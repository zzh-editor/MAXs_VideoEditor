# 安装与依赖

仓库中的 `skills/video-edit/` 是可安装 skill。OpenCode 全局安装：

```bash
npx skills add https://github.com/zzh-editor/MAXs_VideoEditor \
  --skill video-edit --global --agent opencode --copy --yes
```

安装器可能把副本放在 `~/.agents/skills/` 或 `~/.config/opencode/skills/`。以下命令先检查两种常见位置，再运行依赖检查：

```bash
SKILL_DIR="$HOME/.agents/skills/video-edit"
test -f "$SKILL_DIR/SKILL.md" || SKILL_DIR="$HOME/.config/opencode/skills/video-edit"
python3 "$SKILL_DIR/scripts/ensure_dependencies.py" --check
```

检查后只补缺少项：

```bash
SKILL_DIR="$HOME/.agents/skills/video-edit"
test -f "$SKILL_DIR/SKILL.md" || SKILL_DIR="$HOME/.config/opencode/skills/video-edit"
python3 "$SKILL_DIR/scripts/ensure_dependencies.py" --install-missing
```

依赖按 `references/dependencies.json` 的来源仓库分组安装。HyperFrames 已将 `general-video` 并入 `hyperframes`，不再单独安装已退役的 skill。MAXs 与技研Labs 风格、安全框、字幕交接和图表示例都包含在本仓库；`diagram-design`、`lieflat-charts`、`pixelfx` 是可选参考，不会阻塞基础安装。首次安装可能需要克隆较大的 HyperFrames 仓库；脚本默认给 skills CLI 10 分钟，网络较慢时可把 `SKILLS_CLONE_TIMEOUT_MS` 设得更长。

## 随包资源与外部要求

- `assets/fonts/MiSansVF.ttf` 和 `assets/audio/Swoosh_01.wav` 已包含在仓库，项目引用本地副本。
- 渲染需要 Node.js 22+、FFmpeg 和 HyperFrames 支持的 Chrome Headless Shell。可运行 `npx hyperframes doctor --json` 检查；缺少浏览器时运行 `npx hyperframes browser ensure`。

## Node / npx 不在 PATH 或 Windows 执行策略

技能的所有 `npx hyperframes ...` 命令都依赖 Node，但 Node 不一定在系统 PATH 里（mac 的 Homebrew keg-only `node@XX`、nvm/volta/fnm 的版本目录、Windows 的 `%ProgramFiles%\nodejs`）。开工前先运行：

```bash
python3 <skill目录>/scripts/node_env.py
```

它会扫描常见安装位置，找到 node 后打印一段可直接粘贴的 PATH 前缀；找不到就给出安装命令。Windows 上还有一层：PowerShell 会把 `npx` 解析成 `npx.ps1`，而默认 ExecutionPolicy 禁止运行脚本，报 `UnauthorizedAccess`。两个修法：

- 一律用 `npx.cmd` 替代 `npx`（PowerShell 里 `.cmd` 不走脚本策略）；
- 或执行 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` 一次放开当前用户脚本策略。

`scripts/ensure_dependencies.py` 内部已经用 `npx.cmd`（Windows 下），只有 agent 直接在 shell 里敲的命令需要按上面处理。

- Premiere Pro 导入不在依赖管线内，`--check` / `--install-missing` 都不处理 `premiere-pro-mcp`；Premiere Pro、MCP 服务和 Bridge 都是可选外接件，不影响基本剪辑与 MP4 渲染。
- MAXs 官方落版素材不在仓库。需要落版时使用者需提供获准使用的素材；技能不引用个人电脑上的固定绝对路径。
- `lieflat-charts` 上游采用 PolyForm Noncommercial。技能只引用其视觉原则，不复制或打包其代码、模板和素材；商业项目需遵守其许可证说明。
