#!/usr/bin/env python3
"""定位 Node/npx 并打印可导出的 PATH 前缀，不要求 node/npx 已在系统 PATH。

技能的所有 `npx hyperframes ...` 命令都依赖 Node。本脚本扫描各平台常见安装
位置（Homebrew keg-only、nvm、volta、fnm、Windows nodejs / npm / Volta / scoop），
找到后打印一段可直接 source / 赋值到 PATH 的片段，并处理 Windows 的 .ps1
执行策略问题（用 npx.cmd 而非 npx）。

只读环境，不改系统配置；找不到时打印安装提示，退出码 1。
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys

WINDOWS = os.name == "nt"


def node_bin(name):
    """node 目录里的可执行文件名：Windows 带 .exe，其余平台不带。"""
    return name + (".exe" if WINDOWS else "")


def candidates():
    """按顺序返回可能装有 node 的目录，越常用越靠前。"""
    home = os.path.expanduser("~")
    dirs = []
    if WINDOWS:
        dirs += [
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "nodejs"),
            os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"), "nodejs"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "nodejs"),
            os.path.join(os.environ.get("APPDATA", ""), "npm"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Volta", "bin"),
            os.path.join(home, "scoop", "apps", "nodejs", "current"),
        ]
    else:
        dirs += [
            "/opt/homebrew/bin",
            "/usr/local/bin",
            "/usr/bin",
        ]
        dirs += sorted(glob.glob("/opt/homebrew/opt/node@*/bin"))
        dirs += sorted(glob.glob(os.path.join(home, ".nvm", "versions", "node", "*", "bin")))
        dirs.append(os.path.join(home, ".volta", "bin"))
        dirs += sorted(glob.glob(os.path.join(home, ".fnm", "*", "installation", "bin")))

    seen, out = set(), []
    for directory in dirs:
        directory = os.path.normpath(directory) if directory else ""
        if directory and directory not in seen:
            seen.add(directory)
            out.append(directory)
    return out


def has_node(directory):
    return os.path.isfile(os.path.join(directory, node_bin("node")))


def locate():
    for directory in candidates():
        if has_node(directory):
            return directory
    return None


def version_of(exe, cwd=None):
    try:
        out = subprocess.run([exe, "-v"], capture_output=True, text=True,
                             timeout=10, cwd=cwd, check=False)
        return out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
    except (OSError, subprocess.TimeoutExpired, IndexError):
        return ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args()

    on_path = shutil.which("node") is not None and shutil.which("npx") is not None
    found = locate()

    if args.json:
        import json
        print(json.dumps({"on_path": on_path, "node_dir": found}, ensure_ascii=False))
        return 0 if (on_path or found) else 1

    if on_path:
        print(f"node/npx 已在 PATH：node {version_of('node')}")
        _print_windows_hint()
        return 0

    if found:
        version = version_of(os.path.join(found, node_bin("node")))
        print(f"在 {found} 找到 node {version}".rstrip())
        if WINDOWS:
            print(f'把下面这行粘贴进 PowerShell 后再继续：\n  $env:Path = "{found};" + $env:Path')
        else:
            print(f'把下面这行粘贴进当前 shell 后再继续：\n  export PATH="{found}:$PATH"')
        _print_windows_hint()
        return 0

    print("没有在常见位置找到 Node。请先安装 Node.js 22+：", file=sys.stderr)
    if WINDOWS:
        print("  winget install OpenJS.NodeJS.LTS  或到 https://nodejs.org 下载安装包", file=sys.stderr)
    else:
        print("  brew install node@22  或使用 nvm / volta / fnm", file=sys.stderr)
    return 1


def _print_windows_hint():
    if WINDOWS:
        print("Windows 提示：PowerShell 里优先用 `npx.cmd` 而不是 `npx`；"
              "若报 .ps1 禁止运行，执行 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`。")


if __name__ == "__main__":
    sys.exit(main())
