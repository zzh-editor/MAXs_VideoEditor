# 更新记录

## 1.5.1

- `references/subtitle-handoff.md` 固定转写参数：`--language` 按源语言传（中文 `zh`，英文 `en`，不确定时省略让引擎识别），中文横屏 1080p `--max-line-length 25`、9:16 `17`，英文沿用 60/6000；禁止用英文的 60/6000 转中文，也不要把英文音频固定按 `zh` 解码。行长不合意时用 `raw.srt.raw.json` + `raw.srt.vad.json` 跑 `replay_postprocess.py` 重算，不再手写 jieba 重断或去标点。起因是技研课程切片实测中文照抄英文参数，49 条字幕最长 51 字，随后另写脚本重断。
- `references/brand-and-opening.md` 落版改为通用「落版（MAXs / 技研Labs）」：技研Labs 课程切片和直播切片默认接落版、不询问；给出按画幅/语言在项目 assets、同批工程 `.media`、本机品牌包中查找的顺序，找不到才问用户。起因是技研Labs 节目首次交付无落版，用户追加要求后才补。
- SKILL.md 第 1、6 步同步落版措辞。

## 1.5.0

- 新增图解与包装的 anti-slop 审查：`impeccable` 列入 `references/dependencies.json`（仓库 `pbakaus/impeccable`），安装时自包含；SKILL.md 第 6 步要求落稿前跑 `impeccable detect`，命中规则改到清零，品牌例外走 `ignores` 记录。
- 新增 `references/impeccable-review.md`：detector 用法（目标用 HTML 组合文件/预览 URL，不用 SVG，避免欠扫）、critique 深度用法、与自动 hook 的关系（https://impeccable.style/docs/hooks/#allow-the-hook-in-your-harness）。
- SKILL.md 第 7 步：交付续编说明时把 `__SKILL_DIR__` 占位替换成本技能目录绝对路径（配套 1.4.2 的 workflow.md 放开原样复制限制）。

## 1.4.2

- 续编说明的 `node_env.py` 路径改为 `__SKILL_DIR__` 占位；`workflow.md` 放开「原样复制」限制：交付时允许把 `__SKILL_DIR__` 替换成技能实际安装目录的绝对路径，其余内容仍原样保留、不针对项目改写。

## 1.4.1

- 新增 `scripts/node_env.py`：定位 Node/npx 并打印可导出的 PATH 前缀，不要求 node/npx 已在系统 PATH。覆盖 Homebrew keg-only（`/opt/homebrew/opt/node@*/bin`）、nvm/volta/fnm 版本目录、Windows `nodejs`/`npm`/Volta/scoop 常见位置；找不到时给出安装命令。
- Windows 执行策略：PowerShell 里 `npx` 会解析成 `npx.ps1` 报 UnauthorizedAccess。SKILL.md 与 installation.md 统一改为提示用 `npx.cmd`，并说明 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`。`ensure_dependencies.py` 内部早前已按 `.cmd` 处理。
- `assets/continuation-note.txt` 的预览命令改为 Windows / macOS 两版，并指向 `node_env.py`；续编说明仍原样复制，不改写。
- 单测 28 项（新增 `tests/test_node_env.py` 3 例）。

## 1.4.0

- `retime.py` 支持 `--words` 与 `--allow-boundary-clip`：有词级数据时按真实词边界裁剪字幕，替代「切口跨越条目标错」的报错路径；无词级数据时行为不变。
- 新增 `scripts/pipeline_opt.py`：`extract-cues` 从 SRT 提取 15–25 秒高密度候选窗口，免读全量 SRT；`render-chart` 按账号配色 Token 与词级 `step_triggers` 生成图表；`validate-svg` 校验 viewBox、品牌主色与最小字号。
- Premiere Pro MCP 移出依赖管线：`--check` / `--install-missing` 不再检查它，用户明确要求导入时按 `references/premiere-import.md` 手动处理。
- 补测试：词级重映射、边界裁剪、cue 提取与 SVG 校验，单测 25 项。

## 1.3.2

- description 补使用场景与触发词（课程/直播/口播素材、录屏、直播录像、原始录制、现成工程、精剪、去口癖、字幕对时与校对、品牌包装、知识点图解、提问卡、烧录字幕）。触发测试 10 条前后都是 5/5 命中、0 误触，路由无变化，改的是 E0 体检里「没写何时用」的表述缺口。

## 1.3.1

- 第 4 步补词级数据来源：跨剪切点字幕复用 `video-transcribe` 的引擎和环境，不另建转写环境；引擎不可用或没有词级数据时保留整句或列入待确认，禁止改时间戳把条目塞进保留区间。起因是实测中 agent 手改 43.080→43.100 绕开 `retime.py` 的报错。
- On-demand References 表补点 `references/dependencies.json` 与 `references/style-upstreams.json`，两个文件此前从不被 SKILL.md 指向。
- 第 3 步把「保守精剪」定义成具体对象：口吃、自纠改口、说完又否定的重复话默认列入删除，只有伤论点、教学操作或指代时才保留并说明原因。起因是三次实测都只删 1 处、把明显废话留给用户二次确认。

## 1.3.0

- 新增 `references/copy-writing.md`：图表文案七条（标题写所得、每图一个受众标签、品牌主张显式化、两档字数、一图一结论、数字走口径表、内部语汇翻译）与交付前四问；主标题 ≤7 字与「学习的目的：升学与求职」类标签的冲突按两档解决。
- 新增提问卡两段式：触发条件（标题是问句或前 15 秒抛问句、30 秒内给判断）；A 段约 0–3 秒纯文字全屏（`x=10%–88%`、`y=8%–64%`），B 段 A-roll 滑入右下 312×555 并保留提问卡到答案 cue，同一 composition，全片一次；明确不算独立漂浮花字。
- 新增冲击档：全片一个焦点句 `scale 0.92→1.06` 或 `36→56px`、`0.28s power3.out`，仅图形层，不受 A-Roll 不做推拉约束。
- 数字口径表：用户口径优先、可回溯；`BRIEF.md` 记口径，`cards.json` 记 `number_cue` 与 `claim_cue`，交付汇报列出，供逐条抽查。问卷在涉及时长、年限、薪资、人数时同批问一次口径。
- `conceptual-broll.md` 的文案部分改为指向 `copy-writing.md`，候选清单增受众标签、主结论句、数字 cue 与提问卡候选；`SKILL.md` 第 5、6 步、references 表与完成标准同步，回测 prompt 与 eval 各加一条。

## 1.2.0

- SKILL.md 重构为六节结构：When to Use / Outcome / Fixed Workflow（七步含 🔴 STOP）/ Non-Negotiable Constraints / Completion Criteria（含 NO/OK 示例）/ On-demand References；正文不再重复 references 已有细则，96 行压至约 70 行，内容无删减。
- 新增图表占位文字禁令：图表内禁止「口播示例」等非内容文字，所有节点、标签、标题必须由字幕支持。
- 图表风格自包含：diagram-design 51 种类型全量内嵌本地目录（补 SBGN、Requirement traceability、Event modeling、Steps、Unit Grid、Schedule network 六种），运行时不依赖外部 skill；上游同步加类型完整性核对，新增类型自动跟进；风格照搬上游、配色严守账号品牌定义。技研Labs 明确引用 larashero3-dotcom/lieflat-charts 与 patch-gg/pixelfx。
- 多段观点图表呆滞防护：相邻动画段间停留将超 5 秒时，先恢复全覆盖 A-roll，满 5 秒再进入下一段图表 + PIP，类推到底。
- `npx hyperframes init` 关闭自动转写、时间线 `--json` 命令侧筛选两处细节移入 `references/workflow.md`。

## 1.1.9

- HTML 迭代改用 `lint` 快速反馈；批次结束及最终交付前运行完整 `check`，之后再改则重跑。

## 1.1.8

- 口播全屏 A-roll 恢复为常态；加入 PIP 覆盖率与连续时长复查阈值，避免图解和大字报长期压缩说话人。
- 图解动效明确遵循字幕 cue，并要求读取本技能动效参考和 HyperFrames 时间线契约。
- 渲染成功后不再抽取或检查成片帧；保留渲染前视觉检查与渲染后 `ffprobe`/交付件核对。
- 已有工程只索引相关时间线 clip；新增一次生成并复用的精简 cue map。

## 1.1.7

- 口播的全屏 A-roll 恢复为常态；加入 PIP 覆盖率与连续时长复查阈值，避免图解和大字报长期压缩说话人。
- 明确图解动效按字幕 cue 编排，并要求读取本技能动效参考和 HyperFrames 时间线契约。
- 把视觉抽帧检查限定在渲染前；渲染成功后只核对 `ffprobe` 与同名交付文件。

## 1.1.6

- 黄金 30 秒策略可按内容延伸到全片：图表优先，大字报综合相邻字幕信息；对比图逐步揭示时保留先前结果。

## 1.1.5

- MAXs 图解新增安全框占用、字号层级、按字幕推进与进退场节奏规则；大块空白需先重排或放大，不用空卡片填充。

## 1.1.4

- HyperFrames HTML 修改后恢复首帧、图解关键状态抽帧自查；完成自查后仍交由用户在 Studio 做最终验收。

## 1.1.3

- 新项目先导入素材，再用一次批量问卷收集未决选择；后续阶段复用已确认答案，不重复询问。
- HyperFrames 工程默认存入源视频导入目录下的独立文件夹；完成后自动打开 Studio，由用户检查画面，agent 只做结构检查。
- 渲染时原样复制固定续编说明模板；不再按项目动态编写。

## 1.0.6

- MP4 默认烧录字幕，并在 `renders/` 配套输出同名 SRT 和项目续编说明；增加粗剪、图解和渲染的显式 STOP 检查点。包内 SVG 原稿成为图解权威来源，外部图库仅作可选补充；技研Labs 示例文字避开字幕带并有回归测试。

## 1.0.5

- 明确 MAXs 中文竖版落版可与技研Labs 共用作片尾；使用前核对画幅、时长和音轨。

## 1.0.4

- 图表风格和示例随包提供；Diagram Design、Lieflat Charts、PixelFX 改为可选参考，不再阻塞基础安装。

## 1.0.3

- 依赖安装默认允许大型上游仓库最多克隆 10 分钟；保留 `SKILLS_CLONE_TIMEOUT_MS` 覆盖能力。

## 1.0.2

- MAXs 包装先抽 3–5 帧定位福利卡硬字，再按源片实际边界盖卡并放视频标题；不复用固定坐标。
- A-Roll 推拉改为用户明确要求时才加；用户要求撤销时只移除新增推拉，保留既有 PIP 关键帧和 Studio 编辑。

## 1.0.1

- MAXs 包装新增源片 3–5 帧硬字检查；发现营销文字时完整遮罩并让遮罩跟随 A-Roll。
- MAXs 首分钟非图解段支持字幕拍点驱动的 `punch-in` / `pull-out`，并要求全程保留人脸；抠像和字幕外花字不作为默认项。

## 1.0.0

- 补上 HyperFrames talking-head 实践，以及 TikTok、Meta、YouTube 和 Bilibili 的平台/画幅安全区选项；区分官方广告模板与经验值。
- 完善随包依赖来源清单和缺失项安装流程。

## 0.9.0

- 新增依赖清单和检查/安装脚本，分发后可一次补齐视频处理、字幕、HyperFrames、图表样式和特效技能；Premiere MCP 服务仍按需连接。

## 0.8.0

- MAXs 9:16 口播图表统一使用安全框：横向 10%–88%、纵向 8%–59%；适用于 PIP+图表和纯图表。
- 将 Diagram Design、Lieflat Charts、PixelFX 纳入图表风格管线，并加入每 7 天到期时在下一次相关任务中查询上游的规则。

## 0.7.0

- 技研Labs 图解改为活动片段全画幅炭黑底，底部至少 210px 留作字幕禁入区。
- 渲染验证后新增 Premiere Pro 导入确认；用户同意后将独立图解移入工程目录、导入 `hyperframes` bin，并按字幕时间放入序列。

## 0.6.0

- 口播和直播切片默认不加品牌片头、不询问；技研课程/直播继续使用固定片头。
- 区分内容 Hook 与品牌片头；支持 Hook 源段重复、Hook 版 SRT 和主片整体后移，保留原始 SRT。
- Hook 到 A-Roll 的转场请求默认使用账号强调色 0.24 秒推擦。
- `retime.py` 支持 `hook_duplicate`，同时映射 Hook 视频段和字幕。

## 0.5.0

- 中文字幕和新增中文文案统一转为简体；优先使用 `video-transcribe` 的简体提示，若识别结果含繁体，在字幕校对阶段修正，不增加必需依赖。
- Studio 字幕默认放在独立可编辑轨道；渲染前确认是否烧录，干净导出不隐藏或改写主项目轨道。
- 每条视频在字幕定稿后都进行内容扫描；确认后的动画 b-roll 默认集成到主项目 graphics 轨道，单独项目改为用户要求时才使用。

## 0.4.0

- 概念 b-roll 新增四条硬规则：静止段落必须有微妙镜头运动；所有过渡走三次贝塞尔缓动，不用线性插值；平面图形用正交相机正视，避免方框被拉成梯形；说明文字按讲给同学听的口吻写，标题不超过 7 个字。
- 依据「TA 入门课 week10」三条切片产出三段 Three.js b-roll：立方体区间同时驱动材质与粒子、CPU 逐个算与 GPU 并行算、Mesh 表面粒子按三角形与按面积两种分布。
- 暗底版本：背景 `#161616`，强调色仍为 `#ADF911`。
- 使用 TA 入门课的立方体、CPU/GPU 和网格采样主题制作了三段图解样片，用于检验 3D 讲解动效和字幕安全区。
- 0.4.0 管线调整：b-roll 移到字幕完成之后，由技能依据字幕内容自动判定需要图解的区间并输出候选清单（字幕编号、主张、关系、预计时长），用户确认后再制作；b-roll 独立成项目，产出目录默认放在用户传入素材的同级目录（已有项目不搬家）。
- 0.3.3 新增"画面要活就动图形本身"的规则：线条画出来、槽位预亮、阵列闪现；样片里第二条开场用 CPU 槽位逐个预亮 + GPU 阵列闪一下，第三条开场用线段画出容器和两个子系统。
- 0.3.2 修订：去掉全部镜头运动，相机固定不动；新增"相邻两段内容不互相侵入"的交接规则。0.3.1 曾尝试用正交推进代替平移，实际仍会让图形在画面里缓慢位移，已撤回。
- 0.3.1 新增"多个图形用连续形状变化带动视线"的规则，粒子场改分布时用连续形变代替淡入淡出。

## 0.2.0

- 支持把字幕中的知识点做成 3D/图形化 b-roll；原文有比喻时沿用并映射回实际概念，无例子且用户未指定时先询问。
- 概念 b-roll 默认控制在 15–30 秒，写清分镜与字幕来源；已有正确 SRT 时直接使用，不重复转写或擅自读取其他音频。
- 使用 Three.js 时从 HyperFrames 时间确定性地重建每帧，优先把解释做成可独立插入、保留原课音轨的无声视觉段。
- 本版本样片依据 `切片_Enhancer.srt` 第 11–47 条，未使用原 M4A。
- 分镜/样式采用 Lieflat Charts 的 Mono 编辑语法；Three.js 参数与文字层可在 Studio 中调整。

## 0.1.0

- 建立课程切片、直播切片与 A-Roll 口播的 HyperFrames 精剪工作流，入口依次确认账号与视频类型。
- 固定唯一新增字体 MiSans VF；MAXs 使用 `#134FFF`，技研Labs 使用 `#ADF911`。
- 技研课程/直播标题采用透明叠加层，晚视频首帧 5 个输出帧入场；Swoosh 从 0 开始并固定在 `66%` 音量。
- 接入 `video-transcribe` 和 `srt-enhancer`，保留原始词级时间，并通过一份剪辑清单映射音画、字幕与信息卡片。
- 以口播样片验证字体、片头、Swoosh、源视频硬切与时间偏移。
- 验证：HyperFrames 0.8.149 `check --strict` 通过；技能脚本单元测试 8 项通过，SKILL.md 校验通过。

### 0.1.0 时尚未固化的包装

- MAXs 各视频类型的片头样式。
- 技研Labs 口播视频的片头样式。
- 字幕、tips 卡片的最终版式与动效。
