# 图解与包装的 Anti-slop 审查

包装与图解落稿前，对生成的 HTML / SVG 跑一次 `impeccable` 的 anti-slop 检测，把「AI 味」在交付前拦下来。这是 video-edit 第 6 步的必做动作，不依赖 impeccable 的自动 hook。

## 技能来源与安装

`impeccable` 已列入 `references/dependencies.json`（仓库 `pbakaus/impeccable`），`ensure_dependencies.py --check / --install-missing` 会把它装到全局技能目录，通常为 `~/.agents/skills/impeccable`。它是 OpenCode 技能，正文入口在 `.opencode/skills/impeccable/SKILL.md`；自带一个自包含二进制（`scripts/impeccable`），不需要 Node。

技能缺失时先 `python3 scripts/ensure_dependencies.py --install-missing` 补齐，再往下走。

## 默认用法：detector（快、确定性、无 LLM）

`detect` 有 62 条确定性 anti-slop 规则，直接扫文件或目录，不调模型：

```bash
IMPE="$HOME/.agents/skills/impeccable/scripts/impeccable"
test -x "$IMPE" || IMPE="$HOME/.config/opencode/skills/impeccable/scripts/impeccable"

"$IMPE" detect <工程的 .html 组合文件或目录>          # 文本报告，退出码 2 = 有 finding
"$IMPE" detect --json <目标>                          # 机器可读，给后续脚本用
"$IMPE" detect --list-rules                           # 看全部规则 id 与说明
"$IMPE" detect --scope type,layout <目标>             # 只看字型与布局两类
```

**目标必须是 HTML，不要只扫 SVG**：detect 对 `.svg` 只跑正则匹配，`tiny-text`、`low-contrast` 等需要解析页面的规则会跳过，结果是不足额而不是干净。video-edit 的图解是 HyperFrames 的 HTML 组合，把 detect 指向工程的 `index.html` 与 `compositions/*.html`；已在预览时也可扫预览 URL：`"$IMPE" detect http://localhost:<端口>`。

- 退出码 2 = 有 finding，1 = 无法扫描，0 = 干净。命中即按规则方向改到清零，改完重跑一次确认。
- 品牌例外不要静默忽略：用 `"$IMPE" ignores add-value <rule> <value> --reason "<理由>"` 记录，或在文件里加 `<!-- impeccable-disable <rule>: <理由> -->`。无理由的 `--no-config` / 全局关闭等于没查。

## 更深的用法：critique（有 LLM，按需）

当要整体审一整段包装（片头、落版、卡片群）而不是单张图时，加载 impeccable 技能跑 `critique`：

```
@impeccable critique <目标文件或目录>
```

它内部做两次评估（设计评审 + detect 证据）再综合，产出打分与优先级。图表单张图通常 detector 已够，critique 只在对整套包装做最终验收时用，避免每张图都烧一轮子 agent。

## 与自动 hook 的关系

impeccable 还能装一个随编辑自动跑的「设计 hook」，让每次改 UI 文件后自动 detect。它需要 harness 允许才会生效，OpenCode 的配置见 https://impeccable.style/docs/hooks/#allow-the-hook-in-your-harness 。

video-edit 不依赖这个 hook：包装与图解是在交付前显式跑 `detect`，hook 是否开启不影响本步骤。若用户项目里已开 hook，detect 结果会与它一致，不必重复。
