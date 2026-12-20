# Generative Reality Inspire — 目录

生成式沉浸技术目录：可以用来生成并进入情境的模型、产品、API、研究演示、研究与设备。领域包括：视频生成、交互式虚拟人、语音与空间音频、交互式世界模型、三维场景与世界生成、三维资产与动作、捕捉/重建与 4D、智能体与模拟社会、生成式扩展现实体验、沉浸式行为研究与训练，以及平台/API/交付。每个条目都列出核心想法、实现方式、输入、输出、时序（预先生成、回合制、实时、全双工、脚本驱动）与获取方式（开源权重、API、产品、候补、仅研究），并附视频、论文和官方页面链接。由 Reality Design Lab 整理，是一项面向行为科学的生成式沉浸研究议程背后持续更新的综述。技术能力以开发者公布为准。

https://generative.reality.design · 2026-12-20 · 670 个机构与创作者 · 1046 个条目

## AI 助手应如何使用这个文件

- 提出想法时，以下面的具体条目为依据，并说明借鉴的是哪个条目、哪位创作者。
- 引用论文时使用这里给出的 DOI、arXiv 或链接，不要编造参考文献。
- 组合不同条目的输入、输出、时序与获取方式，提出系统与研究方案。
- 技术能力以开发者公布为准，请查看官方页面；不要编造这里没有写到的细节。

## 视频生成

根据文字、图像和参考素材合成视听事件的模型。这是制作情境素材最快的路径，但视频只能观看，不能在其中行动。

### 前沿文生 / 图生视频

闭源旗舰模型（Sora、Veo、可灵、Runway、Luma、海螺、Seedance……），许多已能同时生成声音。

#### Muse Video 2 — Meta (2026-12-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 用一个模型完成生成、续写和编辑，参考素材可以混用，按秒计价；更长的作品靠片段相接，而不是一次生成到底。
- 内容: Meta 的带声音视频模型，2026 年 12 月 16 日与 Muse Image 2 一同发布，可在 Muse 应用和 API 中使用。Muse Video 2 生成 4 至 30 秒的 720p 带声音片段（包括人声和音乐），也可以续写或编辑已有片段。一次请求最多可附 20 张参考图、5 段视频和 5 段音频。API 对输入和输出视频均按每秒 0.08 美元计费，一次渲染需要 1 至 4 分钟。Meta 的文档说明，不同片段之间人物形象、声音和音乐可能不一致。据 The Decoder 报道，发布时 Artificial Analysis 的六个视频榜单中它有五个排名第一。
- 实现方式: 同一个模型（muse-video-2.0）有三种用法：根据文字和参考素材生成、从 previous_video 续写、编辑已有片段。一次请求中的参考素材可以混合图像、视频和音频。
- 参数: 720p · 4–30 s per clip with sound · up to 20 reference images, 5 video clips and 5 audio clips · $0.08 per second of input and output video · render time 1–4 min
- 能力维度: 感知真实感, 创作可及性, 实验控制
- 视频: https://about.fb.com/wp-content/uploads/2026/12/Muse_Header.mp4
- 图片: https://about.fb.com/wp-content/uploads/2026/12/Muse_Image2_Social-Share.png?w=1200 https://research.meta.ai/articles/introducing-muse-image-and-video-2/social/muse-video2-image2-social-v1.webp
- 项目主页: https://research.meta.ai/blog/muse-video2-and-image2
- API 文档: https://dev.meta.ai/docs/muse-video

#### PixVerse V7 — 爱诗科技 PixVerse (2026-12-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 把一分钟的场景写成一份带时间点的脚本：发生什么、何时发生，都在提示词里精确到 0.1 秒，而不是靠拼接短片段完成。
- 内容: PixVerse 的旗舰视频模型，2026 年 12 月 15 日在其网页端、移动端应用和 API 平台上线。测试中的长视频模式可一次生成最长 60 秒、带声音的连续视频，最多 40 个镜头，最高输出 2K；在提示词里写入时间戳（如 [0.5s]），可以把剪辑点、动作、对白和音效精确安排到 0.1 秒。一次请求最多可带 50 张图片、5 段视频和 5 段音频作为参考。PixVerse 称该模型发布当天在 Artificial Analysis 文生视频榜上排名第一；60 秒模式仍在调优中。
- 实现方式: PixVerse 介绍其统一主干 OmniCore 把文本、图像、视频和音频编码到同一表示中，用于生成和编辑，并通过自研稀疏注意力和混合专家设计降低计算量；尚未发表论文。
- 参数: 3–60 s (60 s in beta) · 480p–2K · native audio · 0.1 s timestamp cues · up to 50 images, 5 videos and 5 audio clips as references · about 70 s for a 15 s clip at 480p image-to-video (developer-reported)
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=VBmTo1SeVrM
- 图片: https://media.pixverse.ai/asset/blog/pixverse-v7-press-cover.png?x-oss-process=style/cover-webp-large
- 项目主页: https://pixverse.ai/en/blog/pixverse-unveils-v7
- API 文档: https://platform.pixverse.ai/

#### Kling 4.5 Preview — 快手 / 可灵 (2026-12-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 把长提示词当脚本用：16,000 个 token 的篇幅加上单次 45 秒的时长，一场多镜头的戏可以一次写完，先低成本出草稿，再做最终渲染。
- 内容: 快手下一代可灵视频模型的预览版，2026 年 12 月 14 日向订阅用户开放。Kling 4.5 Preview 一次可生成 3 至 45 秒的视频，同时生成立体声音乐、音效和口型同步的对白；提示词最长可达 16,000 个 token，足以写下逐镜头的脚本。草稿模式先以 480p 出片，确认后再生成 1080p。API（附带 MCP 服务和命令行工具）目前只向部分企业客户和开发者开放，并提供精确模式（Precision Mode）。快手表示，模型在正式发布前仍在打磨。
- 实现方式: 预览版把单次最长 45 秒的生成与“先出 480p 草稿、再渲染 1080p”的流程结合起来。对白支持多种语言的口型同步，配乐为立体声。据 The Decoder 报道，价格从 480p 每秒 0.014 美元、1080p 每秒 0.072 美元起。
- 参数: 3–45 s per pass · 480p draft, 1080p final · prompts up to 16,000 tokens · from $0.014/s (480p) and $0.072/s (1080p), per The Decoder · API for selected enterprise customers and developers
- 能力维度: 感知真实感, 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=-FIY1MrDv-Y
- 图片: https://static-44.klingai-cdn-aws.com/kling-blog/file/c9b0714088d7dcb8b5c2d0881f403940d8d250b4752b3e1d4b0c0446d6138850.png
- 项目主页: https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access
- API 文档: https://kling.ai/dev

#### HappyWan — Alibaba Token Hub (ATH) (2026-12-07)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 一次请求生成 45 秒带声音的视频，并可用几十个参考文件来约束：足以一次做出一个角色贯穿始终的完整短场景，无需拼接片段。
- 内容: 阿里巴巴 ATH 团队继 HappyHorse 之后发布的视频模型，2026 年 12 月 7 日上线百炼（Model Studio）API。一个模型涵盖文生视频、首帧与尾帧控制、参考生视频、视频编辑和续写；最长可生成 45 秒、480p 至 1080p、24 帧/秒的视频，并带有对白、配乐和音效，单次请求最多可传入 70 个参考文件（50 张图片、10 段视频、10 段音频）。更快的 HappyWan Prime 版本能力相同。
- 实现方式: 阿里巴巴尚未公开模型架构；API 以单一模型提供服务，通过任务类型参数（自动、参考、编辑）切换，并分别标注图片、视频和音频参考素材的用途。
- 参数: up to 45 s · 480p / 720p / 1080p · 24 fps · native audio · up to 70 references (50 images, 10 videos, 10 audio clips) · happywan and happywan-prime on Model Studio since 2026-12-07
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=-WJvhER4bxs
- 项目主页: https://help.aliyun.com/en/model-studio/newly-released-models
- API 文档: https://help.aliyun.com/en/model-studio/happywan-video-generation-api-reference

#### MAGI-2 — Sand AI (2026-11-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 带声音的半分钟场景，价格约为同类模型的七分之一，让批量制作同一情境的多个版本更便宜；但成品仍是用来看的，而不是可以在其中行动的。
- 内容: Sand.ai 于 2026 年 11 月 24 日发布的旗舰视频模型：一次生成 4 到 30 秒的 1080p 片段，同时带有对白、音效和音乐；最多接受 20 个图像、视频和音频参考，并能只修改片段中的某一刻而不必整段重做。模型通过 Sand.ai 的应用和 API 提供；与 MAGI-1 和 2026 年 8 月的 114B MAGI-2 Preview 不同，完整模型的权重截至 2026 年 12 月尚未公开。
- 实现方式: Sand.ai 称这是一个 4800 亿参数的混合专家音视频模型，规模约为 2026 年 8 月预览版的四倍，支持多模态参考条件和时间线级别的控制。
- 参数: 480B parameters (mixture of experts) · 1080p · 4–30 s · native audio · up to 20 references · $0.08 per second via API · Artificial Analysis Video Arena v2.1 image-to-video with audio: 1,165 Elo on 2026-11-25, statistically tied for first (developer- and arena-reported)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=in5bRvId5BM
- 项目主页: https://sand.ai/blog/magi-2/

#### Vidu Q4 Preview — 生数科技（Vidu） (2026-10-07)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 候补 / 抢先体验, 产品 / 应用
- 输入: 文字提示, 图像, 语音与音频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 除了参考图像还有参考音频：情境中的角色可以在多个生成镜头里保持同一张脸和同一种声音。
- 内容: Vidu Q4 Preview（2026-10-07）是生数科技下一代旗舰音视频模型的公开预览版，重点在角色表演：面部表情、肢体动作与声音一同生成，可用最多 15 张参考图和 3 段参考音频来约束，输出 2K 或 4K、10 bit 色深。
- 实现方式: 以多张参考图与多段参考音频为条件的音视频联合生成（架构未公开）。
- 参数: 2K / 4K · 10-bit · up to 15 image + 3 audio references · from $0.014/s (launch price)
- 能力维度: 行为似真性, 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=jJcbxCDRRaw
- 图片: https://mmx.prnewswire.com/media/MS2004200/20261007094159EDT_image_1.jpg?id=OA2992270&p=facebook
- 项目主页: https://www.prnewswire.com/news-releases/vidu-launches-q4-preview-making-flagship-ai-video-creation-accessible-to-everyone-302901266.html
- API 文档: https://platform.vidu.com/

#### 可灵 4.0（Kling 4.0） — 快手 / 可灵 (2026-09-28)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 30 秒的长镜头可以在一个连续镜头里容纳一段完整的短互动（接近、交流、反应）。
- 内容: 可灵 4.0 于 2026-09-28 推出（可灵 4.0 Flash 先向部分用户开放），单次生成延长到 30 秒，支持最多 10 个关键帧和最多 15 个组合参考素材、1080p 与 4K 下的 10 bit HDR 以及双声道立体声；可灵将正式全面上线日期定为 2026-10-15。到 2026-10-21，文生、图生、参考生视频和视频编辑接口已可通过 fal 等 API 合作方公开调用（在 fal 上 720p 起价每秒 0.157 美元）。
- 实现方式: 可灵新一代模型；据报道每段最多可用 10 张关键帧图像并输出最高 4K；架构未公开。
- 参数: 3–30 s per generation · up to 10 keyframes · up to 15 reference assets · 720p / 1080p / 4K · 10-bit HDR · stereo audio
- 能力维度: 持久性, 实验控制, 感知真实感
- 视频: https://www.youtube.com/watch?v=nlM7kL3kv_Y
- 项目主页: https://kling.ai/blog/kling-4-vs-3
- API 文档: https://kling.ai/dev

#### 通义万相 3.0（Wan 3.0） — 阿里通义 (2026-08-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 就连最重要的开源视频团队也开始把最新旗舰闭源，开源的 Wan 模型因此落后一代。
- 内容: 通义万相 Wan 3.0 于 2026-08-06 在阿里云开启公测，8 月下旬已在百炼正式提供，并自 2026-08-20 起提供更快的 wan3.0-video-prime 版本；与开源的 Wan 2.1、2.2 不同，它闭源、仅提供 API，可在一个提示中同时接收文本、图像、视频和音频。此前 Wan 2.5（2025 年 9 月）和 Wan 2.6（2025 年 12 月）已加入原生音频与参考角色功能，Wan 2.7（2026-04-03 上线，快照更新至 2026-06-12）又加入了指令式视频编辑，以及最多 5 个图像或视频混合参考、可克隆音色的参考生视频。
- 实现方式: 通过阿里云百炼提供服务的多模态音视频生成模型；截至 2026 年 10 月，架构与权重均未公开。
- 参数: up to 30 s · 1080p (reported)
- 能力维度: 持久性, 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=dC5pu8zL2p8
- 图片: https://img.alicdn.com/imgextra/i1/O1CN01WlNesT1EWvfm8mzKw_!!6000000000360-2-tps-600-315.png
- 项目主页: https://wan.video/
- API 文档: https://www.alibabacloud.com/help/en/model-studio/video-generation

#### FLUX 3 Video — Black Forest Labs (2026-08-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 先出草稿，再定稿：快速预览在定稿时保持相同的主体、构图和动作，实验室可以低成本筛选大量情境变体，只为留下来的那些支付完整画质的费用。
- 内容: FLUX 3 Video 是 Black Forest Labs 的 FLUX 3 模型家族（2026-07-23 发布）中的视频模式，2026-08-04 起通过 BFL API 和合作平台公开：它可根据文字、最多十张定位关键帧，或接着已有片段续写，生成最长 20 秒、带对白、音效和环境声的视频，一次生成可包含多个镜头，还提供低成本的草稿模式，满意后再按原样渲染成完整画质。上线时支持 720p 和 1080p，2026-09-10 增加 2K 和 4K；BFL 预告的开源权重版 FLUX 3 Dev 截至 2026 年 11 月尚未发布。
- 实现方式: 据 BFL 介绍：这是在同一架构中联合训练图像、视频和音频的原生多模态流模型，建立在其对齐生成与理解的 Self-Flow 方法之上；更高分辨率使用同一次生成结果，再经视频上采样器渲染（尚无技术报告）。
- 参数: up to 20 s · 24 fps · 720p / 1080p, 2K and 4K (3840×2176) since 2026-09-10 · native audio · up to 10 keyframes · continuation from up to 4 s of video · 2K $0.40/s, 4K $0.80/s (text-to-video)
- 能力维度: 感知真实感, 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=uqQ_wvhAlJY
- 图片: https://cdn.sanity.io/images/2gpum2i6/production/281b2003f8a62e07391c6085a69ed91eb574d08c-1900x1264.png
- 项目主页: https://bfl.ai/blog/flux-3-video
- API 文档: https://docs.bfl.ai/flux_3/flux3_overview

#### Seedance 2.5 — 字节跳动 Seed (2026-07-31)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 30 秒的单镜头加上续写，足以在不露剪辑痕迹的情况下演完一段完整的互动，从铺垫到后果，让一条提示更接近一场排练过的戏。
- 内容: Seedance 2.5 单次可生成最长 30 秒的音视频，是 Seedance 2.0（15 秒）的两倍，还可多轮续写成几分钟的连贯场景；一次提示最多可放入 30 张图像、10 段视频和 10 段音频作为参考，编辑也能精确到片段中的指定时间点。2026-07-31 在即梦和豆包上线，随后开放 BytePlus ModelArk API（dreamina-seedance-2-5-260628），9 月加入 480p 草稿模式，2026 年 10 月推出 4K 版本，11 月中旬又增加了速度更快、价格更低、仅支持 480p 和 720p 的 Seedance 2.5 Flash（dreamina-seedance-2-5-flash-261115）。2026 年 12 月 16 日，字节跳动在火山引擎 FORCE 大会上发布了后继版本 Seedance 2.6（旗舰版和 Flash 版），API 将随后开放。
- 实现方式: 据字节跳动发布文章：沿用 Seedance 2.0 统一的多模态音视频联合生成架构，强化了对白模、动作和创意参考的理解，加入精确到时间点的音视频编辑、绿幕与机位编辑，以及多轮续写；截至 2026 年 10 月尚无技术报告。
- 参数: 4–30 s per pass + multi-round extension · up to 50 references (30 images, 10 videos, 10 audio) · 480p / 720p / 1080p 10-bit, 4K tier (2026-10-23) · Flash tier 480p / 720p (2026-11) · 24 fps · ModelArk $10.70 per M tokens
- 能力维度: 持久性, 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=LO9VdcXrdWo
- 项目主页: https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
- API 文档: https://docs.byteplus.com/en/docs/ModelArk/1520757

#### Grok Imagine Video 1.5 — xAI (SpaceXSI) (2026-06-03)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示, 语音与音频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 前沿视频模型同时通过聊天应用和开发者 API 提供：生成速度正与画质一样成为主要指标。
- 内容: Grok Imagine Video 1.5 是 xAI 的图生视频模型，提供于 Grok 应用中，并自 2026-06-03 起以 grok-imagine-video-1.5-preview 进入 xAI API：根据描述运镜、节奏与声音的提示让一张静态画面动起来，最高 720p，每段约 25 秒生成。2026-08-07 又推出支持文字、图像与声音参考、可输出 1080p 的版本。
- 实现方式: 闭源图生视频模型，可用提示控制镜头、运动与声音（架构未公开）。
- 参数: 720p in ~25 s (claimed) · up to 10 s per API call · references version: up to 1080p
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=SIfDV2JjLL4
- 图片: https://media.x.ai/v1/website/grok-imagine-1-5-og-342e9fa3.webp
- 项目主页: https://x.ai/news/grok-imagine-1-5
- API 文档: https://docs.x.ai/docs/guides/video-generations

#### Gemini Omni — 谷歌 DeepMind (2026-05-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 生成与编辑合并为一场对话：情境可以逐镜修改（“让旁观者转过身”），而不必整段重新抽卡。
- 内容: Google 在 2026-05-19 I/O 上发布的 Veo 系列后继。首个模型 Gemini Omni Flash 可接受文本、图像、音频与视频的任意组合，生成带声音的视频或通过对话修改视频，已上线 Gemini 应用、Flow、YouTube Shorts 与 Google Vids；在 Gemini API 中于 2026-06-30 进入预览，2026-08-27 以 gemini-omni-1.1-flash 正式发布（GA）。Gemini Omni 1.2 Flash（2026-11-05 在 API 中正式发布）把单段时长提高到 15 秒，可续写到 30 秒，能在最多六张参考图之间保持角色一致，视频输出价格下调 30%；gemini-omni-1.1-flash 已于 2026-12-10 弃用，对它的请求现在会转到 1.2 Flash，并按 1.2 Flash 的价格计费。
- 实现方式: 原生多模态的 Gemini 系列生成模型，可接收最长约 3 秒的参考视频以及图像和音频；DeepMind 称其在编辑以及文生、图生、参考生成视频的人工评测中领先。
- 参数: 360p / 720p · 1080p and 4K via upscaling · up to 3 s video reference · API GA 2026-08-27 · 1.2 Flash (2026-11-05): up to 15 s, extension to 30 s, 6 reference images, $12 per M video output tokens
- 能力维度: 实验控制, 共创与能动性, 创作可及性
- 视频: https://www.youtube.com/watch?v=KUyRq7szZsM
- 项目主页: https://deepmind.google/models/gemini-omni/
- API 文档: https://ai.google.dev/gemini-api/docs/video

#### HappyHorse — Alibaba Token Hub (ATH) (2026-04-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 匿名登榜说明前沿变化之快：阿里另一支团队未经发布的模型，在人类偏好评测中胜过了老牌视频模型。
- 内容: HappyHorse 是阿里巴巴的音视频模型，2026 年 4 月先以匿名身份出现在 Artificial Analysis 视频竞技场，据媒体报道一度排名第一，之后阿里巴巴 ATH 集团才认领。HappyHorse 1.0 于 2026-04-21 登陆百炼 API（文生、图生、参考生视频及视频编辑），HappyHorse 1.1 于 2026-06-16 推出；两者都能一次生成最长 15 秒、带声音的 1080p 视频。
- 实现方式: 据社区整理的资料，是一个对文本、图像、视频与音频 token 统一做自注意力的 150 亿参数 Transformer（未经阿里论文证实）。
- 参数: up to 15 s · 1080p · native audio · 1.0 API 2026-04-21 · 1.1 API 2026-06-16
- 能力维度: 感知真实感, 行为似真性
- 视频: https://www.youtube.com/watch?v=65EBGlhn-lQ
- 项目主页: https://www.alibabacloud.com/help/en/model-studio/newly-released-models
- API 文档: https://www.alibabacloud.com/help/en/model-studio/video-generation

#### PixVerse V6 — 爱诗科技 PixVerse (2026-03-30)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 智能体现在可以在命令行里直接生成带声音的多镜头成片，情境的多个变体无需剪辑即可批量产出。
- 内容: PixVerse V6（2026-03-30）是 PixVerse 应用的旗舰视频模型：一条提示即可生成最长 15 秒、1080p、带原生音频的多镜头短片，并在镜头切换间保持角色情绪，还可以由编程智能体通过命令行工具调用。它之前是 PixVerse V5（2025）、V5.5（2025-12-01，加入带配音和口型同步的多镜头）和 V5.6（2026-01-26）；V6 的文生、图生、首尾帧和多参考生视频模型于 2026-10-22 上架阿里云百炼。
- 实现方式: 闭源音视频联合生成模型，支持多镜头规划（架构未公开）。
- 参数: up to 15 s · 1080p · native audio · multi-shot
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=m-qRU0SY8NQ
- 图片: https://media.pixverse.ai/asset/blog/pixverse-v6-launch-press-release-cover-20260330.webp?x-oss-process=style/cover-webp-large
- 项目主页: https://pixverse.ai/en/blog/pixverse-launches-v6-advancing-ai-video-generation
- API 文档: https://platform.pixverse.ai/

#### Seedance 2.0 — 字节跳动 Seed (2026-02-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 在一个提示中同时给出音频、动作和镜头参考，带来导演级的控制，也让肖像授权成为必须的设计要求。
- 内容: Seedance 2.0（2026-02-12 在字节跳动的即梦与豆包中公开上线，4 月经 BytePlus ModelArk 面向全球）可根据文本以及最多 9 张图像、3 段视频和 3 段音频的任意组合，联合生成 4–15 秒的音视频，并支持续写和编辑。据媒体报道，字节跳动在发布后不久暂停了真人参考素材上传；目前使用真人肖像作为参考需要身份验证或事先取得合法授权。该系列还包括 2.0 Fast、2.0 Mini（模型快照 2026-06-15）和 4K 档（2026 年 7 月前推出）；后继版本 Seedance 2.5（2026-07-31）现为单独条目。
- 实现方式: 统一的多模态音视频联合生成架构，接受文本、图像、音频与视频输入（据 Seedance 2.0 技术报告）。
- 参数: 4–15 s · 480p / 720p / 1080p, 4K 10-bit tier · 24 fps · up to 9 images + 3 videos + 3 audio refs · ModelArk dreamina-seedance-2-0-260128 · ≈ $0.07/s (480p) to $0.78/s (4K), 5 s examples
- 能力维度: 感知真实感, 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2604.14148 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=l89woJ0jidw
- 项目主页: https://seed.bytedance.com/en/seedance2_0
- API 文档: https://docs.byteplus.com/en/docs/ModelArk/1520757

#### 可灵 3.0（Kling 3.0） — 快手 / 可灵 (2026-02-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 可以指定谁在何时说话，多人短对话场景因此可以用作刺激材料。
- 内容: 可灵 3.0（2026-02-04）可生成最长 15 秒的多镜头序列，带原生音频和多语种、口型同步的对白，用户可指定由谁说话；“Omni”版本可用参考视频和图像保持角色一致。
- 实现方式: 沿用 Kling-Omni 架构，加入音视频联合生成与分镜式多镜头规划（据快手新闻稿）。
- 参数: up to 15 s · multi-shot · speech in EN / ZH / JA / KO / ES
- 能力维度: 行为似真性, 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=XD_7FNPhZQY
- 项目主页: https://kling.ai/
- API 文档: https://app.klingai.com/global/dev

#### Vidu Q3 — 生数科技（Vidu） (2026-02-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 体现了国内团队的迭代速度：不到两年推出四代 Vidu，每代都新增参考生成或音频能力。
- 内容: Vidu Q3（2026 年 2 月初）是生数科技的音视频模型，可生成带同步语音和声音的片段，参考生视频的一致性较强。生数科技于 2024 年 4 月与清华大学推出 Vidu 系列，是国内首个 Sora 级模型；2026 年 10 月 Vidu Q4 处于预览阶段。
- 实现方式: 基于清华提出的 U-ViT 扩散 Transformer，扩展到音视频联合生成；Q3 细节未公开。
- 能力维度: 创作可及性, 持久性
- 视频: https://www.youtube.com/watch?v=QQloL2IW8kA
- 项目主页: https://www.vidu.com/
- API 文档: https://platform.vidu.com/

#### Seedance 1.5 pro — 字节跳动 Seed (2025-12-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 字节跳动的视频模型从这里开始“开口说话”：人声、音效与镜头在一次生成中统一规划，生成的场景自带声音，而不是一段等待配音的无声片段。
- 内容: Seedance 系列中第一个让声音与画面一起生成的模型：根据文字提示或首帧图像，生成 4–12 秒带对白、人声和空间音效的片段，口型可与多种语言和中文方言同步，也能按要求完成长镜头、希区柯克变焦等运镜。可在即梦（Dreamina）和豆包中使用，也可通过火山方舟与 BytePlus ModelArk 的 API 调用（seedance-1-5-pro-251215）。
- 实现方式: 据技术报告：视频与音频双分支的扩散 Transformer，通过跨模态联合模块连接；在多阶段音视频数据流程上训练，并进行 SFT 和基于多维奖励模型的 RLHF；另有一套推理加速方案，字节跳动称可提速 10 倍以上。
- 参数: joint audio-video · 480p–1080p · 24 fps · 4–12 s · T2V / I2V / first-last frame · ModelArk $1.2–2.4 per M tokens (online)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2512.13507 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=LQ4Wbk1Kejs
- 项目主页: https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro
- API 文档: https://docs.byteplus.com/en/docs/ModelArk/1520757

#### Gen-4.5 — Runway (2025-12-01)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 前沿模型竞争的重点从分辨率转向身体与物体的物理合理性。
- 内容: Gen-4.5（2025-12-01）提升了动作质量、物体的重量感与提示遵循；Runway 称其发布时以 1247 Elo 位列 Artificial Analysis 文生视频榜首。图生视频功能于 2026 年初推出。
- 实现方式: Runway 新一代视频扩散模型，在 NVIDIA Hopper 与 Blackwell GPU 上训练；细节未公开。
- 参数: #1 Artificial Analysis T2V at launch · 1,247 Elo (Runway claim)
- 能力维度: 行为似真性, 感知真实感
- 视频: https://www.youtube.com/watch?v=ei2PsDpPbB4
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/images/research/gen/launch-post/card-gen-4.5.png
- 项目主页: https://runwayml.com/research/introducing-runway-gen-4.5
- API 文档: https://docs.dev.runwayml.com/

#### Veo 3.1 — 谷歌 DeepMind (2025-10-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 参考图和首尾帧让研究者能在多个片段中固定同一角色与场景，是迈向可控刺激材料集的第一步。
- 内容: Veo 3.1（2025-10-15）在 Veo 3 基础上带来更丰富的原生音频和更好的提示遵循，并在 Flow 与 Gemini API 中提供“素材生成视频”（参考图）、首尾帧过渡，以及延展到一分钟以上的场景扩展。更便宜的 Veo 3.1 Lite 于 2026-03-31 进入预览；Google 将于 2026-10-22 关闭 Gemini API 中的 Veo 3.1 预览端点，改由 gemini-omni-1.1-flash 取代，而 Vertex AI 上正式版 veo-3.1-generate-001 至少支持到 2026-11-17。
- 实现方式: Veo 3 的后继版本，支持参考图条件、首尾帧插值，以及从上一段最后一秒接着生成的片段延展。
- 参数: 8 s per clip · extend to 60 s+ · 720p / 1080p · native audio
- 能力维度: 实验控制, 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=I06Ef8alr2Y
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Veo3.1_Social_v3.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/products/veo-updates-flow/
- API 文档: https://ai.google.dev/gemini-api/docs/video

#### Sora 2 — OpenAI (2025-09-30)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 经授权的肖像插入把视频模型变成了社交媒介；而它在数月内下线，也提醒需要稳定模型版本的研究注意风险。
- 内容: OpenAI 的第二代视频模型，2025-09-30 随一款社交 iOS 应用发布，可生成带同步对白和音效的片段，并能插入经过验证用户的“客串”（cameo）形象。该应用于 2026-04-26 关闭，API 于 2026-09-24 停止。
- 实现方式: 音视频联合生成；OpenAI 称物理合理性有所提升（投篮不中会反弹，而不是瞬移进篮筐），并能遵循多镜头指令；架构未公开。
- 参数: synchronized audio · cameos · app 2025-09-30 → closed 2026-04-26
- 能力维度: 感知真实感, 行为似真性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=lEcg6AJ6DVY
- 图片: https://images.ctfassets.net/kftzwdyauwt9/1Q8NDmnyavsoPAKDlWpW18/a1f595376097668d1772c9cac40fc8ee/16_x_9____1_.png?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/sora-2/

#### Ray3 — Luma AI (2025-09-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 会自我审阅草稿的模型，预示着在呈现之前先按规格检查场景的生成闭环。
- 内容: Ray3（2025-09-18）是 Luma 的“推理型”视频模型，会评估并修正自己的草稿，并能导出 16 位 HDR 以接入影视流程；Ray3.14（2026-01-26）改为原生 1080p，Ray3.2（2026-06-09）支持每段最多 16 个关键帧。
- 实现方式: Luma 称其在视频扩散模型之上加入多模态推理阶段来规划与评估生成结果，并针对 HDR 输出进行训练。
- 参数: 16-bit HDR · draft mode · Ray3.2: up to 16 keyframes
- 能力维度: 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=z2UIcD2xvsA
- 图片: https://cdn.sanity.io/images/2ylxvaa2/production/3f83440c074f2a5e161d1975975cafeb73a81a78-1920x1080.png?rect=0,36,1920,1008&w=1200&h=630&fm=jpg
- 项目主页: https://lumalabs.ai/ray
- API 文档: https://docs.lumalabs.ai/

#### MuseSteamer — 百度 (2025-07)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 平面视频, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 又一家厂商的图生视频模型能连同画面一起生成语音和声音，说明原生音频在 2025 年很快从卖点变成了默认配置。
- 内容: MuseSteamer 是百度的图生视频模型，2025 年 7 月初面向企业客户推出 Turbo、Lite、Pro 三个版本，可生成最长 10 秒的 1080p 视频，部分版本带合成语音和音效；百度报告其 VBench 图生视频得分为 89.38%。MuseSteamer 2.0（2025-08-27）为整个产品线加入带声音的版本，通过百度“绘想”AI 视频创作平台提供。
- 实现方式: 可选同时生成音频的图生视频扩散模型；百度未公开架构细节。
- 参数: up to 10 s · 1080p · Turbo / Lite / Pro · VBench I2V 89.38% (developer-reported)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=uhRHUBN546w
- 项目主页: https://huixiang.baidu.com/

#### Marey — Moonvalley (2025-07-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 仅用授权数据训练，回应了机构使用生成素材前必须面对的数据来源问题。
- 内容: Moonvalley 的 Marey（2025 年 7 月公开上线）只用授权素材训练，面向影视创作者，提供镜头路径重设、姿态迁移等镜头与动作控制。
- 实现方式: Moonvalley 称其基于商业授权视频训练，并与动画工作室 Asteria 共同开发。
- 参数: 1080p · 24 fps
- 能力维度: 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=YbhQnzYAIjM
- 项目主页: https://www.moonvalley.com/

#### 海螺 02（Hailuo 02） — 稀宇科技 MiniMax（海螺 AI） (2025-06-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 可信的全身动作，是以身体行为作为刺激的情境的前提。
- 内容: MiniMax 的海螺 02（2025-06-18）可生成原生 1080p 片段，以体操、杂技等复杂全身动作著称。其小版本更新海螺 2.3 与 2.3 Fast（2025-10-28）改进了肢体动作、面部表情、物理真实感和提示遵循；MiniMax 2026 年的视频旗舰是开放权重的 H3。
- 实现方式: MiniMax 称其采用 NCR（噪声感知计算重分配）架构，训练与推理效率约提升 2.5 倍，参数量为海螺 01 的 3 倍、训练数据为 4 倍。
- 参数: 1080p · 6 s / 768p · 10 s
- 能力维度: 行为似真性, 感知真实感
- 视频: https://www.youtube.com/watch?v=J18idUz87LA
- 项目主页: https://www.minimax.io/news/minimax-hailuo-02
- API 文档: https://platform.minimax.io/docs

#### Midjourney Video V1 — Midjourney (2025-06-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 平面视频
- 核心想法: Midjourney 把它定位为从审美导向的图像模型迈向实时开放世界模拟的一步。
- 内容: Midjourney 首个视频模型（2025-06-18）可把任意 Midjourney 图像做成 5 秒动画，可延展到约 21 秒，运动方式可自动生成或由提示指定。
- 实现方式: 提供“低/高”两档运动强度的图生视频模型；架构未公开。
- 参数: 480p · 5 s, extendable to ~21 s
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=E9PvSeIO5NY
- 项目主页: https://updates.midjourney.com/introducing-our-v1-video-model/

#### Seedance 1.0 — 字节跳动 Seed (2025-06-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 一次生成即可完成多镜头叙事（切换、反打、特写）。
- 内容: 字节跳动 Seed 的 Seedance 1.0（2025-06-11）可生成 1080p 多镜头片段，切镜后主体保持一致；字节跳动称其发布后在 Artificial Analysis 文生与图生视频竞技场排名第一。它有 Lite、Pro 和 Pro Fast 等版本（API 快照日期分别为 2025-04-28、2025-05-28 和 2025-10-15）；在 Seedance 1.5 pro、2.0 和 2.5 推出之后，截至 2026 年 10 月 Pro 与 Pro Fast 仍可通过 BytePlus ModelArk API 调用。
- 实现方式: 据技术报告：采用时空解耦层的扩散 Transformer，结合多源数据筛选、RLHF，以及约 10 倍加速的蒸馏推理方案。
- 参数: 480p–1080p · 24 fps · 2–12 s · multi-shot · ModelArk ids seedance-1-0-lite (250428), seedance-1-0-pro-250528, seedance-1-0-pro-fast-251015 · Pro $2.5, Pro Fast $1.0 per M tokens (online)
- 能力维度: 持久性, 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2506.09113 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=F7wNbB0_uyk
- 项目主页: https://seed.bytedance.com/en/seedance
- API 文档: https://docs.byteplus.com/en/docs/ModelArk/1520757

#### Veo 3 — 谷歌 DeepMind (2025-05-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 声音与口型同步的语音随画面一起生成，生成场景因此能承载社交互动，而不只是一段画面。
- 内容: Veo 3（2025-05-20 Google I/O）可一次生成视频及对白、音效和环境声，使生成场景里“会说话的角色”变得普遍；DeepMind 2025 年 9 月的论文称它能零样本完成感知与物理类任务。其 veo-3.0 API 端点已于 2026-06-30 在 Gemini API 与 Vertex AI 上关闭，由 Veo 3.1 取代。
- 实现方式: 音视频联合扩散模型；论文《Video models are zero-shot learners and reasoners》仅靠提示就用 62 类任务对其进行测试。
- 参数: 8 s · 720p / 1080p · native audio
- 能力维度: 感知真实感, 情境可达性, 行为似真性
- 论文: https://arxiv.org/abs/2509.20328 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=QYnJ3qJ5qJQ
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/5.20v2_SS_1920x1080.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/
- API 文档: https://ai.google.dev/gemini-api/docs/video

#### Vidu Q1 — 生数科技（Vidu） (2025-04-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 用同一条提示同时生成画面和定时音效，让声音成为场景描述的一部分，而不是另一道后期工序。
- 内容: Vidu Q1（2025-04-21）是生数科技的第一款“Q”系列模型：可生成 5 秒 1080p 视频，包括在给定首帧和尾帧之间生成过渡，并能根据文字指令配上与画面同步的 48 kHz 音效、环境声或音乐；生数称其发布时在 VBench 上排名第一。之后是 2025 年秋季的 Vidu Q2（参考生视频于 2025-10-21 上线），再到 2026 年 2 月的 Vidu Q3。
- 实现方式: 很可能沿用生数科技的 U-ViT 路线扩散 Transformer，支持首尾帧条件，并能用文字生成分层、带时间点的音轨（据发布报道每条最长 10 秒）；未公开架构细节。
- 参数: 1080p · 5 s · first-last frame · 48 kHz audio (developer-reported)
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=pvfTkhg8jaA
- 项目主页: https://www.vidu.com/
- API 文档: https://platform.vidu.com/

#### Seaweed-7B：低成本训练的视频生成基础模型（Seaweed-7B） — 字节跳动 Seed (2025-04-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 一个在有限算力下训练的中等规模视频模型，可以成为虚拟人、多镜头故事和实时流式生成的共同底座；同一个实验室的研究线正是这样延伸到多种情境类型的。
- 内容: 字节跳动 Seed 的“Seed-Video”研究型基础模型：一个约 70 亿参数的扩散 Transformer，单镜头最长可生成 20 秒（续写后约一分钟），也能生成多镜头故事，其中一个变体还能与视频同步生成音频。OmniHuman、Phantom、Long Context Tuning 以及 APT 实时模型都建立在它之上。
- 实现方式: 据技术报告：一个从零训练的 70 亿参数扩散 Transformer，在视频、图像与文本数据上使用约 66.5 万 H100 GPU 小时训练；报告记录了在这一算力预算下的设计取舍，下游任务通过轻量微调或继续训练加入。
- 参数: 7B · 665k H100 GPU hours · single shot up to 20 s, ~1 min with extension
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2504.08685 (arXiv 2025)
- 视频: https://seaweed.video/assets/hero/hero.mp4
- 图片: https://seaweed.video/assets/misc/og.jpg
- 项目主页: https://seaweed.video/

#### Gen-4 — Runway (2025-03-31)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 跨镜头保持身份一致，是把零散片段变成有固定角色的情境的关键。
- 内容: Gen-4（2025-03-31）只需一张参考图即可在多个镜头间保持角色、物体与场景一致，同一个人可以出现在不同光照和场景中。
- 实现方式: 带视觉参考（References）条件的图生视频扩散模型，用参考图约束身份与风格；架构未公开。
- 参数: 5 / 10 s · 720p
- 能力维度: 持久性, 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=uRkfzKYFOxc
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/content/images/card_gen4post.jpg
- 项目主页: https://runwayml.com/research/introducing-runway-gen-4
- API 文档: https://docs.dev.runwayml.com/

#### Firefly 视频模型（Firefly Video Model） — Adobe (2025-02-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 训练数据的来源成了产品卖点，这对需要审核刺激材料版权的机构很重要。
- 内容: Adobe 的 Firefly 视频模型（2025-02-12 公开测试）可在 Firefly 网页应用与 Premiere Pro 中根据文字或图像生成视频片段，并提供镜头角度与景别控制；Adobe 称其只用授权与公有领域内容训练，因此“可安全商用”。
- 实现方式: 扩散视频模型，只用 Adobe Stock 等授权内容与公有领域素材训练，从不使用用户内容（据 Adobe；架构未公开）。
- 参数: 1080p (beta, 2025)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=fjk2mMFBpRo
- 图片: https://blog.adobe.com/en/publish/2025/02/12/media_19846d436079bbe9de6505cc71ae92758436e7468.png?width=1200&format=pjpg&optimize=medium
- 项目主页: https://blog.adobe.com/en/publish/2025/02/12/meet-firefly-video-model-ai-powered-creation-with-unparalleled-creative-control

#### Veo 2 — 谷歌 DeepMind (2024-12-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 镜头类型和运镜成为可靠的提示参数，适合需要特定视角的情境素材。
- 内容: 第二代 Veo（2024-12-16），物理表现与镜头控制更好，最高可输出 4K；DeepMind 称其在发布时的人类偏好对比中优于 Sora Turbo、可灵与 MiniMax。后来开放于 Gemini API、Gemini 应用与 YouTube Shorts；其 Gemini API 端点（veo-2.0-generate-001）已于 2026-06-30 关闭。
- 实现方式: 基于扩散的视频模型，强化了对物理、人体运动与电影摄影的建模；细节未公开。
- 参数: up to 4K · 8 s clips (API)
- 能力维度: 感知真实感, 实验控制, 行为似真性
- 视频: https://www.youtube.com/watch?v=PEUcCF-jVCI
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/12-16-24_GenMedia_16x9.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/models-and-research/google-labs/video-image-generation-update-december-2024/
- API 文档: https://ai.google.dev/gemini-api/docs/video

#### Movie Gen — Meta (2024-10-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 把个性化、编辑和声音放进同一个系统，并发布了同代最详细的公开技术报告之一。
- 内容: Meta 的 Movie Gen（2024-10-04）是一套研究模型，可生成 16 秒 1080p 视频，用一张人物照片做个性化，用文字编辑视频，并配上同步音效和音乐；未作为独立产品发布。
- 实现方式: 300 亿参数、以流匹配训练的视频 Transformer，外加 130 亿参数的音频模型，详见 92 页技术报告。
- 参数: 30B video · 13B audio · 16 s · 16 fps · 1080p (upsampled)
- 能力维度: 感知真实感, 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2410.13720 (arXiv 2024)
- 视频: https://www.youtube.com/watch?v=FHSSx4dUs7E
- 项目主页: https://ai.meta.com/research/movie-gen/

#### Gen-3 Alpha — Runway (2024-06-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 明确把商用视频生成定义为世界建模，Runway 后来把这条路线延续到交互式 GWM 模型中。
- 内容: Gen-3 Alpha（2024-06-17）是 Runway 在新的大规模多模态训练设施上训练的第一个模型，人物表情丰富，时间维度的控制更细；Runway 把它定位为迈向“通用世界模型”的一步。
- 实现方式: 在视频与图像上联合训练的扩散模型，使用描述详细、时间上密集的字幕。
- 参数: 10 s · 1280×768
- 能力维度: 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=nByslCkykj8
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/blog/images/research-001.jpg
- 项目主页: https://runwayml.com/research/introducing-gen-3-alpha
- API 文档: https://docs.dev.runwayml.com/

#### Dream Machine — Luma AI (2024-06-12)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 2024 年年中的免费公开访问，让学生当天下午就能上手测试视频生成。
- 内容: Luma 的 Dream Machine（2024-06-12）让高质量的文生/图生视频模型可以在网页上免费试用，约两分钟生成 120 帧片段，是最早向所有人开放的 Sora 级工具之一。
- 实现方式: 直接在视频上训练的 Transformer 视频扩散模型（Luma Ray1）。
- 参数: 5 s · 120 frames
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=Zb3tffmBPRE
- 图片: https://cdn.sanity.io/images/2ylxvaa2/production/b31d99c8312ed2f74080e118e9d58bf6b2b6e953-1200x630.png?w=1200&h=630&fm=jpg
- 项目主页: https://lumalabs.ai/dream-machine
- API 文档: https://docs.lumalabs.ai/

#### 可灵（Kling） — 快手 / 可灵 (2024-06-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 表明一家中国短视频平台能比 OpenAI 早数月把前沿视频生成交到数百万用户手中。
- 内容: 快手首个可灵模型（2024-06-06）是第一个公众能用上的 Sora 级文生视频模型，官方称可生成最长两分钟、1080p、30 fps 的视频；2024 年 7 月面向全球开放。
- 实现方式: 快手称其采用扩散 Transformer、3D VAE 与三维时空注意力，并基于快手规模的视频数据训练。
- 参数: up to 2 min · 1080p · 30 fps (claimed)
- 能力维度: 感知真实感, 持久性, 创作可及性
- 视频: https://www.youtube.com/watch?v=BKNAXS0keoQ
- 项目主页: https://kling.ai/
- API 文档: https://app.klingai.com/global/dev

#### Veo — 谷歌 DeepMind (2024-05-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 候补 / 抢先体验
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 把电影语言当作控制接口：用摄影师的术语来指挥一个镜头。
- 内容: Google DeepMind 首个 Veo 模型，于 2024-05-14 Google I/O 发布，可生成超过一分钟的 1080p 片段，并理解“延时”“航拍”等电影术语；最初只通过 VideoFX 向部分创作者开放。
- 实现方式: 以文本、图像或视频为条件的潜空间扩散 Transformer；DeepMind 称其建立在 GQN、Phenaki、WALT、VideoPoet 与 Lumiere 等工作之上。
- 参数: 1080p · > 60 s (claimed)
- 能力维度: 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=dKAVFLB75xs
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/IO24_Gen_Media_Header_1.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/products/google-generative-ai-veo-imagen-3/

#### Sora — OpenAI (2024-02-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 让“视频模型即世界模拟器”成为整个领域的叙事：一分钟长镜头基本保持物体与空间一致，但人无法在其中行动。
- 内容: OpenAI 的首个文生视频模型，2024 年 2 月以预览形式发布，展示了长达一分钟、场景与镜头运动保持连贯的 1080p 镜头，2024 年 12 月作为产品上线。OpenAI 已于 2026-04-26 关闭 Sora 应用，并于 2026-09-24 停止 API。
- 实现方式: 在压缩视频潜空间的时空块（spacetime patches）上训练扩散 Transformer，训练数据为不同时长、分辨率与画幅的视频和图像。
- 参数: up to 60 s · up to 1080p (Feb 2024 preview)
- 能力维度: 感知真实感, 持久性, 情境多样性
- 论文: https://openai.com/index/video-generation-models-as-world-simulators/ (OpenAI technical report 2024)
- 视频: https://www.youtube.com/watch?v=HK6y8DAPN_0
- 图片: https://images.ctfassets.net/kftzwdyauwt9/8264d3d7-922c-4343-dde924eae75b/c9f68101050dc2a6caaac2f434c0da5e/paper-airplanes.jpg?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/sora/

#### Lumiere — 谷歌 (2024-01-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 对需要在物理上看起来连续的运动而言，整体的时间一致性胜过拼接关键帧。
- 内容: Google Research 的 Lumiere（2024-01-23）一次性生成整段时长，而不是先生成关键帧再插帧，因此运动更连贯；演示包括风格化生成、动态照片（cinemagraph）和视频修补。
- 实现方式: 在预训练文生图扩散模型上构建的时空 U-Net（STUNet），在空间和时间两个维度同时下采样。
- 参数: 80 frames · 16 fps · 5 s
- 能力维度: 行为似真性, 实验控制
- 论文: https://arxiv.org/abs/2401.12945 (SIGGRAPH Asia 2024)
- 视频: https://www.youtube.com/watch?v=f9ThAzZs32M
- 图片: https://lumiere-video.github.io/images/lumiere_frame_poster.jpg
- 项目主页: https://lumiere-video.github.io/

#### Pika 1.0 — Pika (2023-11-28)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 较早表明推动生成视频大众化的是好玩的编辑功能，而不只是画质。
- 内容: Pika 1.0（2023-11-28）把起家于 Discord 的 Pika 机器人变成网页上的“想法生成视频”平台，提供文生视频、让图片动起来，以及局部修改、画面扩展等视频内编辑。
- 实现方式: 自研视频扩散模型；后续 Pika 2.x 加入了 Pikaffects 特效和场景素材组合等功能。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=6b10jGNNbXQ
- 图片: https://pika.art/brand/opengraph.png
- 项目主页: https://pika.art/

#### Gen-2 — Runway (2023-03-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 在视频生成达到照片级真实之前两年，就把“用提示生成片段”交到了非工程师手中。
- 内容: Runway 的 Gen-2（2023-03-20）是首个商用文生视频模型，可在面向影视创作者的网页编辑器中把一句提示或一张图变成 4 秒短片。
- 实现方式: 潜空间视频扩散模型，在 Runway Gen-1（结构与内容引导）的基础上加入文本和图像条件。
- 参数: 4 s clips (at launch)
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=trXPfpV5iRQ
- 图片: https://runway-static-assets.s3.amazonaws.com/site/images/news/Researchhub_014.jpg
- 项目主页: https://runwayml.com/research/gen-2

#### Imagen Video — 谷歌 (2022)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 级联扩散证明了高分辨率可以实现，代价是串联七个模型。
- 内容: Google Research 的 Imagen Video（2022-10-05）可从文字生成 5.3 秒、1280×768、24 fps 的片段，是当时保真度最高的文生视频结果，但从未公开发布。
- 实现方式: 由七个视频扩散模型组成的级联（基础模型加 3 个空间超分和 3 个时间超分阶段），以 T5-XXL 文本编码为条件。
- 参数: 1280×768 · 24 fps · 128 frames
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2210.02303 (arXiv 2022)
- 视频: https://imagen.research.google/video/videos/leaves.mp4
- 图片: https://imagen.research.google/video/leaves.png
- 项目主页: https://imagen.research.google/video/

#### Make-A-Video — Meta (2022)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 证明可以从无标注视频中学习运动、从带字幕的图像中学习外观，这一配方被后来许多模型沿用。
- 内容: Meta AI 的 Make-A-Video（2022-09-29）是最早的文生视频系统之一，可生成低分辨率短片（如泰迪熊画肖像），且不需要成对的文本-视频数据。
- 实现方式: 在文生图扩散模型上加入时空卷积与注意力层，并配合插帧与超分辨率。
- 参数: 16 frames · up to 768×768
- 能力维度: 情境多样性
- 论文: https://arxiv.org/abs/2209.14792 (ICLR 2023)
- 图片: https://makeavideo.studio/assets/A_teddy_bear_painting_a_portrait-sm.gif
- 项目主页: https://makeavideo.studio/

### 开源权重视频模型

Wan、HunyuanVideo、LTX、CogVideoX、Mochi、Open-Sora 等可以本地运行、锁定版本并检查的模型。

#### HyperFlow H3 Flash — Video Rebirth, 稀宇科技 MiniMax（海螺 AI） (2026-11-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 旗舰模型一旦开源，其他团队就能把它缩小一半、削减采样步数，直到带声音的视频生成得和播放一样快；同一套权重既能离线制作刺激材料，也能接近实时地使用。
- 内容: HyperFlow H3 Flash 是 Video Rebirth 推出的 MiniMax H3 压缩少步版本：这个 140 亿参数的模型可根据文字、首尾帧或最多 12 个参考，用 4 到 8 步生成 5–15 秒、带 32 kHz 立体声的视频。Video Rebirth 称，借助英伟达的 SOL-H3 运行时，它在 4 张 B200 上能实时生成 768p 视频，量化后约 9 GB 的文件也能在 24 GB 的消费级显卡上运行。
- 实现方式: 对 MiniMax-H3 Transformer 进行剪枝与蒸馏（fl2va 137 亿、ref2va 139 亿参数，不到原版约 310 亿的一半），无需无分类器引导，以 4、6 或 8 步采样，并提供 INT8 与 GGUF 格式。
- 参数: 13.7B / 13.9B · 5.2–15 s · 24 fps · 1344×768 · 32 kHz stereo · 4/6/8 steps · 5.2 s clip in 8.7 s on 4× B200, 92 s on RTX 5090 · real time on 4× B-series with SOL-H3 · Q4_K_M 9.1 GB (developer-reported)
- 能力维度: 时间响应性, 创作可及性, 感知真实感
- 视频: https://static.bach.art/offical/images/video-rebirth/landing/hyperflow-flash/media/real-time-generation.mp4
- 图片: https://static.bach.art/offical/images/video-rebirth/landing/hyperflow-flash/x-share.jpg
- 项目主页: https://www.videorebirth.com/lp/hyperflow-flash
- 代码: https://github.com/Video-Rebirth/hyperflow-h3-flash

#### Pika H3 Flex — Pika, 稀宇科技 MiniMax（海螺 AI） (2026-10-29)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 一个旗舰级音视频模型，生成速度快过视频本身的播放时长，又能下载并锁定版本：实验室可以在几秒内反复修改情境片段，同时固定使用的确切模型。
- 内容: Pika H3 Flex 是 Pika 在 MiniMax 开源模型 H3 基础上后训练得到的版本，并同样开放权重：它可根据文字、首尾帧或最多 12 个图像、视频和音频参考生成 5–15 秒、带同步立体声的视频，也能按参考或提示修改已有视频，并导出分轨音频。Pika 称 768p、15 秒的片段最快 7 秒即可生成，先以 480p 或 768p 出草稿，再通过 API 精修到最高 4K。
- 实现方式: 在约 310 亿参数的 MiniMax-H3 音视频扩散 Transformer 上加装两个 LoRA 任务适配器（FL2VA 负责文字与首尾帧条件，Ref2VA 负责多模态参考），并经后训练实现六步采样。
- 参数: 5–15 s · 24 fps · 480p / 768p native, up to 4K via API · 6 sampling steps · up to 12 references (9 images, 3 videos, 3 audio) · stereo audio + stems · 15 s clip in ~7 s DiT time (developer-reported)
- 能力维度: 创作可及性, 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=-R2ftjEOSX0
- 图片: https://pika.art/marketing/h3-flex/opengraph.jpg
- 项目主页: https://pika.art/pika-h3-flex
- 代码: https://github.com/Pika-Labs/Pika-H3-Flex

#### Kandinsky 6.0 Video — Kandinsky Lab (2026-10-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: MIT 许可的音视频联合权重，让更多人能在本地生成会说话的角色片段，不再局限于以英文和中文为主的模型。
- 内容: Kandinsky 6.0 Video（2026-10-06）是开源的文生 / 图生音视频模型系列，分 Lite（30 亿参数）与 Pro（290 亿参数）两种规模，可生成 5 秒、带同步 44 kHz 音频（含口型同步语音）的片段，并原生理解俄语。代码与权重以 MIT 许可证发布，支持 Diffusers 与 ComfyUI。
- 实现方式: 生成同步视频与音频的扩散 Transformer，经监督微调、强化学习后训练与蒸馏分阶段训练（据技术报告）。
- 参数: Lite 3B · Pro 29B · 5 s clips · 44 kHz audio · MIT licence
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2610.05608 (arXiv 2026)
- 视频: https://kandinskylab.ai/media/img/models/video-promo-v3.mp4
- 图片: https://kandinskylab.ai/img/showreel-poster.jpg
- 项目主页: https://kandinskylab.ai/models/video/
- 代码: https://github.com/kandinskylab/kandinsky-6

#### Prism — Shuyuan Tu, 腾讯混元 (2026-10-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 说明开源的音视频联合模型也能在 2K 下训练：把注意力花在真正发声和运动的区域，而不是平均分配给整个画面。
- 内容: Prism（复旦大学与腾讯混元，2026-10-04）是一种稀疏注意力方法，用于在 720p、1080p 和 2K 分辨率下原生训练能同时生成视频和声音的模型；已发布的预览权重（偏重稳定的 alpha 版和偏重运动的 beta 版）可在这些分辨率下生成画面与声音同步的视频。作者报告其训练速度是全注意力的 2.5 倍，生成质量还更好。
- 实现方式: 把基于 Wan VAE 潜变量的音视频联合扩散 Transformer 的 token 序列划分为时空宏区域；每个区域根据视频特征方差和音频到视频的交叉注意力强度选择块形状，再用混合块选择规则决定每个查询的稀疏度。
- 参数: native 720p / 1080p / 2K joint video-audio · 2.5× training speed-up vs full attention (developer-reported)
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2610.05416 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=XEL2IkSOSQw
- 项目主页: https://francis-rings.github.io/Prism
- 代码: https://github.com/Tencent-Hunyuan/Prism

#### Video DeltaNet：面向直播式视频生成的混合注意力（VDN-H3）（Video DeltaNet (VDN-H3)） — Haocheng Xi (2026-09-06)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 当一个开源音视频模型的渲染速度超过实时，情境片段就可以在两次试验之间按需生成，而不必提前准备。
- 内容: Video DeltaNet（加州大学伯克利分校与 Impossible, Inc.，2026-09-06）是 MiniMax H3 音视频模型的开源混合注意力版本（VDN-H3）：在 8 张 B200 上约 9 秒就能生成一段 14.4 秒、768p 的有声视频，比播放还快，作者称画质几乎无损。权重、训练与推理代码均已开源，社区项目 FreeVideo 在此基础上让 H3 可在 8 GB 显存的显卡上运行。
- 实现方式: 把部分视频到视频的注意力替换为 Video Delta Attention（逐帧更新的双向线性记忆），并保留局部 softmax 注意力（涉及文本和音频的交互仍用 softmax）；通过分阶段的教师对齐引入新分支，再蒸馏到 8 步，用 SGLang Diffusion 部署。
- 参数: 14.4 s · 768p with audio · ~9.0 s end-to-end on 8×B200 (6.9 s denoising) · 8 steps · 14.5× over 50-step dense H3 (developer-reported)
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2609.20744 (arXiv preprint)
- 视频: https://openvdn.github.io/GeneratedVideos/hf_test_5_vdn_stage_d_step250_8nfe.mp4
- 项目主页: https://openvdn.github.io/
- 代码: https://github.com/OpenVDN/vdn-minimax-h3

#### LTX-2.5 — Lightricks (2026-08-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 可锁定版本、可微调的开源模型已能生成带声音的多镜头场景，实验室可以固定刺激材料生成器的版本，并用自己的素材训练它。
- 内容: LTX-2.5（2026-08-11）是 Lightricks 的 220 亿参数开源权重音视频模型，LTX 将其称为“开放世界模型”：它能一次生成多镜头序列，在镜头切换间保持角色、场景与声音一致，并配套 HDR、Alpha 遮罩、修复、布局到渲染等 IC-LoRA。权重以 LTX 社区许可证发布在 Hugging Face，发布当天即支持 ComfyUI。
- 实现方式: 在 8 倍时间压缩的潜空间中运行的扩散 Transformer，配合新的扩散式视频解码器、Gemma 4 文本编码器与提示增强器，以及按场景复杂度增加高保真关键帧的“Diffusion Fidelity Rendering”（据 LTX）。
- 参数: 22B · open weights · native multi-shot · synchronized audio · 16 GB min VRAM (claimed)
- 能力维度: 实验控制, 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=ZDfjZae7Da0
- 图片: https://cdn.prod.website-files.com/68c6ddbeb26cbd692adc0291/6a7afda4f4de5e107c04180b_Cover-Newsroom.png
- 项目主页: https://ltx.io/newsroom/introducing-ltx-2-5
- API 文档: https://ltx.io/model/ltx-2-5
- 代码: https://huggingface.co/Lightricks/LTX-2.5

#### MiniMax H3 — 稀宇科技 MiniMax（海螺 AI） (2026-07-31)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 可下载权重的旗舰级音视频模型，让实验室能锁定刺激材料背后的确切模型版本。
- 内容: MiniMax H3（2026-07-31）可根据文本、图像、视频和音频上下文生成最长 15 秒、2K 分辨率并带原生立体声的视频，也能按指令编辑视频；少见的是，MiniMax 把这款旗舰模型的权重发布在了 Hugging Face 上。英伟达 SoL-Engine 团队随后开源了 Open-H3-Regenerate-2K（2026-10-26）：一个三步精修模型，可把 768p 的 H3 草稿重绘为 2K 或 4K，用来替代 MiniMax 未开源的 H3-Regenerate-2K API。
- 实现方式: MiniMax 称其采用上下文全模态表征（Contextual Omni Representation），包括 H3-VAE、H3-Omni Transformer，以及用于编辑的上下文再生成。
- 参数: up to 15 s · 2K · native stereo audio
- 能力维度: 创作可及性, 实验控制, 感知真实感
- 视频: https://filecdn.minimax.chat/public/h3-en-v2-video-001-1785473639588.mp4
- 图片: https://file.cdn.minimax.io/public/3df321d9-42bd-4be0-ac58-71f22377a11f.png
- 项目主页: https://www.minimax.io/blog/minimax-h3
- API 文档: https://platform.minimax.io/docs
- 代码: https://huggingface.co/MiniMaxAI/MiniMax-H3

#### 混元视频 1.5（HunyuanVideo 1.5） — 腾讯混元 (2025-11-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 开源模型的竞争转向“每个参数的质量”；实验室不需要集群就能运行。
- 内容: HunyuanVideo 1.5（2025-11-20）是 83 亿参数的轻量开源模型，可生成 720p 视频（配合超分辨率阶段可达 1080p），能在消费级显卡上运行。
- 实现方式: 采用选择性滑动分块注意力（SSTA）的 DiT，配字形感知的中英文本编码和视频超分辨率网络。
- 参数: 8.3B · 720p → 1080p SR
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2511.18870 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/d45ec78e-ea40-47f1-8d4d-f4d9a0682e2d
- 项目主页: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5
- 代码: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5

#### LTX-2 — Lightricks (2025-10-23)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 可锁定版本、达到生产级分辨率的开源音视频生成，并提供用于定制控制的 LoRA 接口。
- 内容: Lightricks 的 LTX-2（2025-10-23 发布，权重随后开放）可生成同步的音频与视频，最高 4K、50 fps；LTX-2.5 于 2026 年 8 月推出，是 220 亿参数的开源模型，配有一系列控制 LoRA。
- 实现方式: 非对称双流 Transformer，通过跨模态注意力联合生成音频与视频（据 LTX-2 论文）。
- 参数: up to 4K · up to 50 fps · up to 20 s · synchronized audio
- 能力维度: 感知真实感, 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2601.03233 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=KRJW3yXwJdY
- 图片: https://cdn.prod.website-files.com/68872d15af29880764eac4aa/695b91d18b612de840f4786e_ltx-2-mode-open-graph.jpg
- 项目主页: https://ltx.io/model/ltx-2
- 代码: https://github.com/Lightricks/LTX-2

#### Ovi — Character.AI (2025-09-30)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 开源的音视频联合生成，让实验室无需闭源 API 就能研究口型同步的语音刺激。
- 内容: Character.AI 的 Ovi（2025-09-30）是一个开源模型，可一次生成 5 秒 720p 视频及其音频（语音、音效、音乐），是最早回应 Veo 3 式“会说话片段”的开源权重模型之一。
- 实现方式: 双主干设计：结构相同的音频与视频扩散 Transformer（视频分支由 Wan 2.2 初始化），逐块通过双向交叉注意力融合。
- 参数: 11B · 5 s · 720p · 24 fps
- 能力维度: 行为似真性, 感知真实感
- 论文: https://arxiv.org/abs/2510.01284 (arXiv 2025)
- 视频: https://aaxwaz.github.io/Ovi/assets/final_ovi_trailer.mp4
- 图片: https://aaxwaz.github.io/Ovi/assets/robot_red_eye.png
- 项目主页: https://aaxwaz.github.io/Ovi/
- 代码: https://github.com/character-ai/Ovi

#### 通义万相 2.2（Wan 2.2） — 阿里通义 (2025-07-28)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 光线、镜头、构图等美学参数，在开源模型中变成明确且可复现的旋钮。
- 内容: 通义万相 Wan 2.2（2025-07-28）是首个开源的混合专家（MoE）视频模型，提供光照、色彩与构图等电影美学控制，其 50 亿参数版本可在单张消费级显卡上生成 720p 视频。
- 实现方式: 双专家 MoE 扩散模型（高噪声专家负责布局，低噪声专家负责细节；总参数 270 亿、激活 140 亿），另有高压缩比的 TI2V-5B 模型。
- 参数: A14B MoE · TI2V-5B · 720p · 24 fps
- 能力维度: 感知真实感, 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=ktDogWm7Hac
- 项目主页: https://wan.video/
- 代码: https://github.com/Wan-Video/Wan2.2

#### 通义万相 2.1（Wan 2.1） — 阿里通义 (2025-02-25)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 2025 年的实时与控制研究大多以它为基础，因此不同实验室的结果可以相互迁移。
- 内容: 阿里巴巴的通义万相 Wan 2.1（2025-02-25 以 Apache 2.0 开源）提供 140 亿和 13 亿参数的文生/图生视频模型，小模型约需 8 GB 显存。它成为 VACE、Self Forcing、Krea Realtime 等众多研究与社区模型的基础。
- 实现方式: 以流匹配训练的扩散 Transformer，配合新的因果 3D VAE（Wan-VAE），可编码任意长度的 1080p 视频。
- 参数: 14B / 1.3B · 480p / 720p · 1.3B on 8.19 GB VRAM
- 能力维度: 创作可及性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2503.20314 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=2CObXv_CLyY
- 项目主页: https://wan.video/
- 代码: https://github.com/Wan-Video/Wan2.1

#### 阶跃 Step-Video-T2V（Step-Video-T2V） — 阶跃星辰 (2025-02-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 把开源模型规模推到 300 亿参数，并记录了视频扩散规模化的实际瓶颈。
- 内容: 阶跃星辰的 Step-Video-T2V（2025-02-17）是 300 亿参数的开源文生视频模型，可根据中文或英文提示生成最多 204 帧。
- 实现方式: 采用三维全注意力的 DiT，配深度压缩视频 VAE（空间 16×16、时间 8 倍），并用 Video-DPO 做偏好优化。
- 参数: 30B · 204 frames · 544×992
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2502.10248 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/9274b351-595d-41fb-aba3-f58e6e91603a
- 项目主页: https://github.com/stepfun-ai/Step-Video-T2V
- 代码: https://github.com/stepfun-ai/Step-Video-T2V

#### 混元视频 HunyuanVideo（HunyuanVideo） — 腾讯混元 (2024-12-03)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 一度缩小了开源与闭源视频模型的质量差距，并带动了大量 LoRA 与控制适配器生态。
- 内容: 腾讯的 HunyuanVideo（2024-12-03）发布时是参数规模最大的开源视频模型（130 亿）；腾讯称其在专业人工评测中优于 Runway Gen-3 和 Luma 1.6。
- 实现方式: 从双流到单流的扩散 Transformer，配 3D 因果 VAE，并用多模态大语言模型作为文本编码器。
- 参数: 13B · 720p · 129 frames
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2412.03603 (arXiv 2024)
- 视频: https://github.com/user-attachments/assets/22440764-0d7e-438e-a44d-d0dad1006d3d
- 项目主页: https://github.com/Tencent-Hunyuan/HunyuanVideo
- 代码: https://github.com/Tencent-Hunyuan/HunyuanVideo

#### LTX-Video — Lightricks (2024-11-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 生成快于实时，是场景能对参与者作出反应的任何闭环的前提。
- 内容: Lightricks 的 LTX-Video（2024-11-22）是首个生成速度快于播放速度的开源视频模型：在 H100 上约 4 秒生成 5 秒 768×512 视频。13B 版本于 2025 年 5 月推出。
- 实现方式: 采用高压缩比 VAE（1:192）的 DiT，VAE 解码器同时完成最后一步去噪。
- 参数: 2B / 13B · 768×512 · 24 fps · faster than real time on H100
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2501.00103 (arXiv 2024)
- 视频: https://www.youtube.com/watch?v=7ZMxtMyUD_U
- 项目主页: https://github.com/Lightricks/LTX-Video
- 代码: https://github.com/Lightricks/LTX-Video

#### Mochi 1 — Genmo (2024-10-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 宽松的许可使其成为学术微调与评测中常用的基础模型。
- 内容: Genmo 的 Mochi 1（2024-10-22）是 100 亿参数、Apache 2.0 许可的开源文生视频模型，运动质量与提示遵循在当时表现较强。
- 实现方式: 非对称扩散 Transformer（AsymmDiT），视频 VAE 压缩 128 倍，只用一个 T5-XXL 文本编码器。
- 参数: 10B · 480p · 30 fps · 5.4 s
- 能力维度: 行为似真性, 实验控制
- 视频: https://cdn.genmo.dev/results/mochi-launch.mp4
- 图片: https://www.genmo.ai/media/social/mochi1.png
- 项目主页: https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video
- 代码: https://github.com/genmoai/mochi

#### CogVideoX（清影）（CogVideoX） — 智谱 (2024-08-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 证明开源模型能在单张消费级显卡上运行，并能被实验室按自身场景微调。
- 内容: 智谱的 CogVideoX（2024-08-06 开源）是国内实验室首个表现强劲的开源文生视频模型，可生成 6 秒 720×480 视频，也是智谱“清影”产品的底座。CogVideoX1.5（2024 年 11 月）把输出提升到 5 秒或 10 秒、1360×768、16 fps，CogVideoX 也成为复旦 Hallo3 等其他开源模型的底座；智谱之后的开源视频工作转向角色动画（SCAIL、SCAIL-2）。
- 实现方式: 带 3D 因果 VAE 的扩散 Transformer，用带专家自适应 LayerNorm 的“专家 Transformer”融合文本与视频 token。
- 参数: 2B / 5B · 6 s · 720×480 · 8 fps (1.5: 5–10 s · 1360×768 · 16 fps)
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2408.06072 (ICLR 2025)
- 视频: https://github.com/user-attachments/assets/cf5953ea-96d3-48fd-9907-c4708752c714
- 项目主页: https://github.com/zai-org/CogVideo
- 代码: https://github.com/zai-org/CogVideo

#### Stable Video Diffusion — Stability AI (2023-11-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 平面视频
- 核心想法: 为研究者提供了可微调的视频先验，后来许多三维、四维生成方法都从 SVD 权重起步。
- 内容: Stable Video Diffusion（2023-11-21）是首个被广泛使用的开源图生视频模型，可把一张静态图变成 14 或 25 帧短片，也被用作多视角三维生成的基础模型。
- 实现方式: 在 Stable Diffusion 2.1 上加入时间层的潜空间视频扩散模型，分三阶段训练：图像预训练、精选视频预训练和高质量微调。
- 参数: 576×1024 · 14 / 25 frames · 3–30 fps
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2311.15127 (arXiv 2023)
- 图片: https://static1.squarespace.com/static/6213c340453c3f502425776e/62f2452bc121595f4d87c713/655c90f932dda45e84c36b21/1728899860281/SVD+blog+cover+image.jpg?format=1500w
- 项目主页: https://stability.ai/news/stable-video-diffusion-open-ai-video-model
- 代码: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt

#### AnimateDiff：无需专门调优即可让个性化文生图模型动起来（AnimateDiff） — Yuwei Guo (2023-07-10)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 把运动与外观分开，让任何图像画风都能动起来，这是开源社区自建视频工具的早期信号。
- 内容: AnimateDiff（香港中文大学、上海人工智能实验室与斯坦福，2023 年 7 月；ICLR 2024 spotlight）为 Stable Diffusion 增加一个即插即用的运动模块，让任何社区微调的图像模型都能以自身画风生成短动画，并用 MotionLoRA 控制镜头运动；它成为 ComfyUI 开源视频工具链的常用组件。
- 实现方式: 在视频上训练时间运动模块，并插入冻结的文生图 U-Net；MotionLoRA 只需少量数据即可适配新的运动模式。
- 参数: 16-frame clips (default) · plug-in for Stable Diffusion 1.5
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2307.04725 (ICLR 2024)
- 视频: https://animatediff.github.io/animations/teaser/ani_01.mp4
- 图片: https://animatediff.github.io/figs/framework.jpg
- 项目主页: https://animatediff.github.io/
- 代码: https://github.com/guoyww/AnimateDiff

### 控制、编辑与角色

镜头路径、动作迁移、参考角色、视频到视频编辑与表演驱动的动画。

#### Film World Model：把电影看作对可执行世界的观察（Film World Model: Films as Observations of Executable Worlds） — Jialong Zuo, Alibaba Token Hub (ATH) (2026-12-15)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 把连贯性变成“继承”：如果每个镜头都是对同一个仿真故事世界的观察，镜头之间的一致就来自这个世界本身，而不是一遍遍重复的描述。
- 内容: Film World Model 把小说拍成多镜头影片的方式是：先搭出故事的世界，再在里面拍摄。它从文本构建一张世界图，记录人物、物体和地点及其随时间变化的状态；在 3D 仿真器里依次执行安排好的事件，并在仿真中架设摄影机；每个镜头都作为摄影机对同一个持久世界的观察来合成，因此场景状态可以跨镜头延续，而不必每个镜头重新描述一遍。由华中科技大学与阿里巴巴 HappyWan 团队及另外五所高校合作完成，代码尚未发布。
- 实现方式: 系统把小说编译成一张记录实体状态与关系的动态世界图，以及一份包含事件和镜头运动的拍摄日程。3D 仿真器执行这些事件，并从规划好的机位输出粗糙的 3D 代理画面，用来引导视频合成。作者还提出了 SceneWorldBench，从六个维度为结果打分。
- 参数: Novel text in, multi-shot film out · dynamic world graph, 3D simulation and camera proxies · SceneWorldBench with six evaluation dimensions
- 能力维度: 持久性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2612.24488 (arXiv 2026)
- 视频: https://intern-data-wlcb.oss-cn-wulanchabu.aliyuncs.com/jlongzuo/filmworldmodel/project_page_videos/overview.mp4
- 图片: https://filmworldmodel.github.io/assets/images/pipeline.png https://filmworldmodel.github.io/assets/images/social-preview.png
- 项目主页: https://filmworldmodel.github.io

#### 用网络照片环游世界（Tour the World Using Internet Photos） — Laith Tahboub (2026-12-15)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 游客照片早已覆盖了世界各地的地标，只是疏密不均：视频模型可以补上照片之间的空白，而照片让它始终贴着真实的地点。
- 内容: WorldTour 把网上关于某个真实地标的几张照片变成一段平滑的长镜头游览，包括完整的 360° 环绕，画面风格与选定的一张参考照片保持一致。这些照片的光照、天气和路人可以各不相同，方法也不需要针对每个场景单独优化。在 MegaScenes 上的用户研究中，观看者在 83% 的对比中更偏好它而不是 Lyra 2.0，在 94% 至 100% 的对比中更偏好它而不是三维重建方法。由马里兰大学帕克分校完成；项目网站把这些游览标在一个地球仪上，代码已预告但尚未发布。
- 实现方式: 对预训练的视频世界模型做微调，使它以参考照片、辅助照片和自己先前生成的帧为条件：点云投影按来源打标签，并配有空间记忆缓存。训练使用 DL3DV 场景，并对其中的帧做编辑，以模拟网络照片集中光照和内容的变化。
- 参数: Long camera-controlled tours with 360° orbits · no per-scene optimization · preferred over Lyra 2.0 in 83% of comparisons and over 3D reconstruction in 94–100% (MegaScenes user study)
- 能力维度: 情境可达性, 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2612.25140 (arXiv 2026)
- 视频: https://pub-d118e449a5df4c35a4b81f5b7121e40d.r2.dev/project/video/teaser.mp4
- 图片: https://worldtourglobe.pages.dev/project/video/teaser.jpg
- 项目主页: https://tour-the-world.net/

#### FLUX 3.1 Video — Black Forest Labs (2026-12-09)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 图像, 视频, 文字提示 → 输出: 平面视频, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 用手头已有的素材搭出一个镜头：一段视频给出动作，照片给出人物和地点，同一张脸还能延续到下一个镜头。
- 内容: Black Forest Labs 的参考生视频模型，2026 年 12 月 9 日通过 BFL API 发布。一次请求可以组合多张图片、多段视频和一条音轨，例如用一段视频提供舞蹈动作、用图片提供服装和场景、再配上一段音乐；模型输出带声音的视频，并让人物面孔和产品在不同镜头之间保持一致。它也支持文生视频、图生视频和用提示词编辑已有视频。BFL 称该模型上线即登上 Design Arena 两个参考生视频榜单的第一名，同时承认很长的视频和带有大量参考素材的提示仍较难处理。
- 实现方式: Black Forest Labs 尚未公开模型架构；API 提供文生视频、图生视频、视频编辑和多参考生成，分为快速和高质量两档，每个参考素材的作用在提示词中说明。
- 参数: a 5 s 720p clip from two reference images in 28.1 s (BFL, quality setting) · fast and quality settings · BFL API only at launch
- 能力维度: 创作可及性, 持久性
- 视频: https://cdn.sanity.io/files/2gpum2i6/production/a6a285a00599e6c57815c5094abe1fad36009a02.mp4
- 图片: https://cdn.sanity.io/images/2gpum2i6/production/e1fb7931efc1f69f0ba35a076a65dfbf2c37075f-2400x1260.webp?w=1200&h=630&q=85&fm=jpg
- 项目主页: https://bfl.ai/blog/flux-3-1-video
- API 文档: https://docs.bfl.ai/flux_3_1/flux31_video_overview

#### Découpage：长篇多镜头视频生成中的导演式音画控制（Découpage: Directorial Audio-Visual Control for Long Multi-Shot Video Generation） — Yifan Wang, 蚂蚁集团 (2026-11-13)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 平面视频, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: “看见谁”和“听见谁”分开写进剧本：生成的对话可以在一方说话时停留在倾听者的反应上，而这正是社会互动研究最常需要的画面。
- 内容: Découpage 由香港科技大学与蚂蚁集团提出：给它一份写明何时切镜头、谁在说话、能听到什么的剧本，它就能生成 15 到 60 秒、带对白的多镜头场景。画面和声音各有独立的时间线，因此一句台词可以跨过剪辑点延续到倾听者的镜头，停顿处保持安静，出现在画面里的倾听者也不会跟着动嘴。
- 实现方式: 在音视频联合扩散模型中加入双时间表的时序交叉注意力，让各自独立划分的画面轨和声音轨都绑定到固定的角色身份上；另有一个口型同步机制，在说话人不在画面内时切断语音对面部动作的驱动。
- 参数: 15–60 s · 7–8 shots in the 60 s examples · multi-character dialogue with J- and L-cuts (author-reported)
- 能力维度: 实验控制, 创作可及性, 行为似真性
- 论文: https://arxiv.org/abs/2611.18866 (arXiv preprint)
- 视频: https://wyf0824.github.io/decoupage/supplementary/assets/videos/long-trumpet-deal.mp4
- 图片: https://wyf0824.github.io/decoupage/assets/trumpet.jpg
- 项目主页: https://wyf0824.github.io/decoupage/

#### MoviEdit：轻松编辑长篇多镜头视频（MoviEdit） — Suhyeon Lee, Adobe (2026-11-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示, 图像 → 输出: 平面视频
- 核心想法: 一次编辑整段剪辑好的场景，而不是逐个镜头修改，能让被替换的角色或物体在每个镜头里保持一致；当一个情境变体需要在整段剧情中保持受控时，这一点很重要。
- 内容: MoviEdit 由 Adobe Research 与 KAIST 提出，只需一条文字或图像指令（例如替换角色或更换服装），就能编辑长篇多镜头视频，并让这一修改在镜头切换、视角变化和场景转换之间保持一致。作者称其效果优于开源编辑模型、与商用前沿模型相当，并发布了用于评估多镜头编辑的 MoviEdit-Bench。
- 实现方式: 级联的双向-自回归结构：先由轻量双向模型在时空压缩表示上生成全局一致的编辑草稿，再由自回归模型把它传播到整段视频并精修；训练数据为从多视角素材、真实多镜头视频和生成视频中自动构建的 8.7 万对编辑样本。
- 参数: 87K paired multi-shot editing videos · text- and image-guided editing · MoviEdit-Bench
- 能力维度: 持久性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2611.02737 (arXiv preprint)
- 视频: https://multi-shot-edit.github.io/asset/media/hero/man-child-subway-quad.mp4
- 图片: https://multi-shot-edit.github.io/asset/media/intro/feature-2-edit.jpg
- 项目主页: https://multi-shot-edit.github.io/
- 代码: https://github.com/adobe-research/MoviEdit-Bench

#### Viggle Remake — Viggle, 稀宇科技 MiniMax（海螺 AI） (2026-10-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 视频, 文字提示, 图像 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 只拍一次真实表演，再重新生成其中的人物、服装和地点，就能得到时间与动作天然完全一致的一组刺激材料变体。
- 内容: Viggle Remake 是一组基于 MiniMax H3 的开源视频到视频适配器，可在保留原片动作、镜头和配乐的同时，替换人物、更换服装、增删物体，或改变天气、光线、场景和风格。它专为由 AI 智能体通过 MCP 服务器调用而设计：给它一部影片和一句话，智能体会自动找出剪辑点、绘制关键帧、逐段渲染并自查，最后交回整部重制后的视频；也可以直接在 Viggle 应用里使用。
- 实现方式: 在 MiniMax-H3 扩散 Transformer 上训练替换与编辑两类 LoRA 适配器，以源视频、文字提示和一到四张绘制的关键帧为条件；面向智能体的 MCP 服务器先把影片切分为镜头和时间窗口，再依次渲染。
- 参数: 1280×736 up to 345 frames per window on one 32 GB GPU · multi-minute films via agent (101–116 s examples) · keeps source audio (developer-reported)
- 能力维度: 创作可及性, 实验控制, 情境多样性
- 视频: https://huggingface.co/Viggle/Viggle-Remake/resolve/main/examples/media/lala-land.mp4
- 图片: https://cdn-thumbnails.huggingface.co/social-thumbnails/models/Viggle/Viggle-Remake.png
- 项目主页: https://huggingface.co/Viggle/Viggle-Remake
- 代码: https://huggingface.co/Viggle/Viggle-Remake

#### 4Director：用刚体 3D 几何控制视频世界模型（4Director） — Stability AI (2026-10-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 场景规格、代码与规则 → 输出: 平面视频
- 核心想法: 像布置 3D 场景那样安排物体路径和镜头，再得到逼真的视频，这已接近实验者编排一场情境事件的方式。
- 内容: 4Director（Stability AI 与伊利诺伊大学厄巴纳-香槟分校，2026 年 10 月）从一张图像出发“导演”视频：每个物体只重建一次为网格，并按帧施加一个刚体 3D 变换，因此镜头运动、已有物体与新插入的物体都在同一个 3D 空间中控制，物体从新角度看也保持形状。
- 实现方式: 把受控的网格场景渲染为深度视频，再由 Motion Adapter 转换成外观、光照与非刚性运动都视角一致的视频；训练数据为 RealCOD-Rigid，含 20,774 段标注了刚体 3D 场景的视频。
- 参数: RealCOD-Rigid: 20,774 clips
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2610.02160 (arXiv 2026)
- 视频: https://stability-ai.github.io/4director/assets/4Director-supplementary.mp4
- 图片: https://stability-ai.github.io/4director/assets/feature-hiker.png
- 项目主页: https://stability-ai.github.io/4director/
- 代码: https://github.com/VVeiCao/4Director

#### 4DStreamCtrl：在线 4D 控制的交互式视频生成（4DStreamCtrl） — Shiqian Li, 腾讯混元 (2026-08-26)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿, 草图与手势 → 输出: 交互式帧流
- 核心想法: 把镜头、物体运动和深度统一为一种可在生成中途修改的三维控制信号，这正是实验者在生成视频里编排事件所需的闭环控制。
- 内容: 4DStreamCtrl（北京大学与腾讯混元，2026-08-26）在流式生成视频的同时，让用户通过三维点轨迹操控镜头和单个物体：在视频播放中用笔刷就能让球滚动、推动罐子或移动人物。作者报告，它在单张高端显卡上以 480p、20 fps 运行，数百帧内保持连贯，并称其为首个可交互 4D 控制的流式生成器。
- 实现方式: 镜头运动、物体轨迹和深度被统一编码为三维点轨迹，由一个轻量的 Geometric Motion Head 接入预训练视频扩散模型；训练数据是从真实视频中挖掘的 OpenVidHD-Motion3D 轨迹；之后蒸馏成一个四步因果流式学生模型，显存占用不随视频长度增长。
- 参数: 480p · 20 fps on one high-end GPU · 4 denoising steps · hundreds of frames (developer-reported)
- 能力维度: 实验控制, 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2608.25479 (arXiv preprint)
- 视频: https://4dstreamctrl.github.io/videos/demo.mp4
- 项目主页: https://4dstreamctrl.github.io/

#### LiveAnimate — Yuxuan Zhang, 阿里通义 (2026-08-13)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 身体、面部与视线追踪 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 被追踪的表演者可以实时操控任何一张照片里的人物：演员或实验助手能以另一副身体实时出现，而动作仍是他们自己的。
- 内容: LiveAnimate（香港中文大学与阿里巴巴千问事业部，2026-08-13）可以按实时输入的人体姿态流，驱动单张参考图中的人物生成动画，在两张 H100 GPU 上约每秒 20 帧，并在数分钟的连续运行中保持外貌和身份稳定，而此前的姿态驱动模型需要离线渲染。截至 2026-10-26，代码已预告但尚未发布。
- 实现方式: 把预训练的双向 14B 视频 DiT 适配成块因果自回归生成器（参考锚定的教师强制），用分块自强制蒸馏把采样步数降到 3 步，并加入有界 KV 缓存（姿态检索 Sink 注意力）：保留第一个块、一个按姿态检索出的历史块和一个短滚动窗口；再用 Ulysses 序列并行和算子融合实现实时运行。
- 参数: 14B DiT · 3 steps · 19.63 fps on 2× H100 · constant per-block latency and memory (developer-reported)
- 能力维度: 时间响应性, 持久性, 反应性
- 论文: https://arxiv.org/abs/2608.11745 (arXiv preprint)
- 视频: https://liveanimate.github.io/assets/demos/17_full_demo.mp4
- 项目主页: https://liveanimate.github.io/
- 代码: https://github.com/liveanimate/LiveAnimate

#### SCAIL-2 — 智谱 (2026-06-09)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频, 文字提示 → 输出: 平面视频, 动作 / 动画
- 核心想法: 把一段录好的表演迁移到任何角色身上：同一位演员的表演可以换成许多不同的虚拟人物，而动作本身作为实验常量保持不变。
- 内容: SCAIL-2（2026-06-09 开放权重）是智谱与清华大学的角色动画模型：它能让参考图中的人物或动物做出驱动视频里的动作，或把角色替换进该视频，支持单个或多个角色，而且不需要先提取姿态骨架。它的前身 SCAIL-Preview（2025 年 12 月）是一个由三维一致姿态渲染驱动的 14B 模型（CVPR 2026 Findings）；两者都可以在 ComfyUI 中使用。
- 实现方式: 把驱动视频的潜变量直接拼接进基于 Wan 的视频扩散 Transformer 的输入序列，并用上下文掩码条件和按模式区分的 RoPE 在动画与替换两种模式间切换；训练数据是用 SCAIL-Preview、Wan-Animate 和 MoCha 合成的 MotionPair-60K 动作对，并用偏差感知 DPO 进一步优化。
- 参数: end-to-end driving (no pose skeleton) · multi-character · MotionPair-60K
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2606.10804 (arXiv preprint)
- 视频: https://teal024.github.io/SCAIL-2/static/videos/Teaser_Samples/multi.mp4
- 图片: https://teal024.github.io/SCAIL-2/static/images/pipeline.png
- 项目主页: https://teal024.github.io/SCAIL-2/
- 代码: https://github.com/zai-org/SCAIL-2

#### Bernini：视频扩散的潜在语义规划（Bernini） — 字节跳动 Seed (2026-05-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 视频, 图像 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 把“要改什么”（由多模态大模型规划）与“看起来怎样”（由视频模型渲染）分开，提供了一种开源、可检查的方式：只改变录制情境中的一个元素，其余保持不变。
- 内容: Bernini（字节跳动）可以按指令编辑和生成视频：修改已有片段中的物体、天气、材质或风格，根据参考图像或视频把人物或物体插入画面，或用最多五张参考图合成新的片段。权重（渲染器 2026-06-01 发布，完整的规划流程 2026-06-11 发布）与代码以 Apache 2.0 开源；字节跳动称在其自建的盲测竞技场中，它的编辑效果与闭源商用模型处于同一梯队。
- 实现方式: 多模态大模型规划器（基于 Qwen2.5-VL-7B）在 ViT 空间中预测目标语义嵌入，复杂请求时使用思维链；基于流匹配的 DiT 渲染器（基于 Wan 2.2-A14B）再根据该规划、文本以及源视频的 VAE 特征生成视频，并用分段感知的三维 RoPE 处理多路视觉输入。
- 参数: 7B planner + 14B renderer · T2V / V2V / reference-guided editing / R2V (up to 5 references) · Apache 2.0
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2605.22344 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=ZE5YgDYkh_g
- 图片: https://bernini-ai.github.io/assets/framework.png
- 项目主页: https://bernini-ai.github.io/
- 代码: https://github.com/bytedance/Bernini

#### Vista4D：基于 4D 点云的视频重拍（Vista4D） — Eyeline Labs (Netflix) (2026-04-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 一次拍摄可以从其他机位观看，录好的情境在事后也能改变视角。
- 内容: Vista4D（Eyeline Labs 与 Netflix，联合哥伦比亚大学、加州大学洛杉矶分校等，CVPR 2026 Highlight）用新的镜头轨迹“重拍”已有视频，同时保持原有动作：输入被提升为 4D 点云，用来保留已拍到的内容并引导镜头，其余部分由模型补全；它还支持场景扩展与重新组合。代码与模型已公开。
- 实现方式: 通过带静态像素分割的 4D 重建得到点云，沿目标镜头路径渲染；视频模型在重建的多视角动态数据上训练，可容忍点云伪影，并据此生成最终视频。
- 能力维度: 实验控制, 感知真实感
- 获奖与认可: CVPR 2026 Highlight
- 论文: https://arxiv.org/abs/2604.21915 (CVPR 2026)
- 视频: https://eyeline-labs.github.io/Vista4D/media/ours_snowboard_back-follow_s52106.mp4
- 图片: https://eyeline-labs.github.io/Vista4D/media/preview.jpg
- 项目主页: https://eyeline-labs.github.io/Vista4D/
- 代码: https://github.com/Eyeline-Labs/Vista4D

#### DreamActor-M2：通用角色图像动画（DreamActor-M2） — 字节跳动 Seed (2026-01-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 视频 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 不经过骨骼中间表示，直接用原始视频驱动任意角色，让一段录制的表演可以被“改派”到许多不同的身体上。
- 内容: DreamActor-M2（字节跳动智能创作团队，SIGGRAPH 2026）可让一张图像中的角色做出驱动视频里的动作，并能跨越体型与物种：人的舞蹈可以驱动卡通动物，动物的动作可以驱动人，半身画面也能驱动全身角色，还支持多角色和手物交互场景。它是 DreamActor-M1（2025 年 4 月）的后续。
- 实现方式: 把动作条件重新表述为视频基础模型上的时空上下文学习：参考外观与驱动动作线索融合进同一个潜变量序列，再通过自举式数据合成流程构造跨身份的伪训练对，从依赖姿态过渡到端到端由 RGB 视频直接驱动。
- 能力维度: 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2601.21716 (SIGGRAPH 2026)
- 视频: https://grisoon.github.io/DreamActor-M2/static/videos/Teasers/multi_1.mp4
- 图片: https://grisoon.github.io/DreamActor-M2/static/images/overview.png
- 项目主页: https://grisoon.github.io/DreamActor-M2/

#### VerseCrafter：具备 4D 几何控制的动态真实视频世界模型（VerseCrafter） — Sixiao Zheng, 腾讯 ARC 实验室 (2026-01-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 场景规格、代码与规则 → 输出: 平面视频
- 核心想法: 谁往哪里走、从哪个视角看，变成可检查的 3D 规格而不是一句提示，这正是布置实验情境所需要的控制。
- 内容: VerseCrafter（复旦大学、香港大学与腾讯 ARC 实验室，CVPR 2026）根据显式的 4D 世界状态生成视频：静态背景点云加上每个物体的 3D 高斯轨迹，因此可以同时指定镜头路径与多个物体的运动，生成结果会照此执行。代码、模型、Blender 插件与 3.5 万段的 VerseControl4D 数据集均已公开。
- 实现方式: 把 4D 几何控制（背景点云与各物体的高斯轨迹）渲染为控制图，作为预训练视频扩散模型的条件；训练数据来自自动构建的真实世界数据集。
- 参数: VerseControl4D: 35K training clips
- 能力维度: 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2601.05138 (CVPR 2026)
- 视频: https://sixiaozheng.github.io/VerseCrafter_page/assets/pipeline_video_com.mp4
- 图片: https://sixiaozheng.github.io/VerseCrafter_page/assets/framework.png
- 项目主页: https://sixiaozheng.github.io/VerseCrafter_page/
- 代码: https://github.com/TencentARC/VerseCrafter

#### 可灵 O1（Kling O1） — 快手 / 可灵 (2025-12-01)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 一个模型同时负责“拍摄”和“剪辑”，场景可以按指令迭代，而角色保持不变。
- 内容: 可灵 O1（2025-12-01）号称首个统一视频模型，在一个多模态提示中同时完成生成、基于参考的创作和视频编辑（替换主体、改变风格、更换镜头）。
- 实现方式: 多模态视觉-语言主干驱动扩散视频生成器，详见 Kling-Omni 技术报告。
- 能力维度: 实验控制, 共创与能动性, 创作可及性
- 论文: https://arxiv.org/abs/2512.16776 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=V_oiFFTpxHs
- 项目主页: https://kling.ai/
- API 文档: https://app.klingai.com/global/dev

#### Video-As-Prompt：以视频为提示的统一语义控制（Video-As-Prompt） — Yuxuan Bian, 字节跳动 Seed (2025-10-23)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像, 文字提示 → 输出: 平面视频
- 核心想法: 给模型看一段示例视频，比用文字描述更快地指定一种运镜或事件；同一段参考还能重复使用，让这一操控在不同实验条件下保持一致。
- 内容: Video-As-Prompt（字节跳动与香港中文大学，ICLR 2026）把一段参考视频当作提示词：新主体会继承参考片段中的特效、运镜、动作或风格（例如希区柯克变焦或角色变身），全部由一个统一模型完成，而不必为每种特效单独训练。模型权重基于 CogVideoX 与 Wan2.1 发布，同时开放了涵盖 100 种语义条件、10 万对视频的 VAP-Data。
- 实现方式: 在冻结的视频扩散 Transformer 上外挂一个即插即用的 Mixture-of-Transformers 专家，以上下文方式读取参考视频，并用带时间偏置的位置编码避免错误的逐帧对应。
- 参数: 100K paired videos · 100 semantic conditions · CogVideoX-I2V-5B and Wan2.1-I2V-14B variants · 38.7% user preference (paper)
- 能力维度: 实验控制, 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2510.20888 (ICLR 2026)
- 视频: https://bytedance.github.io/Video-As-Prompt/videos/application/same_ref_img_diff_ref_video_multi_kind/ours/vidu_hitchcock_zoom--man-19--man-1007.mp4
- 图片: https://bytedance.github.io/Video-As-Prompt/method.png
- 项目主页: https://bytedance.github.io/Video-As-Prompt/
- 代码: https://github.com/bytedance/Video-As-Prompt

#### 通义万相 Wan-Animate（Wan-Animate） — 阿里通义 (2025-09-17)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 开源的表演迁移：任何录下的演员表演，都能在实验室自己的 GPU 上驱动任意角色。
- 内容: Wan-Animate（2025 年 9 月）可用驱动视频中的身体动作与面部表情来驱动一张角色图，或把视频中的人替换成该角色并匹配场景光照；权重以 Wan2.2-Animate-14B 开源。Wan-Animate-2（2026-08-07 开源权重）改用重新设计的扩散 Transformer 直接读取驱动视频。
- 实现方式: 基于 Wan 2.2，用骨架信号控制身体动作，用隐式面部特征控制表情，并用重光照 LoRA 完成角色替换。
- 参数: 14B
- 能力维度: 行为似真性, 实验控制
- 论文: https://arxiv.org/abs/2509.14055 (arXiv 2025)
- 视频: https://humanaigc.github.io/wan-animate/content/aa/rep_shots.mp4
- 图片: https://humanaigc.github.io/wan-animate/content/aa/arch.png
- 项目主页: https://humanaigc.github.io/wan-animate/
- 代码: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B

#### 通义万相 Wan-S2V（Wan-S2V） — 阿里通义 (2025-08-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频, 文字提示 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 由音频驱动、带有肢体语言与运镜的角色，让对话场景走出“说话头像”的画框。
- 内容: Wan-S2V（阿里通义实验室，2025-08-26）把一张静态图和一段音频变成影视风格的角色视频：人物说话、唱歌或表演，带有全身或半身动作与运镜，而不只是一个说话的头像；140 亿参数模型作为 Wan 2.2 的一部分开源。
- 实现方式: 在 Wan 视频模型上加入音频条件，并用文字控制整体场景，另有长视频与口型同步编辑模式。
- 参数: 14B · open weights (Wan2.2-S2V-14B)
- 能力维度: 行为似真性, 感知真实感
- 论文: https://arxiv.org/abs/2508.18621 (arXiv 2025)
- 视频: https://humanaigc.github.io/wan-s2v-webpage/content/v3/video/1-moive_talk.mp4
- 图片: https://humanaigc.github.io/wan-s2v-webpage/content/v3/superman.png
- 项目主页: https://humanaigc.github.io/wan-s2v-webpage/
- 代码: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B

#### Runway Aleph — Runway (2025-07-25)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频, 文字提示, 图像 → 输出: 平面视频
- 核心想法: 按指令编辑真实视频，研究者可以只改变一个因素（光照、道具、天气），而录制场景的其余部分保持不变。
- 内容: Aleph（2025-07-25）是 Runway 的上下文视频编辑模型：给定已有画面，它能增删物体，改变光照、天气或季节，转换风格，或为同一场景生成新的机位；Aleph 2.0 于 2026-05-21 发布。
- 实现方式: 以输入视频加文本或图像指令为条件的上下文视频模型；架构未公开。
- 能力维度: 实验控制, 共创与能动性, 创作可及性
- 视频: https://www.youtube.com/watch?v=KUHx-2uz_qI
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/content/images/rw-card-aleph.jpg
- 项目主页: https://runwayml.com/research/introducing-runway-aleph
- API 文档: https://docs.dev.runwayml.com/

#### Act-Two — Runway (2025-07-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频, 图像 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 人的表演录像成为控制信号：只需演一遍，就能把同一段行为套到许多不同角色身上。
- 内容: Act-Two（2025-07-15）可把演员录制的表演（面部、头部、身体与手部）迁移到任意角色图像或视频上，是只驱动面部的 Act-One（2024 年 10 月）的后继。
- 实现方式: 以驱动视频与角色参考为输入的表演驱动视频生成；架构未公开。
- 能力维度: 实验控制, 行为似真性, 创作可及性
- 视频: https://www.youtube.com/watch?v=JW8PHlFD7HM
- 项目主页: https://runwayml.com/research
- API 文档: https://docs.dev.runwayml.com/

#### ReCamMaster — Jianhong Bai, 快手 / 可灵 (2025-03-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 从新角度“重拍”已录下的事件，是不经三维采集就迈向自由视点视频的一步。
- 内容: ReCamMaster（2025-03-14，浙江大学与快手可灵团队）可沿新的镜头轨迹重新渲染已有视频，从不同视角呈现同一动态场景。
- 实现方式: 在帧维度拼接源视频，以此条件化预训练文生视频模型；训练数据是用虚幻引擎 5 渲染的多机位同步数据集。
- 能力维度: 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2503.11647 (arXiv 2025)
- 视频: https://jianhongbai.github.io/ReCamMaster/videos/ReCamMaster/TEASER_compressed.mp4
- 图片: https://jianhongbai.github.io/ReCamMaster/pics/fig_pipe.png
- 项目主页: https://jianhongbai.github.io/ReCamMaster/
- 代码: https://github.com/KwaiVGI/ReCamMaster

#### VACE — 阿里通义 (2025-03-10)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像, 文字提示 → 输出: 平面视频
- 核心想法: 在一个开源模型中组合姿态、深度、遮罩与参考条件，实验室可以对生成刺激进行细粒度、可复现的控制。
- 内容: VACE（论文 2025-03-10；2025 年 5 月基于 Wan 2.1 开源权重）是阿里巴巴的一体化模型，涵盖参考生视频、视频到视频和遮罩编辑：用同一个网络移动、替换、扩展或驱动片段中的任意对象。
- 实现方式: 用视频条件单元（VCU）把文本、帧和遮罩打包成统一输入，经上下文适配器（Context Adapter）注入扩散 Transformer。
- 参数: 1.3B / 14B (Wan 2.1-based)
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2503.07598 (ICCV 2025)
- 视频: https://ali-vilab.github.io/VACE-Page/assets/videos/SwapAnything_1.mp4
- 项目主页: https://ali-vilab.github.io/VACE-Page/
- 代码: https://github.com/ali-vilab/VACE

### 实时与长视频

因果、自回归与蒸馏模型：实时流式生成视频，或持续生成数分钟。

#### Xmax X2.2 and X2.2-Flash — Xmax AI (2026-12-18)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 视频, 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 把直播画面当作可以边发生边修改的东西：动作和时间仍然来自摄像头，模型只替换画面里的人和物。
- 内容: 一个实时视频模型，它不是生成一段新视频，而是对正在进行的摄像头画面做编辑。通过一句文字提示或一张参考图，就能在视频不中断的情况下更换人物或人脸、换装（虚拟试穿）、替换背景、改变画面风格，或者添加、移除物体；会话进行中也可以直接更换提示词，无需重新连接。Xmax AI 称端到端延迟约为 200 毫秒。2026 年 12 月 18 日发布的这一版着重改进特写镜头里最容易被注意到的细节：换装后衣服上的标志保持清晰，头发和面部更精细，口型和眼神跟随说话者。模型分两档：X2.2（最高 1080p，每小时约 6 美元）和 X2.2-Flash（最高 720p，每小时约 3 美元），通过基于 WebRTC 的 SDK 提供，另有处理已录制视频的异步 API；此前的 X2.0 将于 2026 年 12 月 27 日停用。
- 实现方式: Xmax AI 没有公开模型架构。模型以摄像头画面、直播流、视频文件或单张图像作为输入，配合文字提示或参考图，通过 WebRTC 返回变换后的视频流；在支持的特效中，还可以在画面上拖拽来移动人物或调整姿态。
- 参数: ~200 ms end-to-end latency (Xmax-reported) · X2.2: up to 1080p, about $6/hour · X2.2-Flash: up to 720p, about $3/hour · SDKs for Web, iOS, Android, HarmonyOS, Flutter, React Native, macOS, Windows and Unity
- 能力维度: 时间响应性, 反应性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=1p6Xke1wnXA
- 图片: https://cdn-xmaxai-overseas-1256661457.cos.accelerate.myqcloud.com/official/og/xmax-ai-open-graph.png?v=8
- 项目主页: https://www.prnewswire.com/news-releases/xmax-ai-launches-x2-2-real-time-ai-video-model-that-edits-reality-instead-of-generating-it-302971795.html
- API 文档: https://platform.xmax.ai/docs

#### Causal PDD：面向少步自回归视频生成的因果并行解码蒸馏（Causal PDD: Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation） — Chao Liu, 英伟达 (2026-12-16)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 交互式帧流, 平面视频
- 核心想法: 逐片段对齐因果教师、逐窗口对齐原始模型，得到的少步流式生成器保留了原模型的多样性；再加上一个学出来的压缩记忆，它可以回看一分钟前的内容，而开销不随视频变长而增加。
- 内容: Causal PDD 只用一个蒸馏阶段，就能把大型预训练视频模型变成逐片段生成、每个片段四步的流式模型。NVIDIA 展示了三个这样的学生模型：由 MiniMax H3 蒸馏而来的带声音文生视频，能回到此前看过的视角的相机可控图生视频，以及深度可控的视频到视频，后两者由 Wan 2.1 14B 模型蒸馏而来。据 NVIDIA 报告，相机可控的学生模型在一块 GB300 GPU 上能以 16 fps 实时生成 60 秒的连续画面，用八块时可达 53 fps。由 NVIDIA 与伊利诺伊大学厄巴纳-香槟分校、多伦多大学和斯坦福大学合作完成。项目页的代码链接指向 NVIDIA 开源的 FastGen 蒸馏框架，截至 2026 年 12 月 20 日，其 README 中尚未列出 Causal PDD。
- 实现方式: 单阶段蒸馏同时匹配两个目标：因果教师逐片段的去噪轨迹，以及原始双向模型逐窗口的分布。键值缓存中较早的帧由可学习的压缩器汇聚成细、粗两级 token，选择器只为每个新片段取回最相关的历史。训练时在长视频上流式推进，每次只处理一个 5 秒窗口，历史保存在学生模型的缓存里。
- 参数: 4 steps per chunk · camera-controlled student: 16 fps on one GB300 (18 fps with a lighter decoder), 53 fps on eight GPUs, 60 s rollouts · students from MiniMax H3 (24 fps, with audio) and Wan 2.1 14B (16 fps)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2612.27215 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/genair/causal-pdd/videos/demo/streaming/streamed-mobile.mp4
- 图片: https://research.nvidia.com/labs/genair/causal-pdd/assets/streaming_frames.jpg https://research.nvidia.com/labs/genair/causal-pdd/assets/kv_memory.jpg
- 项目主页: https://research.nvidia.com/labs/genair/causal-pdd
- 代码: https://github.com/NVlabs/FastGen

#### BeST：为长时程流式与交互式视频生成学习“窗口之外”的状态记忆（BeST: Beyond-the-Window State Memory for Long-Horizon Streaming and Interactive Video Generation） — Hongze Chen (2026-12-15)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 交互式帧流
- 核心想法: 有限的窗口会忘掉移出窗口的一切；一个每生成一个片段就改写一次的小型循环状态，让流式生成器能以固定的开销记住发生过变化、之后又重新出现的物体。
- 内容: BeST 是一个流式文生视频生成器：除了通常保留的一小段最近帧之外，它还维护一份紧凑的、不断更新的记忆，记录此前出现过的全部内容。早期出现的人物和场景能在长达一分钟的视频里保持一致，包括在视频生成过程中用一连串提示词引导的情况（其中一个演示用六条提示词生成了 60 秒），而记忆的大小不随视频变长而增加。它逐片段生成 832×480 的视频；作者测得生成 16 fps 视频时的吞吐为每秒 17.6 帧。由香港科技大学与 LIGHTSPEED 合作完成；代码（Apache 2.0）和模型权重均已发布。
- 实现方式: 基于 Causal Forcing（由 Wan 2.1 1.3B 蒸馏得到的四步自回归生成器）。每个注意力头维护一个 128×128 的状态，每完成一个片段就通过一次联想式写入更新，写入带有可学习的邻近项，不做显式衰减。先让记忆适配冻结的生成器，再用分布匹配蒸馏联合训练两者，训练数据混合了以真实视频开头的续写和模型自己生成的长序列。
- 参数: 832×480 · 16 fps video at 17.6 fps throughput (authors' measurement) · 3 latent frames per chunk · 128×128 state per attention head · 60 s interactive runs with prompt switches · Apache 2.0
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2612.25314 (arXiv 2026)
- 视频: https://stopaimme.github.io/Beyond-the-Window/static/videos/interactive/case1__ours.mp4
- 图片: https://stopaimme.github.io/Beyond-the-Window/static/videos/interactive/case1__ours.jpg https://stopaimme.github.io/Beyond-the-Window/static/images/overview.png
- 项目主页: https://stopaimme.github.io/Beyond-the-Window/
- 代码: https://github.com/stopaimme/Beyond-the-Window

#### Vidu S3 — 生数科技（Vidu） (2026-12-07)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 交互式帧流, 虚拟人（脸 / 身体）, 360° / 立体视频
- 核心想法: 一套开放权重的系统：与你对话的角色能边说边照你的要求行动；游戏逻辑以代码保存，视频模型只负责把它画出来。
- 内容: 生数科技第三代实时 Vidu S 系列，2026 年 12 月 7 日公开权重与代码。S3-Avatar 让一张肖像变成可以对话的角色，观众可在直播中让它走动、拿起道具或换装；S3-Editing 根据文字和参考图实时改变摄像头画面或视频；S3-Game 由编程智能体编写游戏逻辑，再由流式视频模型渲染游戏画面。三者都能输出同步的左右眼视图。生数称可实时输出 1080p；随附的实时配置需要 8 张 GPU。
- 实现方式: 混合专家视频主干（Avatar Pro 总参数 1328 亿、激活 236 亿；Editing Pro 1250 亿 / 158 亿；另有 192 亿和 128 亿参数的稠密 Mini 版本）后接各任务专用的精修模型；导演服务处理观众语音与分阶段提示，推理引擎以 H.264 推流。
- 参数: 1080p real-time (developer-reported) · Avatar Pro 132.8B MoE (23.6B active) · Editing Pro 125.0B MoE (15.8B active) · Mini 19.2B / 12.8B · stereo output · Vidu S3 Community License
- 能力维度: 时间响应性, 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2612.05429 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=sVLOHUBJg8E
- 图片: https://raw.githubusercontent.com/shengshu-ai/Vidu-S3/main/assets/vidu-s3-overview.png
- 项目主页: https://www.vidu.com/vidu-stream/avatar
- API 文档: https://platform.vidu.com/vidu-stream/doc/s3-avatar/realtime/quick-start
- 代码: https://github.com/shengshu-ai/Vidu-S3

#### Pika Enact — Pika (2026-11-18)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势, 镜头路径 / 位姿 → 输出: 交互式帧流, 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 生成的场景不再是“写提示再等结果”，而是可以一起排练的对象：角色听到口头意见后会回应，并在画面不中断的情况下重演这一段，这已接近角色扮演训练或实验操控所需要的循环。
- 内容: Pika Enact 是 Pika H3 Flex 实时流式版本的研究预览：它以不到一秒的片段持续生成画面和声音，人可以同时“导戏”——在视频播放时用鼠标把演员或物体拖到新位置，用文字或语音给角色提意见（角色会以角色身份回应并记住这些意见），还能在场景进行中操控镜头。喊一声“Action”，排练内容就会重新拍成一条连贯的镜头。Pika 表示，截至 2026 年 11 月它尚未向普通用户开放。
- 实现方式: 用自强制（self-forcing）分布匹配蒸馏把 Pika H3 Flex 蒸馏成少步因果音视频模型，并配合滑动键值缓存；实时走位以鼠标状态和抓取热力图为条件（用合成的拖拽数据对训练），表演部分由脚本语言模型把导演意见转成结构化的“节拍”，镜头控制则由来自 Blender 的三维运动代理引导。
- 参数: 0.7 s chunks (0.17 s low-latency) · staging responds in < 0.4 s on H100 · generation 1.5–1.8× faster than playback · camera mode 640×480 @ 24 fps on 8× B300 (developer-reported)
- 能力维度: 反应性, 共创与能动性, 时间响应性
- 视频: https://www.youtube.com/watch?v=wPANJO-EaCw
- 图片: https://cdn.pika.art/v2/creation/cms/notion/3d4def814b639f561d66a26a482e3b70.webp
- 项目主页: https://pika.art/blog/pika-enact

#### FastFrames — Gene Chou, 苹果 (2026-11-17)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 流式视频模型一半以上的延迟出在通常被当作固定环节的部分——VAE 解码和缓存更新；把它们换掉，开源模型就能达到交互所需的每次响应 50 毫秒以内。
- 内容: FastFrames 是 Apple 开源的一对自回归视频扩散模型，能以足够快的速度逐帧生成 480p 视频，从而及时回应输入：13 亿参数的 FastFrames-S 在单张 B200 上每帧耗时 36 毫秒，140 亿参数的 FastFrames-L 在 8 张 B200 上每帧 45 毫秒。发布内容还把同样的优化用在世界模型 LingBot 上，据称让键盘控制的镜头漫游提速 16 倍；权重和代码以 Apple 的研究许可公开。
- 实现方式: 基于 Wan2.1 的两步自回归扩散 Transformer：用轻量的像素解码器取代 VAE 解码，用一个小的修正步骤取代完整的键值缓存更新，并根据对整条推理流程的性能剖析，对采样过程做系统级优化。
- 参数: 832×480 · 16 fps output · FastFrames-S 1.3B: 36 ms per frame (28 responses/s) on 1× B200 · FastFrames-L 14B: 45 ms (22 responses/s) on 8× B200 · 2 sampling steps · 16× faster LingBot 1.3B (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2611.23226 (arXiv preprint)
- 视频: https://apple-aiml-research.github.io/ml-fastframes/static/videos/interactive/fastframes_demo_923.mp4
- 图片: https://apple-aiml-research.github.io/ml-fastframes/static/posters/interactive/fastframes_demo_923.webp
- 项目主页: https://apple-aiml-research.github.io/ml-fastframes/
- 代码: https://github.com/apple-aiml-research/ml-fastframes

#### PixVid：回到像素——把潜空间视频扩散模型搬到像素空间（Back to Pixels: Lifting Latent Video Diffusion into Pixel Space） — Yanke Song, Roblox (2026-11-12)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 视频 → 输出: 平面视频
- 核心想法: 视频 VAE 把几帧压成一个潜变量，模型因此只能每隔几帧接受一次条件、给出一次回应；去掉它，就得到逐帧控制和下一帧响应，而这正是可交互世界所需要的。
- 内容: PixVid 来自 Roblox：它对预训练的潜空间视频模型（Wan2.1-14B）进行微调，使其不再经过视频 VAE，而是直接以像素生成每一帧。作者报告，训练 2 万步后画质即可与原模型相当；在每帧 token 数不变的情况下分辨率提高一倍；以深度为条件的编辑在快速运动下仍保持对齐；每个动作在紧接着的下一帧就能得到回应。
- 实现方式: 保留扩散 Transformer，把 VAE 编码器换成线性的像素分块嵌入（通过像素与潜变量的对齐来初始化），把解码器换成因果卷积的细节头，并改为预测干净视频、使用大得多的噪声偏移来训练。
- 参数: fine-tuned from Wan2.1-14B · ~1.3M training clips, 20K iterations · 1664×960 at the token count of 832×480 · per-frame conditioning and response (author-reported)
- 能力维度: 时间响应性, 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2611.17336 (arXiv preprint)
- 视频: https://chenshuo20.github.io/PixVid/media/video/pixvid_teaser.mp4
- 项目主页: https://chenshuo20.github.io/PixVid/

#### Wave Forcing：逼近极限速度的流式视频生成（Wave Forcing） — Yijie Jin (2026-10-31)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 交互式帧流
- 核心想法: 实时视频不必再靠砍到一步去噪来换速度：把多个去噪步骤像流水线一样分摊到多张 GPU 上，就能以远高于显示帧率的速度获得多步去噪的画质。
- 内容: Wave Forcing 是上海交通大学提出的流式长视频生成方法：它在多张 GPU 上同时处理多个处于不同噪声水平的片段，让模型在保留多步去噪的同时，每轮前向计算都输出一个完成的片段。作者在 Wan2.1-1.3B 上报告，8 张 H200 的端到端速度达到每秒 134.8 帧（单卡的 7.07 倍），画质与 Rolling Forcing 相当，长视频中的动态更丰富。
- 实现方式: 采用分块因果注意力，在较早片段尚未完全去噪时就读取其更干净的状态；配合三阶段训练（混合噪声去噪、运动监督、基于自生成历史的因果适配），以及运行时 WaveRT，其波式并行可提前传递 K/V，并让通信与计算重叠。
- 参数: 147.6 DiT fps · 134.8 end-to-end fps on 8× H200 (4-step, Wan2.1-T2V-1.3B) · 7.07× single-GPU throughput · up to 2.53× over Ulysses / Ring parallelism (1.3B–14B)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2611.00859 (arXiv preprint)
- 视频: https://sjtu-deng-lab.github.io/WaveForcing/static/videos/demo/wf10-p003.mp4
- 图片: https://sjtu-deng-lab.github.io/WaveForcing/static/images/paper/qual_reading.jpg
- 项目主页: https://sjtu-deng-lab.github.io/WaveForcing/
- 代码: https://github.com/SJTU-DENG-Lab/WaveForcing

#### Vidu S2 — 生数科技（Vidu） (2026-09-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 图像, 视频 → 输出: 交互式帧流, 虚拟人（脸 / 身体）, 360° / 立体视频
- 核心想法: 实时生成不再只是一个会回话的角色：同一条视频流还能改写摄像头或头显看到的画面，让视频模型成为覆盖在参与者真实环境之上的实时图层。
- 内容: Vidu S2 是生数科技的第二代实时视频系统：S2-Avatar 根据一张参考图驱动角色边听边答，分辨率提升到 720p，参考图可在生成过程中随时更换，还能执行跳舞等动作；S2-Editing 则在视频播放或摄像头直播时实时改写画面，替换服装、人物或背景。生数还展示了把两种视频流实时转换为左右眼画面、用于 VR 头显和透视画面的效果；截至 2026 年 10 月，vidu.com 提供可试玩的在线演示。
- 实现方式: 延续 Vidu S1 的因果自回归视频扩散路线（基于 TurboDiffusion 与 TurboServe），主干与精修模块分别使用不同噪声水平的历史缓存，再用一步超分 Refiner 把 540p 主干输出提升到 720p；S2-Editing 让每个输出片段以输入的源视频帧为条件，立体视图则在流式管线内部生成。
- 参数: 720p · 25–42 fps real-time (Vidu S1: 540p) · live camera-stream editing · stereo output explored (developer-reported)
- 能力维度: 时间响应性, 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2609.11638 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=h60wG1w0jOY
- 项目主页: https://www.vidu.com/vidu-stream

#### EditaLive — Zhiyuan Li (2026-08-27)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示, 图像 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 实时改变直播中人物的造型（制服、年龄特征、服装），是在不重新录制的情况下改变实验助手或参与者自我形象呈现方式的低成本办法。
- 内容: EditaLive（大湾区大学、澳门大学与 vivo，2026-08-27）可以按文字指令编辑直播视频流中的人物，添加、删除或更换服装、配饰或风格，同时保留其面部表情和动作；作者报告在单张 H100 上以 384×672 分辨率达到每秒 14.47 帧，块间延迟约 0.8 秒，并能在长时间直播中保持编辑一致（演示视频长达两分钟）。权重和推理代码于 2026-09-14 发布，仅限学术研究使用。
- 实现方式: 以把外观与动作解耦的 Wan-Animate 为基础，通过“编辑参考帧再重建视频”的方式把它改造成指令式编辑器（在 CharEdit-50K 数据集上训练），再把双向模型改造成适用于实时输入的因果流式生成。
- 参数: 14.47 fps (16.4 fps with Flash-VAED) · 0.83 s inter-chunk latency · 1× H100 · 384×672 (developer-reported)
- 能力维度: 时间响应性, 反应性, 持久性
- 论文: https://arxiv.org/abs/2608.27123 (arXiv preprint)
- 视频: https://huai-chang.github.io/EditaLive/homepage/editalive-showreel-120s.mp4
- 项目主页: https://huai-chang.github.io/EditaLive/
- 代码: https://github.com/GVCLab/EditaLive

#### Ring Forcing：自回归视频扩散的精确长时记忆（Ring Forcing） — Bowen Xue (2026-08-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 限制数分钟情境视频的是记忆而不是分辨率：生成的房间必须把先前出现过的物体原样还回来，长片段的实验控制正需要这一点。
- 内容: Ring Forcing（斯坦福大学与字节跳动，ECCV 2026）针对自回归长视频中的物体恒存性：一本书、一辆车或一幅画离开画面，最长一分钟后再回到画面时，应当保持原样。作者报告，它能维持数分钟的连贯性，物体重新出现时也比以往的长视频方法更忠实。
- 实现方式: 用正放再倒放的环形训练片段，迫使模型从久远的历史中检索内容；通过历史压缩和时间步组合，在固定序列长度下把有效上下文延伸到数分钟；稀疏 RoPE 让预训练视频先验适配长记忆。
- 参数: re-appearance after gaps of 15–60 s · minutes-long effective history (developer-reported)
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2608.26794 (ECCV 2026)
- 视频: https://ringforcing.com/media/gallery/adr/extended/gap-60/case-01.mp4
- 图片: https://ringforcing.com/og.png
- 项目主页: https://ringforcing.com

#### 京东 JoyAI-Video-Edit：实时开放式视频编辑（JoyAI-Video-Edit） — 京东 (2026-08-05)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 开源、可在消费级显卡上运行的摄像头实时改写：参与者在活动时，同一个房间或同一个人就能被换成另一种情境。
- 内容: JoyAI-Video-Edit（京东，2026-08-05）在画面到达时即时编辑实时摄像头流或上传的视频，按文字指令或参考图换装、换背景或改变画风，其余部分保持不变。京东称其在单张 B200 上以约 30 fps 输出 720p，在单张 RTX 5090 上以 24 fps 输出 840x480；权重、代码与浏览器摄像头演示均已公开。
- 实现方式: 160 亿参数多模态扩散 Transformer，配合多模态大模型条件编码器与因果视频 VAE，按块改造为自回归生成，并通过源锚定分布匹配蒸馏到两步。
- 参数: 16B · ~30 fps 720p on 1 B200 · 24 fps 840x480 on RTX 5090 (reported)
- 能力维度: 时间响应性, 反应性, 情境可达性
- 论文: https://arxiv.org/abs/2608.03974 (arXiv 2026)
- 视频: https://github.com/user-attachments/assets/bca232c9-75df-46f9-b366-14cfa2651994
- 图片: https://raw.githubusercontent.com/jd-opensource/JoyAI-Video-Edit/main/assets/live_demo/live_cartoon_group.jpg
- 项目主页: https://github.com/jd-opensource/JoyAI-Video-Edit
- 代码: https://huggingface.co/jdopensource/JoyAI-Video-Edit

#### Visko Orbis 1.0：实时交互长视频“活模型”（Visko Orbis 1.0） — Visko (2026-07-29)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 交互式帧流
- 核心想法: 把生成的场景当作一个持续运行、可随时引导的过程，而不是一次次请求的片段；长时、可调控的实验情境正需要这种框架。
- 内容: Visko Orbis 1.0 是一个“活模型”（Live Model）：用户随时修改提示词时，它仍持续生成视频，每次修改都会在正在播放的视频流中立刻体现。Visko 称它能以 4K、24 fps 实时生成，连续运行一小时也没有明显的色彩或画质漂移。2026 年 9 月 1 日起，visko.ai 对公众开放（需登录）。
- 实现方式: 经过蒸馏的分块因果流式生成器，带有跨块的有界多尺度记忆，并用潜空间世界模型奖励对齐；之后接流式视频超分和优化的 GPU 推理引擎（来自团队技术报告，架构细节有限）。
- 参数: 4K · 24 fps real-time · hour-scale rollouts (developer-reported)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2607.26694 (Technical report (arXiv))
- 视频: https://assets.visko.ai/home/orbis/orbis-720p.webm
- 图片: https://assets.visko.ai/blogs/graphs/introducing-live-models-preview.webp
- 项目主页: https://www.visko.ai/blog/introducing-live-models

#### Vidu S1 — 生数科技（Vidu） (2026-07-03)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 文字提示, 图像 → 输出: 交互式帧流, 语音 / 声音
- 核心想法: 跟得上对话节奏的视频生成，把视频模型带进了虚拟人的轮流对话循环。
- 内容: Vidu S1（2026-07-03）是生数科技的实时交互视频模型：你对它说话时，生成的角色或场景会在毫秒级作出回应，可用于“会说话的宠物”、游戏陪伴等场景。
- 实现方式: 以流式语音输入为条件的实时视频生成；架构未公开。
- 能力维度: 时间响应性, 反应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=jaPLmykNk0I
- 项目主页: https://www.vidu.com/

#### LiveEdit：基于扩散的实时流式视频编辑（LiveEdit） — Xinyu Wang (2026-06-25)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 交互式帧流
- 核心想法: 保留未编辑区域的实时编辑正是透视画面改写所需要的：只改变视野中的一个物体，房间其余部分不会闪烁。
- 内容: LiveEdit（清华大学与港科大，ECCV 2026）按文字指令逐帧编辑实时视频流，只改动指定区域，背景与未编辑部分保持稳定；作者报告其 4 步蒸馏的因果模型可达 12.66 fps。
- 实现方式: 三阶段蒸馏，把双向编辑模型迁移为因果、按块的流式 DiT，并用面向自回归的掩码缓存复用未编辑区域的计算。
- 参数: 12.66 fps · 4-step distilled · causal DiT (reported)
- 能力维度: 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2606.26740 (ECCV 2026)
- 视频: https://live-edit.github.io/assets/liveedit/teaser.mp4
- 图片: https://live-edit.github.io/assets/liveedit/Framework-v2_page-0001.jpg
- 项目主页: https://live-edit.github.io/
- 代码: https://github.com/cp-cp/LiveEdit

#### SANA-Streaming：实时流式视频编辑（SANA-Streaming） — 英伟达 (2026-05-28)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 交互式帧流
- 核心想法: 在消费级显卡上做分钟级的视频到视频编辑，使实时改写参与者的摄像头画面或录制好的情境变得可行，原视频的动作就是控制信号。
- 内容: SANA-Streaming（英伟达，2026-05-28）是一个 2B 参数的开源模型，可按文字指令实时编辑直播或录制的视频流，例如改变风格、替换背景或物体；在单张 RTX 5090 上以 1280×704、端到端 24 fps 运行，可处理约一分钟长的视频。权重于 2026 年 6 月发布，训练代码于 7 月发布，Reactor 上有托管演示。
- 实现方式: 混合扩散 Transformer 把线性注意力（gated DeltaNet）模块与部分 softmax 注意力模块结合；训练时加入循环反推正则，从编辑结果反向预测源视频帧；部署时使用融合算子和针对 Blackwell 显卡调优的混合精度量化。
- 参数: 1280×704 · 24 fps end-to-end (DiT 58 fps) on one RTX 5090 · 2B parameters · up to ~1 min
- 能力维度: 时间响应性, 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2605.30409 (arXiv preprint)
- 视频: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Streaming/assets/teaser/sana-streaming-teaser.mp4
- 图片: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Streaming/assets/figures/latency-breakdown.png
- 项目主页: https://nvlabs.github.io/Sana/Streaming/
- 代码: https://github.com/NVlabs/Sana

#### ShotStream — Yawen Luo, 快手 / 可灵 (2026-03-26)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 让参与者可以一边观看、一边逐个镜头地指挥生成的影片，是从脚本化视频走向交互式叙事的一步。
- 内容: ShotStream（香港中文大学与快手可灵团队，ECCV 2026）以流式方式逐个镜头生成多镜头影片，观看者可以在故事播放时为下一个镜头输入新指令；作者报告其延迟低于一秒，在单张 GPU 上达到每秒 16 帧，并在镜头切换之间保持人物和场景一致。代码和模型均已开源。
- 实现方式: 先把文生视频模型微调成以前面镜头为条件的双向“下一镜头”生成器，再用分布匹配蒸馏得到因果学生模型；全局缓存保存条件帧、局部缓存保存当前镜头已生成的帧，并在切镜处加入 RoPE 不连续标记，以减少漂移。
- 参数: 16 fps on one GPU · sub-second latency (developer-reported)
- 能力维度: 共创与能动性, 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2603.25746 (ECCV 2026)
- 视频: https://luo0207.github.io/ShotStream/videos/5shots/001.mp4
- 图片: https://luo0207.github.io/ShotStream/figs/student.png
- 项目主页: https://luo0207.github.io/ShotStream/
- 代码: https://github.com/KlingAIResearch/ShotStream

#### Helios — Shenghai Yuan (2026-03-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 实时不再意味着只能用 13 亿参数的小模型：质量与响应速度不必二选一。
- 内容: Helios（北京大学与字节跳动，2026 年 3 月）是 140 亿参数的开源模型，可在单张 H100 上实时生成分钟级视频，表明大规模实时模型在速度上也能追平小模型。
- 实现方式: 自回归视频扩散，结合长时稳定性与高效推理技术（据 Helios 论文）。
- 参数: 14B · real-time on 1 H100 · minute-scale (reported)
- 能力维度: 时间响应性, 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2603.04379 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=vd_AgHtOUFQ
- 图片: https://pku-yuangroup.github.io/Helios-Page/figures/highlight_speed_v2.png
- 项目主页: https://pku-yuangroup.github.io/Helios-Page/
- 代码: https://github.com/PKU-YuanGroup/Helios

#### Causal Forcing：面向实时交互视频的自回归扩散蒸馏（Causal Forcing） — Hongzhou Zhu (2026-02-02)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 改进的是实时视频学生模型的初始化方式，而不是推理方式，因此在相同的流式算力下能生成更多运动；它已成为交互视频研究常用的起点。
- 内容: Causal Forcing（清华大学，ICML 2026）是一套蒸馏方法和一组开源权重，可把双向视频扩散模型变成用于实时交互视频的少步自回归生成器。作者报告，在相同推理开销下，它在动态程度上比 Self Forcing 高 19.3%，在指令遵循上高 16.7%；后续版本 Causal Forcing++ 又推出了 2 步和 1 步逐帧模型，2026 年的多项长视频方法以它为基础模型。
- 实现方式: 先用自回归教师模型做 ODE 蒸馏来初始化因果学生模型（双向教师的流映射无法被因果学生复现），再沿用 Self Forcing 的 DMD 训练；基于 Wan 1.3B 发布了分块与逐帧两种版本。
- 参数: Wan 1.3B base · 4-step chunk-wise and frame-wise · 2-step and 1-step frame-wise (Causal Forcing++)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2602.02214 (ICML 2026)
- 视频: https://thu-ml.github.io/CausalForcing.github.io/videos/demo.mp4
- 项目主页: https://thu-ml.github.io/CausalForcing.github.io/
- 代码: https://github.com/thu-ml/Causal-Forcing

#### Lucy 2 — Decart (2026-01-26)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 视频, 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 基于参考图对人的实时画面进行变换，是构建生成式混合现实实验条件的基本模块。
- 内容: Decart 的 Lucy 2（2026-01-26）能以 1080p、30 fps、近乎零延迟编辑实时视频流，依据文本和参考图完成角色替换、换装、植入商品乃至整体环境变换；Lucy 2.5（2026-07-16）提升了时间稳定性。
- 实现方式: 在 MirageLSD 与 Lucy Edit 基础上构建的实时“世界变换”视频模型；Decart 称其无需深度图或三维信息即可学到物理一致性。
- 参数: 1080p · 30 fps · near-zero latency (claimed)
- 能力维度: 时间响应性, 反应性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=N82RN4dPKaM
- 图片: https://cdn.prod.website-files.com/69a974f0b1fffb03644ecf2c/6a4d10c78242cf13741618a1_lucy-og.jpg
- 项目主页: https://decart.ai/publications/lucy-2-introducing-sota-video-generation-in-realtime

#### MemFlow — Sihui Ji, 快手 / 可灵 (2025-12-14)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 与提示相关的记忆，让实时可引导的视频在剧情转向时仍能保住人物和场景；但 StreamEval 最高分只有 33/100，也说明这类系统离可靠地保持状态还很远。
- 内容: MemFlow（香港大学、快手可灵团队与香港科技大学（广州），2025-12-14）是一种开源的流式视频生成记忆方法：观看者每隔几秒更换提示（新动作、增删物体、背景变化）时，它会检索与新提示最相关的早期画面，让人物和场景在长达一分钟的视频中保持一致。作者报告其在单张 H100 上达到每秒 18.7 帧，只比无记忆基线慢 7.9%；StreamEval（2026 年 10 月）在世界生成赛道中将它的总分列为第一，为 33.4/100。
- 实现方式: 以 LongLive 流式生成器（基于 KV 缓存的自回归扩散）为起点，在生成每个片段前按该片段的文字提示检索最相关的历史帧来更新记忆库，注意力层中每个查询只激活最相关的记忆 token，以控制计算开销。
- 参数: 18.7 fps on 1× H100 · 7.9% slower than memory-free baseline · 60 s multi-prompt benchmark (developer-reported)
- 能力维度: 持久性, 共创与能动性, 时间响应性
- 论文: https://arxiv.org/abs/2512.14699 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=QCVdOhD5vFs
- 图片: https://sihuiji.github.io/MemFlow.github.io/assets/pipeline.png
- 项目主页: https://sihuiji.github.io/MemFlow.github.io/
- 代码: https://github.com/KlingAIResearch/MemFlow

#### MotionStream — Joonghyuk Shin, Adobe (2025-11-03)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 草图与手势, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把运动控制从“生成前填写的参数”变成“播放中做出的手势”，人可以像操纵木偶一样实时导演画面中的运动。
- 内容: Adobe Research、首尔大学与卡内基梅隆大学提出的流式视频生成系统：用户用鼠标在画面上拖动点，物体或镜头便沿拖动轨迹实时运动，还可暂停、固定静止点、同时拖动多条轨迹；项目页展示的是这些实时操作的原始录屏。
- 实现方式: 先给文生视频模型加入点轨迹运动条件，再用 Self Forcing 与分布匹配蒸馏把它蒸馏成因果、少步的学生模型；滑动窗口因果注意力加注意力汇聚点（attention sink）和 KV 缓存滚动，使任意长度的视频流都能以恒定速度生成。
- 参数: 1.3B · 480p · 29 fps · 5B · 720p · 24 fps · ~0.4 s latency · single H100 (developer-reported)
- 能力维度: 时间响应性, 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2511.01266 (ICLR 2026 (Oral))
- 视频: https://joonghyuk.com/motionstream-web/assets/streaming_demo/ocean-book_compressed.mp4
- 项目主页: https://joonghyuk.com/motionstream-web/
- 代码: https://github.com/alex4727/motionstream

#### LongCat-Video — 美团 (2025-10-25)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 一个可以按新提示逐段续写场景的开源模型，是低成本编排长时、可引导情境的办法，只是它仍是离线渲染，而不是实时反应。
- 内容: LongCat-Video（2025-10-25）是美团以 MIT 协议开源的 136 亿参数视频模型，一个网络同时完成文生视频、图生视频和视频续写；由于以续写任务预训练，它能把一段视频持续延长到几分钟，交互模式下还可以为每一段输入新的提示，输出 720p、30 fps。美团称它是迈向世界模型的第一步；LongCat-Video-Avatar（2025 年 12 月）和 Avatar 1.5（2026 年 5 月）都基于它构建。
- 实现方式: 一个扩散 Transformer 以 0 帧、1 帧或多帧干净画面为条件，统一处理三类任务；时间与空间上的由粗到细生成策略加上块稀疏注意力，把 720p、30 fps 的推理控制在几分钟内，并用多奖励 RLHF 后训练提升质量（据技术报告）。
- 参数: 13.6B · 720p · 30 fps · minutes-long continuation · MIT licence
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2510.22200 (Technical report (arXiv))
- 视频: https://meituan-longcat.github.io/LongCat-Video/assets/videos/long/1-1.mp4
- 图片: https://meituan-longcat.github.io/LongCat-Video/assets/images/method-1.png
- 项目主页: https://meituan-longcat.github.io/LongCat-Video/
- 代码: https://github.com/meituan-longcat/LongCat-Video

#### Krea Realtime 14B — Krea (2025-10-15)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 视频 → 输出: 交互式帧流
- 核心想法: 140 亿参数规模的实时生成表明，交互性不再必须以小而粗糙的模型为代价。
- 内容: Krea Realtime 14B（2025-10-15）是从 Wan 2.1 14B 蒸馏而来的开源文生视频模型，在单张 B200 上约 11 fps 流式生成，用户可在生成过程中更换提示或重绘画面风格。
- 实现方式: 用 Self Forcing 把 140 亿参数的双向模型蒸馏为自回归模型，并用 KV 缓存重算与注意力偏置抑制误差累积。
- 参数: 14B · ~11 fps on 1 B200 · ~1 s to first frame
- 能力维度: 时间响应性, 共创与能动性
- 视频: https://s.krea.ai/krea-rt-video-blog/prompt_003.mp4
- 图片: https://s.krea.ai/krea_realtime_14b_cover.webp
- 项目主页: https://www.krea.ai/blog/krea-realtime-14b
- 代码: https://huggingface.co/krea/krea-realtime-video

#### Self-Forcing++：迈向分钟级高质量视频生成（Self-Forcing++） — Justin Cui, 字节跳动 Seed (2025-10-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 分钟级的连贯不再需要分钟级的训练视频，这对必须完整展开一段遭遇的情境很重要。
- 内容: Self-Forcing++（加州大学洛杉矶分校与字节跳动 Seed，2025 年 10 月）把从只能生成短片的教师模型蒸馏而来的少步自回归视频模型延伸到数分钟仍保持连贯：作者报告最长 4 分 15 秒，是基线长度的 50 倍以上，且没有过曝或漂移。截至 2026 年 10 月，代码仓库只有论文与演示，尚未发布代码。
- 实现方式: 让短时长教师模型纠正从学生模型自身长序列中采样的片段（在自生成视频上做分布匹配），且无需重复计算重叠帧。
- 参数: up to 4 min 15 s · 20x beyond teacher horizon (reported)
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2510.02283 (arXiv 2025)
- 视频: https://huggingface.co/datasets/self-forcing-plus-plus/website/resolve/main/merged/merged_snow_valley.mp4
- 图片: https://self-forcing-plus-plus.github.io/images/workflow.png
- 项目主页: https://self-forcing-plus-plus.github.io/
- 代码: https://github.com/justincui03/Self-Forcing-Plus-Plus

#### Rolling Forcing：实时自回归长视频扩散（Rolling Forcing） — Kunhao Liu, 腾讯 ARC 实验室 (2025-09-29)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 交互式帧流
- 核心想法: 实时与长时长在一个开源模型中兼得：视频流能以交互速率持续数分钟才出现漂移。
- 内容: Rolling Forcing（南洋理工大学与腾讯 ARC 实验室，ICLR 2026）在单张 GPU 上实时流式生成数分钟视频且误差累积很小：它对一个窗口内的多帧以递增噪声水平同时去噪，而不是逐帧生成。
- 实现方式: 在滚动窗口内以递增噪声联合去噪，用注意力汇（attention sink）保留起始帧的键值状态作为全局锚点，并在不重叠窗口上做少步蒸馏。
- 参数: real-time on 1 GPU · multi-minute streams (reported)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2509.25161 (ICLR 2026)
- 视频: https://kunhao-liu.github.io/Rolling_Forcing_Webpage/videos/2min_videos/A%20dynamic%20action%20scene%20in%20a%20modern%20gym%2C%20featuring%20a%20kangaroo%20wearing%20boxing%20gloves%2C%20engaged%20in%20an%20in-0.mp4
- 项目主页: https://kunhao-liu.github.io/Rolling_Forcing_Webpage/
- 代码: https://github.com/TencentARC/RollingForcing

#### LongLive — Shuai Yang, 英伟达 (2025-09-26)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 交互式帧流
- 核心想法: 一个正在进行、听指令就能改变的场景，是可导演情境的核心。
- 内容: LongLive（NVIDIA、MIT、港科大（广州）等，2025 年 9 月）可实时生成最长 4 分钟的视频，用户能在生成过程中随时输入新提示，画面会平滑过渡。LongLive-2.0（2026 年 5 月）新增 NVFP4 推理和开源 5B 检查点。
- 实现方式: 帧级自回归模型，切换提示时重建 KV 缓存，采用流式长视频微调和带帧汇聚（frame sink）的短窗口注意力。
- 参数: 1.3B · 20.7 fps (H100) · up to 240 s
- 能力维度: 时间响应性, 适应性, 持久性
- 论文: https://arxiv.org/abs/2509.22622 (ICLR 2026)
- 视频: https://www.youtube.com/watch?v=CO1QC7BNvig
- 图片: https://nvlabs.github.io/LongLive/assets/streaming_long.jpg
- 项目主页: https://nvlabs.github.io/LongLive/
- 代码: https://github.com/NVlabs/LongLive

#### MirageLSD — Decart (2025-07-17)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频, 文字提示 → 输出: 交互式帧流
- 核心想法: 对现实世界实时“换皮”，是通向混合现实情境最直接的生成路径，前提是转换保持稳定。
- 内容: Decart 的 MirageLSD（2025-07-17）可按提示把任意实时摄像头、游戏或视频画面实时转换成另一种风格或世界（Decart 称延迟低于 40 毫秒、24 fps）；以网页演示和手机应用形式发布，后由 Lucy 2 接替。
- 实现方式: 实时流扩散（Live-Stream Diffusion）：逐帧因果视频扩散模型，借助扩散强制与历史增强抵抗误差累积，并使用定制 GPU 内核。
- 参数: 24 fps · < 40 ms latency (claimed)
- 能力维度: 时间响应性, 反应性, 共创与能动性
- 视频: https://cdn.prod.website-files.com/6874f65b561c843511ee5b85%2F68791e9e65a7de52792e9cdf_mirage-transcode.mp4
- 图片: https://cdn.prod.website-files.com/6875c2f7957701899283e82a/68793def662cebbb07fd8940_image.png
- 项目主页: https://web.archive.org/web/20250801/https://decart.ai/publications/mirage

#### StreamDiT — Akio Kodaira, Meta (2025-07-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 视频 → 输出: 交互式帧流
- 核心想法: 把文生视频模型变成一条持续播放、随时接受新指令的直播流，而不是一段段排队生成的片段。
- 内容: Meta 与加州大学伯克利分校提出的流式文生视频模型：在单块 GPU 上以 16 fps 生成长达数分钟的视频，观看者在播放中输入新提示词时画面随之转变（猫变成老虎、白天转入夜晚）；同一模型也能对输入的视频流做实时风格转换。
- 实现方式: 4B 参数的 adaLN DiT，在帧的“移动缓冲区”上用流匹配训练（缓冲区内各帧噪声水平不同），配合窗口注意力与多步蒸馏，把采样压缩到每个缓冲块一次网络前向。
- 参数: 4B · 512p · 16 fps · one H100 · minute-long streams (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2507.03745 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=FkxMnptmBK8
- 项目主页: https://cumulo-autumn.github.io/StreamDiT/

#### Seaweed APT2 — 字节跳动 Seed (2025-06-11)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 每帧只需一次网络前向，视频便能像游戏引擎一样响应输入，至少能持续一分钟。
- 内容: 字节跳动 Seed 的 Seaweed APT2（2025 年 6 月）在单张 H100 上以 24 fps 流式生成 736×416 视频，最长约一分钟，可通过镜头运动实时操控，其虚拟人演示中还能由人体姿态驱动。
- 实现方式: 自回归对抗后训练（AAPT）：把预训练视频扩散模型改造为每次网络前向生成一个潜帧，并在长序列上以学生强制方式进行对抗训练。
- 参数: 8B · 24 fps · 736×416 · up to 1,440 frames (1 min)
- 能力维度: 时间响应性, 反应性, 持久性
- 论文: https://arxiv.org/abs/2506.09350 (arXiv 2025)
- 视频: https://cdn.seaweed-apt.com/apt2/highres/man-helmet.mp4
- 图片: https://cdn.seaweed-apt.com/apt2/misc/teaser.jpg
- 项目主页: https://seaweed-apt.com/2

#### Self Forcing — Xun Huang, Adobe (2025-06-09)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 交互式帧流
- 核心想法: 成为 LongLive、Krea Realtime 等实时视频模型常用的训练方法。
- 内容: Self Forcing（Adobe Research 与 UT Austin，2025 年 6 月）让自回归视频模型在自身的生成结果上训练，弥合训练与推理的差距，在单张 H100 上以约 17 fps、亚秒级延迟流式生成视频。
- 实现方式: 训练时就用 KV 缓存进行自回归展开，以整段视频级的分布匹配损失优化，并用滚动 KV 缓存外推更长视频。
- 参数: 1.3B · ~17 fps · < 1 s latency (H100)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2506.08009 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/7548c2db-fe03-4ba8-8dd3-52d2c6160739
- 图片: https://self-forcing.github.io/static/teaser.jpg
- 项目主页: https://self-forcing.github.io/
- 代码: https://github.com/guandeh17/Self-Forcing

#### MAGI-1 — Sand AI (2025-04-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 分块自回归让人能逐秒控制场景如何展开。
- 内容: Sand AI 的 MAGI-1（2025-04-21）是 240 亿参数的开源自回归视频模型，逐块生成视频，支持流式输出、无限延展和逐块更换提示。Sand AI 随后于 2026-08-05 发布 MAGI-2 Preview：开源的 1140 亿参数混合专家模型，每个 token 激活 60 亿参数，可生成带声音的 10 秒片段。
- 实现方式: 以 24 帧为一块进行自回归去噪，越靠后的块噪声越高、前面的块逐步细化，配合基于 Transformer 的 VAE。
- 参数: 24B (4.5B distilled) · 24-frame chunks
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2505.13211 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=RauucR3jmo0
- 图片: https://repository-images.githubusercontent.com/970023948/34ab6cc2-a578-4398-8f10-be2bffa59fa4
- 项目主页: https://github.com/SandAI-org/MAGI-1
- 代码: https://github.com/SandAI-org/MAGI-1

#### SkyReels-V2 — 昆仑万维 Skywork (2025-04-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 扩散强制（diffusion forcing）把片段模型变成连续讲故事的模型，但时长到数分钟时漂移仍会累积。
- 内容: 昆仑万维 Skywork 的 SkyReels-V2（2025 年 4 月）是开源的“无限时长电影”模型，可在保持镜头一致的同时不断延展视频，训练时使用了电影语法标注。Skywork 于 2026-01-29 以开源权重发布 SkyReels V3，新增多主体参考生视频、音频引导生成与视频到视频生成。
- 实现方式: 采用扩散强制框架（每个 token 噪声水平不同），用多模态字幕模型 SkyCaptioner 标注镜头语言，并用强化学习提升运动质量。
- 参数: 1.3B / 14B · 540p / 720p · unlimited length
- 能力维度: 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2504.13074 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/f6f9f9a7-5d5f-433c-9d73-d8d593b7ad25
- 项目主页: https://github.com/SkyworkAI/SkyReels-V2
- 代码: https://github.com/SkyworkAI/SkyReels-V2

#### FramePack — 张吕敏 (2025-04-17)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 平面视频
- 核心想法: 无论视频多长，显存占用都恒定，普通硬件也能生成长镜头。
- 内容: FramePack（斯坦福的张吕敏与 Maneesh Agrawala，2025 年 4 月）把历史帧压缩进固定大小的上下文，从而在 6 GB 显存的笔记本 GPU 上生成 1–2 分钟的图生视频。
- 实现方式: 下一帧段预测，配合渐进式上下文打包（越早的帧分到越少的 token）和防漂移的双向采样，以 HunyuanVideo 为主干。
- 参数: 13B · 30 fps · 60–120 s · 6 GB VRAM
- 能力维度: 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2504.12626 (arXiv 2025)
- 视频: https://lllyasviel.github.io/frame_pack_gitpage/long/250415_173937_297_5230_451.mp4
- 图片: https://lllyasviel.github.io/frame_pack_gitpage/img/sample.png
- 项目主页: https://lllyasviel.github.io/frame_pack_gitpage/
- 代码: https://github.com/lllyasviel/FramePack

#### Seaweed APT：一步视频生成的扩散对抗后训练（Seaweed APT） — 字节跳动 Seed (2025-01-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 把几十步去噪压缩成一步，是后来实时、可操控视频得以出现的前提；这是走向流式生成之前的那一步。
- 内容: Seaweed APT 只需一次网络前向即可生成 2 秒、1280×720、24 fps 的视频，速度足以实时生成，也能一步生成 1024 像素图像。字节跳动称它是首个能一步完成大规模文生视频的模型；后继的 APT2 把这一技术用于交互式流式生成。
- 实现方式: 在扩散预训练之后针对真实数据进行对抗后训练（APT）：通过架构与训练流程的改进以及近似 R1 正则化来稳定训练，把 Seaweed 扩散 Transformer 变成一步生成器。
- 参数: 1 NFE · 1280×720 · 24 fps · 2 s clips · 1024 px images
- 能力维度: 时间响应性
- 论文: https://arxiv.org/abs/2501.08316 (arXiv 2025)
- 视频: https://cdn.seaweed-apt.com/assets/showreel/seaweed-apt.mp4
- 图片: https://cdn.seaweed-apt.com/assets/misc/teaser.jpg
- 项目主页: https://seaweed-apt.com/1

#### CausVid — Tianwei Yin, Adobe (2024-12-10)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 按下生成就开始播放的视频，是离线片段与可实时操控视频流之间的转折点。
- 内容: CausVid（MIT 与 Adobe，2024 年 12 月）把缓慢的双向视频扩散模型转换为因果模型，在单张 GPU 上约 1.3 秒后即可开始以约 9 fps 流式输出画面。
- 实现方式: 用分布匹配蒸馏，把双向教师模型蒸馏成 4 步、块因果注意力并带 KV 缓存的自回归学生模型。
- 参数: 9.4 fps streaming · ~1.3 s first-frame latency
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2412.07772 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=nXAT18XuEKc
- 项目主页: https://causvid.github.io/
- 代码: https://github.com/tianweiy/CausVid

#### StreamDiffusion — Akio Kodaira (2023-12-19)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 交互式帧流
- 核心想法: 对实时摄像头画面逐帧扩散，是第一个能在当下改变人所见画面的实用方案。
- 内容: StreamDiffusion（2023-12-19）可用 Stable Diffusion 实时重绘摄像头或屏幕画面，在单张 RTX 4090 上最高约 90 fps，成为许多 TouchDesigner 与现场表演装置的引擎；StreamDiffusionV2（2025 年 11 月）把它扩展到视频扩散模型。
- 实现方式: 围绕 SD-Turbo、LCM 等少步模型的流水线级优化：去噪步的流式批处理、残差无分类器引导、随机相似度过滤。
- 参数: up to 91 fps img2img on RTX 4090 (reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2312.12491 (arXiv 2023)
- 视频: https://www.youtube.com/watch?v=I9Eq4LoB7Wk
- 图片: https://raw.githubusercontent.com/cumulo-autumn/StreamDiffusion/main/assets/demo_07.gif
- 项目主页: https://github.com/cumulo-autumn/StreamDiffusion
- 代码: https://github.com/cumulo-autumn/StreamDiffusion

#### Phenaki — 谷歌 (2022)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 首次勾勒出由故事驱动、可切换提示的视频流，这一想法后来被 LongLive 等实时模型做成了交互式。
- 内容: Phenaki（Google，2022-10-05）可根据随时间变化的一串提示生成可变长度、最长数分钟的视频，例如逐镜讲述一个故事。
- 实现方式: 用 C-ViViT 把视频压缩为离散 token，再由以文本为条件的双向掩码 Transformer 在时间维度上自回归生成。
- 参数: variable length · minutes (prompt sequences)
- 能力维度: 持久性, 适应性
- 论文: https://arxiv.org/abs/2210.02399 (ICLR 2023)
- 视频: https://www.youtube.com/watch?v=Uf_xSjL0Bh8
- 项目主页: https://phenaki.github.io/

### 全景、立体与空间视频

面向头显的 360°、立体与空间视频生成，以及 2D 转 3D。

#### StereoGraft：通过立体分支实现免训练的文生立体视频（StereoGraft: Training-Free Text-To-Stereo Video Generation Via Stereo Branching） — Israel Ben David (2026-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 视频 → 输出: 360° / 立体视频
- 核心想法: 采样过程中，深度远比外观更早稳定下来，所以另一只眼睛的画面可以从第一路的采样路径上分出去，并且还剩下大部分步数来补出被遮挡的内容。
- 内容: StereoGraft 不需要任何训练，就能把普通的文生视频模型变成立体视频生成器。输入一句文字提示，它生成左眼和右眼两路画面：双眼都能看到的表面保持一致，只有一只眼睛能看到的区域则被补全；同样的方法也能把已有视频转成立体视频，立体感的强弱可以直接设定。论文在 Wan 2.1 和 LTX-2.3 上做了演示。作者报告，在转换真实视频时，两路画面之间的不一致程度比最接近的免训练基线低 18–22%，文生立体视频所需的时间不到该基线的一半。由耶路撒冷希伯来大学与康奈尔大学合作完成；代码以 MIT 许可开源，项目页可用红青立体或左右并排两种方式播放结果。
- 实现方式: 利用模型在采样中途对干净视频的预测估计深度，在采样早期把左眼画面的潜变量按深度变形成右眼画面；之后通过一条“供体链”定期用不断演化的左眼画面刷新双眼共有的表面，而左眼看不到的区域保留右眼分支自己的预测。视频转立体时，先对输入视频做反演，再走同样的流程。
- 参数: Training-free · Wan 2.1 and LTX-2.3 · 18–22% lower multi-view inconsistency than the closest training-free baseline (video-to-stereo) · depth correlation 0.88 (median) after 10% of the sampling steps · MIT-licensed code
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2612.29130 (arXiv 2026)
- 视频: https://www.ibendavid.com/stereograft/media/teaser/teaser_sbs.mp4
- 图片: https://www.ibendavid.com/stereograft/static/images/social-card.jpg https://arxiv.org/html/2612.29130v1/fig1_teaser.png
- 项目主页: https://www.ibendavid.com/stereograft/
- 代码: https://github.com/IsraelBenDavid/StereoGraft

#### Surround：由稀疏视角生成镜头可控的 360° 视频（Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning） — Khiem Vuong, Meta (2026-12-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 文字提示 → 输出: 360° / 立体视频, 高斯泼溅 / 辐射场
- 核心想法: 几张照片变成一段可以环顾的真实房间影像：一次生成整个球面，重建出的点始终留在画面内，几何结构比窄视角视频更稳定。
- 内容: 只需真实地点的一张或几张普通照片，Surround 就能生成沿指定镜头路径移动的 360° 视频（2880×1440），可以环顾四周，也可以重建成高斯泼溅后自由探索。经过蒸馏的自回归版本在单张 B200 GPU 上以每秒 6.8 帧流式生成 1920×960 的 360° 视频，时长约为训练片段的四倍。由 Meta 与卡内基梅隆大学完成，代码和模型已公开。
- 实现方式: 前馈三维模型先从输入视图估计相机位姿和点云；再沿镜头路径把点云渲染成全景图，作为条件输入微调后的视频扩散模型，同时把输入图像作为外观参考；最后蒸馏成少步数的自回归生成器。
- 参数: 2880×1440 360° video · streaming variant 1920×960 at 6.8 fps on 1× B200 · about 4× the 81-frame training length
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2612.22924 (arXiv 2026)
- 视频: https://facebookresearch.github.io/surround/assets/video/teaser.mp4
- 图片: https://facebookresearch.github.io/surround/assets/img/overview.jpg https://facebookresearch.github.io/surround/assets/video/teaser.jpg
- 项目主页: https://facebookresearch.github.io/surround/
- 代码: https://github.com/facebookresearch/surround

#### Pantheon360：用 3D 感知 360° 视频扩散生成数字孪生（Pantheon360） — Ting-Hsuan Chen (2026-05-25)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 镜头路径 / 位姿 → 输出: 360° / 立体视频
- 核心想法: 对真实场所的几次全景拍摄，就能变成可沿任意路径重走的 360° 视频，而且几何是固定的，不会逐帧重新想象。
- 内容: Pantheon360（南加州大学、阳明交通大学、康奈尔大学与博世研究院，CVPR 2026）根据对某个地点的稀疏 360° 拍摄，沿用户自定的任意镜头路径生成 360° 视频：从输入重建的显式 3D 缓存保证几何一致，视频扩散模型负责细化外观，目标是用于仿真的数字孪生。代码标注为即将发布。
- 实现方式: 从稀疏的 360° 输入重建 3D 缓存，沿目标镜头路径渲染作为几何支架，再由 360° 视频扩散模型细化纹理并补全空缺。
- 能力维度: 持久性, 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2605.25449 (CVPR 2026)
- 视频: https://koi953215.github.io/pantheon360_page/pantheon360_videos/teaser.mp4
- 图片: https://koi953215.github.io/pantheon360_page/pantheon360_img/pipeline.jpg
- 项目主页: https://koi953215.github.io/pantheon360_page/

#### Stereo World Model：相机可控的立体视频生成（Stereo World Model） — Yang-Tian Sun, VAST 光影焕像 (2026-03-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 360° / 立体视频
- 核心想法: 同时生成双眼画面，使深度与镜头路径保持一致；这是人们在头显里环顾而不是平面观看情境的前提。
- 内容: Stereo World Model（StereoWorld；香港大学、VAST 与字节跳动 Pico，CVPR 2026）沿给定的镜头路径同时生成左右眼视频，而不是先生成平面视频再转成立体。作者报告，它比“先生成再转换”的管线快 3 倍以上，视差也更准确，并可直接用于无需深度估计或补全的双目 VR 渲染；代码和权重均已开源。
- 实现方式: 在预训练视频扩散模型上微调：统一的相机-帧 RoPE 让镜头条件在视角和时间上保持一致；立体感知注意力把完整的 4D 注意力分解为单视角 3D 注意力加沿极线的水平行注意力；全程只用 RGB，不需要深度输入。
- 参数: >3× faster than monocular-then-convert pipelines · +5% viewpoint consistency (developer-reported)
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2603.17375 (CVPR 2026)
- 视频: https://assets.vast-eden.ai/assets/stereo-world/videos/demo.mp4
- 图片: https://assets.vast-eden.ai/assets/stereo-world/images/teaser.jpg
- 项目主页: https://vast-eden.ai/?p=stereo-world
- 代码: https://github.com/VAST-AI-Research/StereoWorld

#### CubeComposer：从透视视频时空自回归生成 4K 360° 视频（CubeComposer） — Lingen Li, 腾讯 ARC 实验室 (2026-03-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 360° / 立体视频
- 核心想法: 用一段手机视频得到头显级分辨率的 360° 画面：拍到的一个角度可以变成整个场景的环绕视野。
- 内容: CubeComposer（香港中文大学与腾讯 ARC 实验室，CVPR 2026）把普通透视视频扩展为原生 4K 的 360° 视频：它按空间与时间顺序逐个生成立方体贴图的六个面，而不是把低分辨率全景图放大。代码、权重与 4K360Vid 数据集均已公开。
- 实现方式: 在立方体贴图各面与时间窗口上进行时空自回归视频扩散，配合立方体面上下文管理与稀疏上下文注意力。
- 参数: native 4K · 360° equirectangular / cubemap output
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2603.04291 (CVPR 2026)
- 视频: https://lg-li.github.io/pub-videos/CubeComposer/li2026cubecomposer-video.mp4
- 图片: https://raw.githubusercontent.com/TencentARC/CubeComposer/main/assets/images/Teaser.jpg
- 项目主页: https://lg-li.github.io/project/cubecomposer
- 代码: https://github.com/TencentARC/CubeComposer

#### 360Anything：无需几何的图像与视频 360° 提升（360Anything） — Ziyi Wu, 谷歌 DeepMind (2026-01-22)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 视频 → 输出: 360° / 立体视频, 图像 / 全景图
- 核心想法: 任何生成片段，哪怕是世界模型的推演画面，都可以事后“包裹”到观看者四周。
- 内容: 360Anything（Google DeepMind 与多伦多大学，ECCV 2026）无需相机标定，就能把任意透视图像或视频（包括 Genie 3 世界模型的画面）提升为无缝的 360° 全景。
- 实现方式: 无需几何先验的扩散 Transformer，从数据中学习透视输入在全景中的位置，不依赖显式的相机内外参。
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2601.16192 (ECCV 2026)
- 视频: https://360anything.github.io/videos/video_360_viewer/genie_3_concat.mp4
- 图片: https://360anything.github.io/imgs/image_360_viewer/lighthouse_ours.png
- 项目主页: https://360anything.github.io/

#### StereoPilot — Guibao Shen, 快手 / 可灵 (2025-12-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 快速且区分立体格式的转换，让实验室无需重新渲染就能把生成场景投放到不同头显上。
- 内容: StereoPilot（港科大（广州）与快手可灵团队，2025 年 12 月）借助生成式视频先验，一次高效推理即可把单目视频转换为平行式或会聚式两种立体格式。
- 实现方式: 基于视频生成主干的统一前馈式立体转换，在涵盖平行与会聚两种立体格式的数据集上训练。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2512.16915 (arXiv 2025)
- 视频: https://hit-perfect.github.io/StereoPilot/Video_Intro/StereoPilot.mp4
- 图片: https://hit-perfect.github.io/StereoPilot/Figs/PacificRim.gif
- 项目主页: https://hit-perfect.github.io/StereoPilot/
- 代码: https://github.com/KlingTeam/StereoPilot

#### StereoWorld：几何感知的单目转立体视频生成（StereoWorld） — Ke Xing (2025-12-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 生成的或已有的平面素材无需立体摄影机，也能以可信的深度在头显中播放。
- 内容: StereoWorld（北京交通大学与 Dzine AI，CVPR 2026）把预训练视频生成模型改造成单目转立体的转换器：输入普通视频，在几何约束监督下生成另一只眼的画面；训练数据是 1100 多万帧按人眼瞳距对齐的蓝光左右格式视频。
- 实现方式: 以单目视频为条件端到端微调视频扩散模型，配合几何感知正则化与时空分块以支持高分辨率。
- 参数: 11M+ stereo training frames (IPD-aligned)
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2512.09363 (CVPR 2026)
- 视频: https://ke-xing.github.io/StereoWorld/sfsf.mp4
- 图片: https://ke-xing.github.io/StereoWorld/big.png
- 项目主页: https://ke-xing.github.io/StereoWorld/
- 代码: https://github.com/ke-xing/StereoWorldCode

#### Immersity — Leia Inc. (2025-08-13)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 视频 → 输出: 360° / 立体视频, 图像 / 全景图
- 核心想法: 消费级的 2D 转 3D 意味着现有的平面素材库可以低成本地以深度形式用于头显研究。
- 内容: Immersity 是 Leia Inc. 的深度 3D 平台：其网页应用把照片、视频和专辑封面转换为可用于社交媒体、广告或 VR 的 3D 内容，同一套“空间 AI”软件也驱动 Leia 提供给设备厂商的 2D/3D 可切换显示屏。Leia 于 2025-08-13 发布 Immersity 平台。
- 实现方式: 对普通图像和视频做单目深度估计与视图合成（“空间 AI”），输出到 3D 显示屏与立体格式（细节未公开）。
- 能力维度: 情境可达性, 创作可及性
- 视频: https://s3.us-east-1.amazonaws.com/static.immersity.ai/videos/HOMEPAGE/Homepage-Reel_Desktop_compressed.mp4
- 图片: https://static.immersity.ai/img/og-image.png
- 项目主页: https://www.immersity.ai/
- API 文档: https://app.immersity.ai

#### S²VG：基于去噪帧矩阵的 3D 立体与空间视频生成（S²VG） — Peng Dai, 谷歌 (2025-08-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 视频 → 输出: 360° / 立体视频
- 核心想法: 任何文生视频模型都能通过后处理变成面向头显的立体或空间视频生成器。
- 内容: S²VG（香港大学与 Google，2025 年 8 月）无需训练、也无需相机位姿，就能把现成单目视频生成模型的输出变成 3D 立体视频与空间视频：它用估计的深度把生成视频扭曲到新视点，再在视角与时间上补全空洞。
- 实现方式: 基于深度把画面扭曲成由视点与时间组成的帧矩阵，再在两个维度上用视频模型的去噪过程进行免训练补全。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2508.08048 (arXiv 2025)
- 视频: https://daipengwa.github.io/S-2VG_ProjectPage/results1/teaser.mp4
- 图片: https://daipengwa.github.io/S-2VG_ProjectPage/images/astronaut.png
- 项目主页: https://daipengwa.github.io/S-2VG_ProjectPage/

#### Eye2Eye：单目转立体视频合成的简单方法（Eye2Eye） — Michal Geyer, 谷歌 DeepMind (2025-04-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 用生成先验而非深度图来合成立体画面，避免了在反光或透明表面上破坏临场感的扭曲伪影。
- 内容: Eye2Eye（Google DeepMind 与魏茨曼科学研究所，2025 年 4 月）把一段真实单目视频当作右眼画面，用微调后的文生视频模型生成左眼视频，两者可以用 3D 眼镜或 VR 头显观看；由于跳过了深度估计与扭曲，它能处理玻璃、雪花等反光与半透明物体。
- 实现方式: 以输入视角为条件微调预训练文生视频扩散模型，直接生成另一只眼的视图，不使用显式深度或扭曲。
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2505.00135 (arXiv 2025)
- 视频: https://video-eye2eye.github.io/static/videos/Demo.mp4
- 图片: https://video-eye2eye.github.io/static/images/pipeline.png
- 项目主页: https://video-eye2eye.github.io/

#### VideoPanda：基于多视角注意力的全景视频扩散（VideoPanda） — Kevin Xie, 英伟达 (2025-04-15)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 视频 → 输出: 360° / 立体视频
- 核心想法: 一个拍摄视角或一句话就能变成头显中的环绕场景，相当于文生视频的沉浸版。
- 内容: VideoPanda（NVIDIA 多伦多 AI 实验室，2025 年 4 月）可根据文字提示或一段普通视频生成 360° 视频：它生成各个方向上一致的视图并拼成全景，还能以自回归方式延长成更长的片段。
- 实现方式: 在视频扩散模型中加入多视角注意力层，在纯文字与单视角视频两种条件下联合训练，并对帧与视角随机下采样。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2504.11389 (arXiv 2025)
- 视频: https://research.nvidia.com/labs/toronto-ai/VideoPanda/assets_web/release_col_cond_comp/49545422/56_1_samplepanopost2x.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/VideoPanda/assets_web/comp_to_mvdiffusion/pano/11/pano_fix.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/VideoPanda/

#### Imagine360：从透视锚点生成沉浸式 360 视频（Imagine360） — Jing Tan (2024-12-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 把手机拍下的事件画面变成参与者可以环顾的环绕素材。
- 内容: Imagine360（香港中文大学与上海人工智能实验室，NeurIPS 2025）可把普通透视视频扩展成完整的 360° 视频，在保留原有运动的同时补全画框之外的周边环境。
- 实现方式: 透视/全景双分支扩散，配合对跖遮罩（antipodal mask）与仰角感知设计，在全景视频上训练。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2412.03552 (NeurIPS 2025)
- 视频: https://www.youtube.com/watch?v=gRGo4B41GXY
- 项目主页: https://ys-imtech.github.io/projects/Imagine360/
- 代码: https://github.com/YS-IMTech/Imagine360

#### VidPanos：从随手摇拍视频生成全景视频（VidPanos） — Jingwei Ma, 谷歌 DeepMind (2024-10-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 生成式补全填上了摄像机每一刻没有拍到的部分，是从一个拍摄角度走向环绕场景的一步。
- 内容: VidPanos（华盛顿大学与 Google DeepMind，SIGGRAPH Asia 2024）把随手拍的摇镜头视频变成同等长度的全景视频，就像用广角镜头拍摄一样：当前画面外的人和物体仍在运动，而不是像拼接的全景照片那样静止。
- 实现方式: 对全景时空体进行外扩补全：把预训练视频生成模型作为合成系统的一个组件，并绕开其有限的空间与时间上下文。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2410.13832 (SIGGRAPH Asia 2024)
- 视频: https://www.youtube.com/watch?v=93HHOnISoqk
- 图片: https://vidpanos.github.io/static/images/real_results/dynibar_thumb.jpg
- 项目主页: https://vidpanos.github.io/

#### StereoCrafter：单目视频生成长时高保真立体 3D（StereoCrafter） — Sijie Zhao, 腾讯 ARC 实验室 (2024-09-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 360° / 立体视频
- 核心想法: 任何现有或生成的片段都能转成立体视频，是从平面刺激走向头显刺激成本最低的路径。
- 内容: StereoCrafter（腾讯 ARC 实验室，2024 年 9 月）可把普通 2D 视频转换为长时、高保真的立体 3D 视频，供 Apple Vision Pro 等头显观看，并用视频扩散模型补全视差暴露出的遮挡区域。
- 实现方式: 先基于深度做前向变换得到第二视角，再用在大规模立体视频上训练的扩散修补模型填补空洞。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2409.07447 (arXiv 2024)
- 视频: https://github.com/stereocrafter/stereocrafter.github.io/releases/download/V0.0.1/camel_sbs.mp4
- 项目主页: https://stereocrafter.github.io/
- 代码: https://github.com/TencentARC/StereoCrafter

#### 360DVD：可控全景视频生成（360DVD） — Qian Wang (2024-01-12)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 360° / 立体视频
- 核心想法: 最早能生成可环顾四周的环绕视频（而不是一个画框）的方法之一。
- 内容: 360DVD（北京大学，CVPR 2024）可从文字生成 360° 等距柱状全景视频，并可加入运动条件，供 VR 头显观看。
- 实现方式: 在预训练文生视频模型上加入轻量的 360-Adapter 及针对 360° 的增强技术，使用 WEB360 全景视频数据集训练。
- 参数: equirectangular · 512×1024
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2401.06578 (CVPR 2024)
- 视频: https://akaneqwq.github.io/360DVD/static/videos/01-vr.mp4
- 图片: https://akaneqwq.github.io/360DVD/static/images/framework.webp
- 项目主页: https://akaneqwq.github.io/360DVD/
- 代码: https://github.com/akaneqwq/360DVD

## 交互式虚拟人

为对话实时生成的脸和身体：边听边说的视频虚拟人、音频驱动的人像、照片级三维化身，以及非语言行为模型。

### 实时对话视频

以视频形式呈现的全双工视听智能体：Tavus、HeyGen、D-ID、Character.AI、Anam、Hedra 等。

#### Express-Live — Synthesia (2026-12-11)
- 类型: 模型 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 把实时数字人拆成“决策、说话、呈现”三部分，各自按自己的节奏流式运行，面部和声音因此能在三分之一秒内作出反应，不必等整段回答生成完。
- 内容: Synthesia 于 2026 年 12 月 11 日发布的研究预览：一个能进行全双工对话的视频数字人，说话的同时听着也看着用户，被打断时会停下。系统由三个模型组成：Live-Duplex 每 160 毫秒根据原始音频和抽样视频帧做一次决策，Live-Voice 负责发声，Live-Video 以 832×480、每秒 25 帧渲染面部画面。Synthesia 称，首段音频和首帧画面的延迟中位数约为 300 毫秒，在 Cekura 话轮转换基准上排名第一，在 New Measure 所做的对比中比四款商用实时数字人更受青睐。它尚未进入产品，首个版本计划于 2027 年第一季度发布。
- 实现方式: Live-Duplex 读取原始音频和抽样视频帧，每 160 毫秒做一次决策。Live-Voice 是流式语音合成模型，拿到完整文本时延迟中位数为 17 毫秒，文本逐词到达时为 121 毫秒。Live-Video 是自回归视频扩散模型，每个片段只做两步去噪，训练时采用类似 Self-Forcing 的自回归展开。Synthesia 说明，目前系统“看”的细致程度不如“听”。
- 参数: 832×480 at 25 fps · decision every 160 ms · about 300 ms median to first audio and frame · stops for 94% of cut-ins in a quiet room (Cekura benchmark, developer-reported) · preferred across 303 comparisons against Anam, HeyGen LiveAvatar, LemonSlice and Tavus (New Measure)
- 能力维度: 时间响应性, 反应性, 行为似真性
- 视频: https://synthesiaresearch.github.io/express-live/static/videos/intro.mp4
- 图片: https://synthesiaresearch.github.io/express-live/static/posters/intro.jpg
- 项目主页: https://synthesiaresearch.github.io/express-live/

#### Duo v1：面向全双工交互的互惠世界模型（Duo v1） — 蚂蚁集团 (2026-11-11)
- 类型: 研究演示 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 语音与音频, 视频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 平面视频
- 核心想法: 把“对方这个人”视为世界模型的一部分：同一个系统决定何时参与，并渲染出音视频一体的回应，构成的是一个共享情境，而不只是一个说话的头像。
- 内容: Duo v1 是蚂蚁研究院（inclusionAI）提出的“互惠世界模型”：屏幕上生成的人物通过摄像头和麦克风持续看着、听着用户，同时实时回应，可以被打断，能“接过”用户举起的物品、改变身边的场景，或者在不用鼠标键盘的情况下一起玩视听游戏。技术报告于 2026-11-11 发布并附演示视频；截至 2026-11-13，页面列出的代码和权重尚未公开。
- 实现方式: 一个由 Qwen 多模态大模型改造的自回归“意图”模块逐块决定是否以及如何参与，一个以 MiniMax 权重初始化的因果音视频扩散 Transformer 在共享时间轴上以约 0.7 秒的块（24 fps 下 17 帧）渲染同步的语音与半身或全身视频，并用双重 rollout 蒸馏缓解训练与推理的分布偏移。
- 参数: 24 fps · 17-frame chunks (~0.71 s) · 1536×576 or 1152×768
- 能力维度: 时间响应性, 反应性, 共创与能动性
- 论文: https://arxiv.org/abs/2611.15131 (arXiv technical report 2026)
- 视频: https://duo-v1.github.io/media/demo-final-03.mp4
- 图片: https://jianchengpan.space/duov1-homepage/assets/hero-conversation.jpg
- 项目主页: https://duo-v1.github.io/

#### Nuplex 1.0 与 Emma（Nuplex 1.0 and Emma） — Nuance Labs (2026-11-09)
- 类型: 模型 · 时序: 全双工 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 对话伙伴的脸和声音来自同一个始终在听的模型，于是回应时机、打断和表情可以作为一个整体行为来研究，而不是拼接起来的几个部件。
- 内容: Emma 是一个视频聊天角色，任何人只需浏览器和麦克风（摄像头可选）即可与她交谈；她于 2026-11-09 作为 Nuance Labs 的 Nuplex 1.0 模型的第一个角色发布，倾听、观看、说话和表情变化同时进行；开发者也可以通过 Nuplex 测试版 API 搭建自己的角色。Emma 仅支持英语、限 18 岁以上并带有可见水印，测试版禁止克隆真实人物。
- 实现方式: 据 Nuance Labs 介绍，Nuplex 是一个自回归模型，预测下一个音频和视觉 token 而不是下一个词，并位于语言模型之前，可以把较长的任务交给后者；Emma 的脸、声音和举止经授权取自一位女演员，并以她的表演为模型。
- 参数: 500 ms latency target · reply timing matched the original speaker in 89% of 1,785 test turns vs 35% for the next system (developer-reported)
- 能力维度: 时间响应性, 行为似真性, 感知真实感
- 视频: https://www.youtube.com/watch?v=XYa4RH1BwuY
- 图片: https://app.nuancelabs.ai/opengraph-image.png
- 项目主页: https://app.nuancelabs.ai/try

#### Griffin 人类交互模型（Griffin） — Tavus (2026-10-01)
- 类型: 模型 · 时序: 全双工 · 获取方式: 候补 / 抢先体验
- 输入: 视频, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 第一个边说边听、可被打断、会在对方说话时点头的商用虚拟人，让面对面的时机本身成为可生成、可研究的变量。
- 内容: Griffin 是一个面向视频通话的全双工视频到视频模型：它同时看和听对方，每隔不到一秒判断该说话、停顿、附和还是让出话轮，并从一张参考图像实时生成语音和 720p 画面中人物的每一个像素。Tavus 报告称，在一分钟的通话中有 48% 的参与者认为对方是真人；截至 2026 年 10 月，Griffin-Lite 仅以研究预览形式向部分测试者开放。
- 实现方式: 一个连续对话模型以亚秒间隔读取输入的音视频并输出文本和控制信号；随后由流式自回归扩散语音生成器（基于 48 kHz 连续编解码器）和经 DMD2、teacher forcing 与 Self-Forcing 蒸馏的少步因果视频 DiT 渲染回应。
- 参数: 720p · real time · 0.43 s avg audio-to-video latency (H100) · 48% judged human in 1-min calls · VideoFDB generation 3.83 (human 3.92)
- 能力维度: 时间响应性, 行为似真性, 感知真实感
- 视频: https://www.youtube.com/watch?v=lHw6yoyPkpo
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db146f/6abe6c84125e80a50a54a217_Griffin%20OG%20v3%20%E2%80%94%2003%20Split%20%C2%B7%20Type%20Left.jpg
- 项目主页: https://www.tavus.io/griffin
- API 文档: https://docs.tavus.io

#### Sessions 交互虚拟人会话（Sessions (Interactive Avatars)） — Synthesia (2026-10-01)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 主流培训厂商开始销售与会回应的虚拟人进行可打分的角色扮演，这正是模拟训练中“刻意练习”循环的企业级版本。
- 内容: Sessions 是 Synthesia 用于与实时虚拟人双向对话的平台：Roleplay Sessions（2026 年 7 月首发）让员工与会“反驳”的虚拟人演练销售、辅导或客服对话，结束后由 AI 打分并反馈；Survey Sessions 把问卷变成口头访谈。Interactive Avatars API 向开发者开放同一套虚拟人。
- 实现方式: 很可能是级联方案（语音识别、大模型情境提示、语音合成和 Synthesia 的实时虚拟人渲染器），另有一个大模型教练对对话记录评分。
- 能力维度: 情境可达性, 创作可及性, 适应性
- 视频: https://www.youtube.com/watch?v=vcYBbtFejmg
- 图片: https://cdn.prod.website-files.com/65e89895c5a4b8d764c0d70e/6abd354ed0f78074501e8826_GTM_Sessions_Blog-Header_V1.png
- 项目主页: https://www.synthesia.io/post/sessions-interactive-avatar-platform
- API 文档: https://www.synthesia.io/features/avatars/interactive-avatars

#### FlowAct-R2：基于流式多模态参考与主动式智能体规划的交互数字人（FlowAct-R2） — 字节跳动 Seed (2026-09-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 智能体行为与动作
- 核心想法: 让虚拟人从“回答问题”走向“主持一场互动”：人设、议程和可复用技能让生成的人在参与者两次行动之间也能把情境维持下去。
- 内容: FlowAct-R2 可连续数小时流式生成 720p 数字人：无人互动时它按自己的安排行动，观众发言时立即回应；它能在视频通话中聊天、手持并试穿商品进行直播带货、根据弹幕唱歌跳舞，也能处理打断。字节跳动报告称，在视频质量和实时互动的人类偏好评测中明显优于生数科技的 Vidu-S1。
- 实现方式: 一个流式多模态参考扩散 Transformer，由 Seedance 2.0 Mini 参考生视频模型改造而来，采用 diffusion forcing、与视频对齐的 RoPE 和部分加噪的历史帧；再由一个主动式智能体在离线阶段规划人设、议程与技能，在线时调度、打断和恢复各种行为。
- 参数: 720p · hour-level streams · GSB +54.76% video quality / +40.48% real-time interaction vs Vidu-S1 (developer-reported)
- 能力维度: 反应性, 行为似真性, 持久性
- 论文: https://arxiv.org/abs/2609.35728 (arXiv 2026)
- 视频: https://avatar-agent.tos-cn-beijing.volces.com/flowact-r2-project-clean-20260920/static/videos/entertainment_final_danmaku_only/chat4_faststart.mp4
- 项目主页: https://bone-11.github.io/Flowact-R2/

#### Gemini 3.8 Live 实时虚拟人（Live Avatar）（Gemini 3.8 Live with Live Avatar） — 谷歌 DeepMind (2026-09-24)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频, 视频, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 前沿实验室的虚拟人在发布时就内置了溯源标识：生成的每一帧画面和每一句话都带水印，这对需要披露“对话者是合成的”研究很重要。
- 内容: Live Avatar 把 Google 的 Gemini 3.8 Live 对话模型与近实时视频生成结合起来，让企业智能体以一个会说话的角色出现：它能看到和听到用户，在 97 种语言间（可在对话中途切换）保持口型同步，并在后台调用工具时继续对话。它已在 Gemini Enterprise 中提供预设虚拟人；用参考图像定制虚拟人仅向白名单企业开放，所有音频和视频都带有 SynthID 水印。
- 实现方式: Gemini 3.8 Live 原生音频对话（音视频输入、语音输出）与低延迟流式视频生成器原生耦合；轮流发言由 Live 模型处理，像 Live API 一样支持打断（Google 的描述是“流畅的轮流发言”，而非重叠说话）。
- 参数: 97 languages · near-real-time streaming video · SynthID in audio and video
- 能力维度: 时间响应性, 感知真实感, 实验控制
- 视频: https://storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/GLA-Video_3_compression.mp4
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Slide_16_9_-_37.width-1300.png
- 项目主页: https://deepmind.google/blog/introducing-gemini-38-live-with-live-avatar/
- API 文档: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api

#### 角色世界模型 CWM-1（Character World Model-1 (CWM-1)） — LemonSlice (2026-09-23)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频, 图像, 文字提示 → 输出: 虚拟人（脸 / 身体）, 交互式帧流
- 核心想法: 把虚拟人看作以角色为中心的小型世界模型，肢体语言和与物体的互动都是生成出来的，而不是靠绑定动画。
- 内容: CWM-1 只需任意角色（真人、动漫、动物）的一张图像，就能生成整个实时视频通话画面：脸、身体、手、头发和周围环境；其情绪引擎会触发耸肩、前倾、拿起手机等动作。它接替了 2025 年 12 月发布的 LemonSlice-2（一个在单 GPU 上以 20 fps 运行的 20B 因果模型）。
- 实现方式: 一个因果、少步的视频扩散 Transformer，以音频、提示词以及独立情绪引擎（读取对话内容）预测的动作/情绪状态为条件。
- 参数: LemonSlice-2: 20B params · 20 fps on 1 GPU · 471 ms p99 latency (platform)
- 能力维度: 行为似真性, 实验控制, 情境多样性
- 视频: https://lemonslice.com/cwm-1/header/header-1.webm
- 图片: https://lemonslice.com/cwm-1/launch.webp
- 项目主页: https://lemonslice.com/cwm-1
- API 文档: https://lemonslice.com/docs

#### Muse Realtime Avatar — Meta (2026-09-23)
- 类型: 模型 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 语音和面孔由同一条语音 token 流生成，语气、口型和表情因此同步；任何一张图都能以消费级规模获得一个实时的身体。
- 内容: Muse Realtime Avatar 让 Meta 的 Muse 智能体在视频聊天中有了一张脸：只需一张参考图（照片、插画、动物甚至物件），它就能在 Muse Realtime Voice 说话时实时驱动角色的面部、双手和身体，对话持续多久就生成多久。Meta 称在两到三分钟的实时通话中，评测者更偏好它而不是 Runway Characters 和 HeyGen LiveAvatar；2026 年 11 月 5 日起，视频与语音聊天已向美国所有用户开放（手机、网页和 Mac）。
- 实现方式: 一个音频驱动的扩散 Transformer 读取 Muse Realtime Voice 的语音 token 流、参考素材和最近视频潜变量的滚动窗口，逐段生成短的因果视频块；40 步、三路 CFG 的教师模型通过 self-forcing 与分布匹配蒸馏成无引导的两步学生模型，以 4 比特量化和持久 KV 缓存部署，每一帧都嵌入 Video Seal 水印。
- 参数: 448×768 · 25 fps · ~870 ms from end of user turn to first byte · 2 NFE per chunk (from 120) · 12 sessions per GB200 (developer-reported)
- 能力维度: 时间响应性, 感知真实感, 持久性
- 视频: https://x.com/alexandr_wang/status/2102919552254484765
- 图片: https://research.meta.ai/articles/bringing-your-muse-to-life/images/muse-realtime-avatar-character-introduction-first-frame-v3.webp https://research.meta.ai/articles/bringing-your-muse-to-life/images/muse-realtime-avatar-streaming-architecture-v3.webp
- 项目主页: https://research.meta.ai/blog/bringing-your-muse-to-life

#### AVTR-1：实时交互虚拟人开源方案（AVTR-1） — Avaturn Live (2026-09-19)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 为实时虚拟人的底层管线提供开放、可测量的参照，还给出一个检验倾听者动作是否真的依赖对方说话的指标（R-DGG）。
- 内容: AVTR-1 是一个开源的实时虚拟人对话方案：一个小型动作生成器同时听用户和语音智能体的声音，再由渲染器和服务后端把结果变成同步的音视频流，并能处理打断。模型权重、渲染器和后端均按各组件的许可证发布。
- 实现方式: 一个 1.53 亿参数的自回归流匹配动作生成器，以双方音频为条件，配合自蒸馏的流式音频编码器，并对用户可感知的延迟给出解析上界。
- 参数: 153M-param motion model · real time on data-center and consumer GPUs
- 能力维度: 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2609.22913 (arXiv 2026)
- 视频: https://avaturn-live.github.io/avtr-1-projectpage/media/pair_V00_S2019_I00001095.mp4
- 图片: https://avtr-1.avaturn.live/media/og-preview.png
- 项目主页: https://avaturn-live.github.io/avtr-1-projectpage/
- 代码: https://github.com/avaturn-live/avtr-1

#### TaoMate 实时音视频数字人（TaoMate） — 阿里巴巴淘天集团（淘宝直播 AIGC） (2026-07-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 生成的主播能在一小时内保持同一张脸和同一副嗓音，并能在说话中途接受新指令，这正是长时间训练或角色扮演所需要的稳定性。
- 内容: TaoMate 是阿里巴巴淘宝直播团队开源的实时数字人模型，逐块同时生成主播的声音和画面，可支撑长达一小时的直播，并附带交互式浏览器演示，新输入的文字可以随时改变主播接下来说的内容。后续版本有基于 MiniMax H3 的 TaoMate-H3（2026-09-08）和 TaoMate-HD（2026-11-02），后者先在 480p 生成粗略画面块，再细化到 768p。
- 实现方式: 自回归的音视频联合扩散模型，用锚点引导的记忆把不断演进的流状态与参考身份连接起来；TaoMate-HD 增加了三步渐进分辨率调度（两步 480p、一步 768p），每个阶段保留自己的历史，并用模型自身的生成结果做续写训练。
- 参数: 512×768 · 11.1 fps on one GPU (TaoMate) · TaoMate-HD 768p, 8.99 fps on 8×H20 · hour-long streams (developer-reported)
- 能力维度: 持久性, 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2607.24359 (arXiv 2026)
- 视频: https://github.com/user-attachments/assets/4d2027de-49f2-433f-8c01-9345581640d5
- 图片: https://raw.githubusercontent.com/TaoLiveAIGC/TaoMate/main/assets/TaoMate_teaser.png
- 项目主页: https://github.com/TaoLiveAIGC/TaoMate
- 代码: https://huggingface.co/TaoLiveAIGC/TaoMate

#### 开放虚拟人工具包（Virtual Human Toolkit，2026）（Open Virtual Human Toolkit (2026)） — 南加州大学创意技术研究所 (2026-07-23)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: SimSensei 式虚拟人背后的研究传统被重新打造：实验室可通过一个下拉菜单更换大模型或声音，为敏感研究完全在本地运行，同时保持角色其余部分不变。
- 内容: USC ICT 的 Virtual Human Toolkit 于 2026 年开放发布：这是一个 Unity 项目，用于构建能看见、听见用户并以语音和非语言行为回应的对话式三维角色，可部署到网页、手机、桌面和 Quest。语音识别、大模型、语音合成、感知和非语言行为等每项能力都通过同一个 API 接入，可在 20 多家云端服务或完全本地的方案间切换；它获得 IVA 2026 最佳技术演示奖，可免费用于非商业用途。
- 实现方式: 模块化的 Unity 架构，为音视频感知（如 OpenFace、DeepFace）、语音识别（Whisper、Azure、OpenAI Realtime）、大模型（Claude、GPT、Gemini、Ollama、vLLM）、语音合成（ElevenLabs、Piper、Kokoro）、基于关键词或向量的知识检索，以及 Reallusion 角色上基于规则或模型的非语言行为提供统一的接入 API。
- 参数: 20+ providers · cloud or fully local · Web, iOS, Android, Windows, macOS, Linux, Quest
- 能力维度: 实验控制, 创作可及性, 情境可达性
- 获奖与认可: IVA 2026 Best Technical Demonstration
- 论文: https://doi.org/10.1145/3806774.3832327 (IVA 2026)
- 视频: https://www.youtube.com/watch?v=QU_ItB4p_zc
- 图片: https://vhtoolkitwww.ict.usc.edu/demo/VHToolkit_July2026.png
- 项目主页: https://vhtoolkit.ict.usc.edu
- 代码: https://github.com/USC-ICT/vhtoolkit

#### Essence 2 与 Expression 2（端侧实时虚拟人）（Essence 2 and Expression 2） — bitHuman (2026-07-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 能在手机或离线终端上运行的照片级说话人脸，摆脱了按分钟计费的云端依赖，也让研究可以冻结模型版本。
- 内容: Essence 2（照片级真人）和 Expression 2（任何角色：卡通、动物、机器人或人）是 bitHuman 的第二代实时虚拟人模型，于 2026-07-10 开始推出：只需一张肖像，它们就能让脸随语音智能体的语音对口型并做出动作，可以在设备本身（iPhone、Android、Mac、没有 GPU 的 Linux 电脑或支持 WebGPU 的浏览器）上渲染，也可以在 bitHuman 云端运行。bitHuman 称实时播放为 25 fps（Essence 2）和 20 fps（Expression 2），在 iPhone 18 Pro 上 0.38 秒即可开口，设备端每分钟 0.02 美元。
- 实现方式: 音频驱动的肖像动画，以 ONNX 引擎加每个形象的虚拟人文件（.imx）的形式提供给 Swift、Android、Python 和 WebGPU SDK；第一代 Essence 1 则是在 CPU 上把实时口型补丁叠加到预先渲染的动作上。
- 参数: live 25 fps (Essence 2) / 20 fps (Expression 2) · 4.9×–11.9× real time on iPhone 18 Pro · 0.38 s to first speech · $0.02/min on device, $0.04/min in cloud (developer-reported)
- 能力维度: 实验控制, 时间响应性, 情境可达性
- 视频: https://assets.bithuman.ai/bithuman/A23KSG5258/video_20260713_013322_399771.mp4
- 图片: https://www.bithuman.ai/bithuman_heroshot_image.jpg
- 项目主页: https://docs.bithuman.ai/models
- API 文档: https://docs.bithuman.ai

#### FacePlex：全双工对话虚拟人（FacePlex） — Habin Lim (2026-06-29)
- 类型: 研究演示 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 说明全双工的脸需要预判自己将要说的话，而不只是跟着语音动。
- 内容: FacePlex 在用户说话的同时逐 token 地联合生成对话虚拟人的语音和面部动作，在对应音频发出之前就准备好口型，并加入与对话内容相关的非语言反应，最后用高斯泼溅渲染。
- 实现方式: 一个统一的流式框架，把语音 token、面部动作 token 和高斯泼溅渲染放在同一条时间线上，基于全双工语音对话模型构建。
- 参数: 122 ms end-to-end avatar interaction latency
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2606.30145 (arXiv 2026)
- 视频: https://hahminlew.github.io/faceplex/static/videos/compare_offline/session_1.mp4
- 图片: https://hahminlew.github.io/faceplex/static/images/main_figure.png
- 项目主页: https://hahminlew.github.io/faceplex

#### Wan-Streamer：面向实时交互的端到端基础模型（Wan-Streamer） — 阿里通义 (2026-06-24)
- 类型: 模型 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 视频, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 把整条级联压缩进一个流式模型，时机、轮流发言和表情都在一起学习，而不是拼接起来。
- 内容: Wan-Streamer 是一个端到端模型，在同一个 Transformer 中同时完成听、看、思考、说话和视频回应，不依赖单独的语音识别、大模型、语音合成或虚拟人模块。0.3 版（2026 年 7 月）加入“世界设定 + 事件流”的视频预训练以支持自由行为；演示展示了实时的全双工视频对话。
- 实现方式: 在单个 Transformer 中交错排列视觉、音频与文本的输入和输出 token，配合块因果注意力以及因果编码器与解码器，实现增量式流式生成。
- 参数: 640×368 · 25 fps · ~200 ms model-side latency
- 能力维度: 时间响应性, 反应性, 行为似真性
- 论文: https://arxiv.org/abs/2606.25041 (arXiv 2026)
- 视频: https://wan-streamer.com/v0.1/assets/video/realtime.mp4
- 图片: https://wan-streamer.com/v0.1/assets/img/agent-chat-poster.jpg https://wan-streamer.com/v0.1/assets/img/framework.png
- 项目主页: https://wan-streamer.com

#### Moshi-Face：把面部生成接入全双工语音对话系统（Moshi-Face） — Jingjing Jiang (2026-06-20)
- 类型: 研究演示 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 首个公开发表、在全双工对话中既看用户的脸又展示自己面部的模型：可视为 Tavus Griffin 的可检视学术对照。
- 内容: Moshi-Face 为全双工语音模型 Moshi 加上了一张脸：它在说话的同时接收用户的声音和面部动作，并同步生成自己的语音和三维面部动作，从而继承了 Moshi 话语重叠、附和与可被打断的能力，并配上了会动的脸。作者报告其在低延迟下实现了视听对齐，并保持了 Moshi 原有的对话质量。
- 实现方式: 先用 VQ-VAE 面部编解码器把视频中提取的三维头部网格编码成离散的面部 token，再在 Moshi 中加入一个 Face Transformer，与 Moshi 的音频 token 同步、非自回归地预测这些面部 token，并与用户的音频和面部输入流对齐。
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2606.21970 (Interspeech 2026)
- 图片: https://arxiv.org/html/2606.21970v1/overall.png https://arxiv.org/html/2606.21970v1/sample.png
- 项目主页: https://arxiv.org/abs/2606.21970

#### CARA-4 — Anam (2026-05-12)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 图像, 文字提示 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 可导演的表演（痛苦的病人与沉着的教练）让虚拟人的情绪成为可以写下来的实验条件。
- 内容: CARA-4 是 Anam 的实时虚拟人扩散模型：只需一张照片即可以 25 fps 渲染横屏（1152×768）或竖屏（768×1152）的对话人脸；Director Notes 让开发者设定虚拟人的表演方式（温和、痛苦、愤怒等），并允许大模型在一次回复中途改变表演方向。其小版本 Cara-4.1 Express 于 2026-10-20 发布；在 Anam 自己于 2026 年 10 月进行的基准测试中（60 名评分者、960 次对话、各厂商完整流程），Anam 的回复延迟中位数为 1.24 秒，HeyGen 为 1.82 秒，Tavus Phoenix-4.5 为 1.86 秒，LemonSlice 为 2.10 秒。
- 实现方式: 一个实时生成每个像素的扩散模型，以语音和文本表演提示为条件，运行在对话引擎中；从用户说完到虚拟人回应的中位延迟低于 1 秒。
- 参数: 1152×768 / 768×1152 · 25 fps · 1.24 s median reply latency, 1.42 s median connection time (Cara-4.1 Express, Anam's own benchmark, 2026-10-16)
- 能力维度: 感知真实感, 实验控制, 行为似真性
- 视频: https://framerusercontent.com/assets/89hAkOrdOYdbEcy5VV2WX2NS6uk.mp4
- 图片: https://framerusercontent.com/assets/cyASyHEg6g3WK5dCwQoOyyVbFZU.png
- 项目主页: https://anam.ai/research
- API 文档: https://anam.ai/docs/introduction/models

#### LPM 1.0 大型表演模型（LPM 1.0 (Large Performance Model)） — Ailing Zeng (2026-04-09)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 图像, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 把表现力、实时速度和长时身份一致性视为同一个“表演三难”，游戏 NPC 和直播角色必须同时解决。
- 内容: LPM 1.0 是一个用于对话角色表演的视频模型：给定一张角色图像，它会根据用户的音频生成倾听画面，根据合成语音生成说话画面，并可用文本提示控制动作；它实时运行、时长不受限，同时保持身份稳定。作者还提出了交互式角色表演基准 LPM-Bench。
- 实现方式: 在说话-倾听配对的人物视频和身份参考上训练 17B 扩散 Transformer，再蒸馏为因果流式生成器（Online LPM）。
- 参数: 17B base · real-time streaming · infinite length
- 能力维度: 行为似真性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2604.07823 (arXiv 2026)
- 视频: https://pub-4e149c2dec59455a88c79783cc4985c8.r2.dev/videos/hero-demo.mp4
- 项目主页: https://large-performance-model.github.io

#### PikaStream 1.0 — Pika (2026-04-02)
- 类型: 模型 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 图像, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 一家视频生成公司把模型变成智能体的实时面孔，并用逐块替换的文本提示在对话中途操控动作和情绪。
- 内容: PikaStream 1.0 是 Pika 用于与 AI 智能体面对面通话的实时视频引擎：用户的 Pika AI Self（一个带有用户个性与记忆的持久智能体）能以会说话、会做手势的人物形象加入 Google Meet 通话，其他智能体也可通过 GitHub 上发布的 Skill 使用它。Pika 称在单块 H100 上以 480p、24 fps 运行，从语音到视频约 1.5 秒，并可在通话中逐块替换文本提示来调整动作和表情。
- 实现方式: 一个以音频和文本为条件的 90 亿参数 DiT，采用逐帧音频交叉注意力和参考图像注入，先训练双向教师模型，再用 self-forcing 和多奖励 RLHF（身份、口型、动作）蒸馏成因果自回归学生模型，最后由流式 Transformer VAE “FlashVAE”解码（480p 下解码 441 fps，单块 H100 占用 1.1 GB）。
- 参数: 480p · 24 fps on 1× H100 · ~1.5 s speech-to-video latency · 9B DiT (developer-reported)
- 能力维度: 持久性, 时间响应性, 实验控制
- 视频: https://cdn.pika.art/v2/files/agent/a1f8826f-7b74-421e-8094-97703c0640de/Pika-RealTimeVideoCall-007.mp4
- 图片: https://pika.art/blog/video-chat-og2.png
- 项目主页: https://pika.art/blog/introducing-real-time-video-chat

#### Persona-1.5-Live — Keyframe Labs (2026-03-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 把行为与外观分开，就得到一个显式、可记录的“脸在做什么”的信号，介于端到端视频模型与人工绑定的面部骨架之间。
- 内容: Persona-1.5-Live 是 Keyframe Labs 面向视频通话的实时虚拟人模型：一个小型行为模型根据对话音频和目标情绪决定脸部要做什么，再由扩散渲染器每 40 ms 生成一帧照片级画面。Keyframe 称这种拆分让一块 GPU 能同时服务多路通话，价格为每分钟 0.06 美元。
- 实现方式: 从对话视频中学习的语义编码（不使用关键点、blendshape 或三维先验）把姿态、视线和表情与身份、光照分开；一个分块自回归的扩散 Transformer 根据音频和情绪生成编码，扩散渲染器再根据编码和外观逐帧重新解码，因此身份不会漂移。前代 Persona-1（2025-11-05）是基于 flow 的图像 Transformer，在 RTX 4090 上约为实时速度的 2 倍。
- 参数: 25 fps · $0.06/min · Persona-1: ~2× real time on RTX 4090, ~4× on L40S (developer-reported)
- 能力维度: 实验控制, 感知真实感, 时间响应性
- 视频: https://keyframelabs.com/human-realism.mp4
- 图片: https://keyframelabs.com/blog/persona-1-5-live/opengraph-image?a0c5c72ffca39889
- 项目主页: https://keyframelabs.com/blog/persona-1-5-live
- API 文档: https://docs.keyframelabs.com

#### V4 Expressive 可视化智能体（V4 Expressive Visual Agents） — D-ID (2026-03-16)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 与情绪匹配的表情已成为商用智能体的标配，但它跟随的是智能体自己的文本，而不是用户的行为。
- 内容: D-ID 的 V4 Expressive 可视化智能体是实时对话虚拟人，表情会跟随所说内容的情绪基调；只需一段真人短视频即可生成，可部署到网站或通过 API 调用，企业还可自行托管。
- 实现方式: 级联智能体（知识库、大模型、语音合成）驱动 D-ID 的 V4 虚拟人视频模型，该模型以生成语音的情绪为条件控制面部表情。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=-WhLtR1no0M
- 项目主页: https://www.d-id.com/introducing-v4-expressive-avatars/
- API 文档: https://docs.d-id.com

#### Runway Characters — Runway (2026-03-09)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 通用世界模型的虚拟人分支，让吉祥物、历史人物或风格化的对话伙伴都能接通视频通话；Meta 2026 年 9 月的评测认为它的举止与 Muse Realtime Avatar 不相上下。
- 内容: Runway Characters 是一个实时视频智能体 API：只需一张参考图、无需微调，就能创建一个对话角色（写实或风格化、人类或非人类），并可配置声音、性格、知识和工具动作；角色在倾听和说话时都会保持面部表情、视线和手势。2026-03-09 向所有 Runway 开发者客户开放，Runway 网页应用中也提供预设角色。2026 年 11 月，Runway 公开了模型的部署方式：每个实时会话运行一个约 570 亿参数的模型，以 704×1088、24 fps 输出，占用四张 H100，上线时为八张。
- 实现方式: 基于 Runway GWM-1 世界模型的 GWM Avatars 变体（2025 年 12 月），这是一个以参考图像和智能体语音为条件的自回归视频模型，通过实时 API 提供，并可配置大模型、声音和知识库。Runway 的部署论文（2026-11-05）介绍，这是一个约 570 亿参数、60 层的自回归视频扩散 Transformer，每个四帧视频块用四次去噪生成，每个会话独占一组 GPU。
- 参数: ~57B params · 704×1088 · 24 fps · 4× H100 per session (8 at launch) or 3× B200 · median 2.13 s from end of user speech to avatar audio, of which voice agent 1.42 s (developer-reported, 2026-11)
- 能力维度: 创作可及性, 感知真实感, 行为似真性
- 论文: https://arxiv.org/abs/2611.05642 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=kiwPrAjFGWo
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/images/news/characters-hero-og.png
- 项目主页: https://runway.com/news/introducing-runway-characters
- API 文档: https://docs.dev.runwayml.com/

#### Phoenix-4 — Tavus (2026-02-18)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 让“倾听时的脸”而不只是说话的嘴，成为实时渲染器的可控输出。
- 内容: Phoenix-4 能实时渲染真人的全脸视频复刻，可显式控制情绪，并在用户说话时呈现主动倾听的表情；它是 Tavus 对话视频接口的“脸”。Phoenix-4.5（2026-09-09）加入上半身动作和零样本身份，音频到视频延迟约 134 ms。
- 实现方式: 音频特征编码器和行为模型驱动一个在对话视频上训练的实时全脸渲染网络，以情绪和倾听状态作为条件；它与 Sparrow（轮流发言）和 Raven（感知）组成级联系统协同工作。
- 参数: 1080p · 40 fps (Phoenix-4) · ~134 ms audio-to-video (Phoenix-4.5)
- 能力维度: 感知真实感, 行为似真性
- 视频: https://www.youtube.com/watch?v=FDxfK2xisoE
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db147f/6993c0e122a8c8cbd131d6ac_Herop44.avif
- 项目主页: https://www.tavus.io/blog/phoenix-4-real-time-human-rendering-with-emotional-intelligence
- API 文档: https://docs.tavus.io

#### FlowAct-R1：面向交互式人形视频生成（FlowAct-R1） — 字节跳动 Seed (2026-01-15)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 智能体行为与动作
- 核心想法: 生成的人在两次发言之间也不会停住，并有全身的行为状态，这让与虚拟人的视频通话显得“有人在”，而不是画面暂停。
- 内容: FlowAct-R1（字节跳动智能创作团队）可根据一张参考图像流式生成全身数字人，互动持续多久就生成多久，分辨率 480p、帧率 25 fps，首帧延迟约 1.5 秒，并能随对话变化在倾听、说话等行为状态之间自然切换。它是 FlowAct-R2（2026 年 9 月）所延续路线的第一步。
- 实现方式: 基于 MMDiT 的视频模型，采用分块 diffusion forcing 与一种 self-forcing 变体来抑制误差累积，经蒸馏和系统级优化实现实时流式生成，并支持细粒度的全身行为控制。
- 参数: 480p · 25 fps · TTFF ≈1.5 s · arbitrary length
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2601.10103 (arXiv 2026)
- 视频: https://grisoon.github.io/FlowAct-R1/static/videos/teaser1.mp4
- 项目主页: https://grisoon.github.io/FlowAct-R1/

#### RealVideo：实时流式对话视频（RealVideo） — 智谱 (2025-12-11)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 一家中国前沿大模型公司把从聊天到人脸的完整链路作为开源代码发布，虚拟人不再必须来自另一家供应商。
- 内容: RealVideo 是智谱 AI 开源的视频通话系统，用任意参考图像的连续说话视频回答用户输入的文字：GLM-4.5-AirX 生成回复，GLM-TTS 朗读，再由自回归扩散模型通过 WebSocket 流式生成口型同步的人脸。代码和权重于 2025-12-11 以 Apache 2.0 许可发布。
- 实现方式: 级联的 GLM-4.5-AirX 对话与 GLM-TTS 语音，输入一个随音频到来逐块生成视频的自回归扩散说话人头模型，由模块化的 WebSocket 后端提供服务。
- 能力维度: 创作可及性, 时间响应性
- 视频: https://github.com/user-attachments/assets/4353a47f-32db-4f07-af68-c7cf4eb9b7ec
- 图片: https://cdn-thumbnails.huggingface.co/social-thumbnails/models/zai-org/RealVideo.png
- 项目主页: https://github.com/zai-org/RealVideo
- 代码: https://huggingface.co/zai-org/RealVideo

#### LiveAvatar 实时虚拟人（LiveAvatar (Interactive Avatar)） — HeyGen (2025-11)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 实时虚拟人便宜到可以给每个语音智能体配一张脸，问题从“能不能渲染”转向“行为像不像”。
- 内容: LiveAvatar 是 HeyGen 的实时虚拟人流式 API，接替了此前的 Interactive Avatar：一个由图像或两分钟视频克隆而来的半身或全身 1080p 虚拟人，通过 WebRTC 说出语音智能体的回复。HeyGen 称首帧中位时间低于 300 ms，大批量时约每分钟 0.01 美元。2026 年 6 月，HeyGen 推出用于全天候直播虚拟人的 Avatar Realtime API；2026-09-10，又以 MIT 协议开源了一套参考实现，由 OpenAI 的全双工语音模型 GPT-Live-1 驱动 LiveAvatar。
- 实现方式: 仅负责虚拟人渲染，通过 LiveKit/WebRTC 推流；驱动它的可以是 HeyGen 托管的语音识别-大模型-语音合成流程，也可以是开发者自己的语音智能体。
- 参数: 1080p · <300 ms median time to first frame · unlimited concurrency
- 能力维度: 创作可及性, 时间响应性
- 视频: https://www.youtube.com/watch?v=4hVvW4tHFJY
- 图片: https://www.liveavatar.com/og-image-fb.jpg
- 项目主页: https://www.liveavatar.com/
- API 文档: https://docs.liveavatar.com
- 代码: https://github.com/heygen-com/liveavatar-web-sdk

#### PALs（Tavus 个人 AI 伙伴）（PALs） — Tavus (2025-11-12)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 一个跨会话记得你的面对面伙伴，把单次视频通话变成一段关系，而这正是纵向研究需要控制的变量。
- 内容: PALs 是 Tavus 面向个人用户的 AI 人物，于 2025-11-12 推出：你可以和它发消息、打电话或进行实时视频通话，它能看见、听见你，记得之前的对话，并会随时间改变。截至 2026 年 10 月，PALs 运行在 Phoenix-4.5、Raven-1 和 Sparrow-2 上，可以加入 Google Meet 会议（2026 年 7 月），任何人都能用无代码的 PAL Maker（2026-07-29）创建 PAL 并发布到网站或链接；价格从免费（每月 15 分钟通话）到每月 50 美元（500 分钟）。视频展示的是 Tavus 在 2026 年 6 月演示的 PAL “Dom”，它能看到用户的屏幕并操作电脑。
- 实现方式: Tavus 的级联技术栈（Raven 感知、Sparrow 轮流发言、带记忆的大模型和让人设逐渐适应用户的“进化”系统、Phoenix 渲染）支撑文字、语音和 WebRTC 视频客户端；Dom 另外加入了通过操作系统无障碍树操作界面的“电脑使用”框架。
- 参数: Free 15 min · Plus $20/mo 150 min · Max $50/mo 500 min of voice and video calls · 30+ languages
- 能力维度: 持久性, 适应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=YwfLwraMQxs
- 图片: https://cdn.prod.website-files.com/68a3622d17312a5dc16e5cc6/68c726371c9da69ce10a4895_Frame%202147228889.png
- 项目主页: https://www.tavus.io/blog/meet-pals-ai-humans-that-finally-feel-human
- API 文档: https://www.tavus.io/pricing

#### Genesis 2.0 — Beyond Presence (2025-10-22)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 把“脸”作为独立的一层出售，实验室可以保留自己的语音识别、语言模型和声音，只替换虚拟人。
- 内容: Genesis 2.0 是 Beyond Presence 的实时虚拟人模型，于 2025-10-22 发布：它把 AI 智能体的语音实时变成口型同步、带表情和头部动作的说话人脸，既可作为“语音转视频”层接在开发者自己的语音智能体（LiveKit、Pipecat）之下，也可作为嵌入网站的托管智能体使用。Beyond Presence 称推理延迟低于 100 ms，并称在截至 2026 年 9 月的 12 个月里，通过 32.2 万次通话生成了超过 1 亿秒的虚拟人对话。
- 实现方式: 为每个虚拟人形象使用专有的语音转视频生成器，通过 LiveKit 上的 WebRTC 流式传输；Beyond Presence 未公开其架构。
- 参数: <100 ms streaming inference · ≤250 ms global avatar latency (developer-reported)
- 能力维度: 时间响应性, 感知真实感
- 视频: https://www.youtube.com/watch?v=PIokTQBfZCQ
- 图片: https://cdn.prod.website-files.com/68ca870213ee936f26f8f86d/6a9f103028a024372650cc16_article-image.png
- 项目主页: https://www.beyondpresence.ai/blog/what-is-beyond-presence-real-time-ai-avatars-built-for-enterprise
- API 文档: https://docs.bey.dev/api-introduction

#### X-Streamer：音视频交互的统一人类世界建模（X-Streamer） — 字节跳动 Seed (2025-09-25)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 思考、说话和面部动作来自同一个模型，而不是多个独立服务拼接的流程，省去了让虚拟人回应变慢的交接环节。
- 内容: X-Streamer（字节跳动智能创作团队）只需一张人像即可进行开放式视频通话：同一个模型听取并理解用户的语音和文字，决定说什么，并在两张 A100 上实时同步输出说话的人脸、声音和文字。字节跳动展示了长达数小时的对话，人物形象保持一致，并记得之前的内容。
- 实现方式: Thinker-Actor 双 Transformer 架构：Thinker 是预训练的语言-语音模型，对流式输入进行理解和推理；Actor 是分块自回归扩散模型，交叉注意 Thinker 的隐状态，输出时间对齐的文本与音频 token 以及连续的视频潜变量，并通过分块 diffusion forcing 与全局身份参考保持长时稳定。
- 参数: real time on 2× A100 · hours-long sessions (developer-reported)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2509.21574 (arXiv 2025)
- 视频: https://byteaigc.github.io/X-Streamer/assets/teaser_video.mp4
- 图片: https://byteaigc.github.io/X-Streamer/assets/teaser.png
- 项目主页: https://byteaigc.github.io/X-Streamer/

#### Trinity-1 — Simli (2025-07-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 把会说话的面孔从逐帧视频生成换成可驱动的三维高斯头像，让语音情境的每一轮都配上面孔，每小时成本远低于 1 美元。
- 内容: Trinity-1 是 Simli 的高斯泼溅虚拟人模型，2025-07-10 通过 API 以预览形式发布：由一张人像生成的面孔会跟随语音智能体的音频实时对口型，并以视频流推送到应用中。Simli 称它是首个可交互的高斯虚拟人，价格低于每分钟 1 美分。
- 实现方式: 先通过离线 API 任务（“Generate Trinity Face”）把人像重新构图并转换成高斯泼溅面孔；运行时很可能由一个音频到动作的模型根据流式语音驱动这些高斯点，画面通过 WebRTC 直接送达应用，或经由 LiveKit 与 Pipecat 插件接入。
- 参数: $0.009/min, down to $0.005/min at scale · 50 free min/month (developer-reported, October 2026)
- 能力维度: 时间响应性, 感知真实感
- 视频: https://www.youtube.com/watch?v=OWPkzYE5PiA
- 图片: https://i.ytimg.com/vi/OWPkzYE5PiA/maxresdefault.jpg
- 项目主页: https://www.simli.com/
- API 文档: https://docs.simli.com/api-reference/generate-trinity-face

#### OpenAvatarChat：模块化交互数字人对话（OpenAvatarChat） — 阿里通义 (2025-03-28)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 会说话的数字人的每个环节都变成一项配置，研究可以只替换脸、声音或模型，其余部分保持不变并被记录。
- 内容: OpenAvatarChat 是阿里巴巴 HumanAIGC 团队开源的模块化数字人对话方案：语音活动检测、语音识别、大模型（或端到端的 Qwen-Omni）、语音合成和数字人渲染（LiteAvatar 二维、LAM 三维高斯头像、MuseTalk 或 SoulX-FlashHead）都是可替换的处理模块，通过 WebRTC 网页提供服务。团队称平均响应约 2.2 秒；0.6.0 版（2026 年 4 月）让所有数字人都能在回答中途被打断。
- 实现方式: Python 处理模块流水线（SileroVAD 或 Smart Turn、SenseVoice 语音识别、OpenAI 兼容大模型或 Qwen-Omni、CosyVoice 语音合成、数字人渲染模块），配合 RTC 或 WebSocket 客户端；打断通过插话（barge-in）实现，回答仍在用户说完之后。
- 参数: ~2.2 s average response (developer-reported) · Apache 2.0
- 能力维度: 实验控制, 创作可及性
- 视频: https://github.com/user-attachments/assets/e2861200-84b0-4c7a-93f0-f46268a0878b
- 项目主页: https://github.com/HumanAIGC-Engineering/OpenAvatarChat
- API 文档: https://humanaigc-engineering.github.io/OpenAvatarChat/
- 代码: https://github.com/HumanAIGC-Engineering/OpenAvatarChat

#### Phoenix-3 — Tavus (2025-03-06)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 把视频人物拆成三个可替换的模型（脸、感知、时机），这正是大多数商用虚拟人至今沿用的架构。
- 内容: Phoenix-3 是 Tavus 第二代对话视频接口的全脸渲染模型，于 2025-03-06 与感知模型 Raven-0、轮流发言模型 Sparrow-0 一同发布：它驱动的不只是嘴唇，还有眉毛、脸颊、眼睛和嘴，情绪可以显式设定，也可以随对话变化；Raven-0 观察用户的脸、手势和屏幕，Sparrow-0 决定何时回应（Tavus 称回应时间低于 600 ms）。2026 年初，这三个模型被 Phoenix-4、Raven-1 和 Sparrow-1 取代。Tavus 将于 2026-12-14 彻底停用 Phoenix-3。
- 实现方式: Tavus 称 Phoenix-3 是以语音和情绪状态为条件的“高斯扩散”渲染模型；Raven-0 持续处理视频以识别表情、视线和自定义动作触发，Sparrow-0 是取代静音计时的 Transformer 轮流发言模型，三者都运行在通过 WebRTC 流式传输的“语音转文字—大模型—文字转语音”级联流程中。
- 参数: sub-600 ms response (Sparrow-0, developer-reported)
- 能力维度: 感知真实感, 反应性, 时间响应性
- 视频: https://www.youtube.com/watch?v=GD1IvQfBzpY
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db147f/68c8e57e6e512b9573db20fa_67c9a3e8e9ff2f9771b6abf2_again.avif
- 项目主页: https://www.tavus.io/blog/introducing-the-evolution-of-conversational-video-interface-now-with-emotional-intelligence
- API 文档: https://docs.tavus.io

#### Tavus 对话视频接口（CVI）（Conversational Video Interface (Phoenix-2)） — Tavus (2024-08-15)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 把语音识别、大模型、语音合成和渲染出的人脸打包成一个 API，让“会说话的视频人”变成实验室可以按分钟租用的东西。
- 内容: Tavus 的对话视频接口（CVI）把真人的视频复刻放进实时通话中回答口头提问；它于 2024 年 8 月与 Phoenix-2 渲染模型一同发布，Tavus 称这一步突破了实时门槛。截至 2026 年 10 月，CVI 中的“PAL”可配置人设、面孔、声音、目标、护栏、知识库和记忆，可运行于完整的 Tavus 流程、Echo 模式，或接入 LiveKit、Pipecat、Agora。
- 实现方式: 级联流程：语音转文字、大语言模型、文字转语音，再由 Phoenix-2 音频驱动的人脸渲染器生成画面（很可能是用一段短训练视频为每个复刻拟合、带三维先验的说话头模型），通过 WebRTC 流式传输并支持打断。
- 参数: 1080p · WebRTC · overage $0.37/min (Starter, $59/mo) or $0.32/min (Growth, $397/mo) · 30 s minimum per conversation · 1 / 3 / 10 concurrent streams (Free / Starter / Growth) · replica from a 2-min video
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=OZthIm5W-yQ
- 项目主页: https://www.tavus.io/blog/introducing-the-evolution-of-conversational-video-interface-now-with-emotional-intelligence
- API 文档: https://docs.tavus.io

#### Duix Mobile：端侧实时交互数字人（硅基智能）（Duix Mobile） — 硅基智能 (2024-06)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 能在廉价硬件上本地运行的交互式人脸，让终端机和离线部署无需按分钟付费的云端渲染。
- 内容: Duix Mobile 是硅基智能开源的实时交互数字人 SDK，数字人直接运行在手机或嵌入式屏幕（Android、iOS、平板、终端机、车机）上，开发者可接入自己的语音识别、大模型和语音合成；它边合成边播报，并支持插话打断。硅基智能称在骁龙 8 Gen 2 上数字人响应延迟低于 120 ms。
- 实现方式: 在端侧渲染预先构建的数字人形象（可下载的模型包），由流式语音合成驱动口型；对话“大脑”由外部服务提供。
- 参数: <120 ms avatar response on Snapdragon 8 Gen 2 (developer-reported)
- 能力维度: 情境可达性, 实验控制
- 视频: https://github.com/user-attachments/assets/2d1a885e-57d5-4239-8345-c3b6f6f7064a
- 图片: https://www.duix.com/assets/openGraph/home.webp
- 项目主页: https://github.com/duixcom/Duix-Mobile
- 代码: https://github.com/duixcom/Duix-Mobile

#### Azure AI 语音文本转语音虚拟形象（Azure AI Speech text to speech avatar） — 微软 (2023-11-15)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 一个带“脸”的云端语音 API，与其他 Azure 服务一样计价和管理版本；VASA 一类的研究也正是由此首次变成实验室可以调用的服务。
- 内容: Azure 的文本转语音虚拟形象把文字变成照片级的说话主持人，可渲染成视频，也可通过 WebRTC 实时推流给交互式机器人；它于 2023-11-15 开放公测，提供标准形象和定制形象（用几分钟经授权的视频训练）。截至 2026 年 10 月，它还提供基于微软 VASA 模型的照片虚拟形象（2026 年 6 月正式可用），并可通过 Voice Live API 进行虚拟形象对话。
- 实现方式: 神经网络文本转语音驱动一个用演员录像训练的、针对单一身份的说话形象视频模型；照片虚拟形象使用只需一张图像的 VASA 模型，分辨率 512×512；实时输出通过 WebRTC 以 H.264 编码传输，最高 1920×1080、25 fps。
- 参数: real-time 1920×1080 · 25 fps · photo avatar 512×512 (VASA)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=Dvr9ByPUPgc
- 图片: https://techcommunity.microsoft.com/t5/s/gxcuf89792/images/bS0zOTgxNDQ4LTUyNTQ1OGkwRUU4Mjg0MTk4NEQ5RDk3?revision=7
- 项目主页: https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/azure-ai-speech-announces-public-preview-of-text-to-speech-avatar/3981448
- API 文档: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar

#### Soul Machines 数字人（数字大脑）（Soul Machines Digital People (Digital Brain)） — Soul Machines (2023-10-02)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 这是另一条路线：呼吸、视线和反应性表情不是从视频数据中生成，而是来自一个原则上可以检查的模拟神经系统；2026 年的收购也说明，基于单一虚拟人供应商的研究在多大程度上依赖这家供应商。
- 内容: Soul Machines 的 Digital People 是经过渲染的三维数字人，用于客服、辅导和陪伴。公司称其面部由一个“数字大脑”驱动，这个大脑由相互作用的感觉、运动、注意与自主神经系统组成，因此数字人会呼吸、作出反应并形成记忆；对话内容由大语言模型生成。这里展示的官方介绍视频发布于 2023-10-02；公司自 2016 年成立起就在开发 Digital People，并于 2026-09-28 被 AppDirect 收购。
- 实现方式: 一个源自 BabyX 研究的认知模型模拟感觉、运动、注意/知觉与自主神经系统，根据摄像头和麦克风输入驱动渲染出的三维角色的表情与静息行为；对话则来自接入的大语言模型（如 ChatGPT）；角色很可能在云端渲染后以视频流传到浏览器。
- 能力维度: 行为似真性, 反应性
- 视频: https://www.youtube.com/watch?v=qVeGWW93xkw
- 图片: https://i.ytimg.com/vi/qVeGWW93xkw/maxresdefault.jpg
- 项目主页: https://www.soulmachines.com/

### 音频驱动的说话人像与全身

由一张图像加语音生成脸部与全身动画：VASA-1、EMO、OmniHuman、Hallo、LivePortrait……

#### Eleven Lipsync — ElevenLabs (2026-12-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 视频, 语音与音频 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 只重新生成正在说话者的嘴部，所以双人场景配音后，听者的真实反应原样保留：可以让画面里的人改口，而不动镜头的其余部分。
- 内容: ElevenLabs 的第一个口型同步模型，2026 年 12 月 17 日发布。输入一段已录制的视频和一条新的音轨，它会重新生成正在说话的人的嘴部，使口型与新音频一致，而听者和反应镜头保持拍摄时的样子。它与 Eleven Dubbing v2.5 一起构成该公司本地化工具中的视频层；不做翻译时同样可用，比如替换成片里的某一句台词，只要每位说话者的新台词与原来的长度大致相同。目前可在 ElevenAPI、ElevenCreative 和官方托管的 MCP 服务中使用，仅支持已录制的视频：1080p 及以下最长 60 分钟，最高 4K 时最长 15 分钟。
- 实现方式: 一个“视频加音频到视频”的模型：先找出正在说话的人，再按新音频重新合成其嘴部动作；ElevenLabs 没有公开模型架构。
- 参数: Pre-recorded video only · up to 60 min at ≤1080p, or 15 min at up to 4K · API, ElevenCreative and hosted MCP
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=BvrOZOhvGhE
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/ctbj8g7so9u-eleven-lipsync-blog-cover-16x9.webp
- 项目主页: https://elevenlabs.io/blog/eleven-lipsync
- API 文档: https://elevenlabs.io/docs/overview/capabilities/lipsync

#### SenseNova-Realita V1.0 — 商汤科技 (2026-12-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 平面视频
- 核心想法: 一个可以在表演中途改口令、并能连续出镜一整天的角色：导演方式从“每次重新生成一段”变成“一连串简短的动作提示”，不过实时速度仍需要多卡服务器。
- 内容: 商汤科技的流式数字人模型：推理代码于 2026 年 12 月 10 日公开，权重发布在 Hugging Face。只需一张角色图，它就能以 17 帧为一段同时生成画面和语音，由文字或录音驱动；生成过程中每一段（24 帧/秒下约 0.71 秒）都可以更换动作提示。商汤展示了一名舞者在 22.2 秒内依次执行 31 条指令，以及连续 24 小时保持同一角色的生成；在其测试中，达到实时速度需要 4 张 RTX 5090（544p）或 8 张（768p）。
- 实现方式: 在 MiniMax-H3 基础上微调：参考图和全局提示固定角色与场景，每一段音视频都依据此前已生成的内容和当前动作提示生成，四步蒸馏让每段的合成速度足以流式输出；三种模式分别对应生成语音、音频驱动和参考音色。
- 参数: 24 fps · 17-frame chunks (about 0.71 s) · 4 denoising steps · 27 fps at 544p on 4× RTX 5090, 25 fps at 768p on 8× (LightX2V FP8, offline benchmark) · code Apache-2.0, weights under the MiniMax H3 Community License
- 能力维度: 时间响应性, 持久性, 实验控制
- 视频: https://www.sensenova.ai/realita/media/prompt-switch-lehenga.mp4
- 图片: https://www.sensenova.ai/realita/media-small/p061.webp https://www.sensenova.ai/realita/media-small/p055.webp
- 项目主页: https://www.sensenova.ai/realita
- 代码: https://github.com/OpenSenseNova/SenseNova-Realita

#### AURA：音频驱动的流式数字人（AURA: AUdio-dRiven streaming Avatar） — Kyutai (2026-11-20)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 一张实验室可以下载并锁定版本的流式人脸：任何语音智能体的音频都能在单张 GPU 上配上说话的头像，对话再长，内存占用也保持不变。
- 内容: AURA 把一张人像和实时语音流逐块变成说话人像视频，只需要当前这一块的音频，不必预先看到几秒之后的语音。Kyutai 于 2026-11-20 发布，同时公开代码、两个规模的权重（非商用许可）和一个 3 万条视频的合成数据集；AURA 1.3B 在单张 H100 上实时输出 576p，公开演示把它与 Kyutai 的级联语音系统 Unmute 接在一起，访客可以直接与这张脸对话。
- 实现方式: 从 50 步的双向语音生视频教师模型蒸馏出 4 步的因果学生模型，教师分别基于 Wan 2.1（1.3B）和 TalkVerse / Wan 2.2（5B）：先在按块的因果注意力掩码下让学生匹配教师的去噪轨迹，再用分布匹配蒸馏（DMD）精修；滚动 KV 缓存只保留第一块作为身份锚点和最近的一块。
- 参数: AURA 1.3B: 576p · 16 fps playback · 20.7 fps on 1× H100 (23× its teacher) · CC BY-NC 4.0 | AURA 5B: 720p · 25 fps playback · 9.7 fps on 1× H100 · Snap non-commercial licence
- 能力维度: 时间响应性, 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2611.26540 (BMVC 2026)
- 视频: https://github.com/user-attachments/assets/de813f1c-0836-4c17-9851-096e8dfcbdd9
- 图片: https://cdn-thumbnails.huggingface.co/social-thumbnails/models/kyutai/AURA-1.3B.png
- 项目主页: https://kyutai.org/blog/2026-11-20-aura/
- 代码: https://github.com/kyutai-labs/aura

#### Avatar 6 — HeyGen (2026-11-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 预先生成的人物，手势可以逐词编排：同一位说话人的刺激视频可以只改措辞或肢体语言，其余保持不变；HeyGen 自己的测试中，评审仍有 57.8% 的时候能选出真实录像。
- 内容: Avatar 6 是 HeyGen 的音频驱动数字人模型，2026-11-17 发布，接替 Avatar V：只需一张照片（可再加一小段本人录像作为身份参考），就能生成说话视频，手势会跟随台词的含义（指向、数数、手放在胸口），也可以用文字动作提示来指定；分辨率最高 2K，时长没有固定上限。它还能让两位说话人同框对话，或只重新生成已有录像中被修改的词；可在 HeyGen 应用和 API 中使用，分为 Quality 和 Turbo 两个版本。
- 实现方式: HeyGen 称它是音频驱动模型，输入参考照片或录像、语音音频和可选的动作提示；公开报告给出的是评测而不是架构：与九款商用数字人产品在六项指标上的评分，与 Seedance 2.5、Wan 3.0、Kling 4.0 的并排偏好比较，以及真假辨别测试——评审有 42.2% 的时候把 Avatar 6 选为真实片段（HeyGen 据此称“84.4% 无法区分”）。
- 参数: 2880×1620 native, export 1080p or 2K · 25–28 min continuous videos shown · overall rating 4.00 vs 3.68 for the next product · picked as real 42.2% side by side (all developer-reported)
- 能力维度: 感知真实感, 行为似真性, 创作可及性
- 视频: https://www.youtube.com/watch?v=8ZVeOsIFUPg
- 图片: https://cdn.sanity.io/images/pdhqcmb1/production/2789b327ede1f3ba3e222d14a268b2289cd05296-3840x2160.png?fit=max&fm=png
- 项目主页: https://www.heygen.com/research/avatar-6-model
- API 文档: https://developers.heygen.com/docs/models/avatar-6

#### OmniHuman 2.0 — 字节跳动 Seed (2026-10-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 每秒几美分、单镜头 5 分钟的表演，让一个按脚本说话的虚拟人在一次实验时长内也负担得起；不过它仍是离线渲染，而不是实时对话。
- 内容: OmniHuman 2.0 根据一张图像、一段音频和可选的文字提示，生成一人或多人说话、唱歌或表演的 720p 视频，并可控制手势与运镜。在 BytePlus API 上，单个连续镜头的时长从 60 秒提高到 30 秒至 5 分钟，价格从每秒 0.12 美元降到 0.07 美元。
- 实现方式: OmniHuman-1.5 图像与音频条件扩散 Transformer 的后继版本，支持更长的单镜头生成和多人场景；BytePlus 产品页链接的仍是 OmniHuman-1.5 的报告，截至 2026-10-26 尚无 2.0 的独立论文。
- 参数: 720p · 30–300 s per shot · multi-person · $0.07/s (BytePlus)
- 能力维度: 行为似真性, 持久性
- 视频: https://www.youtube.com/watch?v=q-QLlwkvAtM
- 图片: https://lf3-starry.byteimg.com/obj/starry/image/844kv2xufj_omnihuman-desktop@2x.jpeg
- 项目主页: https://www.byteplus.com/en/product/omnihuman
- API 文档: https://docs.byteplus.com/en/docs/byteplus-vision/omnihuman-2-0-video-generation

#### Kandinsky S2V 1.0：音频驱动的虚拟人视频生成（Kandinsky S2V 1.0） — Kandinsky Lab (2026-10-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 一个采用宽松许可证、驱动全身的说话人物模型，训练字幕覆盖英语和俄语，研究团队可以固定版本、离线编排自己的说话角色。
- 内容: Kandinsky S2V 1.0 是一个开源语音生成视频模型系列（Lite 20 亿参数、Pro 210 亿参数），由一张参考图像、一段语音和一句文字提示生成 25 fps 的长视频，嘴唇、表情、姿态和手势都跟随语音，对真人、卡通角色和动物都适用。技术报告于 2026-10-13 发布；完整权重、蒸馏版本、diffusers 支持和 Hugging Face 演示均以 MIT 许可证公开。
- 实现方式: 在冻结的 Hunyuan 视频 VAE 潜空间中以流匹配训练的三维扩散 Transformer，从 Kandinsky 5.0 Video 初始化，由同一个 Qwen2.5-Omni 模型提供文本和音频条件，加入感知参考图的三尺度视觉记忆和按面积自适应的面部损失，在 117 万段单人说话片段上训练；pi-Flow 蒸馏让 Pro 版在无引导条件下只需 16 步（提速 5.4 倍）。
- 参数: Lite 2B / Pro 21B · 25 fps · SD or HD · 5 s chunks for long speech · 48–80 GB GPU
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2610.19290 (arXiv technical report 2026)
- 视频: https://github.com/user-attachments/assets/8e8960ad-b68c-4f79-b560-13c4930d92cb
- 图片: https://kandinskyavatar.github.io/assets/architecture.png
- 项目主页: https://kandinskyavatar.github.io
- 代码: https://github.com/kandinskylab/kandinsky-s2v

#### FaceGAN：无需蒸馏的单次前向实时说话头像（FaceGAN (No Distillation Needed)） — Yu Han, Meta (2026-10-08)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 质疑了“实时虚拟人就要蒸馏大型扩散模型”的默认做法：对面部动作而言，一个小型因果 GAN 可能就够了，这降低了在研究中使用及时回应面孔的成本。
- 内容: FaceGAN（Meta Reality Labs，2026-10-08）用流式音频驱动说话头像，每帧只需一次前向计算，随音频到来输出面部表情和头部姿态，再渲染成头像。作者报告，其生成质量与基于扩散模型的说话头像方法相当或更好，并能无限时长生成而不漂移。
- 实现方式: 一个因果、时不变的生成器把音频映射为表情和头部姿态；由于驱动噪声是合成的，可以提前采样噪声的“未来”并对其做非因果整形，从而突破 i.i.d. 噪声驱动的因果生成器在频谱上的限制，同时音频路径保持因果；有界注意力窗口保证长时间生成稳定。
- 参数: 1 network evaluation per frame · unbounded length (developer-reported)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2610.11070 (arXiv preprint)
- 视频: https://wojciechzielonka.com/assets/facegan-site/videos/combined/A285_C024.mp4
- 图片: https://wojciechzielonka.com/assets/img/facegan/postimg.jpg https://wojciechzielonka.com/assets/facegan-site/teaser.png
- 项目主页: https://wojciechzielonka.com/facegan/

#### PixReenact：像素条件因果视频扩散的流式头像重演（PixReenact） — Gavriel Habib (2026-10-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 视频 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 实时重演让幕后的实验助手或演员即时操纵一张生成的面孔，这是实现可控虚拟对话者的一条“绿野仙踪”式路径。
- 内容: PixReenact（OriginAI 与英伟达，2026-10-04）用实时驱动视频流式地驱动一张参考人像，让一个人的表情和头部动作即时呈现在另一张脸上。作者报告，平均输出延迟约 240 毫秒，五分钟的连续视频流中身份保持稳定，极端转头和遮挡时也是如此。
- 实现方式: 因果视频扩散模型直接以参考帧和驱动帧的 VAE 潜变量为条件，不使用单独的身份或动作编码器；训练采用跨身份伪监督和长程自回放，再分别用冷启动和稳态两个教师蒸馏成 4 步滚动学生模型，每次更新输出 4 帧。
- 参数: 4 NFE · 4 frames per update · ~239 ms mean emission latency · 5-min identity test (developer-reported)
- 能力维度: 时间响应性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2610.05233 (arXiv preprint)
- 视频: https://gavriel-habib.github.io/pixreenact/static/videos/long_identity_5min.mp4
- 图片: https://gavriel-habib.github.io/pixreenact/static/images/teaser.jpg
- 项目主页: https://gavriel-habib.github.io/pixreenact/

#### Hologram 全息人像（Meta Ray-Ban Display / Meta VR Glasses）（Hologram (Meta Ray-Ban Display / Meta VR Glasses)） — Meta (2026-09-23)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频, 视频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 即使没有摄像头对着自己的脸，佩戴者仍能“面对面”出现，因为面孔是从语音和头部运动推断出来的：对方看到的表情是生成的，而不是拍到的。
- 内容: Hologram 是在眼镜上打视频电话时使用的照片级实时人脸。用手机做一次约五分钟的自我采集后，通话对方看到的是一段生成的视频，包含你的脸、表情和头部动作。在 Meta Ray-Ban Display 上，没有摄像头对着佩戴者：视频由佩戴者的声音、对方的声音（因此佩戴者在听的时候 Hologram 也会有反应）以及眼镜传感器测得的头部运动共同驱动。该功能于 2026-09-23 的 Connect 大会发布，2026-12-18 起在美国面向 WhatsApp 视频通话开放抢先体验，并计划在 2027 年春季随 Meta VR Glasses 推出，届时将加入基于摄像头的面部追踪。
- 实现方式: 据 Meta 2026-12-18 的技术文章（经 UploadVR 转述），一个蒸馏到两步的时间因果扩散 Transformer 以每次四帧的方式生成 448×768、25 fps 的竖屏视频，条件包括通话双方的音频、由眼镜 IMU 得到并经过清理的头部姿态，以及从自我采集中抽取的 11 段四秒参考片段。每个片段在一块 Nvidia H100 上生成约需 80 毫秒；推理在 WhatsApp 的 Private Processing 中进行，视频流带有可见标识和不可见的 Video Seal 水印。它建立在 Codec Avatars 研究和 Muse Realtime Avatar 之上，但目前是二维视频，还不是体积化身。
- 参数: 448×768 · 25 fps · 2 diffusion steps · 4-frame chunks (160 ms) generated in about 80 ms on one H100 · mouth-to-ear audio latency under 500 ms (Meta-reported)
- 能力维度: 感知真实感, 时间响应性
- 视频: https://about.fb.com/wp-content/uploads/2026/09/02_Hologram.mp4
- 图片: https://about.fb.com/wp-content/uploads/2026/09/New-Features-for-Meta-Ray-Ban-Display_Header.jpg?w=1200
- 项目主页: https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/

#### Wan-Dancer：分钟级连贯的音乐驱动舞蹈视频生成（Wan-Dancer） — 阿里通义 (2026-07-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 先对整首曲子规划关键帧，突破了音频驱动全身视频约 20 秒的时长限制，让生成的表演者能完整演完一首歌而不出现身份或动作漂移。
- 内容: Wan-Dancer（阿里巴巴通义实验室，2026-07-13）根据整首音乐，让参考图中的人物跳舞并生成视频，动作跟随音乐的节奏与结构，覆盖中国古典舞、K-pop、街舞、踢踏舞、拉丁舞等风格，还支持换装和基于关键帧的动作控制。通义称其可稳定生成超过一分钟的 720p、30 fps 视频（项目页展示了 2 分 36 秒的样例）；14B 权重和推理代码以 Apache-2.0 协议开源，Hugging Face 和魔搭上有在线演示。
- 实现方式: 基于 Wan 的分层图生视频扩散管线：全局阶段根据整首音乐规划关键帧，局部阶段细化关键帧之间的动作；通过时间映射 RoPE 适配动态帧率，用光流损失增强动作连续性，并用动作速度控制保留快速动作中的细节。
- 参数: 720p · 30 fps · >1 min per video (up to 2 min 36 s shown) · 14B parameters
- 能力维度: 持久性, 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2607.09581 (arXiv preprint)
- 视频: https://cloud.video.taobao.com/vod/tHYQgRwFmx0A4CV0q2Kr6aDEKBe2L_baKNTlkdCgGv0.mp4
- 项目主页: https://humanaigc.github.io/wan-dancer-project/
- 代码: https://github.com/Wan-Video/Wan-Dancer

#### LongCat-Video-Avatar 1.5 — 美团 (2026-05)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 一个可固定版本的开源多人说话场景模型，让实验室可以离线渲染多名虚拟人之间的脚本对话，并保留确切的模型版本。
- 内容: LongCat-Video-Avatar 1.5 是美团以 MIT 协议开源的音频驱动说话视频模型：根据语音和文字提示（可选参考图），生成稳定的长时 480p 或 720p 视频，人物可以是一人或多人，能说话、唱歌或拿取物品，也支持动漫和动物角色，还能续写已有视频。它是 LongCat-Video-Avatar 1.0（2025 年 12 月）的升级版。LongCat-Video-Avatar 1.6 于 2026-11-13 发布，同样采用 MIT 协议：美团称口型更自然，超过 10 分钟的视频中误差累积更少，并支持 8 步生成；在其自建的 33,051 票对比评测中，该模型在六个系统中排名第二，仅次于 OmniHuman-2.0，高于 HeyGen 和 Kling Avatar 2.0。
- 实现方式: 在 LongCat-Video 基础模型上微调，支持音频+文本生视频、音频+文本+图像生视频以及视频续写，可输入单路或多路音频；美团同时发布了一个人类评测基准：6 类场景共 508 组图像-音频样本，由 770 名众包评测者打分。
- 参数: 480p / 720p · single- or multi-person · MIT licence · v1.6 (2026-11-13): videos >10 min, 8-step DMD
- 能力维度: 感知真实感, 持久性, 情境多样性
- 视频: https://meigen-ai.github.io/LongCat-Video-Avatar-1.5-Page/videos/teaser/teaser.mp4
- 项目主页: https://meigen-ai.github.io/LongCat-Video-Avatar-1.5-Page/
- 代码: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5

#### Archon：面向完整数字人生成的统一多模态模型（Archon） — Chong Bao, 谷歌 (2026-05-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 当描述、台词、声音、动作和画面都在同一个模型里，虚拟人只需设定一次，就能在实验要改变的那个通道中修改。
- 内容: Archon 用一个模型完成整个数字人：根据一段文字描述，它可以写出角色台词、念出来、驱动面部和身体动画，并渲染出说话视频；也能以其中任一模态为输入，生成或编辑其余模态（例如改写台词而保留表演）。它在七种同步模态上的 72 项任务中训练。
- 实现方式: 一个原生自回归多模态模型，为描述、台词、语音、动画（身份、表情、姿态）、语义视频、图像和 RGB 视频分别配备分词器；用语义视频重参数化把视频 token 减少 4 倍，配合语义驱动的视频扩散解码器，并以“模态内思考”链处理含糊的跨模态任务。
- 参数: 7 modalities · 72 pre-training tasks · 4× video-token reduction
- 能力维度: 创作可及性, 实验控制, 持久性
- 论文: https://arxiv.org/abs/2605.30311 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=9h2_L9E2KjE
- 图片: https://zju3dv.github.io/archon/static/framework_cropped.jpg
- 项目主页: https://zju3dv.github.io/archon/

#### StreamChar：长时流式角色音视频生成（StreamChar） — 阿里通义 (2026-05-25)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 平面视频
- 核心想法: 把“接下来说什么”（大模型编排器）与“这一秒看起来、听起来如何”（局部音视频去噪器）分开，生成的主播才能连续数分钟不跑题、不变样。
- 内容: StreamChar 来自阿里巴巴通义实验室 HumanAIGC 团队（EMO 团队），可根据文稿、提示词和参考图像，在单块 H100 GPU 上实时、连续数分钟地同时生成角色的语音和视频；项目页展示了实时交互的录屏，以及直播带货式的长时间演示。作者称其感知质量与 LTX-2、SoulX-FlashTalk 等 140 亿参数以上的虚拟人和音视频生成模型相当，同时让说出的语音与文稿保持对齐。
- 实现方式: 基于大模型的编排器把文稿和历史转换成与帧对齐的音频条件；音视频一体 DiT 在参考图像和运动帧条件下对每 33 帧的片段做双向去噪；采用两阶段蒸馏（先压缩采样器，再在在线分块滚动生成中用 DMD 微调），并用“进度感知”的文稿指针和锚定首块的记忆抑制漂移。
- 参数: 24 fps · 33-frame chunks (~1.38 s each before overhead) · real time on 1× H100 (author-reported)
- 能力维度: 时间响应性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2605.25659 (arXiv 2026)
- 视频: https://cloud.video.taobao.com/vod/WklFKwhwO_WOpuTWXS2v72bQn7Xj8e5LCI8Zbsk6-yc.mp4
- 图片: https://humanaigc.github.io/StreamChar_page/assets/images/backbone.png
- 项目主页: https://humanaigc.github.io/StreamChar_page/

#### Hallo-Live：实时流式音视频一体虚拟人生成（Hallo-Live） — Fudan Generative Vision Lab (2026-04-26)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 平面视频
- 核心想法: 过去只能离线生成的音视频一体虚拟人达到了对话级延迟，声音和脸不再需要两个容易不同步的独立模型。
- 内容: Hallo-Live 根据文字实时同时生成说话虚拟人的画面和声音，适用于写实、风格化和多人场景；复旦团队称在两块 H200 GPU 上达到 20.38 fps、延迟 0.94 秒，比教师模型 Ovi 的延迟低 99 倍。权重以 MIT 许可开源，论文发表于 ACM MM 2026。
- 实现方式: 异步的音视频双流扩散，“未来扩展注意力”让每个视频块能提前看到一小段音素线索，并用以人为中心的偏好引导 DMD 蒸馏，按画面保真度、语音自然度和同步奖励给样本重新加权。
- 参数: 20.38 fps · 0.94 s latency on 2× H200 · 16× throughput of Ovi (author-reported)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2604.23632 (ACM MM 2026)
- 视频: https://github.com/user-attachments/assets/21b91995-610e-4733-b31c-79fb063fcf02
- 图片: https://huggingface.co/fudan-generative-ai/Hallo-Live/resolve/main/assets/framework.png
- 项目主页: https://github.com/fudan-generative-vision/Hallo-Live
- 代码: https://huggingface.co/fudan-generative-ai/Hallo-Live

#### Avatar V — HeyGen (2026-04-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频, 语音 / 声音
- 核心想法: 把一个人录下的表演与外观分离，一段短录像就能生成同一身份的多种造型，便于制作受控的讲者变体，也带来冒充风险。
- 内容: Avatar V 是 HeyGen 接替 Avatar IV 的虚拟人模型：只需一段 15 秒的手机录像，就能生成一个人的数字分身，用 177 种以上语言和方言念出任意脚本，并在不同机位、更换服装与场景以及长视频中保持面孔一致。自 2026 年 6 月起，可在网页端和 API 中一次生成长达 30 分钟的连续讲话视频。
- 实现方式: 专有的视频扩散虚拟人模型，用多角度和长时长素材训练，从参考片段建立身份表征，再以流式推理生成新造型和长镜头；HeyGen 未公开架构。
- 参数: 15 s reference clip · up to 30 min continuous video (since June 2026) · 177+ languages and dialects (developer-reported)
- 能力维度: 感知真实感, 持久性, 创作可及性
- 视频: https://www.youtube.com/watch?v=OGbsSuHLuMc
- 图片: https://cdn.sanity.io/images/pdhqcmb1/production/2f2a72c9868deb43e26d3ef8a98f7af938632fa4-5760x3240.png?fit=max&fm=png
- 项目主页: https://www.heygen.com/blog/announcing-avatar-v
- API 文档: https://developers.heygen.com/

#### SoulX-FlashHead：无限时长的实时流式说话人头（SoulX-FlashHead） — Soul AI Lab (2026-02-07)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 实时流式虚拟人从服务器机柜走到一块游戏显卡上，实验室因此可以自己部署并固定版本的说话人脸。
- 内容: SoulX-FlashHead 是 Soul AI Lab 开源的 13 亿参数模型，只需一张肖像就能根据音频流式生成不限时长的说话人头，规模小到可以在消费级 GPU 上运行：团队称 Lite 版在一块 RTX 4090 上可达 96 fps（同时支持三路实时流），Pro 版在两块 RTX 5090 上可达 25 fps 以上。权重、782 小时的训练数据集 VividHead 以及 Soul App 中的演示于 2026 年 2 月发布，OpenAvatarChat 用它实现可打断的数字人。
- 实现方式: 自回归的流式说话人头生成器，采用“流式感知时空预训练”和用于短音频片段的“时序音频上下文缓存”，再用借助真实运动先验抑制漂移的“Oracle 引导双向蒸馏”压缩；在 782 小时的 VividHead 数据集上训练。前代为 140 亿参数的 SoulX-FlashTalk（2025 年 12 月）。
- 参数: 1.3B params · Lite 96 fps on 1× RTX 4090 (3 real-time streams) · Pro 10.8 fps on 1× RTX 4090, 25+ fps on 2× RTX 5090 (developer-reported)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2602.07449 (arXiv 2026)
- 视频: https://github.com/Soul-AILab/Soul-AILab.github.io/raw/refs/heads/main/soulx-flashhead/static/examples/demo.mp4
- 图片: https://github.com/Soul-AILab/Soul-AILab.github.io/raw/refs/heads/main/soulx-flashhead/static/images/fh_pipe.png
- 项目主页: https://soul-ailab.github.io/soulx-flashhead/
- 代码: https://github.com/Soul-AILab/SoulX-FlashHead

#### SoulX-FlashTalk — Soul AI Lab (2025-12-29)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 交互式帧流
- 核心想法: 一家社交应用公司开源的实时虚拟人，2026 年被商用全双工系统用作对比基线。
- 内容: SoulX-FlashTalk 用一个 14B 模型流式生成高保真的音频驱动虚拟人，启动时间不到一秒，帧率达到实时，时长不受限；权重已发布在 Hugging Face。
- 实现方式: 自校正双向蒸馏（在片段内保留双向注意力），配合多步回溯自校正机制，以及混合序列并行和并行 VAE 解码。
- 参数: 14B params · 32 fps · 0.87 s start-up latency
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2512.23379 (arXiv 2025)
- 视频: https://github.com/Soul-AILab/Soul-AILab.github.io/raw/refs/heads/main/soulx-livetalk/static/videos/teaser_1_n_0129.mp4
- 项目主页: https://soul-ailab.github.io/soulx-flashtalk/
- 代码: https://github.com/Soul-AILab/SoulX-FlashTalk

#### PersonaLive：面向直播的表现力肖像动画（PersonaLive） — Zhiyuan Li (2025-12-12)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 图像, 视频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 实时表情驱动把人变成生成的角色，同时保留本人的时机、视线和表情，这是一种无需三维绑定的具身操控。
- 内容: PersonaLive 用实时驱动视频让一张肖像动起来，以足以直播的速度流式生成无限长的画面，让表演者在镜头前化身任何角色。代码和权重于 2025-12-12 以学术用途开放，论文被 CVPR 2026 接收；作者称它比此前的扩散肖像动画模型快 7–22 倍，后续工作 EditaLive（2026-08-28）把它扩展到全身。
- 实现方式: 以混合隐式信号（隐式面部表示加三维隐式关键点）驱动的扩散肖像动画模型，采用少步外观蒸馏，以及带滑动训练和历史关键帧的自回归微块流式生成，以保持长视频稳定。
- 参数: 7–22× faster than prior diffusion portrait animators (author-reported) · streaming, unbounded length
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2512.11253 (CVPR 2026)
- 视频: https://github.com/user-attachments/assets/cdc885ef-5e1c-4139-987a-2fa50fefd6a4
- 图片: https://raw.githubusercontent.com/GVCLab/PersonaLive/main/assets/overview.png
- 项目主页: https://github.com/GVCLab/PersonaLive
- 代码: https://github.com/GVCLab/PersonaLive

#### 可灵数字人 2.0（Kling Avatar 2.0） — 快手 / 可灵 (2025-12-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 用一张照片就能低成本做出几分钟、可按提示调度的独白表演，但表演是预先渲染的，不会与观看者对话。
- 内容: 可灵数字人 2.0（2025-12-04，在可灵 Omni 发布周期间推出）能把一张人像变成由上传或生成的声音驱动的说话、唱歌表演，表情和手势可用文字提示来引导，单个场景最长五分钟。发布当天即可通过 API（例如 fal）使用标准版和专业版。它接替了 2025 年 9 月推出的第一版可灵数字人功能；快手关于 2.0 版的技术报告于 2025-12-15 发布。
- 实现方式: 时空级联框架先为整段视频生成低分辨率的“蓝图”关键帧，再用首尾帧策略把它们细化为高分辨率的子片段；由三个分模态大语言模型专家组成的“协同推理导演”把音频、图像和文字输入转成分镜级故事线，“负向导演”负责生成负向提示词，按身份控制的机制还能扩展到多个角色。
- 参数: up to 5 min per scene · multi-character (technical report)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2512.13313 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=W_EsjDme-zk
- 项目主页: https://kling.ai/
- API 文档: https://kling.ai/dev

#### Live Avatar：无限时长实时流式虚拟人（Live Avatar） — 阿里巴巴夸克 (2025-12-04)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 交互式帧流
- 核心想法: 说明只要把去噪步骤分摊到多块 GPU 上，前沿规模的视频模型也能作为实时虚拟人运行。
- 内容: Live Avatar 用一个 14B 扩散模型实时流式生成音频驱动的虚拟人，可连续生成数小时（超过 10000 秒）而身份不漂移；演示展示了与语音智能体的实时互动。
- 实现方式: 两阶段地把双向模型蒸馏为因果、少步的流式模型，加上长时防漂移策略，以及时间步强制流水线并行（每块 GPU 负责一个去噪时间步）。
- 参数: 14B params · 45 fps · 1.21 s time to first frame on 5× H800 · >10,000 s stable
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2512.04677 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=_KwHex65wCU
- 项目主页: https://liveavatar.github.io/
- 代码: https://github.com/Alibaba-Quark/LiveAvatar

#### HuMo：多模态协同条件的以人为中心视频生成（HuMo） — 字节跳动 Seed (2025-09-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 根据文字、照片和声音生成会说话且身份一致的人物，并且权重开源：当研究需要一位按脚本出镜的“实验同伙”时，实验室可以自行部署。
- 内容: HuMo（清华大学与字节跳动智能创作团队）可根据文字提示、人物参考图和音频的任意组合生成人物视频：保持参考图中的面孔和服装，同时让口型与表情跟随语音。17B 与 1.7B 权重以 Apache 2.0 许可开源，可在 ComfyUI 中使用。
- 实现方式: 基于 Wan 2.1 组件，构建配对的文本-图像-音频数据集并分两阶段渐进训练：先以最小侵入的图像注入保持主体一致，再加入音频交叉注意力和“边预测边聚焦”策略，把音频与面部区域关联；推理时采用随时间自适应的无分类器引导。
- 参数: 17B (480p / 720p) and 1.7B (32 GB GPU) · Apache 2.0
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2509.08519 (arXiv 2025)
- 视频: https://phantom-video.github.io/HuMo/assets/videos/teaser_title_26M.mp4
- 图片: https://phantom-video.github.io/HuMo/assets/octopus.png
- 项目主页: https://phantom-video.github.io/HuMo/
- 代码: https://huggingface.co/bytedance-research/HuMo

#### MIDAS：实时自回归多模态交互数字人（MIDAS） — 快手 / 可灵 (2025-08-26)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示, 图像 → 输出: 虚拟人（脸 / 身体）, 交互式帧流
- 核心想法: 用大语言模型骨干充当流式虚拟人的动作规划器，新的控制信号可以像新 token 一样加入。
- 内容: 快手可灵团队的 MIDAS 是一个实时流式数字人，以音频、姿态和文本为控制信号自回归地生成视频，演示了双人双工对话和多语言说话。
- 实现方式: 稍加修改的大语言模型接收多模态条件编码并引导扩散头；配合最高 64 倍压缩的深度压缩自编码器，并使用约 2 万小时对话视频训练。
- 参数: ~20,000 h training dialogue · up to 64× latent compression
- 能力维度: 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2508.19320 (arXiv 2025)
- 视频: https://chenmingthu.github.io/milm/static/videos/dia_duplex.mp4
- 图片: https://chenmingthu.github.io/milm/static/images/dialog.png
- 项目主页: https://chenmingthu.github.io/milm/

#### OmniHuman-1.5 — 字节跳动 Seed (2025-08-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 加入一个“深思”式规划器，让生成的人根据话语内容行动，这是从唇形同步走向行为的一步。
- 内容: OmniHuman-1.5 可生成一个或多个角色、长达一分钟的视频，人物的手势和表情跟随语音的含义和情绪而不只是节奏，并可用文本提示引导；可通过 BytePlus 和即梦使用。2026-10-15，BytePlus 推出后继的 OmniHuman 2.0（单镜头最长 5 分钟，每秒 0.07 美元）；1.5 版仍以每秒 0.12 美元在售。
- 实现方式: 双系统设计：多模态大模型对音频、图像和文本进行推理以规划高层动作，再由带有“伪末帧”身份设计的多模态 DiT 渲染视频。
- 能力维度: 行为似真性, 实验控制
- 论文: https://arxiv.org/abs/2508.19209 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=zjrcDKe2dlI
- 项目主页: https://omnihuman-lab.github.io/v1_5/

#### InfiniteTalk — 美团 (2025-08-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 开源的长时音频驱动视频模型，后来许多实时系统都拿它做对比或在其基础上构建。
- 内容: InfiniteTalk 能为人物配上新的语音并驱动其动作，时长不受限，嘴唇、头部、姿态和表情一起变化并保持身份，输入可以是一段源视频或一张图像。
- 实现方式: 在基于 Wan 的视频扩散模型上做稀疏帧视频配音，以选定的参考帧为条件，使全身动作在分段之间都跟随音频。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2508.14033 (arXiv 2025)
- 视频: https://meigen-ai.github.io/InfiniteTalk/videos/0.mp4
- 图片: https://meigen-ai.github.io/InfiniteTalk/images/0.png
- 项目主页: https://meigen-ai.github.io/InfiniteTalk/
- 代码: https://github.com/MeiGen-AI/InfiniteTalk

#### TalkingMachines：实时 FaceTime 式音频驱动视频（TalkingMachines） — Character.AI (2025-06-03)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 交互式帧流
- 核心想法: 展示了 2026 年多数实时虚拟人采用的做法：把大型双向视频模型蒸馏成因果、少步的流式生成器。
- 内容: TalkingMachines 把预训练的图生视频模型改造成实时的音频驱动角色动画器，与音频大模型配合实现 FaceTime 式通话，可流式生成不限时长且不漂移的视频。2026-10-12，Character.AI 启动自愿性第 11 章破产程序，以在法院监督下出售公司，预计 2026 年 12 月初前完成；公司表示若没有合适的买家，平台将被关闭。
- 实现方式: 由先进的图生视频模型改造而来的 18B 音频条件 DiT，经非对称蒸馏得到稀疏因果的自回归学生模型，并把 DiT 与 VAE 解码拆分到不同 GPU 上。
- 参数: 18B params · real-time streaming
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2506.03099 (arXiv 2025)
- 视频: https://aaxwaz.github.io/TalkingMachines/assets/videos/albert_2.mp4
- 项目主页: https://aaxwaz.github.io/TalkingMachines/

#### 混元 HunyuanVideo-Avatar（HunyuanVideo-Avatar） — 腾讯混元 (2025-05-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 多角色音频驱动场景的开源权重，从单个说话头像迈向一个小型生成的社交情境。
- 内容: HunyuanVideo-Avatar 可根据音频驱动场景中的一个或多个角色，情绪可取自参考图像，不同角色由各自的音频驱动，例如两人相声对话。
- 实现方式: 基于 HunyuanVideo 的多模态 DiT，配有角色图像注入模块、音频情绪模块，以及按人脸区域为每个角色分配音频的人脸感知音频适配器。
- 能力维度: 情境多样性, 行为似真性
- 论文: https://arxiv.org/abs/2505.20156 (arXiv 2025)
- 视频: https://hunyuanvideo-avatar.github.io/static/%E5%8F%8C%E4%BA%BA/%E9%BB%91%E7%99%BD%E7%9B%B8%E5%A3%B0-2.mp4
- 项目主页: https://hunyuanvideo-avatar.github.io/
- 代码: https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar

#### AvatarFX — Character.AI (2025-04-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 文字提示, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 把会动的脸带进大众陪伴聊天平台，也带来了随之而来的安全问题（未成年人、冒充）。
- 内容: AvatarFX 让 Character.AI 用户在应用内把角色图像变成该角色用选定声音说话、唱歌或表达情绪的视频，适用于人类、动物和风格化角色。Character.AI 于 2026-10-12 启动自愿性第 11 章破产出售程序；在寻找买家期间应用照常运行。
- 实现方式: 据 Character.AI 的发布说明，是一个带音频条件的 DiT 扩散视频模型（架构细节未公开）。
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=LEPaWVbRJ1E
- 项目主页: https://character.ai

#### Duix-Avatar (HeyGem) — 硅基智能 (2025-03)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 平面视频
- 核心想法: 形象和声音克隆完全在本地运行，参与者的肖像数据不必上传云端，这对伦理审查很重要；但它也让逼真的真人分身变得极易制作。
- 内容: Duix-Avatar 由硅基智能于 2025 年 3 月以 HeyGem 之名开源，是一款适用于 Windows 和 Ubuntu 的桌面工具：用一段短视频克隆一个人的形象和声音，再由八种语言的文字或录好的音频生成这个数字分身口型同步的视频，全程离线运行。截至 2026 年 10 月它在 GitHub 上约有 1.6 万星标，是星标最多的开源数字人项目之一；用户规模超过 10 万或年收入超过 1000 万美元的机构商用需另签授权。
- 实现方式: 由三个本地 Docker 服务组成的流水线：Fun-ASR 负责语音识别，基于 Fish-Speech 的服务克隆声音并合成脚本语音，Duix 的人脸模型则按生成的音频重新渲染参考视频中的口型和表情。
- 参数: offline · 8 script languages · Windows / Ubuntu 22.04 · NVIDIA GPU
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=4GlyjOy90xg
- 图片: https://raw.githubusercontent.com/duixcom/Duix-Avatar/main/README.assets/2.png
- 项目主页: https://github.com/duixcom/Duix-Avatar
- 代码: https://github.com/duixcom/Duix-Avatar

#### MoCha：迈向电影级说话角色生成（MoCha） — Cong Wei, Meta (2025-03-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 生成的是社交场景，而不只是说话的人：两个生成的人物你来我往地对话，正是行为研究中剧本化情景片段的素材。
- 内容: MoCha 直接根据语音和文本提示生成电影风格的“说话角色”：不仅是脸，而是画面中的整个角色，包括手势和动作；借助结构化提示，它还能跨镜头编排两个或更多角色之间的轮流对话。
- 实现方式: 一个扩散 Transformer 视频模型，用语音-视频窗口注意力对齐语音与视频 token，在带语音标注和带文本标注的视频上联合训练，并用带角色标签的提示模板实现多角色对话。
- 能力维度: 感知真实感, 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2503.23307 (arXiv 2025)
- 视频: https://congwei1230.github.io/MoCha/assets/2p/2p_2clip_2talk/2p_2clip_2talk_woman_man_street_2.mp4
- 项目主页: https://congwei1230.github.io/MoCha/

#### Character-3 — Hedra (2025-03-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 让音频驱动的角色视频成为大规模使用的创作工具，也适用于非人类和风格化角色。
- 内容: Character-3 能把任意角色图像（照片、插画、三维渲染）根据音频和设定情绪与肢体动作的文本提示，变成说话或唱歌的视频，在 Hedra Studio 应用中使用。2026 年 2 月，Hedra 推出后继模型 Omnia，可从单张图像控制镜头、身体动作和背景，同时推出可一次生成最长五分钟视频的 Avatar 模型，两者均可通过 API 使用。到 2026 年 10 月，Hedra 自称是构建视觉-语言-动作模型和世界动作模型的 AI 研究与基础设施公司，也已不在 LiveKit 的实时虚拟人插件名单中。
- 实现方式: 一个同时以图像、文本和音频为条件的“全模态”视频模型（架构未公开）。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=2IcwhZZGJUs
- 项目主页: https://www.hedra.com/
- API 文档: https://www.hedra.com/docs

#### OmniHuman-1 — 字节跳动 Seed (2025-02-03)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 仅限研究
- 输入: 图像, 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 用一个模型在混合条件（文本、音频、姿态）上扩大训练规模，让音频驱动视频从头部扩展到全身。
- 内容: OmniHuman-1 只需一张图像（头像、半身或全身，真人或卡通）加一段音频，就能生成此人说话、唱歌或做手势的视频，包括手部和手持物体；字节跳动后来在即梦 / Dreamina 中上线了它。
- 实现方式: 视频 DiT 模型，采用“全条件”训练策略，混合较弱（文本、音频）和较强（姿态）的条件，使更多训练数据可被利用。
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2502.01061 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=1NU8NzvAxEg
- 项目主页: https://omnihuman-lab.github.io/

#### LatentSync — 字节跳动 Seed (2024-12-12)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 只改变录制人物说的话，脸和场景保持不变，是低成本制作受控视频刺激材料变体的方法。
- 内容: LatentSync 可重新渲染已有视频中人物的嘴部，使其与新的音轨同步，用于配音，或让录制好的讲话者说出另一段台词。字节跳动开源了代码与权重；1.5 版（2025 年 3 月）提升了时间一致性和中文表现，1.6 版（2025 年 6 月）改用 512×512 视频训练，唇齿更清晰。2026 年 10 月，1.6 版在 Hugging Face 上的月下载量约为 30 万次。
- 实现方式: 基于 Stable Diffusion 的音频条件潜空间扩散模型：Whisper 音频嵌入通过交叉注意力进入 U-Net，参考帧与遮罩帧和加噪潜变量按通道拼接，并在像素空间施加 SyncNet、LPIPS 和时间表征对齐（TREPA）损失。
- 参数: v1.6 · 512×512 face region · OpenRAIL++
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2412.09262 (arXiv 2024)
- 视频: https://github.com/user-attachments/assets/ac791682-1541-4e6a-aa11-edd9427b977e
- 图片: https://raw.githubusercontent.com/bytedance/LatentSync/main/docs/framework.png
- 项目主页: https://github.com/bytedance/LatentSync
- 代码: https://huggingface.co/ByteDance/LatentSync-1.6

#### Ditto：基于运动空间扩散的可控实时说话人头（Ditto） — 蚂蚁集团 (2024-11-29)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 在紧凑的运动空间而不是像素空间里生成，是扩散式虚拟人能够实时运行、同时接受显式控制信号的关键。
- 内容: Ditto 是蚂蚁集团为 AI 助手打造的开源扩散说话人头模型：只需一张肖像和语音，就能以较低的首帧延迟实时流式生成说话人脸，并允许开发者控制视线、头部姿态和情绪。论文发布于 2024-11-29，代码和权重（Apache 2.0）于 2025 年 1 月公开，并发表于 ACM MM 2025。
- 实现方式: 扩散 Transformer 根据音频和条件信号，在现成运动提取器的运动表示空间（与身份解耦）中生成运动，再由渲染器生成画面；整个流程针对流式推理联合优化。
- 能力维度: 实验控制, 时间响应性
- 论文: https://arxiv.org/abs/2411.19509 (ACM MM 2025)
- 视频: https://digital-avatar.github.io/ai/Ditto/asserts/videos/acmmm25_mfp1949_ditto_mpv_v250925.mp4
- 项目主页: https://digital-avatar.github.io/ai/Ditto/
- 代码: https://github.com/antgroup/ditto-talkinghead

#### Loopy — 字节跳动 Seed (2024-09-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 长时间的时间上下文让非语言动作从音频中自然产生，而不是来自循环播放的模板。
- 内容: Loopy 仅凭音频驱动人像，叹气、眉毛动作和头部运动都跟随语音的节奏和情绪，不需要空间动作模板。
- 实现方式: 视频扩散模型，配有片段间与片段内的时间模块，以及音频到隐变量的模块，以建模长期动作依赖。
- 能力维度: 感知真实感, 行为似真性
- 论文: https://arxiv.org/abs/2409.02634 (ICLR 2025 (Oral))
- 视频: https://loopyavatar.github.io/video/diverse_1.mp4
- 项目主页: https://loopyavatar.github.io/

#### EchoMimic — 蚂蚁集团 (2024-07-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 研究者既可以只用音频驱动一个说话的虚拟人，也可以用面部关键点把表情固定下来，在自然度和对刺激的精确控制之间取舍。
- 内容: EchoMimic 是蚂蚁集团开源的音频驱动人体动画系列：EchoMimic（2024 年 7 月，AAAI 2025）可由语音、面部关键点或两者共同驱动人像；EchoMimicV2（2024 年 11 月，CVPR 2025）扩展到带手势的上半身；EchoMimicV3（2025 年 7 月，AAAI 2026）是一个 1.3B 模型，在一个网络中处理多种动画任务和输入模态。每个版本都开放了代码和权重，截至 2026 年 10 月 GitHub 星标合计约 1 万。
- 实现方式: 以参考图像、音频特征以及可选的面部关键点或手部姿态为条件的扩散模型；V1 同时用音频和关键点训练，因此可以单独或组合驱动人脸；V3 在一个 1.3B 视频扩散 Transformer 中统一多种任务，依靠多任务掩码输入（“任务汤”）和耦合-解耦的多模态交叉注意力模块（“模态汤”）。
- 参数: V3: 1.3B · half-body with hands (V2)
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2411.10061 (CVPR 2025)
- 视频: https://antgroup.github.io/ai/echomimic_v2/asserts/demo_videos/echomimicv2_demo_video.mp4
- 图片: https://antgroup.github.io/ai/echomimic_v2/asserts/algo_framework.png
- 项目主页: https://antgroup.github.io/ai/echomimic_v2/
- 代码: https://github.com/antgroup/echomimic_v2

#### LivePortrait — 快手 / 可灵 (2024-07-03)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 一个快速、可控的开源表情迁移工具，成为用真人表演操控生成人脸的默认方式。
- 内容: LivePortrait 能把驱动视频中的表情和头部姿态迁移到一张静态人像上（后续版本也支持动物），每帧约 13 ms，并可显式控制眼睛和嘴唇的开合，再无缝拼回原图。
- 实现方式: 基于隐式关键点（非扩散）的动画框架，训练数据扩展到约 6900 万帧，并配有小型 MLP 拼接模块和眼部/唇部重定向模块。
- 参数: 12.8 ms per frame on RTX 4090
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2407.03168 (arXiv 2024)
- 视频: https://liveportrait.github.io/src/video/all_cross_opt.mp4
- 图片: https://liveportrait.github.io/src/img/live-portrait.png
- 项目主页: https://liveportrait.github.io/
- 代码: https://github.com/KlingAIResearch/LivePortrait

#### Hallo — Fudan Generative Vision Lab, 百度 (2024-06-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 一个开源、可检查的音频到人脸合成基线，实验室可以在本地运行、锁定版本，并与商业数字人引擎对比。
- 内容: Hallo 是复旦大学与百度合作的开源音频驱动人像动画系列：Hallo（2024 年 6 月）让一张人像随语音说话，Hallo2（2024 年 10 月，ICLR 2025）把输出扩展到长达数十分钟的 4K 视频（作者称最长可达一小时），并可用文字标签控制表情，Hallo3（2024 年 12 月，CVPR 2025）改用视频扩散 Transformer，让转头、前景物体和背景也能动起来。截至 2026 年 10 月，仅第一代 Hallo 仓库就有约 8700 个 GitHub 星标。
- 实现方式: Hallo 使用分层的音频到视觉扩散模型，对嘴唇、表情和姿态分别做注意力；Hallo2 加入图块丢弃增强和向量量化潜变量，以支持长时长、高分辨率输出；Hallo3 在 CogVideoX-5B 图生视频 Transformer 上微调，加入身份参考网络和语音音频条件。
- 参数: Hallo2: 4K · tens of minutes · Hallo3: CogVideoX-5B I2V fine-tune
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2412.00733 (CVPR 2025)
- 视频: https://github.com/user-attachments/assets/f14bf935-ceaa-4dae-98b9-d7e54633475d
- 项目主页: https://fudan-generative-vision.github.io/hallo3/
- 代码: https://github.com/fudan-generative-vision/hallo3

#### VASA-1：实时生成的逼真说话人脸（VASA-1） — 微软 (2024-04-16)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究, 公开 API
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 证明了一张照片就能变成实时对话的人脸，也说明了开发者为何因冒充风险而不公开它。
- 内容: VASA-1 只需一张人像照片和一段语音，就能生成唇形同步、带细微表情和自然头部动作的逼真说话人脸，可在线以 512×512、最高 40 fps 生成。微软从未公开发布这一研究模型本身；2025 年微软称在 Copilot Portraits 中用 VASA-1 驱动风格化的面孔；截至 2026 年 10 月，VASA 模型为 Azure AI Speech 的照片虚拟形象提供支持（2026 年 6 月起正式可用），可通过 API 生成视频或进行实时对话。
- 实现方式: 扩散 Transformer 在从视频中学到的解耦人脸隐空间里生成整体面部动态和头部动作，再由解码器根据隐编码渲染画面。
- 参数: 512×512 · up to 40 fps online · negligible starting latency
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2404.10667 (NeurIPS 2024 (Oral))
- 视频: https://vasavatar.github.io/VASA-1/video/realtime_demo.mp4
- 项目主页: https://www.microsoft.com/en-us/research/project/vasa-1/

#### MuseTalk：基于时空采样的实时高保真视频配音（MuseTalk） — 腾讯音乐天琴实验室 (2024-04-02)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 在录好的底版视频上做口型同步，是制作实时数字人最便宜的办法，这也是大多数直播数字人总是重复那几个动作的原因。
- 内容: MuseTalk 是腾讯音乐天琴实验室开源的口型同步模型：它重绘人脸视频的嘴部区域，使之与新的中文、英文、日文等语音一致，速度足以用于实时场景（V100 上 30 fps）。它于 2024-04-02 发布，1.5 版（清晰度、身份一致性和同步更好）及训练代码于 2025 年 3–4 月公开，是 LiveTalking、OpenAvatarChat 等许多开源数字人方案接入的口型引擎。
- 实现方式: 采用借鉴 Stable Diffusion v1.4 的 UNet 在潜空间单步修补（并非扩散）：冻结的 VAE 编码遮罩后的人脸与参考帧，冻结的 whisper-tiny 音频特征通过交叉注意力融合；1.5 版加入感知损失、GAN 损失和同步损失，并采用两阶段训练与时空数据采样。
- 参数: 256×256 face region · 30 fps+ on NVIDIA V100
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2410.10122 (arXiv 2024)
- 视频: https://github.com/user-attachments/assets/999a6f5b-61dd-48e1-b902-bb3f9cbc7247
- 图片: https://cdn-thumbnails.huggingface.co/social-thumbnails/models/TMElyralab/MuseTalk.png
- 项目主页: https://github.com/TMElyralab/MuseTalk
- 代码: https://github.com/TMElyralab/MuseTalk

#### Phoenix — Tavus (2024-03-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 视频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: Tavus 的模型线始于离线渲染的个性化视频消息；同一个复刻后来成为实时对话的“脸”。
- 内容: Phoenix 是 Tavus 的第一代“复刻”模型，于 2024-03-12 随其开发者平台公测一同发布：用一段人物的短训练视频构建数字复刻，之后可以让它说出任何脚本，生成嘴唇、脸颊、眉毛和下巴都随克隆声音运动的说话人头视频。它是预先渲染视频的模型；可实时运行的 Phoenix-2 于 2024 年 8 月随对话视频接口一同推出。
- 实现方式: 据 Tavus 介绍，Phoenix 不做二维对口型，而是用神经辐射场（NeRF）从二维视频重建脸部的动态三维场景，再由脚本合成的语音驱动渲染；通过测试版 Replica API 提供。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=ry16nUuiDwg
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db147f/68c8e57e6e512b9573db20ee_67a56e94f7435b10573c0b02_65f04e4c0e190aceaffbd359_BP_01.avif
- 项目主页: https://www.tavus.io/blog/introducing-phoenix-the-tavus-developer-platform-public-beta
- API 文档: https://docs.tavus.io

#### EMO：让人像活起来（EMO (Emote Portrait Alive)） — 阿里通义 (2024-02-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 平面视频
- 核心想法: 让说话头像从只动嘴的唇形同步，进化到由音频直接驱动的整张脸的情绪表演。
- 内容: EMO 能让一张人像随任意音频说话或唱歌，表情和头部动作丰富，中间不经过三维人脸模型或面部关键点。
- 实现方式: 音频到视频的扩散模型（以 Stable Diffusion 为骨干，结合 ReferenceNet 身份特征、音频交叉注意力以及速度和人脸区域控制），在 250 多小时的说话视频上训练。
- 能力维度: 感知真实感, 行为似真性
- 论文: https://arxiv.org/abs/2402.17485 (arXiv 2024)
- 视频: https://humanaigc.github.io/emote-portrait-alive/content/video/%E8%B5%AB%E6%9C%AC16_9.mp4
- 图片: https://humanaigc.github.io/emote-portrait-alive/content/images/framework/intro.png
- 项目主页: https://humanaigc.github.io/emote-portrait-alive/

#### Wav2Lip 唇形同步（Wav2Lip） — K R Prajwal (2020-08-23)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 平面视频, 虚拟人（脸 / 身体）
- 核心想法: 这一谱系的前身：一旦唇形能跟随任何声音，人脸就能与合成语音配对；它的唇形同步指标（LSE-C/D）在 2026 年仍被用来给虚拟人打分。
- 内容: Wav2Lip 能把任意视频中说话人的唇形重新对齐到一段新的音频上，适用于任何身份和语言，无需针对说话人训练。
- 实现方式: 基于 GAN 的唇形生成器，训练时用一个冻结的、预训练好的唇形同步专家判别器（SyncNet）惩罚不同步的口型。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2008.10010 (ACM Multimedia 2020)
- 视频: https://www.youtube.com/watch?v=0fXaDCZNOJc
- 项目主页: https://github.com/Rudrabha/Wav2Lip
- 代码: https://github.com/Rudrabha/Wav2Lip

### 照片级三维化身

Codec Avatars、高斯头部与全身化身、MetaHuman、Personas、NVIDIA ACE：可驱动的 XR 三维人物。

#### FlexAvatar++：从单张图像重建可驱动的高斯头部化身（FlexAvatar++: Reconstructing Animatable Gaussian Head Avatars from a Single Image） — Cheng Peng (2026-12-15)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 先把一张照片变成多个彼此一致的视角再做重建，就把一个欠约束的问题变成了条件良好的问题，这正是“一张自拍生成的化身”从侧面看也站得住的原因。
- 内容: FlexAvatar++ 用一张随手拍的人像，就能生成由高斯泼溅构成的可驱动三维头部化身，不需要针对每个人做优化；作者称生成的化身可以在移动设备上实时驱动。它先把这张照片扩展成同一表情的多个视角，再由前馈模型把这些视角重建成静态的高斯头部，最后由一个轻量的动态分支补上随表情变化的细节。该工作是 FlexAvatar（CVPR 2026）的期刊扩展版，由清华大学与字节跳动合作完成。项目页展示了结果与对比，代码没有发布。
- 实现方式: 一个面向重建的多视角合成器在受控相机下生成同一表情的多个视角；前馈模型把它们聚合成与 UV 对齐的潜表示，并解码出静态高斯化身；UV 空间的分支在位置图的引导下预测表情残差，用于动态高斯。训练数据混合了实拍的三维数据和生成的伪 4D 数据。
- 参数: Single image in · feed-forward, no per-subject optimization · real-time driving on mobile devices (authors' report)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2612.23969 (arXiv 2026)
- 视频: https://pengc02.github.io/flexavatarpp/assets/videos/teaser_expressions_scroll.mp4
- 图片: https://pengc02.github.io/flexavatarpp/assets/images/teaser.png
- 项目主页: https://pengc02.github.io/flexavatarpp/

#### Gen3 数字人（Gen3 Digital Humans） — Uneeq (2026-11-10)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 与渲染式（而非视频生成式）陪练进行角色扮演培训：卖点是学员还在说话时角色就有反应，这正是虚拟人行为研究长期想要的倾听行为；这些说法来自厂商，且未公布具体延迟数字。
- 内容: Gen3 是 Uneeq 渲染式三维数字人的第三代，2026-11-10 在其 Immersive Training Platform 中上线；员工在浏览器里与 AI 角色演练销售、客服和领导力对话。Uneeq 称角色现在能在学员说话的同时处理其话语，因此可以在句中被打断，并在学员说完之前就改变表情，表现力范围是上一代的十倍；35 个新的预设角色将在 2026 年底前陆续上线。
- 实现方式: Uneeq 介绍了两个自研部分：Context Streaming（专利申请中）在学员说话时即时读取其话语和情绪线索；动画系统 Synanim 把这些线索转成微表情、重心变化和声音变化。角色以光线追踪光照、全局光照和发丝级头发实时渲染，并以流媒体方式传到网页，客户也可以接入自托管的大模型。
- 能力维度: 时间响应性, 行为似真性, 情境可达性
- 视频: https://www.youtube.com/watch?v=wg_gTdPiQQI
- 图片: https://cdn.prod.website-files.com/63a5141427f93656e3af9e76/6af128d458d40ae886a06606_Uneeq%20Launches%20Gen3%20Digital%20Humans%2C%20Bringing%20Social%20Presence%20to%20Enterprise%20Training%20%20(1).png
- 项目主页: https://www.uneeq.com/blog/uneeq-launches-gen3-digital-humans

#### FiCA：从单张人像前馈即时生成高斯 Codec Avatars（FiCA） — Kim Youwang, Meta (2026-06-23)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 一张自拍在几秒内变成 Codec Avatar 级别的三维头部，把特定面孔放进 XR 场景的成本降到接近于零。
- 内容: FiCA（前馈即时高斯 Codec Avatars）只需一张随手拍的人像照片，约五秒即可生成照片级、可驱动的三维高斯头部化身，随后可实时驱动出新的表情，无需针对每个人做优化。
- 实现方式: 先用微调的 Sapiens 模型把照片展开为不完整的 UV 纹理、法线和几何图，再由 UV 空间扩散模型补全，前馈细化网络增强身份特征，最后由通用 Codec Avatar 先验把网格解码成三维高斯。
- 参数: single image · ~5 s per avatar · real-time animation
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2606.24232 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=oIW3ZooWaQw
- 项目主页: https://youwangk.github.io/FiCA.html

#### HumanNOVA：由单张图像快速生成照片级三维人体化身（HumanNOVA） — Hezhen Hu (2026-06-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 一秒内把一张照片变成全身三维人物，使按参与者或实验助手定制化身的成本低到可以每次实验都做。
- 内容: HumanNOVA（得克萨斯大学奥斯汀分校，CVPR 2026 Highlight）能在一秒内由一张照片生成一个人的照片级全身三维化身，无需针对每个人做优化。它的训练数据是 10 万个化身，来自给已绑定骨骼的资产摆出大量姿态，以及对多机位拍摄重新拟合；代码和 Colab 演示已公开。
- 实现方式: 把图像和估计出的 SMPL 人体网格编码为紧凑的 token，通过交叉注意力在一次前馈中融合成三平面（triplane）化身；训练集通过给绑定资产套用日常姿态、以及对多机位拍摄做拟合补充视角，扩充到 10 万个资产。
- 参数: <1 s per avatar · single image · 100k training assets
- 能力维度: 创作可及性, 感知真实感
- 获奖与认可: CVPR 2026 Highlight
- 论文: https://arxiv.org/abs/2606.02573 (CVPR 2026 (Highlight))
- 视频: https://www.youtube.com/watch?v=pslYhxFiALE
- 项目主页: https://humannova.github.io
- 代码: https://github.com/HumanNOVA/HumanNOVA

#### 大规模 Codec Avatars（LCA）（Large-scale Codec Avatars (LCA)） — Junxuan Li, Meta (2026-04-02)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 视频 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 把基础模型的做法（在一百万段真实视频上预训练，再用影棚数据后训练）用于三维化身，让人群多样性不再受限于采集。
- 内容: LCA 只需一次前向推理就能为几乎任何人生成高保真的全身三维化身，具备细致的面部表情和手指级控制，并能泛化到不同发型、服装和人群。
- 实现方式: 先在一百万段真实场景视频上预训练前馈高斯化身模型以获得外观与几何先验，再在精选多视角数据上后训练以提升表现力和保真度。
- 参数: 1M pretraining videos · full body · feed-forward
- 能力维度: 情境多样性, 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2604.02320 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=eqFz2GFPIkE
- 项目主页: https://junxuan-li.github.io/lca

#### Audio2Face-3D 语音驱动面部动画（Audio2Face-3D） — 英伟达 (2025-09-24)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 动作 / 动画, 虚拟人（脸 / 身体）
- 核心想法: 为游戏引擎 NPC 和 XR 智能体提供开放、可检视的“语音到面部”层，可与大模型和语音合成并行运行。
- 内容: Audio2Face-3D 可根据语音音频实时为绑定好的三维角色生成唇形同步和面部表情；NVIDIA 于 2025 年 9 月开源了模型、SDK 和训练框架，并提供 Unreal Engine 与 Maya 插件。Audio2Face-3D 微服务 2.0 版（2026 年 3 月）新增基于扩散的 Multi v3.2 模型和可选的舌部 blendshape。
- 实现方式: 神经网络（回归与扩散两种版本）把音频特征映射为面部 blendshape 或顶点动画以及情绪，属于 NVIDIA ACE 的一部分。
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2508.16401 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=-l8kjQUTfQk
- 图片: https://developer-blogs.nvidia.com/wp-content/uploads/2025/09/NVIDIA-Open-Source-Audio2Face-video-500x282.gif
- 项目主页: https://developer.nvidia.com/blog/nvidia-open-sources-audio2face-animation-model/
- 代码: https://github.com/NVIDIA/Audio2Face-3D

#### Persona 数字分身（visionOS 26）（Personas (visionOS 26)） — 苹果 (2025-06-09)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 多数 XR 用户真正接触到的第一个照片级自我化身，因此是具身远程临场研究的现实基线。
- 内容: Persona 是 Apple Vision Pro 佩戴者的三维形象：用头显快速扫描面部生成，在 FaceTime 和共享空间应用中由头显的眼部、面部和手部追踪实时驱动；visionOS 26 重新打造了 Persona，头发、皮肤、睫毛和侧脸更逼真。
- 实现方式: 由头显前置摄像头在设备端重建（Apple 在 visionOS 26 中称使用了“体积渲染”和机器学习），并由内部的眼部和面部摄像头驱动。
- 能力维度: 感知真实感, 时间响应性
- 视频: https://www.youtube.com/watch?v=81bsjbTN88g
- 项目主页: https://www.apple.com/os/visionos/

#### LHM：数秒内从单张图像重建可动画人体（LHM） — 阿里通义 (2025-03-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 任何被拍下的人，包括特定的实验助手或参与者本人，都能在几秒内成为场景中的全身三维角色。
- 内容: LHM（大型可动画人体重建模型）能在几秒内把一张全身照片变成可驱动的三维高斯化身，保留服装和面部细节，并可用从视频中提取的动作来驱动。其后继版本 LHM++ 于 2026 年 3 月开源，支持任意数量的视角输入，8 视角输入只需 8 GB 显存。
- 实现方式: 多模态 Transformer 用注意力编码人体位置特征和图像特征，并加入头部特征金字塔以保留面部身份，一次前馈即可预测标准姿态下的三维高斯，再通过基于 SMPL-X 的蒙皮驱动。
- 参数: single image → animatable 3D Gaussian human in seconds · LHM++ (open-sourced 2026-03): any-view input, 8 views on 8 GB GPU
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2503.10625 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=tivEpz_yiEo
- 项目主页: https://aigc3d.github.io/projects/LHM/
- 代码: https://github.com/aigc3d/LHM

#### LAM 大型化身模型（LAM (Large Avatar Model)） — 阿里通义 (2025-02-25)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 单图生成、成本低到能在浏览器里运行的三维头部，让具身智能体无需 GPU 推流也能部署。
- 内容: LAM 只需一张照片、一次前向推理就能生成可驱动的三维高斯头部，可在手机和 WebGL 中实时运行；阿里巴巴还把它与音频驱动动画结合用于聊天虚拟人。
- 实现方式: 以 FLAME 规范点为查询、与多尺度图像特征交互的 Transformer 预测规范空间中的高斯属性，再用标准线性混合蒙皮和修正 blendshape 驱动。
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2502.17796 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=FrfE3RYSKhk
- 项目主页: https://aigc3d.github.io/projects/LAM/
- 代码: https://github.com/aigc3d/LAM

#### URAvatar：通用可重光照高斯化身（URAvatar） — Junxuan Li, Meta (2024-10-31)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 把 Codec Avatar 的质量从采集影棚带到手机上，这一步让研究可以使用参与者自己的脸。
- 内容: URAvatar 只需一次手机扫描就能生成可重光照、可驱动的照片级头部化身；它利用从数百名影棚采集者身上学到的通用先验，并能在新光照下实时渲染。
- 实现方式: 在多视角、多光照采集数据上训练通用的可重光照高斯化身先验；手机扫描通过逆向渲染对先验进行拟合与微调。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2410.24223 (SIGGRAPH Asia 2024)
- 视频: https://junxuan-li.github.io/urgca-website/static/videos/ica-driving-video_crop.mp4
- 图片: https://junxuan-li.github.io/urgca-website/static/images/overview.png
- 项目主页: https://junxuan-li.github.io/urgca-website/

#### 可重光照高斯 Codec Avatars（Relightable Gaussian Codec Avatars） — Shunsuke Saito, Meta (2023-12-06)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 光照一致是可信度的一部分：无视房间光线的脸看起来就像贴上去的。
- 内容: 可重光照高斯 Codec Avatars 能在任意光照下实时渲染可驱动的三维头部，包括单根发丝、皮肤毛孔和眼睛反光，使化身与所处场景的光照一致。
- 实现方式: 把三维高斯附着在可变形头部模型上，学习辐射传输（漫反射球谐与球面高斯镜面反射），再加上显式的眼睛模型，在光场舞台多视角采集数据上训练。
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2312.03704 (CVPR 2024 (Oral))
- 视频: https://shunsukesaito.github.io/rgca/static/videos/full_video.mp4
- 图片: https://shunsukesaito.github.io/rgca/static/images/overview.png
- 项目主页: https://shunsukesaito.github.io/rgca/

#### GaussianAvatars：绑定三维高斯的照片级头部化身（GaussianAvatars） — Shenhan Qian (2023-12-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 把高斯绑定到标准人脸模型上，让高斯化身可以用游戏和追踪器已在使用的参数来驱动。
- 内容: GaussianAvatars 把三维高斯绑定到 FLAME 人脸网格上，从多视角视频中构建照片级三维头部，可用新的表情和姿态重新驱动，并能从任意视角实时渲染。
- 实现方式: 三维高斯挂接在 FLAME 网格三角形上并随之运动，致密化时继承绑定关系，在多视角视频上与 FLAME 参数联合优化。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2312.02069 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=lVEY78RwU_I
- 项目主页: https://shenhanqian.github.io/gaussian-avatars
- 代码: https://github.com/ShenhanQian/GaussianAvatars

#### MetaHuman Animator — Epic Games (2023-06-15)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 视频, 身体、面部与视线追踪 → 输出: 动作 / 动画, 虚拟人（脸 / 身体）
- 核心想法: 人人可用的表演捕捉，一条“人工制作但基于真实录制”的可信虚拟人行为路线。
- 内容: MetaHuman Animator 能在几分钟内把用 iPhone 或立体头戴相机拍摄的演员表演，转换为任意 MetaHuman 上的高保真面部动画；后续版本支持仅用网络摄像头或仅用音频生成动画，Unreal Engine 5.8（2026）又加入了用单个网络摄像头或手机摄像头对单名演员做无标记身体捕捉的功能。
- 实现方式: 4D 求解器先用少量帧拟合出该演员的 MetaHuman 身份，再追踪采集的视频与深度，把表演迁移到标准面部绑定上。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=bIGnx2jvrbg
- 项目主页: https://www.metahuman.com/

#### MetaHuman Creator — Epic Games (2021-02-10)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 场景规格、代码与规则, 多视角拍摄 / 扫描 → 输出: 虚拟人（脸 / 身体）, 网格 / 三维资产
- 核心想法: 非生成式的基线：人工制作、完整绑定、可控，每个参数都能记录；在可控性上，生成式虚拟人仍难以企及。
- 内容: MetaHuman Creator 让任何人通过混合扫描人脸并调整皮肤、头发和体型，在几分钟内设计出逼真且完整绑定的数字人，可直接在 Unreal Engine 中驱动；自 Unreal Engine 5.6（2025）起，它在引擎内运行并接受网格或扫描输入。MetaHuman 5.8（2026 年 6 月）可把任意拓扑的全身网格转换为 MetaHuman，支持数百到数千个实时角色的人群，并以 MIT 协议开源 RigLogic 与 DNA 库（OpenRigLogic）。
- 实现方式: 在扫描人脸与身体数据库（来自 3Lateral 和 Cubic Motion）上做参数化混合，配有标准面部绑定和用于实时渲染的多级细节（LOD）。
- 能力维度: 创作可及性, 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=OeUBATSJSr0
- 项目主页: https://www.metahuman.com/

#### Codec Avatars 照片级远程临场化身（Codec Avatars） — Meta (2019-03)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 多视角拍摄 / 扫描 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 确立了后来的高斯化身、手机扫描化身和前馈化身所追赶的目标：像编解码器一样编码、传输、解码一张脸的远程临场。
- 内容: Codec Avatars 是 Meta 为真人打造的照片级三维化身：在多相机影棚中采集，由 VR 头显内部的摄像头实时驱动，让戴着头显的两个人能看到对方的三维面孔。最著名的公开演示是 2023 年 Lex Fridman 与扎克伯格完全通过 Codec Avatars 进行的访谈。
- 实现方式: 深度外观模型（变分自编码器）从影棚采集数据中学习个人专属的面部几何与视角相关纹理的隐编码；头显摄像头实时回归该编码，再由解码器渲染。
- 能力维度: 感知真实感, 时间响应性
- 论文: https://doi.org/10.1145/3197517.3201401 (ACM TOG (SIGGRAPH 2018))
- 视频: https://www.youtube.com/watch?v=MVYrJJNdrEg
- 项目主页: https://tech.facebook.com/reality-labs/2019/3/codec-avatars-facebook-reality-labs/

### 倾听、手势与双人互动行为

建模两人之间的回应信号、视线、手势与轮流发言。

#### ELLSA 2：语音、表情与手势的全双工交互（ELLSA 2） — Siyin Wang, 字节跳动 Seed (2026-10-15)
- 类型: 研究演示 · 时序: 全双工 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 语音与音频 → 输出: 语音 / 声音, 动作 / 动画, 对话 / 文本
- 核心想法: 让倾听行为与语音共用同一条全双工时钟，角色在决定接话之前就能用身体对参与者正在说的话作出反应。
- 内容: ELLSA 2 是一个端到端全双工对话模型，能同时听和说，并为三维角色流式生成上半身手势、手部动作和面部表情，包括在不说话时点头、微笑，以及根据对话内容选择有意义的手势。评测采用人工核验的测试集，涵盖附和、话语重叠与打断；截至 2026 年 10 月，已以 Apache 2.0 协议发布数据处理流程、评测代码、测试集和独立的流式手势-表情生成器，完整的联合模型尚未发布。
- 实现方式: 一个属于 SALMONN-omni 系列的全双工语音对话主干，将分开的倾听与说话隐藏状态以及双方的预训练声学特征输入一个自回归分块合成器，每 0.8 秒输出 SMPL-H 上半身、手部、FLAME 表情和口型编码；上下文语义调用与模板引导分别决定何时以及如何做出语义手势，训练数据整理自 Seamless Interaction。
- 参数: gesture/expression codes every 0.8 s · test set 138 clips (67 full-duplex, 71 semantic) · Apache 2.0
- 能力维度: 行为似真性, 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2610.21452 (arXiv 2026)
- 图片: https://raw.githubusercontent.com/bytedance/SALMONN/ELLSA2/code/assets/paper/architecture.png https://arxiv.org/html/2610.21452v1/seg_1.png
- 项目主页: https://github.com/bytedance/SALMONN/tree/ELLSA2
- 代码: https://huggingface.co/tsinghua-ee/ELLSA2

#### GLARE：生成做出恰当反应的倾听头像（GLARE） — Zikai Liao (2026-09-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 把倾听行为看作带有时间点的离散、可标注反应，这正是行为编码本来就采用的形式。
- 内容: GLARE 在两人对话中生成倾听者的面部，并决定何时、以何种方式反应：点头、摇头、微笑、大笑、皱眉或表现惊讶。它附带约 147 小时的说话者-倾听者配对视频，含 64,557 条事件级反应标注，以及衡量反应是否恰当（而不只是画面是否逼真）的指标。
- 实现方式: 一个流匹配 Transformer 根据说话者音频驱动参考人像，以 Qwen2-Audio 提取的韵律特征为条件，并在从 RealTalk 与 Seamless Interaction 整理出的片段上用时序反应损失训练。
- 参数: ~147 h paired speaker-listener video · 64,557 reaction annotations · 6 reaction types
- 能力维度: 行为似真性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2609.40317 (NeurIPS 2026)
- 图片: https://raw.githubusercontent.com/lzk901372/glare/main/overview.png
- 项目主页: https://github.com/lzk901372/glare
- 代码: https://github.com/lzk901372/glare

#### Motion-Omni：端到端联合生成语音与全身动作的语音对话模型（Motion-Omni） — Chengqian Ma (2026-08-28)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音, 动作 / 动画, 对话 / 文本
- 核心想法: 当肢体语言出自选择措辞的同一个模型，手势就能表达级联系统无从得知的信息，例如对它自己决定强调的词加以强调。
- 内容: Motion-Omni 是一个语音对话模型：对口头提问，它在用语音作答的同时，从同一组隐藏状态直接生成面部表情以及手部、上半身和下半身动作，因此三维角色的手势与说话内容一同产生，而不是在语音生成完后再由另一个模型补上。模型代码、训练方案和数据已开源；截至 2026 年 10 月，权重仍在准备中。
- 实现方式: 一个基于大语言模型的语音对话模型，语音生成器和动作生成器读取同一组隐藏状态，在语音与动作两个目标上联合训练；作者发现若冻结语音通路，动作就会与语音错位。
- 能力维度: 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2609.04250 (arXiv 2026)
- 视频: https://step-out.github.io/Motion-Omni-Page/videos/demo1_feedback_to_interns.mp4
- 图片: https://step-out.github.io/Motion-Omni-Page/assets/architecture.png
- 项目主页: https://step-out.github.io/Motion-Omni-Page/
- 代码: https://github.com/step-out/Motion-Omni

#### Sparrow-2 轮流发言模型（Sparrow-2） — Tavus (2026-08-27)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 语音与音频 → 输出: 智能体行为与动作
- 核心想法: 对话时机如今是有专门基准的可测量模型输出，这让回应延迟成为实验可以设定的变量。
- 内容: Sparrow-2 是 Tavus 的轮流发言模型：它每 10 ms 判断一次语音或视频智能体应该听、等还是说，能区分思考中的停顿与话轮结束，也能区分真正的打断与背景噪声。Tavus 称它在 TurnBench 基准上的话轮结束检测（召回率 92.4%）和打断检测（召回率 97.4%）均排名第一。
- 实现方式: 一个基于整体音频场景（说话意图、韵律、环境）的流式声学-语义模型，取代静音计时与 VAD 端点检测；前代为 Sparrow-0（2025）和 Sparrow-1（2026 年 1 月）。
- 参数: 10 ms decision frame · TurnBench end-of-turn recall 92.4% · interruption recall 97.4%
- 能力维度: 时间响应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=E7MjlfJQkJM
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db147f/6a8ff14fd7938137631903b7_download%20(2).avif
- 项目主页: https://www.tavus.io/blog/sparrow-2
- API 文档: https://docs.tavus.io

#### 倾听重要吗？AI 分身中的附和与点头（Does Listening Matter? Backchanneling and Nodding in an AI Clone） — Koji Inoue (2026-08-20)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 动作 / 动画
- 核心想法: 证据表明，分身的逼真度也包括它如何倾听：即使声音和内容不变，附和与点头也会改变人们感受到的临场感。
- 内容: 京都大学与 Sony CSL 的一项被试内研究（N=35）：参与者与一位真实研究者的 AI 分身（克隆声音、大模型回复）交谈，对比在其说话时有无实时预测的语言附和与点头。加入倾听行为后，分身被评为更专注、更像在与真人交谈，共在感也更强。
- 实现方式: 采用 AB/BA 平衡的被试内设计，比较有无倾听行为的 AI 分身；倾听行为由基于 Voice Activity Projection 的实时模型驱动，预测附和时机以及点头的时机和运动参数（Kato 等，ICMI 2026）。
- 参数: N=35 · within-subjects
- 能力维度: 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2608.19527 (ICMI 2026 (Late-Breaking Results))
- 图片: https://arxiv.org/html/2608.19527v1/interface-crop.png https://arxiv.org/html/2608.19527v1/system-crop.png
- 项目主页: https://arxiv.org/abs/2608.19527
- 代码: https://github.com/MaAI-Kyoto/MaAI

#### STEER：可调控的双人对话头部化身（STEER） — Kartik Teotia (2026-07-26)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 身体、面部与视线追踪, 文字提示 → 输出: 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 视线和点头成为实验者可以设定和记录的自变量，而不是音频的副产品。
- 内容: STEER 在两人对话中驱动一个三维头部化身，并让使用者调控它如何倾听和反应：注视或回避目光、头部动作的节奏以及情绪都是可同时编辑的显式控制量；它还提供可与真人实时对话的交互界面。
- 实现方式: 一个因果流匹配动作先验，根据对方的动作与音频以及目标人物自己的音频，生成目标人物 61 维 FLAME 状态（表情、下颌、颈部、眼球转动、眼睑）；视线、头部节奏和情绪控制量来自双人对话语料，由新的追踪与标注流程逐帧标注；推理代码已开源。
- 能力维度: 实验控制, 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2607.23840 (SIGGRAPH Asia 2026)
- 视频: https://kartik-teotia.github.io/STEER/assets/videos/hero-control-with-input.mp4
- 图片: https://kartik-teotia.github.io/STEER/assets/images/og.png
- 项目主页: https://kartik-teotia.github.io/STEER/
- 代码: https://github.com/Kartik-Teotia/STEER

#### DyaPlex：面向双人互动的全双工语音-动作模型（DyaPlex） — Koki Nagano, 英伟达 (2026-06-02)
- 类型: 研究演示 · 时序: 全双工 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 语音 / 声音, 动作 / 动画
- 核心想法: 语音、倾听行为和手势出自同一个能感知对方身体的全双工模型，虚拟对话者因此能在参与者还在说话时点头或模仿其动作。
- 内容: DyaPlex（英伟达与香港科技大学，NeurIPS 2026）是一个流式模型，在听和看对方的同时说话和做动作：它根据对方的语音和身体动作生成智能体自己的语音和身体动作，包括点头之类的视觉回应信号和手势模仿。英伟达展示了用它驱动虚拟智能体和机器人，以及生成合成的双人对话数据。
- 实现方式: 双塔 Transformer 保留一个冻结的全双工语音模型（PersonaPlex，可重叠说话并发出回应信号），再加上一个可训练的因果动作塔，对双方的 RVQ-VAE 动作 token 建模；通过双人 token 交织和时间对齐的语音-动作 RoPE 与语音对齐；在 Meta 的 Seamless Interaction 数据集（4000 小时）上训练。
- 参数: 4,000 h of dyadic training data · streaming, causal · speech + body motion
- 能力维度: 时间响应性, 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2606.03874 (NeurIPS 2026)
- 视频: https://www.youtube.com/watch?v=Ls9l6daowyE
- 项目主页: https://research.nvidia.com/labs/amri/projects/DyaPlex/

#### VideoFDB 全双工视听对话基准（VideoFDB） — 英伟达 (2026-05-28)
- 类型: 数据集 / 基准 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 视频, 语音与音频 → 输出: 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 为全双工虚拟人提供带有人类参照分数的共同标尺，让各家厂商的说法可以相互比较。
- 内容: VideoFDB 是第一个评测全双工“视听到视听”对话智能体的基准：包含来自真实视频通话、由专家标注的 237 段双人片段，覆盖 11 种非语言互动动态；分别对感知（智能体能否读懂当下）和生成（能否以恰当的语音、视线和表情回应）打分，并设有公开排行榜。
- 实现方式: 从自然视频通话中截取片段，按区分感知与生成行为的分类体系标注，再由基于评分细则的语言模型评审，从流畅度、情绪匹配、非语言契合度和时机等维度打分。
- 参数: 237 clips · 11 nonverbal dynamics · human reference 3.92
- 能力维度: 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2605.30256 (arXiv 2026)
- 图片: https://research.nvidia.com/labs/amri/projects/video-fdb/og/videofdb-sunburst.png
- 项目主页: https://research.nvidia.com/labs/amri/projects/video-fdb/
- 代码: https://huggingface.co/datasets/nvidia/video-full-duplex-benchmark

#### EmbodiedHead：面向对话智能体的实时倾听与说话头像（EmbodiedHead） — Yu Zhang (2026-04-19)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: “正在倾听”是脸部必须显式表达的状态；否则虚拟人要么跟着用户的话动嘴，要么在对方说话时僵住。
- 内容: EmbodiedHead 为大模型语音智能体提供一个既会说也会听的实时头部虚拟人：用户说话时它闭着嘴做出反应，大模型回复时它对口型说话；两种状态在单路音频流中切换，不需要预知对方接下来会说什么。
- 实现方式: 一个最少四步采样的整流流扩散 Transformer，以参考图、动作幅度和逐帧的倾听/说话状态为条件生成人脸模型系数；流式音频调度器合并用户与大模型的音频作为输入，再由可微渲染器生成画面。
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2604.17211 (ECCV 2026)
- 视频: https://www.youtube.com/watch?v=rHMcwFDAh-Y
- 项目主页: https://vpx-ecnu.github.io/EmbodiedHead-Website/

#### AgentHands：为 XR 中空间锚定的智能体对话生成交互式手势（AgentHands） — Ziyi Liu, 谷歌, Ruofei Du (2026-04-13)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 透视画面与实时环境, 身体、面部与视线追踪 → 输出: 动作 / 动画, 语音 / 声音, 对话 / 文本
- 核心想法: 非语言行为可以锚定在参与者所处的真实房间里：智能体说“这个”的那一刻，手势正好落在实物上。
- 内容: AgentHands 是 Google XR 的研究原型：头显中的语音智能体获得一双虚拟手，能随着话语指向、描摹和演示用户身边的真实物体（例如勾勒兰花的气生根，或在高温的 3D 打印机喷嘴上加一道警示光晕）。在一项被试内研究（N=12）中，与台词相同的纯语音条件相比，参与者明显更容易找到所指物体、理解方向和需要做的动作。
- 实现方式: 先借助眼动和场景重建把物体登记为三维包围盒；大模型在回复中插入与触发词绑定的 GestureEvent（惯用手、手势、空间性、时间动态、交互性、视觉效果），头显端解析器依据语音合成的逐词时间戳，从手势库中同步播放这些手部动作。系统设计基于一项面向 XR 与手势专家的形成性研究。
- 参数: N=12 within-subjects · 2 tasks (orchid care, 3D printer) · 6-dimension gesture taxonomy
- 能力维度: 情境可达性, 行为似真性, 反应性
- 论文: https://doi.org/10.1145/3772318.3790938 (CHI 2026)
- 视频: https://storage.googleapis.com/gweb-research2023-media/media/AgentHands1_Demo.mp4
- 图片: https://storage.googleapis.com/gweb-research2023-media/images/HO_previewImage1.width-800.format-jpeg.jpg
- 项目主页: https://research.google/blog/agenthands-generating-interactive-hand-gestures-for-spatially-grounded-agent-conversations-in-xr/

#### Raven-1 多模态感知模型（Raven-1） — Tavus (2026-02-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 视频, 语音与音频 → 输出: 对话 / 文本, 智能体行为与动作
- 核心想法: 对人的感知成为一个可单独替换的模型，其输出可以记录下来，作为智能体“看到了什么”的日志。
- 内容: Raven-1 是 Tavus 用于实时对话的多模态感知模型：它把用户的语气、面部表情、视线、姿态和迟疑融合成持续更新的自然语言描述供智能体的大模型读取，于是语气平淡的“还行”和愉快的“还行”会得到不同的回应。Raven-2（2026-10-23，需手动启用）处理摄像头和屏幕画面的速度约为原来的三倍，并保留通话中所见内容的可检索记录，智能体因此可以提到已经不在画面中的东西，还能在用户沉默时主动说出它看到的情况。
- 实现方式: 统一的视听融合，输出大模型可读的描述而非情绪标签，并滚动更新，使上下文的滞后不超过约 300 ms。
- 参数: audio descriptions <100 ms · context ≤300 ms stale · pipeline <600 ms
- 能力维度: 反应性, 时间响应性
- 视频: https://www.youtube.com/watch?v=GH9-EmgtABw
- 图片: https://cdn.prod.website-files.com/68c8e57d6e512b9573db147f/698ac479d3b6b3e85ef6cb96_processed-image%20(97).avif
- 项目主页: https://www.tavus.io/blog/raven-1-bringing-emotional-intelligence-to-artificial-intelligence
- API 文档: https://docs.tavus.io

#### Avatar Forcing：实时交互头部虚拟人（Avatar Forcing） — Taekyung Ki (2026-01-02)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 以用户的动作（而不只是音频）为条件，让人像虚拟人能对参与者不说话时的行为作出反应。
- 内容: Avatar Forcing 驱动的头部虚拟人能实时回应用户的声音和可见行为（说话、点头、笑声）以及它自己的语音，在单个 GPU 上延迟约 500 ms。
- 实现方式: 在动作隐空间上做 diffusion forcing，以因果方式实时接收用户音频与动作等多模态条件；并用去掉用户条件的样本作为负例做偏好优化。
- 参数: ~500 ms latency · single H100 (14 GB) · 6.8× faster than baseline
- 能力维度: 反应性, 时间响应性
- 论文: https://arxiv.org/abs/2601.00664 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=TARPGnJ8GW4
- 项目主页: https://taekyungki.github.io/AvatarForcing/
- 代码: https://github.com/TaekyungKi/AvatarForcing

#### Seamless Interaction 双人互动数据集与模型（Seamless Interaction） — Meta (2025-06-27)
- 类型: 数据集 / 基准 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 动作 / 动画, 虚拟人（脸 / 身体）
- 核心想法: 开放的大规模双人互动数据是全双工虚拟人训练和评测的基础；2026 年的 GENEA 手势生成挑战赛就建立在它之上。
- 内容: Seamless Interaction 是 Meta FAIR 发布的数据集，包含 4000 多名参与者超过 4000 小时的面对面对话，并附带双人动作模型：根据双方音频和对方的视觉行为生成说话者的面部表情与手势，可用于二维视频或三维 Codec Avatars。
- 实现方式: 多机位录制自然对话与即兴表演的双人会话；基于扩散的视听双人动作模型可控制情绪与表现力，也可由大模型生成的语音驱动。
- 参数: 4,000+ hours · 4,000+ participants
- 能力维度: 行为似真性, 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2506.22554 (arXiv 2025)
- 图片: https://raw.githubusercontent.com/facebookresearch/seamless_interaction/main/assets/banner.gif
- 项目主页: https://ai.meta.com/research/seamless-interaction/
- 代码: https://github.com/facebookresearch/seamless_interaction

#### INFP：双人对话中的交互式头部生成（INFP） — 字节跳动 Seed (2024-12-05)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 语音与音频, 图像 → 输出: 虚拟人（脸 / 身体）
- 核心想法: 去掉了多数说话头像需要的“现在说 / 现在听”手动切换，这是自然轮流发言的前提。
- 内容: INFP 根据对话双方的音频驱动一张人像，在说话和倾听之间自动切换，在对方说话时呈现点头、视线和表情等反应。
- 实现方式: 第一阶段从真实对话视频中学习低维动作隐空间（头部模仿）；第二阶段用去噪模型把双轨音频映射到这些隐变量；训练数据为新构建的双人对话数据集 DyConv。
- 能力维度: 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2412.04037 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=6exuYJ393LI
- 图片: https://grisoon.github.io/INFP/static/images/task-v3.png
- 项目主页: https://grisoon.github.io/INFP/

#### Audio2Photoreal：从音频到照片级对话化身（Audio2Photoreal） — Evonne Ng, Meta (2024-01-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 说明照片级渲染会暴露火柴人看不出的细微手势错误，所以行为与外观必须一起评估。
- 内容: Audio2Photoreal 把两人对话的音频转换成照片级三维化身的面部、身体和手势动作（包括倾听时的行为），并用 Meta 的 Codec Avatars 渲染。
- 实现方式: 先由 VQ-Transformer 预测引导姿态，再由扩散模型补全身体动作，另一个以音频为条件的扩散模型生成面部编码；训练数据为新采集的多视角对话数据集。
- 能力维度: 行为似真性, 感知真实感
- 论文: https://arxiv.org/abs/2401.01885 (arXiv 2024)
- 视频: https://www.youtube.com/watch?v=Y0GMaMtUynQ
- 项目主页: https://people.eecs.berkeley.edu/~evonne_ng/projects/audio2photoreal/
- 代码: https://github.com/facebookresearch/audio2photoreal

#### 学会倾听：非确定性双人面部动作建模（Learning to Listen） — Evonne Ng (2022-04-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 动作 / 动画, 虚拟人（脸 / 身体）
- 核心想法: 把倾听当作一种非确定的、可生成的行为，补上了对话虚拟人缺失的另一半。
- 内容: Learning to Listen 根据说话者的话语、声音和面部，生成倾听者的面部反应（点头、微笑、皱眉），并能为同一段发言生成多种合理的倾听反应。
- 实现方式: 用 VQ-VAE 码本表示倾听者动作，再用 Transformer 根据说话者的多模态输入自回归地预测倾听者编码，训练数据为真实场景中的双人访谈视频。
- 能力维度: 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2204.08451 (CVPR 2022)
- 视频: https://www.youtube.com/watch?v=3CSlKZ5T6DU
- 项目主页: https://evonneng.github.io/learning2listen/
- 代码: https://github.com/evonneng/learning2listen

## 语音、声音与空间音频

视听沉浸中“听”的一半：可以被打断的全双工语音模型、富有表现力的声音、生成的音效与音乐，以及空间音频。

### 全双工语音与语音智能体

边说边听的语音到语音模型：Moshi、Sesame、GPT realtime、Gemini Live、Hume EVI……

#### GPT-Live-1.2 — OpenAI (2026-12-18)
- 类型: 模型 · 时序: 全双工 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 给全双工语音加上“看”的能力：模型一边听说一边跟随摄像头或屏幕，可以在事情进行的当下给出指导，而不是等用户发来一张照片之后。
- 内容: OpenAI 的第二代全双工语音模型，2026 年 12 月 18 日发布。GPT-Live-1.2 在 GPT-Live-1 边听边说的基础上加入了实时视频：对话进行时，它可以同时看手机摄像头或用户共享的手机屏幕。它是 ChatGPT 付费套餐（Plus、Pro、Business 和 Enterprise）的默认语音模型，也用于 Codex 的语音功能；免费版和 Go 用户使用较小的 GPT-Live-1.2 Quip，开发者可通过 API 调用。OpenAI 称它在五项视频基准中的四项上排名第一或并列第一，在五项语音基准中的四项上排名第一；同时列出了局限：可能漏看快速动作、读错小字，或把跳过的步骤说成已经完成。
- 实现方式: 在 GPT-Live-1 的全双工音频模型基础上，把来自摄像头或共享屏幕的实时视频作为连续输入加入。API 中新增的 speech_eagerness 参数用来设定模型回应的快慢：调高适合快速的一来一往，调低则给用户留出停顿和思考的时间。ChatGPT 提供 11 种语言的 41 种声音，API 提供 40 种声音。OpenAI 随模型发布了系统卡。
- 参数: Live video and screen sharing on iOS and Android · 41 voices in 11 languages (ChatGPT), 40 API voices · speech_eagerness parameter · GPT-Live-1.2 Quip for Free and Go
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=gTyzGrtjL8Y
- 图片: https://images.ctfassets.net/kftzwdyauwt9/6ovMGFKAgBbIuf1Mm3ScD0/1df26d1f3c8dad304b3451ec3dee6e3f/chatgpt-voice-cup-social.png?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/introducing-gpt-live-1-2/
- API 文档: https://developers.openai.com/api/docs/guides/live

#### Inkling Interaction — Thinking Machines Lab (2026-12-17)
- 类型: 模型 · 时序: 全双工 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 让交互成为模型的原生方式，而不是套在聊天模型外面的一层：感知和说话以很小的时间步一起推进，耗时的工作放到分支里做，对话不必停顿。
- 内容: Thinking Machines Lab 首个向公众开放的交互模型，2026 年 12 月 17 日发布；该实验室曾在 5 月以研究预览的形式介绍过这一思路。Inkling Interaction 始终在线：同时跟随语音、摄像头和屏幕，并以 200 毫秒为一步用语音回应。说话的同时，它可以分出一个分支去调用工具或较慢的后端模型，再把结果并回对话。该实验室称，模型单独运行时在 Artificial Analysis 语音到语音指数上得 86.9 分，搭配 Inkling 2 后端为 87.4 分，首段音频延迟 0.55 秒。在线试用平台已开放，Interaction API 需排队申请，目前先向设计合作伙伴提供。
- 实现方式: 模型属于 Inkling 2 系列（总参数约 4100 亿，激活参数约 116 亿），视觉特征来自 Perception Encoder，音频采用 10 Hz 的 dMel 表示，以 200 毫秒为一个微话轮：每次读入两个音频 token，输出两个。基于分叉的并行解码让一个分支去调用工具或后端会话，再合并回来。该实验室称，全双工预训练数据为 4000 亿 token，中期训练为 5000 亿 token。
- 参数: 200 ms micro-turns · about 410B total / 11.6B active parameters · time to first audio 0.55 s · Artificial Analysis Speech-to-Speech Index 86.9 (87.4 with Inkling 2 backend), developer-reported
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=fB_W1gU6L-4
- 图片: https://thinkingmachines.ai/news/inkling-interaction/images/cover-social.jpg
- 项目主页: https://thinkingmachines.ai/news/inkling-interaction/

#### Muse Realtime Voice — Meta (2026-12-17)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 让负责说话的模型保持轻快，把重活委托出去：语音立刻作答，更大的模型或开发者的智能体在后台工作，低廉的小时价格和有分量的回答因此可以兼得。
- 内容: Meta 面向语音智能体的语音到语音模型，2026 年 12 月 17 日向开发者开放；Muse 应用中的语音和 Muse Realtime Avatar 此前已在使用它。模型先做一步简短的“快思考”，在几百毫秒内开口回答；较费时的任务则在后台交给 Muse 文本模型或开发者自己的智能体，对话不中断。Meta 称，搭配 Muse Ember 1.0 Max 时，它在 Artificial Analysis 语音到语音指数上得 87 分，每小时输入音频的成本为 1.41 美元。模型提供 200 多种声音，可通过 Meta Model API、LiveKit 和 Pipecat 使用。
- 实现方式: 这个语音到语音模型在开口前先做一步简短推理，并可异步委托 Muse 文本模型或外部智能体，等结果返回后再说出来。训练覆盖 70 多种语言，其中 11 种经 Meta 验证。在 Meta 的评测配置中，价格为每小时语音 1.20 美元，另加被委托模型约 0.21 美元的 token 费用。
- 参数: $1.41 per hour of input audio with Muse Ember 1.0 Max ($1.20 voice + $0.21 tokens) · Artificial Analysis Speech-to-Speech Index 87 (Meta-reported) · 200+ voices · 11 verified languages of 70+ trained · Meta Model API, LiveKit, Pipecat
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=289AJWWmsw8
- 图片: https://research.meta.ai/articles/muse-realtime-voice/social/muse-realtime-voice-social-v2.webp
- 项目主页: https://research.meta.ai/blog/muse-realtime-voice
- API 文档: https://dev.meta.ai/docs/muse-realtime-voice

#### Gemini Live Duplex 1 and Gemini Live 1 — 谷歌 DeepMind, 谷歌 (2026-12-16)
- 类型: 模型 · 时序: 全双工 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把对话当作一条连续的流，而不是一轮一轮的问答：麦克风、摄像头和模型自己的声音共用一条时间线，说话时也不会停止倾听。
- 内容: Google 的第一个全双工语音模型，2026 年 12 月 16 日与 Gemini Live 1 一同发布。Gemini Live Duplex 1 可以同时听、看实时视频并说话：会用“嗯”之类的短促回应表示在听，用户只是随声附和时不会停下，也能主动插话。它目前主要支持英语，提供 2000 多种声音；据 Google 称，在 Full-Duplex-Bench v1.5 上平均得分 88.4%，发布时在 Artificial Analysis 语音到语音指数上排名第一。同时发布的 Gemini Live 1 是轮流对话的版本，支持 70 多种语言，已用于 Gemini 应用。两者都可在 Google AI Studio 和 Live Interactions API 中使用，生成的音频全部带有 SynthID 水印。
- 实现方式: 据 Google 介绍，模型把传入的音频、实时视频和自己的语音编织成一条连续的流，其底座与 Gemini 4 Live 共用并做了升级。随模型一起发布的还有用于评测实时视听对话的 LiveAV-Bench。在 API 中两个模型分别为 gemini-live-duplex-1 和 gemini-live-1，并支持隐式上下文缓存，缓存的输入可享 95% 折扣；Google 称 Gemini Live 1 在 Tau-Bench 3.0 Voice 上得分 88.0%，此前为 79.2%。
- 参数: Full-Duplex-Bench v1.5 88.4% average (Google-reported) · first on the Artificial Analysis Speech-to-Speech Index at launch · 2,000+ voices, mainly English · Gemini Live 1: 70+ languages, Tau-Bench 3.0 Voice 88.0% · SynthID on all audio
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=fUG4HaMqnek
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-live-duplex-1-and-gemini-live-1-bundle.width-1300_xoCI79j.png
- 项目主页: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/
- API 文档: https://aistudio.google.com/docs/live-api/live-interactions

#### Realtime1-Mini — Fish Audio (2026-12-14)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 对话 / 文本, 语音 / 声音
- 核心想法: 把电话级语音智能体拆成两个开放模型：一个负责理解与决策，一个负责把握说话时机，实验室可以自己部署并固定“听和想”的这一半。
- 内容: Fish Audio 全双工语音智能体的开放权重核心，2026 年 12 月 14 日发布。Realtime1-Mini-Thinker 直接听来电者的原始音频并进行推理，输出要说的话或一次工具调用；另一个轮次检测模型 Fish Audio ATD 每 320 毫秒判断一次：该回答、在对方“嗯嗯”时继续说，还是因被打断而停下。开源版本输出的是文本，需要搭配流式语音合成模型才能出声；Fish Audio 的托管服务用自家的 Live 3 模型发声，据该公司称在 Artificial Analysis 语音到语音指数上得 84.9 分，在 23 个系统中排第五。
- 实现方式: 把预训练音频编码器改造成因果流式编码器（每秒 13 个 token），接入一个 350 亿参数、每个 token 激活 30 亿参数的混合线性注意力混合专家语言模型；训练依次为音频-文本中期训练、监督微调和三个阶段的强化学习，最后一个阶段在带有打断的模拟嘈杂电话上进行。ATD（6 亿参数编码器加 40 亿参数主干）把每 320 毫秒的音频片段标成八种轮次标记之一。
- 参数: 35B total / 3B active · turn detection every 320 ms · time to first token 77–85 ms on 1× B200 (developer-reported) · turn detection tested in 10 languages · Fish Audio Community License v1.1
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2612.21664 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=ZeJdTK6iPks
- 图片: https://public-platform.r2.fish.audio/media/blog-images/e66c9cdcc4ec49c78a548dac3e31be69
- 项目主页: https://fish.audio/blog/fish-audio-realtime1-mini/
- API 文档: https://docs.fish.audio/
- 代码: https://github.com/fishaudio/fish-realtime

#### Gemini 4 Live 与 Gemini 4 Live Translate（Gemini 4 Live and Gemini 4 Live Translate） — 谷歌 DeepMind, 谷歌 (2026-12-02)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 回应时间落在人类对话换手的间隙之内，并且边办事边说话，让情境中的语音角色不再像一个查询框；这些数字来自 Google 自己，而模型仍是轮流发言，不会与用户同时说话。
- 内容: Google 于 2026 年 12 月 2 日发布的实时语音模型。Gemini 4 Live 在用户说完约 0.39 秒后开始回应，可以观看实时摄像头画面并主动开口（主动视频），在后台执行工具调用的同时先口头应答，并向开发者提供 2000 多种预设音色和自定义声音复制。Gemini 4 Live Translate 支持 70 多种语言的语音到语音翻译，不到两秒即可开始输出。两个模型正在 Google AI Studio、Gemini Live API、Gemini 应用、搜索、翻译和 Meet 中陆续上线，并将用于 12 月 10 日发售的 Google 智能眼镜。
- 实现方式: 原生音频模型，思考等级可调：低等级用于快速应答，高等级用于多步工具调用，其间模型先回应用户并继续对话，调用在后台并行完成；输出音频带有 SynthID 水印。
- 参数: 0.39 s time to first audio, over 3× faster than Gemini 3.8 Live · 79.6% on Tau Voice v2 at high thinking (65.1% before) · 2,000+ preset voices · Live Translate: 70+ languages, start under 2 s (developer-reported)
- 能力维度: 时间响应性, 反应性
- 视频: https://storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/aira_blog_top3_16x9_v13_gemini_4_live_with_end_card.mp4
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A__S2ST_Bundle__blog_header__light__static_.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/
- API 文档: https://ai.google.dev/gemini-api/docs/live-api/live-translate

#### Qwen-Audio-3.1-Live — 阿里通义 (2026-11-30)
- 类型: 模型 · 时序: 全双工 · 获取方式: 公开 API
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把始终在场的声音与负责干活的模型分开，因此在耗时任务进行的过程中，语音角色仍可以被打断和改派。
- 内容: 阿里巴巴通义千问的全双工语音模型，2026 年 11 月 30 日发布：说话的同时仍在听，用户可以在它说到一半时补充条件、修改要求或取消任务；后台模型或企业自有的智能体处理较慢的推理与工具调用时，它继续维持对话。模型只通过阿里云百炼的托管 API 提供，按会话秒数计费，没有公开权重。
- 实现方式: 双流交织架构把用户音频（A 流）与助手的说话、续说或静默状态（S 流）排在同一条时间线上，模型因此同时决定说什么和何时说；实时协作 Harness 以 Client 或 Responses 模式把任务交给后台模型，并把进展带回对话。
- 参数: $0.000710 per second (Singapore), $0.000471 per second (Beijing), 3 s minimum per session · FDB-V3 pass@1 58.0, Tool F1 92.1 · turn-taking rate 0.9916 on smooth handover (developer-reported)
- 能力维度: 时间响应性, 反应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=dkqtPqBfjXY
- 项目主页: https://x.com/Alibaba_Qwen/status/2127335657353969688
- API 文档: https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-live
- 代码: https://github.com/QwenAudio/qwen-audio-agent

#### Haru-4B — higurashi (2026-11-13)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 对话的节奏可以从 1300 万小时经过分离的真实对话中学到，而不必依靠脚本或合成的轮次；成果能在笔记本电脑上运行，实验室可以固定版本并微调。
- 内容: 东京公司 higurashi 发布的开源（Apache 2.0）全双工语音对话基础模型：它在九种主要语言中边听边说，会发出回应信号，也会与对方话语重叠；角色由一张文字卡片设定，声音由一段 3 秒到 3 分钟的参考音频设定。代码库附带网页演示、原生 macOS 应用和 vLLM-Omni 插件；higurashi 把它定位为供研究使用的预训练基础模型，并说明 40 亿参数的骨干限制了回答质量。
- 实现方式: Qwen3.5-4B 语言模型每 133 毫秒（7.5 Hz）接收一个位置的输入，由用户音频潜变量、模型上一帧音频潜变量和上一个文本词元相加而成；一个 MLP 头用单步 MeanFlow 采样输出下一个 64 维连续音频潜变量。预训练用了 4000 多万小时语音，其中 1300 万小时是用团队的 FastDialogueSidon 模型把单声道对话分离成双声道得到的。
- 参数: 4B (Qwen3.5-4B backbone) · 7.5 Hz, 133 ms frames · ~65 ms end-to-end on an M1 Max MacBook plus up to 133 ms framing (developer claim) · 9 main languages · ~12 GB GPU memory · Apache 2.0
- 能力维度: 时间响应性, 行为似真性, 实验控制
- 视频: https://www.higurashi.ai/haru4b/investment-caption-en.mp4
- 图片: https://blog.higurashi.ai/ogp/melte-haru4b.png
- 项目主页: https://blog.higurashi.ai/melte/haru4b/
- 代码: https://github.com/higurashi-ai/Haru

#### Live 3 — Fish Audio (2026-11-10)
- 类型: 模型 · 时序: 全双工 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 从真实对话中学到的轮流发言方式（而不是靠静音阈值），能让模拟对话者容忍真实参与者的犹豫与改口。
- 内容: Fish Audio 面向电话与网页智能体的全双工语音模型，说话时一直在听：来电者分段报号码时，它会说“嗯嗯”或复述数字；对方只说“对”时它继续讲；真正被打断时它停下；对方自我纠正（“两个披萨……不，三个”）时它会等对方说完。发布时仅支持英语，可通过 Fish Agent 平台、API 和本地部署使用。
- 实现方式: 一个在真实人类对话上训练的语音模型，随时决定是回应信号、等待、作答还是停下，取代级联流程中单独的语音活动检测与轮次结束规则；Fish Audio 称最快 186 毫秒就能作出回应决定。
- 参数: English only · decision latency from 186 ms (developer claim)
- 能力维度: 时间响应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=oItmrzDM9lk
- 图片: https://public-platform.r2.fish.audio/media/blog-images/da9099ac575e4398b179d85bb24197a4
- 项目主页: https://fish.audio/blog/introducing-live-3/

#### Sophon-Realtime v1 — Adventists AI (2026-11-08)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 一个可自行部署、不仅听内容还听语气的语音对话者，让实验室能设定并记录有情绪回应的角色，而不必把参与者的音频交给厂商。
- 内容: Adventists AI 开源（Apache 2.0）的全双工语音模型系列：它说话时一直在听，被打断就停下，能听出对方的语气（犹豫、强调、讽刺、笑声），自己的声音里也会带上笑声、叹气和呼吸。三个 320 亿参数的版本（Tag、Flash、E2E）各用一块 80 GB 显卡即可提供服务；之后十天的更新又加入了零样本声音克隆、与 OpenAI Realtime 兼容的托管 API、一个使用 GPT-Live 协议并把查询交给后端模型的网关，以及可在 24 GB 显卡或 16 GB Mac 上运行的 40 亿参数版本。
- 实现方式: 一个 320 亿参数的语音语言模型（团队自研的 DuplexJev）持续倾听，决定何时接话或让出话轮，并在用户还在说话时起草带声音标签的回复；随后由独立的语音阶段把它说出来：可以是按标签表演的高表现力语音模型（Tag）、更轻量的语音模型（Flash），或直接生成连续声音向量的 3.5 亿参数说话模块（E2E）。
- 参数: 32B and 4B builds · first audio ~0.25 s (E2E), 0.31 s (Flash), ~0.6 s (Tag) · 16–40 concurrent users per 80 GB GPU · VoiceBench 82.8 · Big Bench Audio 81.8% · Full-Duplex-Bench v3 Pass@1 48% (self-run developer claims)
- 能力维度: 时间响应性, 行为似真性, 反应性
- 视频: https://www.adventists.ai/media/sophon-realtime/clone_v11_en.mp4
- 图片: https://huggingface.co/adventists-ai/Sophon-Realtime-v1/resolve/main/assets/banner_v1_en.png
- 项目主页: https://github.com/adventists-ai/sophon-realtime
- API 文档: https://api.adventists.ai/console/docs
- 代码: https://huggingface.co/adventists-ai/Sophon-Realtime-v1

#### Higgs Realtime Duplex — Boson AI (2026-11-05)
- 类型: 模型 · 时序: 全双工 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 一个能分辨哪些话是对它说的、并且一边干活一边继续交谈的对话者，正是多人生成情境里的角色所需要的。
- 内容: 这是 Boson AI 的第一个全双工全模态模型：它在说话的同时听你的声音、看你的摄像头或共享屏幕，并实时渲染一张与声音同步的面孔。Boson 的演示中，它会说“嗯嗯”，在对方说完之前接话，被打断时停下，司机在得来速窗口点餐时保持沉默，还能在后台调用工具或更大的模型而不中断对话；截至 2026 年 11 月，API 仍需排队申请。
- 实现方式: 一个 450 亿参数的混合专家前端模型，在约 2 万亿个文本、音频与视频词元上训练，把所有输入输出流（用户的声音与视频、工具结果、它自己的声音、面孔和后台工作）切成 160 毫秒的片段放在同一条时间线上，并异步调用后端模型与工具。
- 参数: 45B MoE front model · 160 ms chunks · ~2T training tokens (developer claims)
- 能力维度: 时间响应性, 反应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=vclcTznkNjM
- 图片: https://www.boson.ai/images/blog/higgs-realtime-duplex/cover-v2.png
- 项目主页: https://www.boson.ai/blog/higgs-realtime-duplex
- API 文档: https://www.boson.ai/api-waitlist

#### Eleven Realtime — ElevenLabs (2026-10-19)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 最大的语音厂商如今出售一个整体调好的语音到语音套件，而不是需要自行拼装的流程：实验室搭建语音智能体条件更容易，但也更难检查内部。
- 内容: ElevenLabs 面向语音智能体的语音到语音模型系列：v1 Mini 用于助手、家教和角色之类的自然对话，v1 Max 先推理再回答，适合多步工具调用。选一个模型即可取代分别配置的转写、轮流发言、LLM 与语音；它从 2026 年 10 月 19 日开始逐步上线，11 月 2 日向所有 ElevenAgents 工作区开放，并提供与 OpenAI Realtime 兼容的 API。
- 实现方式: 把语音识别、轮流发言、LLM 与 ElevenLabs 声音作为一个服务系统端到端调优（内部很可能仍分阶段）；Max 在开口前增加推理步骤。
- 参数: Time to first audio: Mini 620 ms, Max 570 ms · Full-Duplex-Bench 95.8% (Mini) · Big Bench Audio 98.8% (Max) (developer claims)
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=bwZ82ef77Y8
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/dsoehvhxwtw-Open-Graph-Image.webp
- 项目主页: https://elevenlabs.io/realtime
- API 文档: https://elevenlabs.io/docs/eleven-agents/customization/realtime-models

#### Grok Voice 3.0 — xAI (SpaceXSI) (2026-10-14)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 语音智能体的排名如今同时考察推理、任务完成与轮流发言，而目前的领先者是为解决客服来电而调校的，并非陪伴型产品。
- 内容: xAI 的第三代语音到语音模型，在 Voice Agent API 中按每分钟 0.08 美元提供，已用于特斯拉汽车、Grok Bot 的语音模式和 Starlink 客服热线。xAI 引用 Artificial Analysis 2026 年 10 月 13 日的结果：它在 Speech-to-Speech Index 上排名第一（86.9 分，高于 GPT-Live-1 与 Gemini 3.8 Live），在 Full Duplex Bench 上得分 97%。
- 实现方式: 原生语音到语音模型（架构未公开）；grok-voice-latest 已自动切换到该模型。目前没有公开证据表明它会在用户说话时发出附和，因此按回合制归类。
- 参数: $0.08/min · <1 s latency (developer claim) · AA Speech-to-Speech Index 86.9
- 能力维度: 时间响应性, 反应性
- 图片: https://media.x.ai/v1/website/og-grok-voice-3-0-b281361b.webp
- 项目主页: https://x.ai/news/grok-voice-3

#### D2：由半双工主干构建高能力全双工口语模型（D2 (Dialogue-to-Duplex)） — Cheng-Kuang Chang (2026-10-12)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 通过给现有主干模型补上双工时序、而不是从头训练双工模型，缩小了“能力强”与“对话流畅”之间的取舍。
- 内容: D2（麻省理工学院 CSAIL 与 MIT-IBM Watson AI Lab，2026-10-12）把能力较强的回合制口语语言模型 Qwen3-Omni 和 LLaMA-Omni 2 转换为边说边听的模型：用户说完时回答，被打断时让出话轮，同时保留大部分问答能力。作者报告 Qwen3-Omni-D2 的轮次交接成功率为 99.2%（521 毫秒），打断处理成功率为 99.5%（403 毫秒）；它不发出回应信号，因此这里归为回合制。
- 实现方式: 先在不需要转写的情况下，把冻结的离线语音编码器蒸馏成块内双向、块间因果的流式编码器；再用对齐的用户与助手音频、延迟的自身音频反馈，以及表示开始和停止的显式控制 token 微调主干，块长 80–160 毫秒。
- 参数: 12.5 Hz updates · 80 ms chunks · VoiceBench 70.1 · turn-taking 99.2% at 521 ms · interruption 99.5% at 403 ms (developer-reported)
- 能力维度: 时间响应性
- 论文: https://arxiv.org/abs/2610.17124 (arXiv preprint)
- 视频: https://d2-duplex-demo.github.io/assets/video/interruption.mp4
- 项目主页: https://d2-duplex-demo.github.io/

#### Gemini 3.8 Live — 谷歌 DeepMind (2026-09-15)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 说话时在后台推理，缩小了“反应快”和“想得深”之间的差距，适合需要一边保持回应、一边处理复杂情境逻辑的角色。
- 内容: 两款用于 Live API 的音频到音频模型，自 2026 年 9 月 15 日起正式可用：Gemini 3.8 Live 面向低延迟对话，Gemini 3.8 Live Extended Thinking 能在对话进行中于后台推理。谷歌重点介绍了异步函数调用与主动音频，即智能体只在相关时才开口。
- 实现方式: 音频到音频的 Gemini 模型，支持交错推理与默认异步函数调用，接替 2026 年 3 月的 gemini-3.1-flash-live-preview。
- 参数: audio $0.005/min in · $0.018/min out (paid tier)
- 能力维度: 时间响应性, 反应性
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/SeC1i4kt5pDKGMWX/gemini-audio__demo__multi-tasking.webm
- 项目主页: https://deepmind.google/models/gemini-audio/
- API 文档: https://ai.google.dev/gemini-api/docs/live

#### Realtime-Venus — 蚂蚁集团 (2026-09-12)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把语音智能体拆成快速的对话前端和较慢的后台委托执行，让虚拟对话者在查资料或推理时仍能及时回应。
- 内容: Realtime-Venus（蚂蚁集团与清华大学，2026-09-12）是两个开源的 9B 对话模型，一个处理语音，一个处理语音加摄像头视频。它们边说边听：用户说“嗯嗯”时继续讲，用户真正打断时停下，能对微波炉提示音之类的声音和画面作出反应，还能把查航班这类较长的任务交给后台智能体，同时对话照常进行。它在倾听时不会主动发出回应信号，因此这里归为回合制；权重和 Android 测试版应用均已公开。
- 实现方式: 两个前端都基于开源的 MiniCPM-o 4.5（9B），在同一条因果时间线上预测交互控制 token、回复文本和委托请求，并用合成的双工、主动发言和任务委托场景做后训练；独立的 Harness 执行委托任务并准备好回复，由前端决定何时说出。
- 参数: 2 × 9B (Omni: audio + video; Audio) · Full-Duplex-Bench v1.5: 75% interruption response, 97% continuation under user backchannels (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2609.13814 (Technical report (arXiv))
- 视频: https://realtime-venus.github.io/assets/demos/microwave.mp4
- 图片: https://realtime-venus.github.io/assets/system-overview.png
- 项目主页: https://realtime-venus.github.io/
- 代码: https://github.com/inclusionAI/Realtime-Venus

#### 阶跃星辰 StepAudio 3 Realtime（StepAudio 3 Realtime） — 阶跃星辰 (2026-09-12)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 从双方两路音频中学到的话轮管理，让语音角色能分辨对方是在附和还是在纠正；不过报告没有展示它自己发出附和。
- 内容: 阶跃星辰 2026 年的语音对话模型，围绕“听—说—想—做”的循环构建：听者说“对”“嗯”时它会继续讲，真正被打断时让出话轮，边说边在后台私下推理，并在后台调用工具。阶跃星辰报告其在 Artificial Analysis 的 Full Duplex Bench 上排名第一（总分 98.9）；通过阶跃 Realtime API 和 Voice Studio 提供。StepAudio 3 Realtime 已于 2026 年 12 月 18 日与 Chat、Gen、Music 模型一同正式发布（GA），预览版模型 ID 将于 2026 年 12 月 31 日停用。
- 实现方式: 混合专家音频语言模型（总参数约 1960 亿、激活 110 亿），以 Step 3.7 Flash 为主干，采用 Qwen3-Omni 的 AuT 音频编码器，用户与模型音频作为两路同步流，并支持边说边想。报告描述了如何处理用户的附和，但没有描述模型自己发出附和，因此按回合制归类。
- 参数: ~196B MoE (11B active) · AA Full Duplex Bench 98.9 (developer-reported)
- 能力维度: 时间响应性, 反应性, 行为似真性
- 论文: https://arxiv.org/abs/2609.14005 (Technical report)
- 视频: https://stepaudiollm.github.io/step-audio-3-realtime/assets/hero.mp4?v=37c74f6a
- 图片: https://arxiv.org/html/2609.14005v3/stepaudio3-realtime-main-results.png
- 项目主页: https://stepaudiollm.github.io/step-audio-3-realtime/
- API 文档: https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime

#### Gander：多模态双工交互智能体（Gander (Multimodal Duplex Interaction Agent)） — 腾讯混元 (2026-09-08)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 与 Realtime-Venus 类似，快速的“小脑”负责对话节奏，较慢的“大脑”负责干活；这种模式让虚拟人在执行长任务时仍能保持社交上的及时回应。
- 内容: Gander（腾讯混元语音团队与浙江大学、上海交通大学，2026-09-08）是一个开源的音视频对话智能体，边说边听：用户简短附和时继续讲，用户明确要求停下时暂停，画面中出现相关内容时主动提醒，还能在对话进行的同时在后台完成编程或工具任务。模型权重、代码和训练数据均已发布；它在倾听时不会主动发出回应信号，因此这里归为回合制。
- 实现方式: 基于 MiniCPM-o 4.5 的流式 Thinker–Talker“小脑”把用户输入和模型输出按块展平为一条 token 流（每块 1 秒，上下文 128 块），通过工具调用与“大脑”智能体协作；训练语料约 270 万条，涵盖语音、音视频、智能体和抗干扰场景。
- 参数: 1 s streaming chunks · 128-chunk context · ~2.7M training samples · MiniCPM-o 4.5 base
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2609.08977 (arXiv preprint)
- 视频: https://omni-interaction-gander.github.io/Omni-Interaction-Agent/asset/videos/full-duplex.mp4
- 项目主页: https://omni-interaction-gander.github.io/Omni-Interaction-Agent/
- 代码: https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent

#### SeedRealtime 视听全双工大模型（SeedRealtime） — 字节跳动 Seed (2026-08-05)
- 类型: 模型 · 时序: 全双工 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 在已部署的产品中实现主动、抗干扰的对话时机：系统根据看到和听到的内容决定何时开口，而不是依据静音。
- 内容: 字节跳动 Seed 的原生视听全双工模型：能同时看、听、说，在合适的时机插话或停顿，并能忽略旁人闲聊和背景噪音。Seed 报告称，人工评测中它的对话节奏问题比级联系统减少一半，并已全量大规模上线。
- 实现方式: 统一架构原生融合连续的音频、视频与文本流，并对用户的对话状态建模，取代外部的语音活动检测器。
- 能力维度: 时间响应性, 反应性
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4msff67ew.mp4
- 项目主页: https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction

#### NemotronLabs VoiceChat — 英伟达 (2026-08-03)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 智能体行为与动作
- 核心想法: 一个不仅能全双工对话、还能做事的开源声音：生成的角色可以一边继续交谈，一边查询信息或改变场景，而且权重可由实验室固定版本。
- 内容: NVIDIA 继 PersonaPlex 之后于 2026 年 8 月推出的 110 亿参数开放权重全双工模型：一个流式模型边听边说，用户插话时让出话轮，还能在对话中途调用工具，并在工具运行时说一句由开发者设定的“请稍等”。NVIDIA 称它是第一个支持工具调用的开源全双工模型；权重以 OpenMDW 1.1 许可发布在 Hugging Face，代码在 NVIDIA 的 NeMo Speech 仓库，社区已把它移植到 Apple 芯片上运行。
- 实现方式: Fast Conformer 流式语音编码器把音频送入 Nemotron Nano v2 9B（Mamba 与 Transformer 混合）语言模型，由它预测智能体文本；另有独立的输出通道生成工具调用脚本，一个 RNN-T 分支转写用户语音，流式 TTS 解码器输出 22 kHz 语音。训练用了约 55 万小时的真实与合成音频。
- 参数: 11B · turn-taking latency ~450 ms · VoiceBench 55.1 · Full-Duplex-Bench v3 tool selection 82.5%, Pass@1 33% · English · OpenMDW 1.1 (developer-reported)
- 能力维度: 时间响应性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2609.21967 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=6LCxSnIMB-M
- 图片: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B/resolve/main/VoiceChat-v1-TC%20voicechatv1.png
- 项目主页: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- 代码: https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat

#### GPT-Live — OpenAI (2026-07-08)
- 类型: 模型 · 时序: 全双工 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: OpenAI 自己告别了回合制语音：主流的 ChatGPT 语音如今会重叠发言、会附和，全双工的对话节奏不再只是研究原型的特性。
- 内容: 一个全双工语音模型，现在驱动 ChatGPT 语音：它边说边听，会用“嗯哼”“对”表示在听，也能在用户思考时保持安静。较难的请求会在后台交给前沿模型（发布时为 GPT-5.5）处理，对话不中断。GPT-Live-1 于 2026 年 9 月 10 日在 API 中正式可用，GPT-Live-1.1（2026 年 10 月 15 日）为 ChatGPT 增加了新声音和口音。GPT-Live-1.2（2026 年 12 月 18 日，另有条目）加入了实时视频，现为 ChatGPT 付费套餐的默认语音模型。
- 实现方式: 全双工架构：在生成输出的同时持续处理输入，并把推理任务委托给后台模型；自 2026 年 7 月 31 日起输出带有 SynthID 水印。
- 参数: GPT-Live-1 and GPT-Live-1 mini · ChatGPT · API GA 2026-09-10 (v1/live/sessions) · $0.05/min billed per second (backend model billed separately)
- 能力维度: 时间响应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=EAN5Cj347PY
- 图片: https://images.ctfassets.net/kftzwdyauwt9/54glGpDpS58mKdx6Y3GobW/6ea5121851a36b8cf0505a96be2de994/bidi-art-card_16_9__1_.png?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/introducing-gpt-live/
- API 文档: https://developers.openai.com/api/docs/changelog

#### DuplexSLA — 阶跃星辰 (2026-05)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本, 智能体行为与动作
- 核心想法: 把语音、规划和动作放在同一条时钟上，虚拟角色就能一边说话一边对世界采取行动（开门、播放声音），而不必等说完才动作。
- 内容: DuplexSLA（阶跃星辰与北京大学、南洋理工大学、上海交通大学等合作，2026 年 5 月）是一个 7B 语音对话模型：它边说边听，能在一句话说到一半时发出工具调用（例如调空调温度或播放音乐）而不中断说话；用户说“嗯嗯”时继续讲，真正被打断时让出发言，报告的平均轮换延迟为 0.30 秒。它能识别用户的回应信号，但自己不会发出回应信号，因此这里归为回合制；截至 2026-10-26，权重仍标注为“即将发布”。
- 实现方式: 单一主干在共享的 160 毫秒块时钟上同时解码三个通道：连续的用户音频特征（80 毫秒步长）、离散的助手音频，以及限速的文本动作通道，其中承载规划片段、轮换标签（回应、打断、回应信号）和 JSON 工具调用；先在约 50 万小时数据上持续预训练，再用约 5 万小时侧重时序的数据做后训练。
- 参数: 7B · 160 ms chunks · 0.30 s average turn-taking delay · 0.64 s tool-call latency · 98.3% backchannel classification (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2605.20755 (Technical report (arXiv))
- 视频: https://hyzhang24.github.io/DuplexSLA/vedio/backchannel_action_new.mp4
- 图片: https://hyzhang24.github.io/DuplexSLA/figures/fig_arch_chunk-1.png
- 项目主页: https://hyzhang24.github.io/DuplexSLA/
- 代码: https://github.com/hyzhang24/DuplexSLA

#### GPT-Realtime-2 — OpenAI (2026-05-07)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 能在对话中推理并采取行动的语音智能体，让多步骤角色扮演情境（调度员、办事员、谈判对手）可以在电话中实现。
- 内容: OpenAI 第一个具备 GPT-5 级推理能力的语音模型，同时发布 GPT-Realtime-Translate（70 多种输入语言到 13 种输出语言的实时翻译）和 GPT-Realtime-Whisper（流式转写）。它会先说一句“我查一下”之类的过渡语，可以并行调用多个工具，并在处理任务时继续对话。GPT-Realtime-2.1 及 2.1 mini（2026 年 7 月 6 日）改进了字母数字识别、噪声处理和被打断时的表现。
- 实现方式: 在 Realtime API 中提供的语音到语音模型，可调节推理强度，支持过渡语与并行工具调用；对话仍按轮次切分。
- 参数: +15.2% Big Bench Audio vs GPT-Realtime-1.5 (OpenAI)
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=JOu8v6CBjkE
- 图片: https://images.ctfassets.net/kftzwdyauwt9/CtzMayHtxIkcMPAo8BpqJ/966285cf3802995841337122190ec2fd/OAI_GPT-Realtime-2_Art_Card_16x9.png.png?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/
- API 文档: https://platform.openai.com/docs/guides/realtime

#### Seeduplex 全双工语音大模型（Seeduplex） — 字节跳动 Seed (2026-04-09)
- 类型: 模型 · 时序: 全双工 · 获取方式: 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 由模型而非静音检测来决定何时轮到谁说话，并在消费级应用的规模上实现：这是生成的对话者能与人共处嘈杂空间的首要条件。
- 内容: 字节跳动 Seed 的原生全双工语音大模型，已作为豆包 App 的语音能力全量上线：它边说边听，能忽略背景噪音和旁人说话，在用户犹豫时耐心等待、说完后迅速回应。Seed 报告称，与上一代半双工的豆包语音模型相比，误回复和误打断减少一半，抢话减少 40%；其视听版本的后继是 SeedRealtime（2026 年 8 月）。
- 实现方式: 据字节跳动发布文章：基于 Seed 大模型底座并经过语音数据预训练的全双工框架，在生成的同时持续编码输入音频流，并结合声学与语义特征判断用户是否说完，取代独立的语音活动检测与前端降噪模块。
- 参数: false-reply / false-interruption rate −50%, premature replies −40% vs half-duplex (developer-reported)
- 能力维度: 时间响应性, 反应性
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/3gxwwmnonbpee.mp4
- 项目主页: https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction

#### 通义千问 Qwen3.5-Omni（Qwen3.5-Omni） — 阿里通义 (2026-03-30)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 开放的 Qwen-Omni 系列在 2026 年转为仅通过 API 提供，基于 Qwen3-Omni 权重开展工作的实验室只能沿用旧模型，或接受托管服务。
- 内容: 阿里巴巴 2026 年的全模态模型，能听语音、看视频并用语音回答，通过 Model Studio（qwen3.5-omni-plus）和 Qwen Chat 提供，没有开放权重。Qwen 重点介绍了语义打断、74 种语言的语音识别、29 种语言的富表现力语音生成，以及“音视频氛围编程”：对着摄像头口头描述，就能生成一个网站或小游戏。其后续版本 Qwen3.8-Omni-Flash 于 2026-09-17 上线百炼，2026-09-21 又推出支持 WebRTC 接入和多声道音频的实时版本。
- 实现方式: Thinker-Talker 架构，两部分都采用混合注意力的混合专家结构，训练数据包含超过一亿小时的音视频内容；ARIA 对齐文本与语音单元，使流式语音更稳定。
- 参数: 256k context · 10+ h audio input · 400 s of 720p video at 1 fps
- 能力维度: 反应性, 时间响应性
- 论文: https://arxiv.org/abs/2604.15804 (Technical report)
- 视频: https://www.youtube.com/watch?v=-iTkqXlhLK8
- 项目主页: https://qwen.ai/blog?id=qwen3.5-omni
- API 文档: https://www.alibabacloud.com/help/en/model-studio/qwen-omni

#### Hibiki-Zero 同声传译模型（Hibiki-Zero） — Kyutai (2026-02-12)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 带声音迁移的实时传译让跨语言相遇可以被布置出来：参与者能以短而自然的延迟，用自己的语言听到外语对话者的话。
- 内容: 一个同声传译式的语音到语音翻译模型：听法语、西班牙语、葡萄牙语或德语，在对方还在说话时就用对方自己的声音说出英文译文。它是 Hibiki（2025 年 2 月）的后续，不再需要逐词对齐的训练数据。
- 实现方式: 一个 3B 的仅解码器多流 Transformer，基于 12.5 Hz 的 Mimi 音频标记，联合建模源语音与目标语音，并自适应调整延迟以积累恰好足够的上下文，训练时无需词级对齐。
- 参数: 3B · 12.5 Hz · FR/ES/PT/DE → EN · CC BY-NC-SA 4.0
- 能力维度: 时间响应性, 情境可达性
- 论文: https://arxiv.org/abs/2602.11072 (arXiv 2026)
- 视频: https://github.com/user-attachments/assets/d533ec45-8d5e-4e41-886a-0b2d198be6f3
- 图片: https://opengraph.githubassets.com/645106f5c200b440e2f106671ceaf13e48ac82c921672b8db6c2724e1a6ddc6e/kyutai-labs/hibiki-zero
- 项目主页: https://kyutai.org/blog/2026-02-12-hibiki-zero/
- 代码: https://github.com/kyutai-labs/hibiki-zero

#### MiniCPM-o 4.5 — 面壁智能 OpenBMB (2026-02-03)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 体量小到单张 GPU 即可运行的全双工视听对话，让头显情境中的对话者可以离线、锁定版本地运行。
- 内容: 一个 9B 的开源全模态模型，能看实时摄像头画面，同时听和说，发现情况时还能主动开口。它可以通过 llama.cpp、Ollama 和 vLLM 在本地运行，并用一小段参考音频克隆声音。
- 实现方式: 由 SigLIP2 视觉编码器、Whisper-medium 音频编码器、CosyVoice2 语音解码器和 Qwen3-8B 主干端到端组装而成，持续处理音视频输入，并同时输出文本与语音流，二者互不阻塞。
- 参数: 9B · full-duplex audio + video · local inference (llama.cpp-omni)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2604.27393 (Technical report (arXiv 2026))
- 视频: https://www.youtube.com/watch?v=6UzC-O1Q-1U
- 图片: https://opengraph.githubassets.com/32a28717382bef321452043efe551d5e3b48d955488f80e319b7355cba3a43eb/OpenBMB/MiniCPM-V
- 项目主页: https://github.com/OpenBMB/MiniCPM-V
- 代码: https://huggingface.co/openbmb/MiniCPM-o-4_5

#### PersonaPlex — 英伟达 (2026-01-15)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 消除了“可配置角色”与“全双工自然度”之间的取舍，这正是行为研究中按脚本行事的实验助手所需要的。
- 内容: 一个开源的全双工对话模型：开发者可以选择声音，并用文字提示定义任意角色（客服、宇航员、奇幻人物），同时保留 Moshi 式的打断、附和与对话节奏。
- 实现方式: 基于 Moshi 的 7B 双流架构，使用语音加文本的混合系统提示；在由大模型补写角色描述的 Fisher 对话以及合成对话上微调。
- 参数: 7B · Moshi architecture · open weights
- 能力维度: 行为似真性, 实验控制
- 论文: https://research.nvidia.com/labs/adlr/files/personaplex/personaplex_preprint.pdf (Preprint 2026)
- 视频: https://research.nvidia.com/labs/adlr/files/personaplex/personaplex-intro.mp4
- 图片: https://opengraph.githubassets.com/b3ed03a6cecaddba122da6989b7312f8f08ca56a739ca320f413dca7aaff6350/NVIDIA/personaplex
- 项目主页: https://research.nvidia.com/labs/adlr/personaplex/
- 代码: https://github.com/NVIDIA/personaplex

#### Gemini 实时语音翻译（Gemini live speech translation） — 谷歌 DeepMind (2025-12-12)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 让没有共同语言的两个人也能留在同一场口语交流中，扩大了能参与语音驱动情境的人群。
- 内容: Gemini 原生音频模型提供的连续语音到语音翻译：戴上耳机，Google 翻译应用（2025 年 12 月起测试）会把身边人说的话转成你的语言，同时保留说话人的语调、节奏和音高，覆盖 70 多种语言、2000 多个语言对。谷歌现在在 AI Studio 中以 Gemini 3.5 Live Translate 的名称向开发者提供该模型。
- 实现方式: 基于 Gemini 2.5 Flash Native Audio（2025 年 12 月更新）的流式音频到音频翻译，保留说话风格并过滤噪声；后续由 Gemini 3.5 Live Translate 接替。
- 参数: 70+ languages · 2,000+ language pairs
- 能力维度: 情境可达性, 时间响应性
- 视频: https://www.youtube.com/watch?v=xdPIwgDriTg
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-audio-flash__keyword_meta__dark.width-1300.png
- 项目主页: https://blog.google/products-and-platforms/products/gemini/gemini-audio-model-updates/

#### Qwen LiveTranslate — 阿里通义 (2025-09-22)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 实时口译让没有共同语言的两个人也能进行同一场对话，这是构建跨语言社交情境（真人或虚拟对话者）的基础组件。
- 内容: Qwen LiveTranslate 是阿里巴巴的同声传译模型系列：它边听说话人讲话，也可以把说话人的视频画面作为视觉上下文，并在对方还在说话时就说出译文，支持实时和离线两种模式。Qwen3-LiveTranslate-Flash（2025-09-22）能听懂 19 种语言、会说 10 种语言以及 8 种中文方言；基于 Qwen3.5-Omni 的 Qwen3.5-LiveTranslate-Flash（2026-05-19）能听懂 60 种语言、会说 29 种语言。它只通过阿里云百炼 API 提供。
- 实现方式: 基于 Qwen3-Omni 和 Qwen3.5-Omni 主干，加入跨语言、跨模态对齐和视觉增强技术，并通过百炼以流式实时模型提供。
- 参数: Qwen3: 19 languages in, 10 out + 8 Chinese dialects · Qwen3.5: 60 languages in, 29 out
- 能力维度: 时间响应性, 情境可达性
- 视频: https://www.youtube.com/watch?v=sAU256E4u4o
- 项目主页: https://www.alibabacloud.com/help/en/model-studio/newly-released-models
- API 文档: https://www.alibabacloud.com/help/en/model-studio/newly-released-models

#### 通义千问 Qwen3-Omni（Qwen3-Omni） — 阿里通义 (2025-09-22)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 语音与音频, 视频, 图像 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 一个实验室可以自行部署的开源模型，能听、能看参与者并用语音回应，是闭源实时 API 的自托管替代方案。
- 内容: 一个开源权重、原生全模态的模型，接收文本、图像、音频和视频，并以流式文本和自然语音回答。阿里巴巴报告它在 36 项音频与视听基准中的 32 项上达到开源最佳，支持 119 种文本语言、19 种语音输入语言和 10 种语音输出语言。
- 实现方式: 混合专家的 Thinker–Talker 架构（总参数 30B，激活 3B），采用 AuT 音频编码器，并用多码本 Talker 流式生成语音。
- 参数: 30B-A3B MoE · 234 ms theoretical first-packet latency (Qwen) · 119 / 19 / 10 languages
- 能力维度: 时间响应性, 情境多样性
- 论文: https://arxiv.org/abs/2509.17765 (Technical report (arXiv 2025))
- 视频: https://www.youtube.com/watch?v=_zdOrPju4_g
- 图片: https://opengraph.githubassets.com/d43656f30182aae86d2489ca2e28f8912ccf78430f4743f461ca6c3166c2c752/QwenLM/Qwen3-Omni
- 项目主页: https://github.com/QwenLM/Qwen3-Omni
- 代码: https://github.com/QwenLM/Qwen3-Omni

#### gpt-realtime — OpenAI (2025-08-28)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 语音与音频, 图像, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 让可被指令控制、会调用工具的语音智能体成为现成 API：情境作者可以在系统提示里定义一个电话中的角色。
- 内容: OpenAI 面向 Realtime API 的生产级语音到语音模型，同时推出远程 MCP 工具、图像输入与 SIP 电话呼叫。它能遵循“说快一点、带点同理心”这类语气指令，在一句话中切换语言，并新增 Cedar 与 Marin 两种声音。OpenAI 已将其弃用，由 gpt-realtime-2.1 取代，将于 2027 年 1 月 20 日停止服务。
- 实现方式: 单一的语音到语音模型，通过 WebRTC、WebSocket 或 SIP 提供；轮次由服务器端或语义语音活动检测切分，支持用户插话打断。
- 参数: Big Bench Audio 82.8% vs 65.6% for the Dec 2024 model (OpenAI)
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=nfBbmtMJhX0
- 图片: https://images.ctfassets.net/kftzwdyauwt9/16qATUOZ1GSdE7JHHr0qFG/47b074ae6486a3d8f9ad14adb7812d13/RealtimeAPI_Blog_Open_Graphic_Image__1200x630_.png?w=1600&h=900&fit=fill
- 项目主页: https://openai.com/index/introducing-gpt-realtime/
- API 文档: https://platform.openai.com/docs/guides/realtime

#### Seed LiveInterpret 2.0 端到端同声传译模型（Seed LiveInterpret 2.0） — 字节跳动 Seed (2025-07-24)
- 类型: 模型 · 时序: 全双工 · 获取方式: 公开 API
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 说另一种语言的对话者，可以在几秒延迟内用自己的声音说出你的语言：跨语言的相遇无需人工译员也能被搭建出来。
- 内容: 一个端到端的中英双向同声传译模型：边听边说，可处理多人发言，延迟 2–3 秒，并能在无需预先录音的情况下用每位发言者自己的声音说出译文。字节跳动称，经人工同传评估，复杂多人场景下准确率超过 70%，单人演讲超过 80%；已在火山引擎上线。
- 实现方式: 据技术报告：一个双工的语音到语音理解与生成框架，通过大规模预训练与强化学习在准确率与延迟之间取得平衡，并支持零样本声音复刻。
- 参数: zh ↔ en · 2–3 s latency · zero-shot voice cloning · >70% accuracy multi-speaker (developer-reported)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2507.17527 (arXiv 2025)
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymdgyq90r.mp4
- 项目主页: https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning
- API 文档: https://console.volcengine.com/ark/region:ark+cn-beijing/experience/voice?type=SI

#### 阶跃星辰 Step-Audio 2（Step-Audio 2） — 阶跃星辰 (2025-07-22)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 不仅理解说了什么，还能读出是怎么说的，这是虚拟对话者对参与者的紧张或犹豫做出反应的前提。
- 内容: 阶跃星辰的端到端音频语言模型，用于口语对话：能捕捉情绪等副语言线索，按口头要求切换音色，并能在对话中联网搜索。阶跃星辰报告其在 LibriSpeech、MMAU 和 URO-Bench 上达到最佳；较小的 Step-Audio 2 mini 开源权重。
- 实现方式: 音频编码器加大模型，生成交错的文本与离散音频标记；训练中使用面向推理的强化学习，以及包含音频检索的检索增强生成。
- 能力维度: 感知真实感, 适应性
- 论文: https://arxiv.org/abs/2507.16632 (Technical report (arXiv 2025))
- 视频: https://www.youtube.com/watch?v=AAsl0pwbKME
- 图片: https://opengraph.githubassets.com/b3e3c4a9bb21755a2be0af80a3424e5bb4422426ffe5ea35b27cd073fdc1bd7e/stepfun-ai/Step-Audio2
- 项目主页: https://github.com/stepfun-ai/Step-Audio2
- 代码: https://github.com/stepfun-ai/Step-Audio2

#### EVI 3 — Hume AI (2025-05-29)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 通过提示设计、带情绪表达的声音，让一项研究可以低成本地“选角”出许多不同的虚拟角色。
- 内容: Hume 的第三代共情语音接口，一个语音-语言模型：能在一秒内根据文字提示生成新的声音和性格，并用它对话。在 Hume 的盲测比较中，它在同理心、表现力、自然度、被打断时的表现和响应速度上的评分高于 GPT-4o。Hume 于 2026 年 10 月 2 日宣布停止提供 EVI 与 TTS API，访问将于 2026 年 11 月 13 日结束。
- 实现方式: 单一的语音到语音语言模型，流式接收用户语音并同时生成语音与语言，说话时还能调用推理模型与网络搜索。
- 能力维度: 感知真实感, 适应性
- 视频: https://www.youtube.com/watch?v=SyO7sRtkcRE
- 图片: https://cdn.sanity.io/images/xqnc2for/production/282c4a42cdd49007a55031f3e06a2f880373f9bf-2160x2160.png?rect=0,513,2160,1134&w=1200&h=630
- 项目主页: https://www.hume.ai/blog/introducing-evi-3
- API 文档: https://dev.hume.ai/docs/speech-to-speech-evi/overview

#### Unmute — Kyutai (2025-05-22)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 给研究者一个可以接入任意大模型和角色设定的语音前端，代价是采用轮流发言，而不是 Moshi 那样的重叠对话。
- 内容: 一个模块化的语音层，让任何文本大模型都能听会说：它把 Kyutai 的流式语音识别、流式语音合成与语义轮次检测组合在一起。在 unmute.sh 上，人们可以和它交谈、打断它，并选择声音与性格。
- 实现方式: 级联结构：带语义语音活动检测的流式语音识别、任意文本大模型，以及在回复写完之前就开始说话的流式语音合成；2025 年 7 月开源。
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=sRUaYQyX2vw
- 图片: https://opengraph.githubassets.com/871275284d27de66853e8b7ea8593ad83e38d94d709d5974ea8ca7996a1291dc/kyutai-labs/unmute
- 项目主页: https://kyutai.org/blog/2025-05-22-unmute/
- 代码: https://github.com/kyutai-labs/unmute

#### Kimi-Audio — 月之暗面 (2025-04-25)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 一个既能听懂话语、也能听懂环境声音的开源模型，可以作为虚拟对话者的起点，让它不仅回应参与者说了什么，也回应参与者周围发生了什么。
- 内容: Kimi-Audio（2025-04-25）是月之暗面开源的 7B 音频基础模型，能听懂语音、声音和音乐，并以文字或语音作答，因此一个模型就能完成语音识别、音频描述和语音对话；发布时月之暗面报告其在多项音频基准上达到最优，并公开了评测工具包。它在用户说完之后才回答，不会与用户话语重叠或发出回应信号。
- 实现方式: 连续声学特征与 12.5 Hz 离散语义 token 一起输入以 Qwen2.5-7B 初始化的大语言模型，由并行输出头同时生成文本 token 和音频 token；分块流式的流匹配解码器把音频 token 转换为波形；预训练使用了超过 1300 万小时的语音、声音与音乐数据。
- 参数: 7B · 12.5 Hz audio tokens · >13M h pretraining audio
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2504.18425 (Technical report (arXiv))
- 图片: https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_framework.png
- 项目主页: https://github.com/MoonshotAI/Kimi-Audio
- 代码: https://github.com/MoonshotAI/Kimi-Audio

#### Amazon Nova Sonic — Amazon (2025-04-08)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把会调用工具的语音到语音智能体带进企业云，对受数据治理要求限制、只能使用 AWS 的机构很有意义。
- 内容: Amazon Bedrock 上的语音到语音基础模型，双向流式对话，能根据说话人的语气调整表达，也能处理用户插话。Nova 2 Sonic 于 2025 年 12 月推出。
- 实现方式: 统一的语音理解与生成模型，通过 Bedrock 的双向流式 API 提供，支持插话打断。
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=68HjtdRYkUI
- 图片: https://d2908q01vomqb2.cloudfront.net/da4b9237bacccdf19c0760cab7aec4a8359010b0/2024/11/20/Bedrock-Nova-feat-img-1260x630.png
- 项目主页: https://aws.amazon.com/blogs/aws/introducing-amazon-nova-sonic-human-like-voice-conversations-for-generative-ai-applications/
- API 文档: https://docs.aws.amazon.com/nova/latest/userguide/speech.html

#### Sesame 对话语音模型 CSM（Maya 与 Miles）（Sesame CSM (Maya & Miles)） — Sesame (2025-02-27)
- 类型: 模型 · 时序: 回合制 · 获取方式: 产品 / 应用, 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 瞄准“声音临场感”：决定语调的不只是文本，还有此前的对话上下文，而这正是让虚拟对话者显得“在场”的线索。
- 内容: Sesame 的对话语音模型，通过语音伴侣 Maya 与 Miles 展示：它们会停顿、发笑、变换语气、自我纠正，许多听众难以分辨是否真人。1B 规模的 CSM 于 2025 年 3 月开源权重；自 2026 年 10 月 6 日起，Sesame 的语音助手在其 iOS 与 Android 应用中向所有人开放，眼镜计划于 2027 年推出。
- 实现方式: 两个基于交错文本与音频标记的自回归 Transformer：主干根据对话历史预测第一层 RVQ 码本，小型解码器预测其余各层；训练数据约一百万小时，以英语为主。
- 参数: Tiny 1B · Small 3B · Medium 8B backbones · CSM-1B open (Apache 2.0)
- 能力维度: 感知真实感, 行为似真性
- 视频: https://www.youtube.com/watch?v=i1BoLH1r2lU
- 图片: https://www.sesame.com/assets/images/og/sesame.jpg
- 项目主页: https://www.sesame.com/research/crossing_the_uncanny_valley_of_voice
- 代码: https://github.com/SesameAILabs/csm

#### 豆包实时语音大模型（Doubao Realtime Voice Model） — 字节跳动 Seed (2025-01-20)
- 类型: 模型 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 在拥有数亿用户的 App 中提供富有表现力、可随时打断的语音，让与 AI 说话在中国成为日常情境，也成为后来全双工模型的比较基线。
- 内容: 字节跳动首个端到端语音对话模型，2025-01-20 在豆包 App 向全部用户开放：主要用中文对话，延迟低，可随时打断，能按指令切换语气、方言甚至唱歌，并能承接用户的情绪。字节跳动称，在外部众测中，它在语气自然度和情绪饱满度上明显优于 GPT-4o。
- 实现方式: 据字节跳动发布文章：用一个模型对语音与语义联合建模，统一完成理解与生成，取代“语音识别 → 大模型 → 语音合成”的级联流程；它仍等待用户说完（半双工），但支持随时打断。
- 能力维度: 时间响应性, 行为似真性
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/3r7ojm64xnphi.mp4
- 项目主页: https://seed.bytedance.com/zh/blog/%E8%B1%86%E5%8C%85%E5%AE%9E%E6%97%B6%E8%AF%AD%E9%9F%B3%E5%A4%A7%E6%A8%A1%E5%9E%8B%E4%B8%8A%E7%BA%BF%E5%8D%B3%E5%BC%80%E6%94%BE-%E6%83%85%E5%95%86%E6%99%BA%E5%95%86%E5%8F%8C%E9%AB%98

#### Gemini 原生音频（Live API）（Gemini native audio (Live API)） — 谷歌 DeepMind (2024-12-11)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 让语音智能体在说话的同时看到参与者摄像头里的画面，这正是头显情境需要的视听输入。
- 内容: Gemini 2.0 推出原生音频输出和多模态 Live API，可进行语音加摄像头的流式对话；Gemini 2.5 Flash 原生音频（2025 年 5 月起预览，9 月与 12 月更新）加入了情感对话与主动音频。
- 实现方式: 原生多模态的 Gemini 模型，接收流式音频与视频并直接输出音频标记，通过双向 WebSocket 提供，带语音活动检测与插话打断。
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=qE673AY-WEI
- 图片: https://ai.google.dev/static/site-assets/images/share-gemini-api-2026-07.png
- 项目主页: https://ai.google.dev/gemini-api/docs/live
- API 文档: https://ai.google.dev/gemini-api/docs/live

#### Moshi — Kyutai (2024-07-03)
- 类型: 模型 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 第一个公开发布的全双工语音模型：实验室可以运行、锁定版本并检查一个像人一样会重叠说话、而不是等待沉默的对话伙伴。
- 内容: 一个开源的语音-文本基础模型，能边听边说，因此可以被打断、主动插话并实时附和。Kyutai 在 2024 年 7 月现场演示，并于 2024 年 9 月发布权重、代码与论文。
- 实现方式: 在 7B 的 Helium 文本大模型上增加用户与模型两路并行音频流，由流式 Mimi 编解码器以 12.5 Hz 编码，并加入时间对齐的文本“内心独白”。
- 参数: 7B · Mimi codec 12.5 Hz · 160 ms theoretical / ~200 ms practical latency
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2410.00037 (Technical report (arXiv 2024))
- 视频: https://www.youtube.com/watch?v=hm2IJSKcYvo
- 图片: https://opengraph.githubassets.com/c8a1dcee9d391167fc1993e466ce1b5b2a2da00e30da3e390021a0478eea6fbb/kyutai-labs/moshi
- 项目主页: https://kyutai.org/blog/2024-09-18-moshi-release/
- 代码: https://github.com/kyutai-labs/moshi

#### GPT-4o 语音（高级语音模式）（GPT-4o voice (Advanced Voice Mode)） — OpenAI (2024-05-13)
- 类型: 模型 · 时序: 回合制 · 获取方式: 产品 / 应用, 公开 API
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把“语音识别—大模型—语音合成”的级联压缩为一个模型，使副语言线索得以保留；但 OpenAI 后来自己也称其为回合制，因为它要等用户停下来。
- 内容: OpenAI 在 ChatGPT 中的第一个端到端音频模型：能听出语气，用带情绪、笑声甚至歌唱的声音回答，被打断时会停下；OpenAI 报告平均响应时间为 320 毫秒。2024 年 5 月现场演示，同年晚些时候以“高级语音模式”进入 ChatGPT，并于 2024 年 10 月通过 Realtime API 测试版向开发者开放。OpenAI 已于 2026 年 12 月在 ChatGPT 中停用高级语音模式，其中的实时视频和屏幕共享改由 GPT-Live-1.2 提供。
- 实现方式: 一个在文本、视觉和音频上端到端训练的多模态 Transformer；轮次结束由语音活动检测根据静音判断。
- 参数: 232 ms min / 320 ms avg audio response (OpenAI)
- 能力维度: 时间响应性, 感知真实感
- 视频: https://www.youtube.com/watch?v=1uM8jhcqDP0
- 项目主页: https://openai.com/index/hello-gpt-4o/

#### dGSLM（生成式口语对话语言模型）（dGSLM (Generative Spoken Dialogue Language Modeling)） — Tu Anh Nguyen, Meta (2022-03-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 证明了轮流说话、重叠发言和“嗯嗯”这类附和可以直接从双声道原始音频中学到，是全双工语音智能体在概念上的前身。
- 内容: 一个不依赖文本的模型，直接从音频生成双声道口语对话，包括两位说话人之间的重叠发言、笑声和附和语。给它一段真实对话的开头，它会以音频形式同时续写双方。
- 实现方式: 为每个说话人的声道提取离散 HuBERT 单元，用带交叉注意力的双塔 Transformer 建模，在约 2000 小时的 Fisher 电话对话上训练。
- 参数: 2 audio channels · ~2,000 h training audio
- 能力维度: 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2203.16502 (TACL 2023)
- 图片: https://speechbot.github.io/dgslm/figure.png
- 项目主页: https://speechbot.github.io/dgslm/
- 代码: https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm

### 富表现力语音与声音克隆

带情绪、节奏与音色设计的语音合成；用几秒音频克隆声音。

#### ZONOS3-Mini — Zyphra (2026-11-09)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 有表现力、可克隆的角色声音不再需要 GPU 服务器或厂商 API：它们可以直接运行在承载体验的头显、手机或网页里。
- 内容: Zyphra 的小型开源（Apache 2.0）语音合成模型：它能从一小段样本克隆声音，也能按年龄、口音和音色设计声音，创作者可以把情绪、语速和表达方式细调到单个词，支持 43 种语言。它在手机和笔记本电脑上实时流式合成，包括通过 WebGPU 直接在浏览器标签页里运行、无需服务器，也可在 Zyphra Cloud 上调用。
- 实现方式: 稀疏混合专家 Transformer，活跃参数 1 亿、总参数 8 亿，用 112 块 H100 训练 2.5 天；词级表达控制依靠在流式生成时监测对齐注意力头，以及一个单独的编辑模型；提供 WebGPU、SGLang、vLLM 与 GGML 运行时。
- 参数: 100M active / 800M total parameters · 43 languages · time to first audio <150 ms in the browser on an M3 MacBook Air, <570 ms on a Pixel 9 (developer claims) · Apache 2.0
- 能力维度: 创作可及性, 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2611.16525 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=sjYxVEkQyN0
- 图片: https://cdn.sanity.io/images/6pyafx7r/production/c4f7e31f9d0ad18bdd83895f31e848555d044963-2400x1256.png
- 项目主页: https://www.zyphra.com/our-work/zonos3-mini
- API 文档: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- 代码: https://github.com/Zyphra/ZONOS3-Mini

#### Drama 3 多角色语音合成（Drama 3） — Fish Audio (2026-10-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API, 产品 / 应用
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 整场多声音的戏可以在实验室自己的 GPU 上生成并固定版本，而不必逐句租用封闭的语音 API。
- 内容: 一个面向多角色场景的开源权重语音合成模型：一段脚本最多可包含 16 个带标签的说话人，每个声音都可以用一小段参考音频克隆，并支持 [sighs]、[laughs] 这类行内提示。Fish Audio 于 2026 年 10 月 13 日在 Hugging Face 以其研究许可发布权重，Artificial Analysis 将其预览版列为开源权重语音合成模型第一名。
- 实现方式: 混合专家文本主干（350 亿参数，每个词元激活 30 亿），结合全注意力与线性注意力，配合因果多码本音频解码器（10 个码本）；可用 SGLang-Omni 与 vLLM-Omni 部署。
- 参数: 35B MoE (3B active) · up to 16 speakers · 83 languages (developer claim)
- 能力维度: 感知真实感, 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=L5IjgBBuCpg
- 项目主页: https://huggingface.co/fishaudio/drama-3
- 代码: https://huggingface.co/fishaudio/drama-3

#### Eleven v4 — ElevenLabs (2026-09-28)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 语音 / 声音
- 核心想法: 一次生成里同时包含表演指示和行内声音提示，模糊了“一句台词”和“一个小型声音场景”之间的界线。
- 内容: ElevenLabs 2026 年的新一代语音合成：新架构、面向低延迟智能体的 Turbo 版本、同一声音跨多种语言，以及更稳定的声音克隆。ElevenLabs 表示，它比 v3 更准确地遵循 [laughs]、[said angrily in French accent] 这类行内指示，甚至 [light rain] 这样的声音提示。
- 实现方式: 新的语音合成架构（未公开），另有用于实时场景的 Turbo 模型；遵循音频标签与表演指示提示。
- 参数: v4 + v4 Turbo
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=th_tXR2QQ6U
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/3o2hqbr4pb7-1920x1080.webp
- 项目主页: https://elevenlabs.io/blog/eleven-v4
- API 文档: https://elevenlabs.io/docs

#### Gemini 3.8 Flash 语音合成（Gemini 3.8 Flash TTS） — 谷歌 DeepMind (2026-09-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 可以跨会话保存的提示设计声音，让低成本地为一组角色稳定“选角”成为可能，克隆声音时还内置了授权核验。
- 内容: 谷歌的语音合成模型，自 2026 年 9 月 22 日起在 Gemini API 中正式可用：Gemini 3.8 Flash TTS 面向有表演指导的演绎、地方口音和双人对话，Flash-Lite TTS 面向大批量生成和实时智能体流程。新的 Voices 接口可以根据文字提示设计可长期保存的声音，并在验证授权后复刻某个声音；两天后，Hume 的 Real World VoiceEQ 排行榜把 Flash TTS 排在第一位。
- 实现方式: 基于 Gemini 的语音生成（架构未公开），用自然语言指导发声；Flash-Lite 取代 2026 年 4 月的 gemini-3.1-flash-tts-preview。
- 参数: 150+ prebuilt and custom voices · two-speaker dialogue
- 能力维度: 创作可及性, 感知真实感, 情境多样性
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/nqVLpNNIjrfo9GQS/TTSfinal.webm
- 项目主页: https://deepmind.google/models/gemini-audio/
- API 文档: https://ai.google.dev/gemini-api/docs/changelog

#### AuK — 腾讯混元 (2026-09-09)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 用指令编辑录好的台词（改一个词、加一声笑、把嘈杂房间换成安静房间），就能得到同一句话的精细受控变体，用作实验刺激材料。
- 内容: AuK（2026-09-09 开源）是腾讯混元与上海交通大学合作、以 MIT 协议发布的 15 亿参数模型，用自然语言指令同时完成语音生成和语音编辑：零样本和指令式语音合成、修改已有录音中的字词、增删笑声等副语言声音、改变声学环境与背景，以及语音增强和声源分离。蒸馏版 AuK-Flash 只需四步推理；AuK 是 ICASSP 2027 音频编辑挑战赛的端到端基线模型。
- 实现方式: 多模态大模型（Qwen2.5-Omni-3B）提供语义条件，一个在语音、通用音频和音乐上联合训练的 VAE 提供声学条件，二者共同驱动混合整流流 Transformer（先双流 MMDiT 块，再单流 DiT 块）；训练数据约 30 亿条指令-音频样本，并用人类偏好优化和基于奖励的强化学习做后训练。
- 参数: 1.5B · AuK-Flash 4-step · ~1.95M h of supervision · MIT licence
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2609.08936 (Technical report (arXiv))
- 视频: https://github.com/user-attachments/assets/d07332fc-5f69-4f16-9d00-a7443cc19e6a
- 图片: https://auk-project.github.io/assets/figures/auk-sota-comparison.png
- 项目主页: https://auk-project.github.io/
- 代码: https://github.com/Tencent-Hunyuan/AuK

#### Realtime TTS-2 实时语音合成（Realtime TTS-2） — Inworld AI (2026-05-05)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 根据对方实际的说话语气来调整发声，让脚本化的角色无需逐句标注也能有情绪上的回应。
- 内容: Inworld 面向实时对话的语音合成模型：它能听到前几轮对话的音频，因此同一句话在坏消息之后会更柔和，在玩笑之后会更明快；它还接受用日常英语写的表演指示，例如 [speak tired but warm]。2026 年 5 月 5 日发布，8 月 31 日起正式可用；Inworld 的 Realtime API 把它封装成语音到语音会话，宣传为全双工，但实际上要等用户说完才回应，被打断时停止说话。
- 实现方式: 以前几轮对话音频为上下文的语音合成模型，支持自然语言表演指示标签和用文字描述设计声音；2026 年 8 月 9 日推出的 Flash 版本去掉表演指示以换取更低延迟。
- 参数: TTS-2 ~100 ms · TTS-2 Flash 20 ms time to first audio (server-side P90, developer claim) · 100+ languages
- 能力维度: 行为似真性, 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=Y82bWkYKOMw
- 项目主页: https://inworld.ai/blog/realtime-tts-2
- API 文档: https://docs.inworld.ai/release-notes/tts

#### Seed Speech 2.0 语音合成与识别（Seed Speech 2.0） — 字节跳动 Seed (2026-03-16)
- 类型: 模型 · 时序: 回合制 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 与 Inworld 的 TTS-2 类似，它让回答的语气取决于对方刚刚说了什么，这是脚本化语音流程原本缺少的线索。
- 内容: 字节跳动 2026 年在 BytePlus 上推出的语音技术组合，包含 TTS 2.0 与 ASR 2.0。TTS 2.0 会把用户的问题和它要说出的回答一起理解，使语气、节奏和停顿契合这次交流；提示词或参考上下文可以设定情绪、语速、音高、音色和风格。BytePlus 报告其朗读数学与科学公式的准确率约为 90%。
- 实现方式: 以对话中的提问和回答文本共同为条件的“问—答”式语音合成，并支持提示词与参考上下文控制（架构未公开）。
- 能力维度: 行为似真性, 创作可及性
- 视频: https://www.youtube.com/watch?v=Rno7SlzOPh8
- 图片: https://sf-bpcms.bytepluscdn.com/obj/byteplus-public-aiso/onebyte/seedspeech-kv-a193a405-a1a1-493f-90c8-986aad92486c.png
- 项目主页: https://www.byteplus.com/en/blog/seed-speech-2-0

#### TADA — Hume AI (2026-03-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 文本忠实度有保证对实验很重要：一个从不漏词、不多词的刺激声音，才是可控的刺激。
- 内容: Hume 开源的语音-语言模型，让文本与音频一一对齐，因此从结构上就不会漏词或凭空多出词。Hume 报告其实时率为 0.09，比同级别的大模型语音合成快五倍以上。
- 实现方式: 基于 Llama 的 1B（英语）与 3B（多语言）模型，配合每秒仅 2–3 帧的音频分词器，实现文本与声学的双重对齐。
- 参数: 1B / 3B · RTF 0.09 · 2-3 tokens per second of audio
- 能力维度: 实验控制, 时间响应性
- 论文: https://arxiv.org/abs/2602.23068 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=eT5c_nsAO_Q
- 图片: https://cdn.sanity.io/images/xqnc2for/production/05620681ef774dc41236f42520a269829e11851a-4800x2520.png?w=1200&h=630
- 项目主页: https://www.hume.ai/blog/opensource-tada
- 代码: https://github.com/HumeAI/tada

#### Gradium — Gradium (2025-12-02)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 做出第一个开源全双工模型的团队，如今出售的是快速的级联组件，这说明了 2026 年生产环境中语音智能体所处的位置。
- 内容: 一家 2025 年由 Kyutai 的 Moshi 研究者（Neil Zeghidour、Alexandre Défossez、Laurent Mazaré、Olivier Teboul）创立的语音 AI 公司，为语音智能体提供流式语音合成、语音识别、实时翻译、声音克隆、提示式声音设计和端侧语音合成。2025 年 12 月以 7000 万美元种子轮亮相，2026 年 7 月扩展到 1 亿美元，并报告语音合成延迟低于 50 毫秒、声音库达 1400 个（2026 年 10 月）。
- 实现方式: 流式语音合成与语音识别模型（很可能源自 Kyutai 的延迟流建模工作），以及提示式声音设计；Gradium 报告在盲听两两比较中，母语者有 72.6% 的情况更偏好其声音而非五家竞品。
- 参数: sub-50 ms TTS latency (developer claim) · 1.4k voices · EN/FR/ES/DE/PT
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=qaaaXWs_bMg
- 图片: https://gradium.ai/assets/og-voice-ai.jpg
- 项目主页: https://gradium.ai

#### Qwen3-TTS — 阿里通义 (2025-09-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 研究者可以用文字描述一个声音（例如“一位疲惫的中年护士，语速很快”），并用可锁定版本的开源模型为情境中的每个角色生成可复用的声音。
- 内容: Qwen3-TTS 是通义千问团队的语音合成系列：2025 年 9 月起通过阿里云 API 提供，2026-01-22 以 Apache-2.0 协议开放 0.6B 和 1.7B 两个规模的权重。它用约 3 秒音频即可克隆音色，能根据文字描述设计新声音，并按指令调整说话风格，支持 10 种语言。闭源的 API 后续版本 Qwen-Audio-3.0-TTS 于 2026-07-14 推出。
- 实现方式: 双轨语言模型以流式方式由文本生成语音 token，再由两种分词器之一解码：12.5 Hz、16 层多码本分词器配轻量因果卷积网络（首个音频包 97 毫秒输出），或 25 Hz 单码本分词器配分块 DiT；训练数据超过 500 万小时语音。
- 参数: 0.6B / 1.7B · 10 languages · 3-s voice cloning · 97 ms first packet (developer-reported)
- 能力维度: 创作可及性, 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2601.15621 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=hPg_0QFJnFU
- 图片: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- 项目主页: https://qwen.ai/blog?id=qwen3tts-0115
- API 文档: https://www.alibabacloud.com/help/en/model-studio/qwen-tts-realtime
- 代码: https://github.com/QwenLM/Qwen3-TTS

#### MiMo-Audio — 小米 (2025-09-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 能用同样的声音把录好的场景续写下去，意味着只需几秒钟真实音频，就能生成多人声景：一群人、一场辩论或一段广播。
- 内容: MiMo-Audio（2025-09-19）是小米开源的 7B 音频语言模型：给它几秒钟音频，它就能用同样的声音、在同样的场景里接着说下去，生成脱口秀、辩论、朗诵或直播；只需几个示例，它还能完成训练中没有专门学过的声音转换、风格迁移和语音编辑。指令微调版本也能用语音作答。
- 实现方式: 统一的音频分词器同时保留语义与声学细节；采用分块编码与解码的 7B 音频语言模型，在超过一亿小时音频上做下一个 token 预测预训练，由此涌现出少样本上下文学习能力。
- 参数: 7B · >100M h pretraining audio
- 能力维度: 情境多样性, 感知真实感
- 论文: https://arxiv.org/abs/2512.23808 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=hA4aNg15g5g
- 图片: https://xiaomimimo.github.io/MiMo-Audio-Demo/assets/mimo-audio/model.png
- 项目主页: https://xiaomimimo.github.io/MiMo-Audio-Demo/
- 代码: https://github.com/XiaomiMiMo/MiMo-Audio

#### Eleven v3 — ElevenLabs (2025-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 语音 / 声音
- 核心想法: 把剧本变成有打断、有情绪的表演场景，降低录制多样化有声刺激材料的成本。
- 内容: ElevenLabs 发布时表现力最强的语音合成模型，可用 [whispers]、[sighs]、[excited] 等行内音频标签来“导戏”，并能以 70 多种语言生成多人对话。2025 年 6 月以 alpha 版发布，2026 年 2 月 2 日正式可用。
- 实现方式: 一种新的语音合成架构（细节未公开），根据文本上下文和方括号音频标签控制情绪、语气与非语言声音。
- 参数: 70+ languages · multi-speaker dialogue
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=zv_IoWIO5Ek
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/xffpzuby3yb-cover.webp
- 项目主页: https://elevenlabs.io/blog/eleven-v3
- API 文档: https://elevenlabs.io/docs

#### IndexTTS2 — 哔哩哔哩 (2025-06-23)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 时长控制让生成的语音准确落在指定时间点上；当语音必须与生成视频或预设的 VR 事件同步时，这一点必不可少。
- 内容: 哔哩哔哩 Index 团队的开源零样本语音合成模型：用一小段样本克隆声音，情绪与音色可分别控制，还能精确指定输出时长，正好满足配音所需。它的演示为电影和动画片段重新配音，涵盖中文与英文。
- 实现方式: 自回归的文本到语义 Transformer，通过显式的标记数量控制时长，并解耦说话人与情绪提示；之后接语义到梅尔谱模型和声码器。
- 能力维度: 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2506.21619 (arXiv 2025)
- 视频: https://index-tts.github.io/index-tts2.github.io/ex6/Let_the_Bullets_Fly_1.mp4
- 项目主页: https://index-tts.github.io/index-tts2.github.io/
- 代码: https://github.com/index-tts/index-tts

#### MiniMax Speech — 稀宇科技 MiniMax（海螺 AI） (2025-04-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 呼吸、迟疑和口头填充词，正是让合成声音听起来像人在说话、而不是播音员在念稿的关键，现在这些都可以直接写进脚本。
- 内容: MiniMax 的语音合成系列能用一小段无需转写的音频零样本克隆音色，支持 30 多种语言：Speech-02（2025-04-02）曾登上公开的 TTS Arena 榜首，Speech 2.5（2025-08-06）把语言扩展到 40 种，Speech 2.6（2025-10-29）降低了语音智能体场景下的延迟，Speech 2.8（2026-01-23）加入了呼吸、笑声以及“嗯”“呃”等口头填充词的标签。它通过 MiniMax API 和 MiniMax Audio 应用提供，没有开放权重。
- 实现方式: 自回归 Transformer 生成语音 token，并以可学习的说话人编码器为条件：该编码器无需转写即可从参考音频中提取音色；Flow-VAE 解码器提升波形质量（据 Speech-02 技术报告）。
- 参数: 32 languages (Speech-02) → 40 (Speech 2.5) · 10-s cloning sample (Speech 2.8, developer-reported)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2505.07916 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=fvfM1myv7yc
- 图片: https://filecdn.minimax.chat/public/58eca777-e31f-448a-9823-e2220e49b426.png
- 项目主页: https://www.minimax.io/news/minimax-speech-28
- API 文档: https://platform.minimax.io/docs/release-notes/models

#### Octave — Hume AI (2025-02-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 语音 / 声音
- 核心想法: 用描述来设计声音，实验者可以直接指定角色（“一位紧张的年轻急救员”），而不必在现成声音库里翻找。
- 内容: Hume 基于大模型的语音合成：能从剧本中推断台词该怎么说（低声说出秘密、得意地高喊），并能根据文字描述创造新的声音。之后的 Octave 2 扩展到更多语言。Hume 于 2026 年 10 月 2 日宣布停止提供 EVI 与 TTS API，访问将于 2026 年 11 月 13 日结束。
- 实现方式: 一个经训练能理解并合成语音的语音-语言模型，根据文本、表演指示和上下文预测语调、节奏与音色。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=rKcgsg0HBlY
- 图片: https://cdn.sanity.io/images/xqnc2for/production/9b31d5726693ff81fd8347008940845ea7824338-1080x1080.png?rect=0,257,1080,567&w=1200&h=630
- 项目主页: https://www.hume.ai/blog/octave-the-first-text-to-speech-model-that-understands-what-its-saying
- API 文档: https://dev.hume.ai/docs/text-to-speech-tts/overview

#### CosyVoice — 阿里通义 (2024-07)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 一个小巧、文档完善、支持流式输出的开源 TTS 模型，正是大多数会说话的虚拟角色研究原型实际在用的底层组件。
- 内容: CosyVoice 是阿里通义实验室的开源零样本语音合成系列，也是使用最广的开源 TTS 项目之一（截至 2026 年 10 月 GitHub 星标约 2.4 万）：CosyVoice 1（2024 年 7 月）可跨语言克隆音色，CosyVoice 2（2024 年 12 月）以 0.5B 模型实现低延迟双向流式合成，Fun-CosyVoice 3（论文 2025 年 5 月，0.5B 权重 2025 年 12 月开放）覆盖 9 种语言和 18 种汉语方言。CosyVoice v3 Plus 和 Flash 通过阿里云百炼 API 提供。
- 实现方式: 文本-语音语言模型预测有监督的语义语音 token，再由分块感知的流匹配模型转换为声学特征交给声码器；CosyVoice 3 增加了多任务训练的分词器、用于后训练的可微奖励模型，以及 100 万小时的训练数据。
- 参数: 0.3B (v1) · 0.5B (v2, Fun-CosyVoice3 open) · 1.5B (v3 paper) · 9 languages + 18 Chinese dialects (v3)
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2412.10117 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=q5IfFAF3q_s
- 图片: https://fun-audio-llm.github.io/pics/overview-cosyvoice.png
- 项目主页: https://github.com/FunAudioLLM/CosyVoice
- API 文档: https://www.alibabacloud.com/help/en/model-studio/newly-released-models
- 代码: https://github.com/FunAudioLLM/CosyVoice

#### GPT-SoVITS — RVC-Boss (2024-01)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音
- 核心想法: 只需一分钟某人的录音，就能在本地让脚本角色用上这个人的声音：这让刺激材料的配音变得极其容易，也同样容易被滥用。
- 内容: GPT-SoVITS（2024 年 1 月）是 MIT 协议的开源声音克隆语音合成工具包，带网页界面：用 5 秒样本即可零样本说出新音色，用约一分钟音频微调后相似度更高，支持中文、英语、日语、韩语和粤语。它先后更新到 v2 至 v4 和 v2Pro，截至 2026 年 10 月在 GitHub 上约有 6.4 万星标，是星标最多的开源 TTS 项目之一；开发者报告其在 RTX 4090 上的实时率为 0.014。
- 实现方式: GPT 式自回归模型根据文本和参考提示预测语义 token（来自中文 HuBERT 编码器），再由 SoVITS（VITS 系列）解码器用参考音色渲染出语音；后续版本换用了新的声码器并提高了采样率。
- 参数: zero-shot from 5 s · few-shot from 1 min · RTF 0.014 on RTX 4090 (v2 ProPlus, developer-reported) · MIT licence
- 能力维度: 创作可及性, 感知真实感
- 图片: https://github.com/user-attachments/assets/8c2a0e0a-7212-4b77-b5ef-2d192e09127f
- 项目主页: https://github.com/RVC-Boss/GPT-SoVITS
- 代码: https://github.com/RVC-Boss/GPT-SoVITS

#### RVC (Retrieval-based Voice Conversion) — RVC-Boss (2023-03)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 实时变声让参与者或实验助手能以另一个人的声音（不同年龄、性别或身份）说话，而用词和节奏仍是自己的，可以看作虚拟化身具身研究在声音上的对应物。
- 内容: RVC 是 MIT 协议的开源变声工具包（2023 年 3 月）：用约十分钟录音训练出目标音色，再把说话或歌声转换成这个音色；它还带有实时变声界面，开发者报告端到端延迟为 170 毫秒（使用 ASIO 音频驱动时为 90 毫秒）。截至 2026 年 10 月它在 GitHub 上约有 3.9 万星标，被广泛用于 AI 翻唱以及直播、游戏中的实时变声。
- 实现方式: 基于 VITS 的转换模型以输入语音的 HuBERT 内容特征和 RMVPE 音高为条件；用从目标说话人训练集中检索到的最近邻（top-1）特征替换输入特征，以抑制原说话人音色的泄漏。
- 参数: ~10 min training data · real-time GUI 170 ms end-to-end (90 ms with ASIO) (developer-reported) · MIT licence
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=pHhjg2JwdPI
- 项目主页: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- 代码: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI

### 音效、音乐与视频配音

生成拟音、环境声、音乐，以及与视频同步的配乐。

#### Lyria 4 — 谷歌 DeepMind (2026-12-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 语音与音频 → 输出: 音效、音乐与空间音频
- 核心想法: 为生成场景配的音乐可以逐个分轨地修改，而不必整首重来，并默认带有来源标记；代价是 Google 可实时操控的音乐流不复存在。
- 内容: Google DeepMind 的音乐模型，2026 年 12 月 15 日起在 Gemini API 正式提供，每次请求 0.10 美元。它能根据提示生成约 45 秒到 5 分钟的完整歌曲（48 kHz 立体声），也能围绕一段器乐录音、一段哼唱旋律或单个分轨来编曲，并支持多轮修改：续写、重绘某个时间段、改歌词，或者添加、移除、替换分轨。所有输出都带有 SynthID 水印和 C2PA 元数据。同一天，Google 关停了可实时操控的音乐模型 Lyria RealTime，且没有提供实时替代方案。
- 实现方式: Google 尚未公开模型架构；DeepMind 称该模型会先规划整首歌再生成，API 通过交互 ID 或思维签名在多轮编辑之间保留状态。
- 参数: 48 kHz stereo · about 45 s to 5 min · MP3 or WAV · $0.10 per request (paid tier) · SynthID and C2PA
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=7xRooahzm-8
- 图片: https://lh3.googleusercontent.com/fzKg0MJMkfrxWC8xEttJXbLTegMfz4LwWqeTk8q72teWMcO5h5utoy4wJ4Qum7QT0cOJRcK2_KtmgCvgNQu3DmbEJpfgzcnW2AZBOXtmpKC42rwqwQ=w1440-rw-lo
- 项目主页: https://deepmind.google/models/lyria/
- API 文档: https://ai.google.dev/gemini-api/docs/music-generation

#### LiveFoley — Yusheng Dai (2026-11-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频 → 输出: 音效、音乐与空间音频
- 核心想法: 可以为参与者此刻看到的任何画面实时生成声音，游戏引擎或世界模型场景不再需要为每个事件手工准备音效库。
- 内容: 一个流式视频生成音频的“声音引擎”，可以根据任意实时画面流（游戏引擎渲染、AR/VR 画面或摄像头画面）生成同步拟音，而不依赖自己的视频生成器。作者报告在单张 A800 GPU 上端到端延迟为 156 毫秒，时间对齐与离线模型相当，在游戏和头显画面上也能稳定生成长时音频。
- 实现方式: 因果自回归扩散：用“尾随滑动窗口”把非因果的片段级编码器（如 Synchformer）转成仅需 0.08 秒前瞻的流式模块，局部扩散 Transformer 头借助历史上下文为每个音频片段去噪，可变步长框架按场景在延迟与质量之间权衡。
- 参数: 156 ms end-to-end latency (1× A800) · 0.08 s visual look-ahead · DeSync 0.48 vs 0.47 offline
- 能力维度: 时间响应性, 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2611.05988 (arXiv preprint)
- 视频: https://dalision.github.io/livefoley-page/static/videos/overview/livefoley_demo.mp4
- 图片: https://dalision.github.io/livefoley-page/static/videos/overview/livefoley_demo_poster.jpg
- 项目主页: https://dalision.github.io/livefoley-page/
- 代码: https://github.com/dalision/livefoley

#### SFX v3 — ElevenLabs (2026-11-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 一句话就能生成可循环的环境声与分层音效，小团队也能为整个虚拟环境配声；但这是封闭模型，版本按厂商的时间表下线。
- 内容: ElevenLabs 的第三代文本生成音效模型，自 2026 年 11 月 2 日起向所有工作区开放：它更准确地执行包含多条指令的提示，能处理带音乐或人声的提示，高频削波更少，还能生成无缝循环。它是 ElevenLabs 音效、Studio 与 Flows 工具的默认模型，也为 Video to Music 添加的音效提供支持；v2 将于 2027 年 3 月 1 日下线。
- 实现方式: 通过 API 提供的专有文本生成音频模型（模型 ID 为 eleven_text_to_sound_v3），带循环选项；架构未公开。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=O4662zuKj2A
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/vemqqy7citb-OG%20Image%20SFX.webp
- 项目主页: https://elevenlabs.io/sound-effects
- API 文档: https://elevenlabs.io/docs/changelog

#### Instant Soundtracks 视频即时配乐（Instant Soundtracks） — ElevenLabs (2026-10-15)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频 → 输出: 音效、音乐与空间音频
- 核心想法: 音乐与音效以分开且带时间点的图层返回，而不是一条合成好的音轨，因此可以按实验条件分别修改。
- 内容: ElevenLabs 的一项功能：为上传的视频配上原创音乐，并在模型识别出的时刻放置生成的音效，例如标志出现时的“嗖”声；音效保留在独立的图层上，可以移动或替换。它还能把视频原有的音频作为曲风、速度与配器的参考，自 2026 年 10 月 15 日起在 ElevenCreative、ElevenMusic 和 API 中提供。
- 实现方式: 通过视频分析找出音效时机与情绪变化，驱动 ElevenLabs 的音乐模型（很可能是 Music v2）和音效生成，并对齐到编辑器时间线上的时间点。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=WtPiZ0ym13k
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/sm49fesxdni-Blog-cover.webp
- 项目主页: https://elevenlabs.io/blog/introducing-instant-soundtracks

#### Mirelo SFX 2.0 视频生成音效（Mirelo SFX 2.0） — Mirelo (2026-10-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 视频 → 输出: 音效、音乐与空间音频
- 核心想法: 把声音层重新从生成视频中分离出来，研究者可以固定画面，只改变听到的内容。
- 内容: 一个视频生成音效模型，无需重新生成画面就能替换片段的声音：它保留对白，去掉不需要的音乐，生成与动作同步、跨镜头保持一致的音效、拟音和环境声，单个视频最长 10 分钟。2026 年 10 月 14 日在 Mirelo 的工作室和 API 上线，也可在 fal、Runway 等平台使用。
- 实现方式: 以视频为条件的音频生成，包含对白检测与保留、非对白音频去除（架构未公开）；Mirelo 报告了与其他视频生成音效模型及视频模型原生音频的盲听比较。
- 参数: up to 10 min per pass (Studio and API)
- 能力维度: 感知真实感, 实验控制, 创作可及性
- 视频: https://x.com/MireloAI/status/2110360787780800611
- 图片: https://mirelo.ai/marketing/blog/mirelo-sfx-2-0-hero.jpg
- 项目主页: https://mirelo.ai/blog/mirelo-sfx-2-0

#### Soundwich：分层可控音频的视频生成（Soundwich） — Zhuo Ning (2026-09-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 音效、音乐与空间音频, 平面视频
- 核心想法: 独立音轨让生成的声音从片段的固定属性变成可操纵的实验变量：同一场景可以分别呈现有或没有警笛、人声的版本。
- 内容: Soundwich（西蒙弗雷泽大学与特拉维夫大学，2026-09-30）让现有的音视频联合生成模型输出相互同步、各自可控时间的独立音轨（人声、音乐、音效、环境声），而不是一条混音；这样就能在不重新生成画面的情况下调整某个声音的时间、静音、替换或重新混音。它无需训练，可直接运行在 LTX-2.5、MiniMax H3 等冻结的开源模型上。
- 实现方式: 无需训练的采样方案：为每个声源生成一条音轨，用共享的场景表示在音轨之间传递全局视听上下文，并把每条音轨的跨模态注意力引向它对应的画面声源。
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2610.00691 (arXiv preprint)
- 视频: https://pub-238c8a4431a4476c8eb0f5bd97a3846e.r2.dev/media/demo/20260926/video.mp4
- 项目主页: https://soundwich.avdemo.workers.dev/
- 代码: https://github.com/CodyNing/Soundwich

#### Passing — Ryu Furusawa, 索尼 (2026-09-23)
- 类型: 体验 / 艺术作品 · 时序: 实时流式
- 输入: 视频, 身体、面部与视线追踪 → 输出: 音效、音乐与空间音频, 平面视频
- 核心想法: 把视频生成音频模型当作一位实时“聆听者”，面对它从未见过的画面，并让观众的在场引导它听到什么。
- 内容: 一件影像装置：把一段连续拍摄的单轨列车车窗影像当作时空体重新采样，变成一段没有尽头、不断变化的旅程；摄像头检测屏幕前是否有人，并据此引导画面转换。影像流由索尼的实时视频生成音频模型 SpecMaskFoley 现场配声，为一个不再遵循常规时空的风景“设想”出可能的声音。
- 实现方式: 把帧堆叠成时空体并沿非线性轨迹切片；基于摄像头的在场检测选择片段；实时 SpecMaskFoley 生成同步声景。
- 能力维度: 共创与能动性, 反应性
- 论文: https://arxiv.org/abs/2609.27489 (NeurIPS 2026 Creative AI Track)
- 视频: https://vimeo.com/1188576972
- 图片: https://live.staticflickr.com/65535/55220401637_78df0d4611_b.jpg
- 项目主页: https://ryufurusawa.com/passing

#### 阶跃星辰 StepAudio 3 Gen 全要素音频生成（StepAudio 3 Gen） — 阶跃星辰 (2026-09-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 候补 / 抢先体验
- 输入: 文字提示, 语音与音频 → 输出: 语音 / 声音, 音效、音乐与空间音频
- 核心想法: 从生成一句台词走向生成一个声音情境：谁在说话、周围发生了什么、配什么音乐，都用文字一并设定。
- 内容: 一个通用音频模型，能根据一段描述生成完整的声音场景：多个角色以设计好的音色、情绪和方言彼此对话，再加上音效、环境声、背景音乐和演唱，并按指定顺序排在同一条时间线上。阶跃星辰于 2026 年 9 月 11 日以免费预览形式在 API 中发布（stepaudio-3-gen-preview），同时推出 StepAudio 3 TTS 与 Music。
- 实现方式: 在语音、音效与音乐共享的 12.5 Hz RVQ 码空间（16 × 2048）上做离散自回归生成：主干沿时间预测第一层码本，轻量因果 Transformer 补全其余十五层；采用考虑干扰的渐进式预训练，以保留大模型的文本能力。
- 参数: 12.5 Hz tokenizer · 16 × 2048 RVQ · free preview
- 能力维度: 创作可及性, 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2609.12945 (Technical report)
- 视频: https://stepaudiollm.github.io/step-audio-3-gen/video/gen-hero-overview.mp4
- 项目主页: https://stepaudiollm.github.io/step-audio-3-gen/
- API 文档: https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-gen

#### Suno v6 — Suno (2026-09-09)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 语音与音频 → 输出: 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 与唱片公司合作训练、而非抓取曲库，成了前沿音乐模型的卖点之一；当生成音乐出现在发表的研究或展出的作品中时，这一点很重要。
- 内容: Suno 2026 年的新一代音乐模型，与华纳音乐、BMG 和 Believe 合作开发；Suno 称其更快、更有表现力、可控性更强，同时对上传的音频和歌词进行未授权使用筛查。2026 年 10 月 1 日，Suno 又推出 Speech（测试版），把人声朗读与背景音乐作为一条音轨同时生成。
- 实现方式: 与唱片公司和版权方合作开发的音乐生成模型（架构未公开），并对上传内容做未授权素材筛查。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=_lHvWn2SNC4
- 图片: https://suno.com/blog/introducing-v6/opengraph-image?4a0be6b3238f1ddc
- 项目主页: https://suno.com/blog/introducing-v6

#### MiniMax Music 3.0 音乐生成模型（MiniMax Music 3.0） — 稀宇科技 MiniMax（海螺 AI） (2026-08-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 为实验室提供一个开放、可固定版本、能按段落控制的完整歌曲生成模型，而不是封闭的订阅应用。
- 内容: MiniMax 的开源权重歌曲模型：根据带段落标签的歌词和结构化描述（曲风、BPM、调性、人声、编曲），一次生成最长五分钟、带人声的完整歌曲。权重已发布在 Hugging Face 和 GitHub，也可通过 MiniMax API 调用。
- 实现方式: 混合语言模型：80 亿参数的全局大模型（由 Qwen3-8B 初始化）预测八层 RVQ 中的第一层以把握长程结构，6 亿参数的局部模型预测其余各层，再由 24 亿参数的流匹配解码器结合 Flow-VAE，从两者融合的隐藏状态渲染 32 kHz 音频。
- 参数: 8B global + 0.6B local LM · 2.4B flow matching · up to 5 min · 32 kHz
- 能力维度: 创作可及性, 实验控制, 情境多样性
- 图片: https://file.cdn.minimax.io/public/32b0b01d-d945-4c9d-a8e0-8bb9204737c2.png
- 项目主页: https://www.minimax.io/blog/minimax-music-3-0-next-generation-open-weights-production-ready-versatile-music-model
- 代码: https://huggingface.co/MiniMaxAI/MiniMax-Music3

#### Seed Audio 1.0 音频创作模型（Seed Audio 1.0） — 字节跳动 Seed (2026-07-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示 → 输出: 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 生成的是整个声音场景，而不是零散的片段，更接近人们在沉浸情境中真实听到的样子。
- 内容: 字节跳动 Seed 的场景级音频创作模型，用一个提示同时生成语音、音效、环境声与背景质感，让一句台词连同房间混响、脚步声和警报声一起出现。可通过 BytePlus 使用。
- 实现方式: 统一的生成框架，联合建模同一场景中的语音、音效与环境声（架构未公开）。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4mrsklaag.mp4
- 项目主页: https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model

#### Magenta RealTime 2 — 谷歌 DeepMind (2026-06-04)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 语音与音频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 把能即时响应的音乐生成器放到笔记本电脑上、交到演奏者手里，生成的声音环境能在约五分之一秒内跟上人的演奏，而且可离线运行、固定版本。
- 内容: Google DeepMind Magenta 团队的开源权重实时音乐模型：在 MacBook 上流式生成音乐，并随演奏者的 MIDI 键盘、音频示例或文字风格的变化即时跟随；同时发布了音乐软件插件和可演奏的示例乐器，用于音色克隆、风格融合和实时伴奏。
- 实现方式: 基于 SpectroStream 音频 token 与 MusicCoCa 风格嵌入的编解码器语言模型；此版改为仅解码器 Transformer，按帧（40 ms）自回归，MIDI 与风格条件逐帧对齐注入，并使用因果滑动窗口注意力；通过 MLX 编译，由 C++ 推理引擎在 Apple Silicon 上运行。
- 参数: 2.4B and 230M · 48 kHz stereo · 40 ms frames · ~200 ms control latency (vs ~3 s for Magenta RealTime 1) · real-time on Apple Silicon MacBooks (developer-reported)
- 能力维度: 时间响应性, 共创与能动性, 实验控制
- 视频: https://storage.googleapis.com/magenta-rt-public/magenta-rt-2/media/hero.mp4
- 图片: https://magenta.withgoogle.com/assets/magenta_realtime_2/jam.png
- 项目主页: https://magenta.withgoogle.com/magenta-realtime-2
- 代码: https://huggingface.co/google/magenta-realtime-2

#### Suno v5.5 — Suno (2026-03-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 语音与音频 → 输出: 音效、音乐与空间音频
- 核心想法: 个人声音与风格模型，让音乐生成从千篇一律的曲目走向个人自己的声音身份。
- 内容: Suno 歌曲生成器的 2026 年版本，新增 Voices（用你自己录制的声音演唱）、按创作者作品定制的模型，以及个人口味画像。它是 Suno v5（2025 年 9 月）的后续版本。
- 实现方式: 专有的歌曲生成模型（可能是基于音频标记的 Transformer），具备声音克隆与按用户定制模型的功能。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=eVlFcpX1VGA
- 图片: https://suno.com/blog/v5-5/opengraph-image?4a0be6b3238f1ddc
- 项目主页: https://suno.com/blog/v5-5

#### Lyria 3 — 谷歌 DeepMind (2026-02-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 音效、音乐与空间音频
- 核心想法: 从图像生成音乐，让配乐可以从场景的外观中推导出来，使音乐与场景保持一致。
- 内容: Google DeepMind 2026 年带人声的音乐模型，2026 年 2 月 18 日在 Gemini 应用中上线，随后推出生成完整歌曲的 Lyria 3 Pro（2026 年 3 月 25 日）和 Lyria 3.5（2026 年 9 月 3 日正式可用）。它接受文字和图像提示，所有输出都带 SynthID 水印。
- 实现方式: 带人声的生成式音乐模型（架构未公开），提供 30 秒片段与完整歌曲两种版本；输出带 SynthID 水印。
- 参数: 48 kHz stereo (Lyria 3 API) · 44.1 kHz stereo (Lyria 3.5)
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=Op8X8RmiE98
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/0217_KeywordHeaderFinalc.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/products/gemini-app/lyria-3
- API 文档: https://ai.google.dev/gemini-api/docs/music-generation

#### HeartMuLa — HeartMuLa team (2026-01-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频 → 输出: 音效、音乐与空间音频
- 核心想法: 一个实验室能自己运行、固定版本、并能逐段控制风格的模型，让研究中的音乐可以被有意地变化，而不是从封闭服务里反复抽签。
- 内容: 一组开源音乐基础模型，其中 HeartMuLa 生成模型可根据风格标签、歌词和可选的参考曲目写出带人声的完整歌曲，最长六分钟，还能为每个段落（前奏、主歌、副歌）分别指定风格。整套模型还包括 HeartCodec 音乐编解码器、歌词识别模型和音频文本对齐模型，均采用 Apache 2.0 许可（截至 2026 年 11 月 GitHub 星标 3.8k）。
- 实现方式: 基于大语言模型的生成器（30 亿参数全局主干加 3 亿参数局部解码器）预测 12.5 Hz 音乐编解码器的词元，由约 15 亿参数的流匹配解码器还原音频，并用强化学习加强风格与标签控制；作者称 7B 版本效果更好（尚未发布）。
- 参数: 3B + 300M generator · 12.5 Hz codec · songs up to 6 min · Apache 2.0
- 能力维度: 创作可及性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2601.10547 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=QebE-jVc0Ic
- 图片: https://heartmula.github.io/static/images/overview.png
- 项目主页: https://heartmula.github.io/
- 代码: https://github.com/HeartMuLa/heartlib

#### Stable Audio 2.5 — Stability AI (2025-09-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 快速的声音设计加上开源的同系列模型，使其成为可锁定版本、可复现的刺激材料制作方案。
- 内容: Stability AI 面向企业的音乐与声音设计模型；Stability 称其能在一块 GPU 上用不到两秒生成最长三分钟的曲目，并支持音频修补。开源的 Stable Audio Open（2024）和 Stable Audio 3 系列（2026 年 5 月，在 Hugging Face 上提供小型与中型的音乐与音效模型）为实验室提供了可下载的替代方案。
- 实现方式: 潜空间扩散 Transformer，采用对抗式相对-对比（ARC）后训练以实现少步采样，训练数据经过授权。
- 参数: up to 3 min of audio in < 2 s (Stability)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=zlldXbV72SM
- 图片: http://static1.squarespace.com/static/6213c340453c3f502425776e/62f2452bc121595f4d87c713/68af30c1f7616137793f399f/1765490304733/StableAudio2.5_Thumbnail_1x1_v5+%281%29.png?format=1500w
- 项目主页: https://stability.ai/news/stability-ai-introduces-stable-audio-25-the-first-audio-model-built-for-enterprise-sound-production-at-scale
- 代码: https://huggingface.co/stabilityai/stable-audio-3-medium

#### 混元 HunyuanVideo-Foley 视频拟音（HunyuanVideo-Foley） — 腾讯混元 (2025-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 在文字要求与画面内容之间取得平衡，声音设计师可以用提示来引导一个场景的拟音。
- 内容: 腾讯混元的开源“文本+视频到音频”模型，生成与画面匹配的高保真拟音和环境声。它的演示页在相同片段上与 MMAudio、FoleyCrafter 和 ThinkSound 并排对比。
- 实现方式: 多模态扩散 Transformer，采用音视频联合注意力与文本交叉注意力，并与自监督音频特征做表征对齐，在大规模自动筛选的数据集上训练。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2508.16930 (arXiv 2025)
- 视频: https://texttoaudio-train-1258344703.cos.ap-guangzhou.myqcloud.com/hunyuanvideo-foley_demo/demo_show/1-1.mp4
- 图片: https://opengraph.githubassets.com/4837e51d5700901b7328e37eca87975e75c4648e45fdbd4bfb31c6d00d89539f/Tencent-Hunyuan/HunyuanVideo-Foley
- 项目主页: https://szczesnys.github.io/hunyuanvideo-foley/
- 代码: https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley

#### Eleven Music — ElevenLabs (2025-08-05)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 经授权、可编辑的音乐生成，降低了随研究一同发表的刺激材料的版权风险。
- 内容: ElevenLabs 的音乐模型，可根据提示生成录音室品质、带或不带人声的歌曲，支持按段落编辑和多语言歌词；ElevenLabs 表示，通过与音乐版权方的授权合作，它可用于商业用途。之后推出了 Music v2 和 Music v2.5（2026 年 9 月 11 日）。最初的 music_v1 模型已弃用，将于 2027 年 1 月 31 日下线。
- 实现方式: 文本到音乐模型，可在结构层面控制段落、歌词与风格（架构未公开）。
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=VDwTSuKbrg8
- 图片: https://eleven-public-cdn.elevenlabs.io/payloadcms/qoyke7g9a6g-image%20(44).webp
- 项目主页: https://elevenlabs.io/blog/eleven-music-is-here
- API 文档: https://elevenlabs.io/docs

#### ThinkSound：思维链引导的视频配音（ThinkSound） — Huadai Liu, 阿里通义 (2025-06-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 声音设计变成一串可以检查的推理步骤，人可以逐个物体地加以引导。
- 内容: 一个开源的视频生成音频模型，先推理再配声：先为无声片段生成连贯的拟音，再让用户点选某个物体细化它的声音，最后根据文字指令编辑结果；每个阶段都由多模态大模型写出思维链来引导。由阿里通义语音团队连同 AudioCoT 数据集一起发布，论文发表于 NeurIPS 2025。
- 实现方式: 多模态大模型生成关于画面动态与声学环境的思维链描述，用来驱动统一的流匹配音频基础模型，覆盖生成、以物体为中心的细化和基于指令的编辑三个阶段。
- 能力维度: 创作可及性, 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2506.21448 (NeurIPS 2025)
- 视频: https://raw.githubusercontent.com/ThinkSound-Demo/ThinkSound-Demo.github.io/main/interactive/iter1/_8JGpCc5RI8_000160_stage1.mp4
- 项目主页: https://thinksound-project.github.io/
- 代码: https://github.com/QwenAudio/ThinkSound

#### 可灵 Kling-Foley 视频拟音（Kling-Foley） — 快手 / 可灵 (2025-06-24)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 展示了前沿视频团队如何先把声音做成独立、可适应时长的环节，再把音频并入视频模型本身。
- 内容: 快手可灵团队的视频生成音频模型：根据视频和可选的文字提示，生成与画面同步、任意时长的立体声音效与背景音乐。快手随之开源了工业级评测基准 Kling-Audio-Eval，但没有公开模型权重。
- 实现方式: 以文本、视频和逐帧特征联合为条件的多模态流匹配 MMDiT 预测 VAE 隐变量，解码为单声道梅尔谱，经 Mono2Stereo 模块转为立体声后再由声码器合成波形。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2506.19774 (arXiv 2025)
- 视频: https://p2-kling.klingai.com/kcdn/cdn-kcdn112595/00.mp4
- 图片: https://klingfoley.github.io/Kling-Foley/static/image/kling.png
- 项目主页: https://klingfoley.github.io/Kling-Foley/
- 代码: https://github.com/klingfoley/Kling-Foley

#### Lyria RealTime — 谷歌 DeepMind (2025-05)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 自适应配乐：音乐随情境的展开而变化，而不是从歌单里挑一首。
- 内容: 一个持续输出音乐流的模型，人们可以通过混合、调整文字提示的权重来实时引导音乐走向；它用于 MusicFX DJ，并曾在 Gemini API 中提供，直到 2026 年 12 月 15 日 Google 关停 lyria-realtime-exp 模型和 Live Music API（12 月 8 日宣布弃用），且未提供实时替代方案。其开源对应版本 Magenta RealTime 可在本地运行。
- 实现方式: 逐段生成音乐，以前面的音频以及可变、带权重的文字提示为条件（细节大多未公开；开源的 Magenta RealTime 很可能采用相同的流式方案）。
- 能力维度: 时间响应性, 共创与能动性
- 论文: https://arxiv.org/abs/2508.04651
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/media/lyria_realtime_header.mp4
- 项目主页: https://deepmind.google/models/lyria/lyria-realtime/

#### ReaLJam：人机实时即兴合奏（ReaLJam） — Alexander Scarlatos, 谷歌 DeepMind (2025-02-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 音效、音乐与空间音频
- 核心想法: 实时生成的伙伴之所以“能一起玩”，不只在于回应快，还在于它会把下一步打算展示出来。
- 内容: Google DeepMind Magenta 团队的网页应用：音乐人在 MIDI 键盘上弹旋律，Transformer 智能体实时为其配和弦，并在屏幕上显示它接下来打算弹的和弦，让人能提前预判；用户研究中有六位资深音乐人与它即兴合奏。
- 实现方式: 和弦智能体基于 ReaLchords（用强化学习微调、可在线伴奏的 Transformer），在服务器端根据会话历史不断预测接下来若干拍的和弦；客户端把这份计划与用户实时的 MIDI 输入同步、确认并显示出来。
- 能力维度: 共创与能动性, 时间响应性, 反应性
- 论文: https://doi.org/10.1145/3706599.3720227 (CHI EA 2025)
- 视频: https://www.youtube.com/watch?v=fMEYp-FAAfc
- 项目主页: https://arxiv.org/abs/2502.21267

#### MMAudio — Ho Kei Cheng (2024-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 快速、开源的拟音能力，让生成流程可以为每段视频配上可信的声音，但它不生成可懂的语音或有结构的音乐。
- 内容: 一个开源的视频配音模型，为无声视频添加同步的音效与环境声；作者报告最小的模型约 1.2 秒即可为 8 秒视频生成音频。它已成为被广泛使用的开源拟音基线。
- 实现方式: 基于流匹配的多模态 Transformer，在视频-音频与大规模文本-音频数据上联合训练，并用同步模块将音频与视频帧特征对齐。
- 参数: 157M-1.03B parameters · 8 s audio in ~1.2 s (small model, authors)
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2412.15322 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=YElewUT2M4M
- 图片: https://opengraph.githubassets.com/9338427bbd0a4344c8597ed9e14235a566d9f7d523bd22ebe5ebc26f20250eaa/hkchengrex/MMAudio
- 项目主页: https://hkchengrex.github.io/MMAudio
- 代码: https://github.com/hkchengrex/MMAudio

#### V2A（视频生成音频）（V2A (video-to-audio)） — 谷歌 DeepMind (2024-06-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 逐帧跟随画面的声音，把一段无声的生成视频变成视听事件。
- 内容: Google DeepMind 的视频配音研究：为无声视频生成配乐、音效甚至对白，并可用可选的正向与反向文字提示来引导。
- 实现方式: 扩散模型以编码后的视频帧和文本为条件，从噪声中逐步生成音频；训练时使用 AI 生成的声音标注与对白文本；输出带 SynthID 水印。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=9Q0-t8D9XFI
- 项目主页: https://deepmind.google/discover/blog/generating-audio-for-video/

### 空间与全景声音频

在三维空间中定位与渲染的声音，为头显生成或升混。

#### SepGen：单一模型中的多音轨音视频分离与生成（SepGen） — Aviad Dahan, 谷歌 (2026-10-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 视频 → 输出: 音效、音乐与空间音频, 平面视频
- 核心想法: 空间渲染需要按声源分开的音频：一个人声和声音可分离的生成场景，无论参与者站在哪里都能听得对。
- 内容: SepGen（特拉维夫大学与谷歌，2026-10-08）扩展了一个预训练的音视频生成模型，使其在一次采样中同时输出视频、混音音轨，以及每个带文字描述的声源各自的波形，例如对话中每位说话人一条音轨；在分离模式下，它可以按文字描述拆分已有录音。分离出的声源可以在三维场景中定位和移动，从而渲染空间音频；代码、权重和数据均已开源。
- 实现方式: 微调音视频联合生成模型，使其在混音之外，按每个声源的文字描述额外输出音频流；分离模式下保持输入混音不变，从中提取被描述的声源。
- 能力维度: 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2610.11361 (arXiv preprint)
- 视频: https://sepgen.github.io/figures/demo.mp4
- 图片: https://sepgen.github.io/figures/og.png
- 项目主页: https://sepgen.github.io/
- 代码: https://github.com/AviadDahan/SepGen

#### WorldSonus：为世界模型配上声音（WorldSonus） — Pengjun Fang (2026-10-06)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频, 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 声音可以和可玩的世界模型同步实时生成，并在体验过程中被改变方向，而不是事后为成片补配。
- 内容: 一个流式视频生成音频模型，目标是为交互式世界模型配上声音：随着画面帧到来，它以 100 毫秒为单位生成立体声，跟随镜头运动与场景布局，并能在生成过程中接受新的声音指令。作者报告其实时率为 0.41，在开放领域的视频生成音频基准上与离线双向模型质量相当；权重以非商用许可发布。
- 实现方式: 对音频片段做因果自回归扩散，用面向音频的字幕流程生成按片段编号调度的提示，并以从立体声与全景声录音中整理出的立体声数据进行监督训练。
- 参数: stereo · 100 ms chunks · RTF 0.41 · CC BY-NC 4.0 weights
- 能力维度: 时间响应性, 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2610.08760 (arXiv 2026)
- 视频: https://soundreactor-wbench-public-728750562872-20260920.s3.us-east-2.amazonaws.com/demo-v1/overview-ust-l4-smaller-hq-20261007-v1/h264/overview.mp4
- 图片: https://noizai.github.io/WorldSonus/assets/method-overview-v27.png
- 项目主页: https://noizai.github.io/WorldSonus/
- 代码: https://github.com/NoizAI/WorldSonus

#### StereoBind：音视频联合生成中的动态立体声（StereoBind） — Hanmo Chen (2026-09-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 生成视频的原生音频开始带有方向感，这正是头显所需、而单声道配乐缺少的线索。
- 内容: 把音视频联合生成扩展到立体声，让生成的声音随画面中的声源左右移动，作者称之为“动态空间对应”。西安电子科技大学与 vivo 团队还构建了带运动轨迹的立体声音视频数据集 StereoWorld-29K，以及衡量音画空间一致性的 StereoWorldBench。
- 实现方式: 用运动轨迹为音视频联合生成器提供条件：视觉运动绑定建立声源对应，空间轨迹编码器表示声源的绝对位置，残差轨迹 RoPE 刻画相对运动。
- 参数: StereoWorld-29K dataset · StereoWorldBench
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2609.38748 (arXiv 2026)
- 视频: https://vivocameraresearch.github.io/Stereo-Bind-Project/media/case-video.mp4
- 图片: https://vivocameraresearch.github.io/Stereo-Bind-Project/media/teaser.jpg
- 项目主页: https://vivocameraresearch.github.io/Stereo-Bind-Project/

#### Audible World Models：为三维世界生成空间感知的声音（Audible World Models） — Duowen Chen (2026-09-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 音效、音乐与空间音频
- 核心想法: 把声音放进世界状态而不是渲染出的视频里，访客绕着声源走动时，声源仍待在原处。
- 内容: 一个无需训练的流程，为文本生成的三维世界配上位置固定的声源：先构建世界的全景三维代理，找出发声物体与环境声区域，为每一项合成干声，再按听者的移动渲染其听到的声音。在 80 个生成场景上，作者（佐治亚理工学院与杜比）报告其空间一致性高于以文本、视频和全景图为条件的基线；论文发表于 NeurIPS 2026。
- 实现方式: 全景图转三维代理并做语义分层，按标签合成干声，把声源锚定到重建的几何上，再用几何声学传播做随听者位置变化的渲染。
- 参数: 80 generated scenes evaluated
- 能力维度: 持久性, 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2609.38444 (NeurIPS 2026)
- 图片: https://arxiv.org/html/2609.38444v1/img/Picture2.png
- 项目主页: https://arxiv.org/abs/2609.38444

#### OmniDream：从任意视频生成沉浸式视听体验（OmniDream） — Zitong Lan (2026-09-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 音效、音乐与空间音频, 360° / 立体视频
- 核心想法: 任意一段普通视频都能变成可以环顾、且各个方向听起来都对的场景，无需录制空间音频。
- 内容: 把一段无声、视野狭窄的视频变成 360° 视听场景：在把画面扩展为全景的同时，为每个可见声源单独生成声音，经模拟场景传播后渲染成空间音频，观众转头环顾时声音始终与画面对齐。宾夕法尼亚大学的作者报告，其音画对齐、空间正确性与主观沉浸感均优于基线。
- 实现方式: 无需训练：以物体为中心的音频表示把每个声源的本征声音与场景相关的声学效果分开，从而分别生成声源、用物理方法模拟传播，并渲染为一阶全景声。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2609.36295 (arXiv 2026)
- 视频: https://huggingface.co/spaces/CuriousAlien000/spatial-audio-360-demo/resolve/main/media/elephant/elephant_acoustic.mp4
- 图片: https://arxiv.org/html/2609.36295v1/teaser_v2.png
- 项目主页: https://huggingface.co/spaces/CuriousAlien000/spatial-audio-360-demo

#### ViSAGe：视频生成空间音频（ViSAGe） — Jaeyeon Kim (2025-06-13)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频, 镜头路径 / 位姿 → 输出: 音效、音乐与空间音频
- 核心想法: 可随头部追踪变化的视频空间声音：从立体声配乐迈向属于头显中三维场景的音频。
- 内容: 根据一段无声的视野视频及其镜头方向生成一阶全景声，使听者转头时声源仍停留在画面中对应的位置。作者还发布了 YT-Ambigen 数据集，包含约 10.2 万段带全景声的 YouTube 片段。
- 实现方式: 基于神经编解码器的自回归模型，以 CLIP 视频特征、分块能量图和镜头方向为条件生成全景声各声道，并提出了新的空间音频评测指标。
- 参数: first-order ambisonics (4 channels)
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2506.12199 (ICLR 2025)
- 视频: https://www.youtube.com/watch?v=awUvswKbNyQ
- 项目主页: https://jaeyeonkim99.github.io/visage/

#### OmniAudio：从 360° 视频生成空间音频（OmniAudio） — Huadai Liu (2025-04-21)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频 → 输出: 音效、音乐与空间音频
- 核心想法: 与生成的 360° 视频天然配合：让一段被观看的全景画面变成一个在听觉上也有空间感的地方。
- 内容: 根据 360° 视频生成一阶全景声，使全景片段的声景在各个方向上都与观看者周围的画面一致。作者构建了 Sphere360 数据集，包含 10.3 万多段带空间音频的真实 360° 片段。
- 实现方式: 先在空间与非空间音频上做自监督流匹配预训练，再用全景视频与视野视频特征的双分支进行条件生成。
- 参数: first-order ambisonics · Sphere360 103K clips
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2504.14906 (ICML 2025)
- 视频: https://www.youtube.com/watch?v=Bg1xqWy0ugs
- 图片: https://opengraph.githubassets.com/a2469ea8c177f6d51c3aaafca025bf2971cf0717b6912d3d141e00bc591ac654/liuhuadai/OmniAudio
- 项目主页: https://github.com/liuhuadai/OmniAudio
- 代码: https://github.com/liuhuadai/OmniAudio

#### Both Ears Wide Open：语言驱动的空间音频生成（Both Ears Wide Open (BEWO)） — Peiwen Sun (2024-10-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 文字提示, 图像 → 输出: 音效、音乐与空间音频
- 核心想法: 用文字控制声音的位置与移动，作者无需声音引擎就能为 VR 场景编排空间线索。
- 内容: 根据文字描述生成双耳空间音频，按描述放置并移动声源（例如左边一只狗在叫，然后跑到右边），也接受图像提示。作者发布了约一百万对“文本—空间音频”的 BEWO-1M 数据集。
- 实现方式: SpatialSonic：单阶段潜空间扩散模型，由具备空间感知的文本与图像编码器以及方位角状态条件引导，在 BEWO-1M 上训练。
- 参数: binaural stereo · BEWO-1M dataset
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2410.10676 (ICLR 2025)
- 图片: https://peiwensun2000.github.io/bewo/static/I2A_audios/image_001.jpg
- 项目主页: https://peiwensun2000.github.io/bewo/
- 代码: https://github.com/PeiwenSun2000/Both-Ears-Wide-Open

#### Sounding Bodies：由身体姿态与音频建模人体三维空间声音（Sounding Bodies） — Xudong Xu, Meta (2023-11-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 音效、音乐与空间音频
- 核心想法: 空间上正确的身体声音，才让“同在”的虚拟化身听起来真的同在；这个模型把它与被追踪的姿态联系起来。
- 内容: 根据头显麦克风音频和被追踪的身体姿态，渲染人体发出的完整三维声场（说话、脚步、拍手、打响指），让虚拟人从任何听音位置听起来都正确。与 Meta Reality Labs Research 合作完成。
- 实现方式: 神经网络把头戴麦克风信号与三维身体姿态映射为身体周围的声场，训练数据来自大型球形麦克风阵列录制的多视角采集。
- 能力维度: 感知真实感, 行为似真性
- 论文: https://arxiv.org/abs/2311.06285 (NeurIPS 2023)
- 图片: https://opengraph.githubassets.com/041b4f76c06e31a7107b494fd5503ebe36ad06f5021380c741bc640d600a9a6c/facebookresearch/SoundingBodies
- 项目主页: https://github.com/facebookresearch/SoundingBodies
- 代码: https://github.com/facebookresearch/SoundingBodies

## 交互式世界模型

以动作为条件的模型：根据键盘、手柄或智能体的输入生成世界的下一刻，例如 Genie 及其同类。已经可以“玩”，但持久性、可控性与头显支持仍是未解问题。

### 通用世界模型

由文字或一张图像生成可交互的世界：Genie 3、Project Genie、GWM-1、Mirage、Odyssey、Matrix-Game、Hunyuan-GameCraft……

#### 动则所见，见则所动：结合人体动作的世界建模（See as I Move, Move as I See: World Modeling with Human Motion） — Jungbin Cho (2026-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 图像, 视频 → 输出: 平面视频, 动作 / 动画
- 核心想法: 看与动可以互相预测，所以同时学会这两个方向的模型，就是一个由全身而不是几个按键驱动的第一人称世界模型。
- 内容: SeeMo 把“人看到什么”和“人怎么动”当作一个相互耦合的过程来建模。给定身体动作和起始视角，它生成这段动作会带来的第一人称视频；给定第一人称视频，它还原出背后的身体动作；也可以两者一起生成。作者报告，其姿态误差（PA-MPJPE）比使用真实相机位姿的最强基线低 6.6%，视频的 FVD 比 EgoControl 低 28.9%。由宾夕法尼亚大学与延世大学、KAIST、卡内基梅隆大学、LG AI Research 合作完成，代码尚未发布。
- 实现方式: 冻结的视频生成器和冻结的动作生成器之间，用可训练的 Visuomotor Bridges 连接；其中的 Temporally Local Grouped 注意力让视频帧与时间上邻近的动作帧交换信息。
- 参数: Motion-to-video, video-to-motion and joint generation · 6.6% lower PA-MPJPE than the strongest ground-truth-camera baseline · 28.9% lower FVD than EgoControl
- 能力维度: 反应性, 感知真实感
- 论文: https://arxiv.org/abs/2612.28024 (arXiv 2026)
- 视频: https://lgai-research.github.io/SeeMo/assets/nymeria/m2v01.mp4
- 图片: https://lgai-research.github.io/SeeMo/assets/teaser.jpg
- 项目主页: https://lgai-research.github.io/SeeMo

#### Seed-World 1.0 Preview — 字节跳动 Seed (2026-12-16)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流, 平面视频
- 核心想法: 把“世界”和“到访”分开：世界是可以反复使用的起点，每次会话则是一次有日志、可回放的运行，交互式生成因此成了可以保存、比较和研究的对象。
- 内容: 字节跳动首个以豆包名义正式发布的世界模型，2026 年 12 月 16 日在火山引擎 FORCE 大会上亮相，目前在火山方舟上邀测。Seed-World 1.0 Preview 可根据一段文字、一张首帧图片或两者结合，实时生成一个可由用户操控的世界：用 W/A/S/D 键和鼠标移动与转动视角，用文字指令改变场景（例如“让天色变暗”），也可以拖出一条路径，或采纳系统给出的建议。每次会话最长 60 秒，结束后生成一段 720p、24 帧/秒的 MP4 和记录每次交互的 JSONL 日志。一个“世界”可以保存下来，在新的会话中再次打开。
- 实现方式: 模型（doubao-seed-world-1-0-preview-261215）通过火山方舟以实时流的形式提供；Web SDK（@volcengine/seed-world）发送按键、鼠标、文字和拖拽路径事件并接收画面。会话结束后，服务返回视频和交互日志。
- 参数: Up to 60 s per session · output 720p, 16:9, 24 fps MP4 plus a JSONL interaction log · controls: W/A/S/D, mouse, text, drag path · invitation-only on Volcano Ark
- 能力维度: 反应性, 共创与能动性, 实验控制
- 视频: https://asset.ark-doc-resources.cn/videos/seed-world/seed-world-kitchen.mp4
- 图片: https://asset.ark-doc-resources.cn/images/seed-world/seed-world-kitchen.png https://asset.ark-doc-resources.cn/images/seed-world/seed-world-prism.png
- 项目主页: https://ark.volcengine.com/region:cn-beijing/docs/seed-world-1-0
- API 文档: https://ark.volcengine.com/region:cn-beijing/docs/seed-world-web-sdk

#### CSVR：代码作世界模拟器，视频模型作实时渲染器（CSVR: Code as a World Simulator, Video Models as Real-Time Renderers） — Junhao Chen (2026-12-15)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 世界模型不一定要自己记住一切：状态和规则可以交给普通代码，视频模型只当渲染器，把粗糙的画面变得真实。
- 内容: CSVR 把世界保存在代码里，视频模型只负责把它画出来。一个持久的 3D 仿真保存场景的全部状态，包括镜头之外发生的事，并为每名玩家的相机渲染一幅带明暗的粗糙画面；因果视频模型再把这路画面变成细致的视频，在单张 H800 GPU 上约为每秒 24 帧。由于状态保存在仿真器里，画面外的动作同样会改变玩家之后看到的内容，多名玩家也可以共享同一个世界。由清华大学与南洋理工大学、南京大学、香港理工大学、香港科技大学合作完成，代码和适配器权重已公开。
- 实现方式: 仿真器把状态投影成每个相机的带明暗粗糙 RGB 视频。秩为 32 的 LoRA 适配器把 LTX-2.5 改造成因果渲染器，用成对的引擎视频训练；去噪早期优先处理新到的引导帧，生成与解码交叠进行。两步去噪时在单张 H800 上达到每秒 24.01 帧，帧龄中位数为 1.62 秒。使用带明暗的 RGB 引导时运动端点误差为 0.70 像素，白模为 0.87，结构代理为 1.03；48 个 WorldDraft 场景中有 40 个事件时序正确。
- 参数: 24.01 fps on 1× H800 (2 steps), 25.45 fps on 2× H800 with pre-encoded guides · median frame age 1.62 s · endpoint error 0.70 px · correct timing in 40 of 48 WorldDraft scenes · off-screen actions handled in 7 of 8 settings
- 能力维度: 持久性, 实验控制, 时间响应性
- 论文: https://arxiv.org/abs/2612.25010 (arXiv 2026)
- 视频: https://yisuanwang.github.io/CSVR/demo.mp4
- 图片: https://yisuanwang.github.io/CSVR/film.jpg
- 项目主页: https://yisuanwang.github.io/CSVR
- 代码: https://github.com/yisuanwang/CSVR

#### Just-in-Time Worlds：随你所到之处生长的智能体世界模型（Just-in-Time Worlds: An Agentic World Model That Grows Where You Go） — Canyu Zhao, 腾讯 ARC 实验室 (2026-12-14)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 文字提示 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 把世界状态保存在方框和代码里，把外观交给视频模型，因此视线之外的世界也能继续运转；智能体只需要大致说明东西在哪里。
- 内容: 一个在人走到之前才搭建起来的世界。编程智能体在用户到达之前，用带标签的三维方框布置好每个新区域，并为非玩家角色编写行为程序；世界引擎执行这些程序并保存每一次改变，流式视频模型再根据投影到二维的方框渲染出用户看到的画面。用户或角色改动过的东西会保持改动后的样子，镜头移开时角色仍在继续行动。由浙江大学、腾讯 ARC Lab 和南京大学完成，代码和权重已公开；作者说明，受训练规模限制，画面外观和细微动作仍有瑕疵。
- 实现方式: 建造智能体在用户周围和前进方向上不断添加 16 米见方的三维方框区块，NPC 智能体编写行为程序；引擎把可见的方框投影到二维，流式视频模型根据这些方框、实体描述、首帧、上一段画面以及按相机位姿检索出的两段更早画面，生成每段 17 帧的视频。模型用约 10 万段带有二维跟踪框的真实视频学会这种接口，不需要任何三维标注。
- 参数: 832×480 · one 17-frame block in 1.26 s with 4 denoising steps · about 100,000 training clips · released video checkpoint is a LoRA on MiniMax-H3
- 能力维度: 持久性, 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2612.22951 (arXiv 2026)
- 视频: https://volcverse.github.io/JiT-World/assets/demos/highlights-reel.mp4
- 图片: https://volcverse.github.io/JiT-World/assets/fig/fig1.webp https://volcverse.github.io/JiT-World/assets/demos/highlights-reel.jpg
- 项目主页: https://volcverse.github.io/JiT-World/
- 代码: https://github.com/TencentARC/JiT-World

#### Synchro：用视角—时间自回归学习统一的视频世界模型（Synchro: Learning a Unified Video World Model with View-Time Autoregression） — Zun Wang, Adobe (2026-12-02)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 视频, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让生成的世界可以共享：多个视角之间，以及与此前所见之间保持一致，包括发生在视野之外的事件。
- 内容: 北卡罗来纳大学教堂山分校、Adobe Research 与 Roblox 提出的视频世界模型，用同一个网络处理单人、多人以及基于视频的探索：从任意领域的图像或视频出发，长时间实时生成最多四个同步视角，因此几名玩家可以在同一个生成世界中活动，一名玩家也可以同时看到第一人称和第三人称画面。
- 实现方式: 视角—时间自回归每次生成某一视角的一个视频块，以所有已给定和已生成观测构成的共享记忆为条件，并用稀疏的视角—时间注意力检索记忆；多视角学生模型由双视角教师模型蒸馏而来，训练数据 SyncOpenVid 把真实视频重新渲染成同步的多视角组。
- 参数: up to 4 views in real time · 1.3B backbone (developer-reported)
- 能力维度: 持久性, 共创与能动性, 时间响应性
- 论文: https://arxiv.org/abs/2612.04228 (arXiv 2026)
- 视频: https://videos.zunwang.org/sizzle.mp4
- 项目主页: https://synchro-world-model.github.io/

#### ABot-World-0.5 — 高德地图 (2026-11)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 把世界模型的目标定为"后果站得住"：掉下去的东西就留在那里，并影响接下来发生的事；同时生成与画面同步的声音。
- 内容: 高德的第二代交互式世界模型，2026 年 11 月下旬发布，12 月 3 日公开技术报告：人可以从一张图或一段提示出发，用键盘操控场景，包括攻击、跳跃和驾驶，物体会作出物理反应，而且后果会延续下去。模型分为 Iris-5B 和 Halo-30B：前者开放权重（Apache 2.0），可在单张消费级显卡上运行；后者通过 ABot World Studio 在云端生成带同步声音的画面流。
- 实现方式: Iris-5B（动作条件视频）和 Halo-30B（音视频联合扩散 Transformer）在多达 120 万段由 PhysTracer 筛选并标注因果事件的交互片段上训练，并把推演中的失败样例回收为训练数据；少步因果蒸馏和流式解码器让 Halo 能够实时运行。
- 参数: Iris 5B (open weights) · Halo 30B · Halo 720p · 24 fps with synchronised audio on 4× B200 · 1.2M interaction clips (developer-reported)
- 能力维度: 行为似真性, 反应性, 持久性
- 论文: https://arxiv.org/abs/2612.05986 (Technical report 2026)
- 视频: https://www.youtube.com/watch?v=4Fr4jEAvu1A
- 图片: https://amap-cvlab.github.io/ABot-World/assets/world-05/ABot-World-0.5-poster.png
- 项目主页: https://amap-cvlab.github.io/ABot-World/
- 代码: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris

#### Project Genie：接入 Genie 4、Project Genie 智能体与社区画廊（Project Genie with Genie 4, the Project Genie agent and a community gallery） — 谷歌 DeepMind, 谷歌 (2026-11-18)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 创作一个生成的世界变成了一场对话，成品还能发布出来供他人进入和改编；不过 Google 仍把镜头延迟、复杂的物理交互、音频精度和场景的长期恒常性列为尚未解决的问题。
- 内容: Google 的 Project Genie 网页应用在 2026 年 11 月的更新，面向符合条件的 Google AI Ultra 订阅用户逐步开放：模型选择器里加入了 Genie 4，人可以一边在世界中行走一边输入提示词，改变天气、放进一个角色或让情节转向，并带有生成的声音与对白；新的 Project Genie 智能体通过对话为世界搭建视觉风格和背景配乐；新增的社区画廊让人发布、探索并改编彼此的世界。Genie 3 仍可选用，单次体验最长 3 分钟，可用 360° 全景图作为起点，并能把多个世界串联起来；Google AI Pro 会员可加入候补名单。
- 实现方式: Project Genie 智能体调度 Google 的多模态模型，生成世界的开场画面和背景配乐；随后由 Genie 4 或 Genie 3 根据移动操作和输入的提示词实时生成世界；Gemini 模型可以在一旁观察体验过程，给出下一步去向的建议，或自动触发世界中的事件；所有视频与音频都带有 SynthID 水印。
- 参数: Genie 3 runs up to 3 min per generation (up from 60 s) · 360° panorama grounding · world chaining · Google AI Ultra rollout, Google AI Pro waitlist (developer-reported)
- 能力维度: 创作可及性, 共创与能动性, 反应性
- 视频: https://www.youtube.com/watch?v=EDp4IoAUsXY
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/resized_ProjectGenie_Thumbnail_v02.width-1300.png
- 项目主页: https://deepmind.google/blog/genie-4-is-now-available/
- API 文档: https://labs.google/projectgenie

#### PAN 2 — MBZUAI Institute of Foundation Models (2026-11-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 任何拥有大显存 GPU 的人都可以问“如果我先这样、再那样，会发生什么”，并看到一个可公开检查的回答；不过约三分之二的多步计划仍会漏掉某一步。
- 内容: MBZUAI 基础模型研究院推出的开源权重世界模型：给定一张起始图像和/或一段文字，以及用自然语言写出的一串动作，它会把接下来发生的事生成为最长 20 秒的视频，让智能体在行动前预演不同计划的结果。代码与 290 亿参数的扩散模型权重于 2026 年 11 月以 Apache 2.0 许可发布；它模拟的是“动作到结果”，并不是可实时游玩的世界。
- 实现方式: 采用生成式潜在预测（GLP）架构：先由一个外部的指令型大语言模型（“概念推理器”，报告中主要用 Kimi K3，也测试了 Claude Opus 5.5 与 GPT-6 Astra）把观察与动作改写为带时间戳的结构化世界状态描述，再由一个从零训练的 290 亿参数 MMDiT 潜在扩散模型（配合冻结的 Qwen3.5-9B 文本编码器与 Wan 2.2 VAE）把这段描述渲染成视频。
- 参数: 29B diffusion backbone · 704×1248 · 24 fps · ~10 s default, up to 20 s · 50 sampling steps · ~58 GB bf16 + ~19 GB text encoder · Apache 2.0 · full-plan completion ~1 in 3 (developer-reported)
- 能力维度: 行为似真性, 情境可达性, 实验控制
- 视频: https://huggingface.co/IFM/PAN2-TEST/resolve/main/assets/video.mp4
- 图片: https://huggingface.co/IFM/PAN2/resolve/main/assets/report/architecture.png
- 项目主页: https://huggingface.co/IFM/PAN2
- 代码: https://github.com/ifm-ai/PAN2

#### Frameboy (Atlas in real time) — World Labs (2026-11-05)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 镜头路径 / 位姿, 图像, 多视角拍摄 / 扫描 → 输出: 交互式帧流
- 核心想法: 一旦生成速度跟得上镜头，人们就不再预先规划镜头，而是直接探索；World Labs 也承认目前仍需昂贵的云端 GPU。
- 内容: World Labs 发布的研究预览版浏览器演示：一个为速度优化的 Atlas 世界模型变体在云端 GPU 上运行，你操控镜头时，它以最高 15 fps 把新生成的画面推流到浏览器；可以游览由单张图片扩展出的想象世界，也可以游览用多视角照片重建的真实地标。同样的流式模式也加入了 World Labs 的场景搭建应用 Viewfinder，作为实时浏览叠加层。
- 实现方式: 基于 Atlas 的自回归逐帧新视角生成，镜头控制精确到像素；模型经过蒸馏与推理加速优化，并以一组空间视点作为上下文——这些视点或由 Atlas 先围绕种子图像生成，或来自多视角拍摄。
- 参数: up to 15 fps · cloud-GPU streaming to the browser · single image or multi-view capture as input
- 能力维度: 时间响应性, 持久性, 创作可及性
- 视频: https://www.youtube.com/watch?v=m0LlkSEbAnI
- 图片: https://www.worldlabs.ai/images/blog/atlas-realtime-frameboy-daydream.jpg
- 项目主页: https://www.worldlabs.ai/blog/atlas-realtime

#### Genie 4 — 谷歌 DeepMind (2026-10-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 键盘与手柄动作, 文字提示, 图像 → 输出: 交互式帧流, 音效、音乐与空间音频, 对话 / 文本
- 核心想法: 把会动、会说话的人和他们的声音放进一个可以实时操控的世界，并把剧情交给一个盯着画面的语言模型；但 DeepMind 也承认，体验时间一长，细节和物体恒常性仍会漂移。
- 内容: Google DeepMind 的第四代 Genie 世界模型（2026-10-27 发布）可实时生成照片级逼真的世界：人用键盘和镜头控制在其中探索，并能在体验中途用文字改变世界，比如换天气或加入一个人；同一个模型还会生成环境声、音乐和角色的对白，场景里的人会移动、作出反应并开口回应。在面向受信测试者的研究预览之后，它于 2026-11-18 在 Project Genie 中向符合条件的 Google AI Ultra 订阅用户开放，并于 2026-11-19 通过 Gemini API（Interactions API）付费层和 Google AI Studio 向开发者开放，生成的世界约每秒 0.10 美元，单次会话上限 120 秒。
- 实现方式: 建立在 Gemini 系列之上：Gemini Omni 让外观与行为贴近真实世界，Gemini 3.8 Flash 则在回路中运行，把用户的文字提示改写成适合当前场景的指令，把目标拆成步骤，检查新生成的画面是否完成了每一步，并在两次输入之间引导世界演进；DeepMind 称这是迈向“混合世界模型”的早期一步，未公布架构；API 文档（2026 年 11 月）说明画面是在一个滚动的时间窗口上生成的，并不维护持久的三维场景。
- 参数: 1280×720 · 24 fps · 48 kHz stereo audio · keys respond in ~0.2–0.5 s, text events in ~1–2 s · sessions capped at 120 s, stability may degrade past 60–90 s · ~US$0.10/s on the Gemini API (API documentation, 2026-11) · Gemini 3.8 Flash in the loop · SynthID on video and audio
- 能力维度: 感知真实感, 行为似真性, 时间响应性
- 视频: https://www.youtube.com/watch?v=sFfPkUJd_Jk
- 图片: https://lh3.googleusercontent.com/i7iotPkcMbMubxRzAdriO5wsIsowROonBvjLNnmPbOaRgEb1k4LKTBqay5VrcPpZi0R4il_bYCCsPYQ0Gy_-XbAw66azAGEfE-E6_9Izz5apP0BMJVE=w1200-h630-n-nu-rw
- 项目主页: https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/
- API 文档: https://ai.google.dev/gemini-api/docs/genie

#### 混元 Hy-Nomas（Hy-Nomas） — 腾讯混元 (2026-10-23)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 让人在体验中途改变生成世界变得像写提示词一样自由，适合需要按时机引入事件、又不想重启场景的实验者。
- 内容: 腾讯混元（Hy）开源的视频世界模型，一段一段地生成世界：每段之间，人可以随意输入指令（加入物体、改变风格或场景、描述角色的动作），也可以给出镜头路径，世界会在已生成内容的基础上继续下去。
- 实现方式: 分段自回归的双流 MMDiT，以 Qwen2.5-VL 文本编码器、镜头交叉注意力和覆盖全部历史片段的持久 KV 缓存为条件，蒸馏到 8 步去噪，并用微调的 PixelUMM 解码器解码；同时发布 Hy-Nomas-Bench（280 个测试用例，覆盖多轮提示、导航与空间记忆），以及电影风格和双臂机器人画面的 LoRA。
- 参数: 1280 × 720 · 24 fps · 8-step distilled segments · 120 s worlds tested on 8 × B200
- 能力维度: 共创与能动性, 持久性, 创作可及性
- 视频: https://x.com/TencentHunyuan/status/2113676827114053892
- 图片: https://hy-nomas.hy.tencent.com/gallery/promo-draft-v2-20261023.jpg
- 项目主页: https://hy-nomas.hy.tencent.com/
- 代码: https://github.com/Tencent-Hunyuan/Hy-Nomas

#### Murea-Inworld — Murea Labs (2026-10-13)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频, 音效、音乐与空间音频, 对话 / 文本
- 核心想法: 把故事状态（由智能体维护，并与实际渲染出的画面核对）和音视频渲染分开，使生成场景中的每一轮都能保留后果。
- 内容: 一个交互式音视频故事世界：玩家输入接下来发生什么，世界智能体 Murea-Mind 决定故事如何推进，并记录角色、物体、地点和剧情进度，再由快速生成器把这一轮渲染成带声音和台词的视频片段；历史可以分支，多名玩家也可以在同一个镜头里行动。
- 实现方式: Murea-Mind 规划每一轮，并把渲染结果写回世界状态；Murea 音视频生成器有两种配置：Murea-Pro（多轮交互，蒸馏版 720p）和 Murea-Fast（8 步蒸馏）；代码和权重发布在 GitHub 和 Hugging Face，arXiv 论文已预告。
- 参数: Murea-Pro: 3.6 s to generate a 5.04 s 720p clip on NVIDIA RTX PRO 6000 Blackwell GPUs · Murea-Fast: 8 steps, 121 frames at 24 fps · WBench Full-289 overall 81.13 (self-evaluated)
- 能力维度: 持久性, 共创与能动性, 行为似真性
- 视频: https://murea-labs.github.io/InWorld/page/assets/video/inworld-demo-720p.mp4
- 图片: https://murea-labs.github.io/InWorld/page/assets/img/og-murea-inworld.jpg?v=type-unified-20261015
- 项目主页: https://murea-labs.github.io/InWorld/
- 代码: https://github.com/Murea-Labs/InWorld

#### WorldPlay2 — Haiyu Zhang (2026-09-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 在提示中把“世界是什么”“我是谁”“现在发生什么”分开，是在运行中的世界里编排事件的一步。
- 内容: 腾讯混元 WorldPlay（HY-World 1.5）的后续研究，作者多有重合：一个实时世界模型，由键盘与镜头动作以及结构化文字共同驱动，文字分别设定场景、被控角色和定时事件（点燃炉灶、气球升起），并在更长的旅程中保持一致。
- 实现方式: 分解式混合控制（逐帧对齐的动作，加上拆分为场景、实体与事件三个字段的描述），把历史帧压缩为紧凑记忆 token 的可学习压缩器，以及蒸馏为少步自回归学生模型的 “Stable Forcing” 方法。
- 能力维度: 实验控制, 持久性, 反应性
- 论文: https://arxiv.org/abs/2609.35560 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=_pFzHHslhgc
- 图片: https://worldplay2.github.io/assets/figures/overview.webp
- 项目主页: https://worldplay2.github.io/
- 代码: https://github.com/WorldPlay2/WorldPlay2

#### Agora-2：多智能体世界模型（Agora-2） — Odyssey (2026-09-24)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 共享的生成世界是社会情境的前提；Agora-2 展示了它的可行性，但目前局限于一款游戏的画面世界。
- 内容: 一个可游玩的多智能体世界模型研究预览：最多 20 名人类与 AI 智能体实时共处于同一个生成世界，每个人的动作都会改变其他人看到的画面；训练数据来自《暗黑破坏神 II》的游戏录像。
- 实现方式: 以配对了观察、动作与游戏状态的《暗黑破坏神 II》录像训练的世界模型，根据多名参与者的同时动作预测共享状态；相较 Agora-1（2026 年 5 月）参与人数增加 5 倍，并支持多个环境。
- 参数: up to 20 participants · real-time (developer-reported)
- 能力维度: 共创与能动性, 持久性, 行为似真性
- 视频: https://framerusercontent.com/assets/ZfcIM6TLKcPbbzfURMa87Lo6ww.mp4
- 图片: https://framerusercontent.com/assets/G8pOTIjyosApbiNbN1y31BVpbM.jpeg
- 项目主页: https://odyssey.ml/introducing-agora-2
- API 文档: https://agora.odyssey.systems

#### PixVerse R2（爱诗科技）（PixVerse R2） — 爱诗科技 PixVerse (2026-09-22)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 键盘与手柄动作, 文字提示, 语音与音频 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 让后果在运行中的世界里延续，再加上语音输入，使世界模型向审讯、访谈这类交互情境靠近。
- 内容: 一个用于连续音视频交互的实时世界模型：用户用 WASD 移动，用提示改变天气或召来车辆，也可以说话或添加参考素材，而这些改变的后果会延续下去；PixVerse 自己的演示中包括实时审问一名 AI 嫌疑人。
- 实现方式: 在 PixVerse 音视频模型之上，把不同速率的移动、提示、音频与参考输入融合进同一个连续生成循环。
- 能力维度: 反应性, 持久性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=PEGqOLcdVIs
- 图片: https://media.pixverse.ai/asset/blog/pixverse-r2-real-time-omni-world-model-cover-v5.webp
- 项目主页: https://pixverse.ai/en/model/pixverse-r2

#### Astronex-World 1.0 — Astronex (2026-09-17)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 一个小型开源模型用同一个动作接口处理镜头、游戏操控与机器人，便于在不同具身形态下测试同一情境。
- 内容: 一个以 Apache 2.0 协议开源权重的世界模型基座：根据提示或首帧，在镜头轨迹、连续动作和具身标识的条件下预测视频，并接受在推演中指定位置插入的文字事件；其因果版本可在单张 48 GB GPU 上实时流式生成。
- 实现方式: 基于 Wan2.2-TI2V-5B 视频先验，用 PRoPE 编码相机参数，以 64 维动作流调制每一层 Transformer，并提供带跨块 KV 缓存的块因果版本；五个训练阶段均在两张 NVIDIA L20 上完成。
- 参数: 5B parameters · 832×480 · 24 fps on one L20 48 GB (developer-reported)
- 能力维度: 实验控制, 反应性
- 论文: https://arxiv.org/abs/2609.20034 (arXiv 2026)
- 视频: https://world.astronex.com.cn/assets/videos/Astronex_01_720p24.mp4
- 图片: https://world.astronex.com.cn/assets/img/teaser.jpg
- 项目主页: https://world.astronex.com.cn/
- 代码: https://github.com/Astronex-Robotics/Astronex-World

#### DAO 道与 JING 镜（DAO and JING） — 原初之境科技 (2026-09-17)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 键盘与手柄动作, 文字提示, 图像 → 输出: 交互式帧流, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 把世界本身与世界的画面分开：后果保存在一个明确的共享状态里，不会因某个观察者离开而消失；视频模型只渲染每位观察者能感知到的部分。
- 内容: XGEN Labs 推出的生成式世界模拟，分为两部分：DAO 是一个世界引擎，记录角色、物体与空间的状态，让自主角色按各自目标行动，并按规则与世界时间推进一切；JING 是一个模型，根据每位观察者能感知到的内容生成第一人称的画面与声音。截至 2026 年 10 月，公开的只有 JING：开源权重可以把一段预先写好的键盘与文字操作序列生成为 5–15 秒的片段；DAO、因果实时版 JING 以及项目页上的多观察者小镇只出现在视频与技术报告中，尚未发布。
- 实现方式: DAO 维护一张实体图、角色状态（意图、情绪、需求）、世界时钟与正在发生的事件；它按可达性与规则检查接受或拒绝动作，以有序的更新循环推进状态，并用快照与事件历史保存下来，再按感知范围、视野与遮挡为每位观察者生成交给 JING 的条件。JING 在 MiniMax-H3 音视频联合 DiT 的基础上加入 FiLM 镜头控制编码器，用重采样强制（resampling forcing）训练分块因果生成，按注意力键相似度检索音视频记忆，并以 VMM 初始化、DMD 蒸馏到四步。已发布的 JING-Flash-v1 是四步双向版本。
- 参数: JING-Flash-v1 · 4-step bidirectional · video + stereo audio · reference demo on 6× H100 · Hugging Face Space: 5–15 s at 1344×768 or 960×544, 24 fps · WBench Full 81.0 (#1 on 2026-09-17, #2 behind Murea-Pro by 2026-10-12; self-evaluated) · Navi 81.9 (#2) · no latency figure published
- 能力维度: 持久性, 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2610.19726 (arXiv 2026)
- 视频: https://resources.xgenlabs.ai/research/videos/research-jing-dao-xgen-jing-demo-20260916.mp4
- 图片: https://huggingface.co/XGENlabs/XGEN-JING/resolve/main/assets/xgen-jing-cover.jpg?v=5d27805a7323 https://resources.xgenlabs.ai/research/images/research-jing-dao-nori-poster.jpg https://resources.xgenlabs.ai/research/images/research-jing-dao-jing-hero-loop-poster.jpg
- 项目主页: https://xgenlabs.ai/research/generative-world-simulation
- 代码: https://github.com/XGEN-Labs/XGEN-JING

#### Zing-0.5：动作与文字实时联合控制的可玩世界（Zing-0.5） — 涌跃智能 (2026-09-15)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 键盘与文字同时控制，让人能在场景进行中改变事件走向；开发者报告的成本让长时间体验变得便宜。
- 内容: 涌跃智能（Seedleap.ai）推出的开源权重 5B 世界模型：玩家用键盘在生成的世界中行走，同时可以输入文字改变接下来发生的事，且无需重新开始生成；开发者称其以 832×480、24 fps 运行，每分钟流式画面的服务器租用成本约 0.009 美元。
- 实现方式: 把带力度信息的键盘输入与时间对齐的文字指令统一作为条件；在多提示词连续视频上训练的片段级教师模型，通过 DMD 监督块因果学生模型；四步生成配合保留上下文的流式推理，并以基于 SGLang 的 WebSocket 服务部署。
- 参数: 5B · 832×480 · 24 fps · ~US$0.009 per stream-minute (developer-reported) · WBench navigation 81.0
- 能力维度: 共创与能动性, 时间响应性
- 论文: https://arxiv.org/abs/2609.17909 (arXiv 2026)
- 视频: https://cdn.jsdelivr.net/gh/seedleap/zing-world-model@main/assets/case0.mp4
- 项目主页: https://zing.loopit.me/
- 代码: https://github.com/seedleap/zing-world-model

#### GWM Worlds 2 — Runway (2026-09-03)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 文字提示, 镜头路径 / 位姿, 图像 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 把“持续存在的东西”（场景、角色、规则）与“发生的事”（带时间戳的事件）分开，这与实验者编排情境的方式非常接近。
- 内容: 一个可游玩世界模型的研究预览，同时流式生成画面与声音；一个人扮演角色，另一个人可以用发给任何对象的文字动作“导演”场景，比如挥剑、说一句话，或让房间进水。
- 实现方式: 基于 Runway 的音视频生成模型，由“WorldPrompt”驱动：包含场景、角色与规则的创世提示、首帧、带时间戳的自由文本动作流，以及逐帧镜头输入。
- 参数: 720p · 24 fps · 48 kHz audio · no preset session length (developer-reported)
- 能力维度: 共创与能动性, 实验控制, 反应性
- 视频: https://www.youtube.com/watch?v=pmjyB-lc4KQ
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/research/gwm-worlds-2/images/gwm-worlds-2-card.webp
- 项目主页: https://runway.com/research/introducing-gwm-worlds-2

#### HelixWorld — Noiz AI (2026-09-03)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 候补 / 抢先体验
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 随头部与镜头移动而变化的空间声音正是头显体验所需要的；它是最早直接生成、而不是事后配音的世界模型之一。
- 内容: Noiz AI 与香港科技大学推出的实时世界模型，同时生成视频与随镜头变化的立体声：声场随视角转动，声音随引发它的动作起止；网页预览版可以把上传的照片变成带声音的可进入世界，代码以 Apache 2.0 协议开源。
- 实现方式: 以 6 自由度镜头轨迹和用户动作为条件的双向音视频教师模型，在带有度量级相机位姿的立体声数据集上训练，再蒸馏为因果、低延迟的学生模型。
- 参数: 768×512 · 24 fps · real-time factor 0.77 on one H800 (developer-reported)
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2609.38123 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=cSLm_BPwJ2U
- 项目主页: https://helixworld.org/
- 代码: https://github.com/NoizAI/HelixWorld

#### EchoWM：可进入的开源全模态世界模型（EchoWM） — 京东 (2026-08-24)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像, 文字提示 → 输出: 交互式帧流, 音效、音乐与空间音频, 语音 / 声音
- 核心想法: 声音与画面在世界模型内部一起生成，进入的场景从一开始就有合适的声音，而不是事后再配音。
- 内容: 京东开源的全模态世界模型，属于 JoyAI-Echo 1.5 的一部分：用户以第一或第三人称在场景中移动时，它同时生成 720p 视频以及环境音、音乐与语音，并在长时会话中保持同步。
- 实现方式: 把离散指令与连续位姿统一映射为真实尺度的相对六自由度轨迹；第三人称下相机与角色的运动关系直接从数据中学习；借助专门的数据引擎、渐进式音视频联合训练与自回归后训练，把生成延伸到长时程。
- 参数: 720p · video + ambient sound, music, speech
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2608.23189 (arXiv 2026)
- 视频: https://echovideo.jd.cn/Echo15/wm/assets/optimized/featured/hero-reel.mp4
- 项目主页: https://echo-team-joy-future-academy-jd.github.io/Echo-1.5-Page/wm/
- 代码: https://github.com/jd-opensource/JoyAI-Echo

#### Khora：可按人数扩展的多智能体世界模型（Khora） — RhOS.ai, Ophilus.AI (2026-08-09)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 把“世界里发生了什么”与“每个人看到了什么”分开；一旦共享的社会情境里不止寥寥几人，就需要这种拆分。
- 内容: 一个多智能体世界模型：维护一份共享的世界状态，每名玩家的画面都通过查询这份状态渲染出来，因此推理时可以加入更多观察者而无需重新训练；RhOS.ai 与 Ophilus.AI 在《反恐精英》类地图上展示了它，提供在线演示，并称成本随视角数量大致线性增长。
- 实现方式: 把世界状态的演化与画面渲染解耦，并以与人数无关的渲染机制引入其他智能体的信息，使跨视角一致性来自共享状态，而不是依赖视频生成器内部各观测流之间的稠密注意力。
- 参数: any number of agents at inference · ~linear scaling with views (developer-reported)
- 能力维度: 共创与能动性, 持久性
- 论文: https://arxiv.org/abs/2608.08600 (arXiv 2026)
- 视频: https://rhos.ai/research/khora/assets/videos/HIGHLIGHT1.trimmed.mp4
- 图片: https://rhos.ai/research/khora/assets/images/khora-social-preview.jpg
- 项目主页: https://rhos.ai/research/khora

#### AlayaWorld — Alaya Lab (2026-07-08)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 开放的不只是权重，还有训练代码与数据，这才让实验室能够用自己的情境重新训练世界模型。
- 内容: 一个可游玩视频世界的开源全栈框架，公开了训练与推理代码、权重以及部分训练数据：15B 自回归模型在屏幕摇杆控制镜头的情况下以 720p、24 fps 流式生成，可随时切换提示，每段可连续生成一分钟以上且无明显漂移。
- 实现方式: 分块自回归视频生成，经 DMD 蒸馏为少步推理；在带漂移的历史上训练，并用“误差库”重新注入累积伪影；v1.1（2026 年 8 月）把基于深度扭曲的空间记忆换成流式三维点缓存渲染器。
- 参数: 720p · 24 fps · 15B parameters · over 1 min per rollout (developer-reported)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2607.06291 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=n0jIEg7taTI
- 项目主页: https://alaya-lab.github.io/AlayaWorld/
- 代码: https://github.com/AlayaLab/AlayaWorld

#### LingBot-World 2.0（蚂蚁灵波）（LingBot-World 2.0） — 蚂蚁灵波科技 (2026-07-08)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 键盘与手柄动作, 图像 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 把世界模型与两个大模型智能体搭配：一个负责行动、一个负责导演，这一模式可以直接对应实验中的“同谋者”与“实验者”角色。
- 内容: 第二代 LingBot 世界模型（又名 LingBot-World-Infinity），灵波科技称其为首个可交互一小时的世界模型：交互时长不设上限，支持攻击、射箭、施法等动作和文字驱动的事件，并配有智能体框架：“驾驶员”智能体负责游玩，“导演”智能体负责添加场景元素。
- 实现方式: 通过因果预训练实现无上限的推演，蒸馏出实时版本，并加入智能体框架：驾驶员智能体规划角色行为，导演智能体随场景推进合成新的环境元素。
- 参数: 720p · 60 fps real-time variant · hour-long sessions (developer-reported) · 14B causal-fast, causal-pretrained and bidirectional plus 1.3B causal-fast (480p) checkpoints · CC BY-NC-SA 4.0
- 能力维度: 持久性, 反应性, 共创与能动性
- 论文: https://arxiv.org/abs/2607.07534 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=78l_RW_f12c
- 图片: https://raw.githubusercontent.com/Robbyant/lingbot-world-v2/main/assets/teaser.png
- 项目主页: https://technology.robbyant.com/lingbot-world-v2
- API 文档: https://www.reactor.inc/lingbot-world-v2
- 代码: https://github.com/Robbyant/lingbot-world-v2

#### MoWorld — Moxin (2026-07-07)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 不依赖 NVIDIA 硬件的实时世界模型，会改变谁能负担得起运行它们，在中国尤其如此。
- 内容: 一个在国产 NPU 上训练和部署的“闪电”交互视频世界模型（代码面向华为昇腾）：Moxin 称其可连续控制生成、最高 50 fps，推理成本为现有世界模型方案的 30%–50%；曾在 2026 年世界人工智能大会展出，并于 2026 年 9 月开源。
- 实现方式: 用三维原生数据引擎生成几何一致的训练片段，配合课程式跨帧预训练、去噪步数蒸馏，以及 NPU 上的混合精度并行推理框架。
- 参数: up to 50 fps on NPUs · 30–50% of reference inference cost (developer-reported)
- 能力维度: 时间响应性
- 论文: https://arxiv.org/abs/2607.06216 (arXiv 2026)
- 视频: https://moxin-tech.github.io/moworld/moworld/videos/0.mp4
- 项目主页: https://moxin-tech.github.io/moworld/
- 代码: https://github.com/Moxin-Tech/moworld_base

#### DreamX-World 1.0 — 高德地图 (2026-06-15)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 把 2026 年主要的持久性与事件控制技术集于一个模型，是了解通用世界模型现状的一个参照点。
- 内容: 高德（阿里巴巴）的通用交互世界模型：根据文字或图像，在镜头漫游中流式生成写实、游戏或风格化的世界，用户回到原处时保留先前的画面，并能响应提示的事件；截至 2026 年 10 月只公开了技术报告。
- 实现方式: 通过因果强制与 DMD 式蒸馏，把双向视频生成器改造为少步自回归模型；采用 E-PRoPE 相机编码、按相机几何检索记忆、事件指令微调与强化学习对齐；训练数据包括虚幻引擎渲染、游戏录像与真实视频。
- 参数: up to 16 fps on eight RTX 5090 (developer-reported)
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2606.16993 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=6IWCQWWgPNU
- 项目主页: https://amap-ml.github.io/DreamX_World/
- 代码: https://github.com/AMAP-ML/DreamX-World

#### MoVerse：基于全景高斯骨架的实时视频世界模型（MoVerse） — Yang Zhou (2026-06-11)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 交互式帧流, 高斯泼溅 / 辐射场
- 核心想法: 在视频渲染器下面垫一层显式三维骨架，转头再回来时几何保持不变，画面依然逼真。
- 内容: 一个实时世界模型，把一张普通照片变成可以漫游的场景：先补全为 360° 全景，再提升为持久的三维高斯“骨架”，最后沿用户的相机路径渲染出照片级视频；由优酷（阿里巴巴）Orange 3DV 团队推出，作者报告帧率为 8 fps。
- 实现方式: 用拓扑感知的扩散模型把输入扩展为重力对齐的 360° 全景；通过全景几何感知的残差预测，把全景提升为三维高斯骨架；再由以高斯渲染为条件的视频渲染器（双向教师模型蒸馏为因果学生模型）把骨架渲染结果转成视频。
- 参数: 1 image in · 360° panorama → 3D Gaussian scaffold · 8 fps (developer-reported)
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2606.13376 (arXiv 2026)
- 视频: https://orange-3dv-team.github.io/MoVerse/assets/videos/moverse.mp4
- 图片: https://orange-3dv-team.github.io/MoVerse/assets/pipeline_overview.png
- 项目主页: https://orange-3dv-team.github.io/MoVerse/
- 代码: https://github.com/Orange-3DV-Team/MoVerse

#### minWM：实时交互视频世界模型全栈开源框架（minWM） — 生数科技（Vidu） (2026-05-28)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 镜头路径 / 位姿, 图像, 文字提示 → 输出: 交互式帧流
- 核心想法: 把实时世界模型的配方变成实验室能在开源骨干模型上复现的流程。
- 内容: 生数科技（Vidu 背后的公司）开源的端到端框架与教程：把现有的文生视频或图生视频模型改造成可控相机、少步自回归、低延迟流式输出的世界模型，并在 Wan2.1-1.3B 与 HunyuanVideo-1.5-8B 上做了演示。
- 实现方式: 先为双向视频扩散模型加入相机控制微调，再套用 Causal Forcing / Causal Forcing++ 流程（自回归扩散训练、因果 ODE 或一致性蒸馏、非对称 DMD），得到少步自回归生成器；也可用于改造 HY-WorldPlay 等现有世界模型。
- 参数: Apache-2.0 · backbones Wan2.1-T2V-1.3B, HunyuanVideo-1.5-TI2V-8B
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2605.30263 (arXiv 2026)
- 视频: https://github.com/user-attachments/assets/99c25915-7fe7-4a20-a2c4-9d291502fccf
- 项目主页: https://github.com/shengshu-ai/minWM
- 代码: https://github.com/shengshu-ai/minWM

#### Gamma-World (γ-World) — Fangfu Liu, 英伟达 (2026-05-27)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 社会情境需要多人共享的世界；这个模型增加参与者时无需针对人数重新训练。
- 内容: 一个世界模型：两到四名可独立操控的玩家同时在同一个生成世界中行动，每人看到的共享场景保持一致，应用从多人游戏延伸到真实机器人协作；作者称其能以 24 fps 对动作作出响应。
- 实现方式: “单纯形旋转智能体编码”（把智能体表示为 RoPE 角度空间中正单纯形的顶点，身份无需固定槽位），用可学习枢纽 token 实现线性跨智能体代价的“稀疏枢纽注意力”，以及把扩散教师模型蒸馏为带 KV 缓存的因果学生模型。
- 参数: 2–4 players · 24 fps (developer-reported)
- 能力维度: 共创与能动性, 反应性
- 论文: https://arxiv.org/abs/2605.28816 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/sil/projects/gamma-world/videos/16-all.mp4
- 项目主页: https://research.nvidia.com/labs/sil/projects/gamma-world/

#### Project Genie：街景锚定（Project Genie: Street View grounding） — 谷歌 DeepMind, 谷歌 (2026-05-19)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让生成的世界锚定在一条真实的街道上，使基于具体地点的情境成为可能；但它只是带风格化的起点，随着移动会逐渐偏离。
- 内容: 2026 年 I/O 大会上的更新，让 Project Genie 可以从真实地点出发：用户在地图上为美国某处放置图钉，选择“海洋世界”或“黑白电影”等风格并描述角色，Genie 便基于街景图像生成世界；同日向全球 Google AI Ultra 订阅用户开放。
- 实现方式: 通过谷歌的 Maps Imagery Grounding 调取街景图像作为开场画面的条件，之后由 Genie 3 根据用户动作实时延续世界。
- 参数: U.S. places at launch · global Google AI Ultra rollout (developer-reported)
- 能力维度: 情境可达性, 感知真实感, 创作可及性
- 视频: https://storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/GeoGenie_hero_small_kA4AQO6.mp4
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/projectgenie-social.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie-expands/
- API 文档: https://labs.google/projectgenie

#### Starchild-1 — Odyssey (2026-05-17)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 语音与音频, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 把声音纳入世界模型的交互回路；在许多情境中，人听到的东西（一个声音、一声警报）正是驱动其行为的关键。
- 内容: 一个世界模型的研究预览：用户持续输入文字、语音与动作时，它实时生成同步的声音与画面，场景中的环境声、对话和事件都随之改变。
- 实现方式: 把一个双向音视频基础模型因果蒸馏为自回归世界模型，并用异步 KV 缓存处理长时推演中音频与视频不同的时间尺度（据 Odyssey 技术报告）。
- 能力维度: 感知真实感, 反应性, 时间响应性
- 视频: https://framerusercontent.com/assets/k0v24lxPs3XttPIexzq95yIYE.mp4
- 图片: https://framerusercontent.com/assets/jGMTDQnPXnvR324lQwGegNJDIg.jpg
- 项目主页: https://odyssey.ml/introducing-starchild-1

#### SANA-WM：高效的分钟级世界模型（SANA-WM） — 英伟达 (2026-05-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 文字提示 → 输出: 平面视频
- 核心想法: 小到能在一张消费级显卡上运行的模型就能生成一分钟可控相机的世界，让单台实验室机器也能做世界生成。
- 内容: 英伟达开源的 26 亿参数世界模型，原生训练即面向一分钟、720p、沿给定六自由度相机路径运动的视频；英伟达称其画质可与 LingBot-World、HY-WorldPlay 相当而成本低得多：在 64 张 H100 上训练 15 天，每段一分钟视频只需一张 GPU。
- 实现方式: 用混合线性注意力（逐帧 Gated DeltaNet 加 softmax 注意力）处理长上下文，采用双分支相机控制、带长视频精修器的两阶段生成流程，并从约 21.3 万段公开视频中提取真实尺度的六自由度相机位姿作为监督。
- 参数: 2.6B · 720p · 60 s clips · distilled NVFP4 variant denoises a 60 s clip in 34 s on one RTX 5090 (developer-reported)
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2605.15178 (arXiv 2026)
- 视频: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/WM/media/videos/hero_reel_v9.mp4
- 项目主页: https://nvlabs.github.io/Sana/WM/
- 代码: https://github.com/NVlabs/Sana

#### 快乐生蚝（HappyOyster） — Alibaba Token Hub (ATH) (2026-04-16)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验, 公开 API
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 把世界模型当作现场导演工具：人可以随时介入，也能回溯到某一刻改走另一条分支，更像在运行一个情境，而不是渲染一段视频。
- 内容: 阿里巴巴推出的实时世界模型产品：在“执导”模式中，用户可用文字、语音或图片引导一段持续演进的场景，最长三分钟；在“漫游”（后改为“冒险”）模式中，可以第一或第三人称探索不断延展的世界。2026 年 6 月 17 日的 HappyOyster 1.0 加入了冲刺、跳跃、攻击、骑马或进入载具等动作，并可回溯到关键时刻，让剧情走向另一条分支。
- 实现方式: 一个原生多模态视频模型，在长视频数据上训练，把文字、导航动作和图像作为持续的控制信号，在同一条流中生成音频与视频；架构细节未公开。
- 参数: Directing up to 3 min at 480p / 720p · Wandering up to 1 min at 480p (developer-reported)
- 能力维度: 创作可及性, 共创与能动性, 反应性
- 视频: https://www.youtube.com/watch?v=HQYY3xUl6AY
- 图片: https://alizila.oss-us-west-1.aliyuncs.com/uploads/2026/06/Image1.png https://alizila.oss-us-west-1.aliyuncs.com/uploads/2026/04/HappyOyster.png
- 项目主页: https://www.alizila.com/alibaba-launches-happyoyster-a-world-model-product-for-real-time-immersive-creation-and-interaction/
- API 文档: https://fal.ai/happy-oyster

#### Waypoint-1.5 — Overworld (2026-04-09)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让世界模型跑在消费级硬件上：实验室可以离线运行、记录会话，并避开云端延迟。
- 内容: 一个开源权重的实时世界模型，可在游戏电脑上本地运行或通过串流使用，把一段提示或一张图像变成可探索的第一人称世界；它是 Waypoint-1（2026 年 1 月）的后继，2026 年 10 月 Waypoint 2 正在分批邀请开发者内测。
- 实现方式: 实时扩散世界模型，配有把用户输入改写为种子图像、合成视频与对齐操控信号的提示流程；分为 720p 与 360p 两档，可本地运行或串流。
- 参数: up to 720p · 60 fps · 1B parameters · consumer GPUs (developer-reported)
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2609.37107 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=W2vDzB4KvxU
- 图片: https://over.world/blog/waypoint-1-5/og.jpg
- 项目主页: https://over.world/blog/waypoint-1-5
- 代码: https://huggingface.co/Overworld/Waypoint-1.5-1B

#### InSpatio-WorldFM — InSpatio 空间智能 (2026-03)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 逐帧独立生成、而不是按视频窗口生成，可以降低延迟；当“镜头”就是人的头部时，这一点很重要。
- 内容: 一个开源的实时“帧模型”：镜头移动时独立渲染生成场景的每一帧，并在消费级 GPU 上保持多视角一致；演示中用于生成一致场景的模型属于内部模型，不在开源范围内。
- 实现方式: 用显式三维锚点与隐式空间记忆保证多视角一致；分三阶段把预训练图像扩散模型变成可控帧模型，再通过少步蒸馏变成实时生成器。
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2603.11911 (arXiv 2026)
- 视频: https://www.inspatio.com/assets/worldfm-demo.mp4
- 图片: https://www.inspatio.com/assets/worldfm-cover.webp
- 项目主页: https://www.inspatio.com/models/worldfm
- 代码: https://github.com/inspatio/worldfm

#### Generated Reality：手部与相机控制的以人为中心的交互世界模拟（Generated Reality） — Linxi Xie (2026-02-20)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 让身体而不是键盘来控制生成的世界，这正是基于头显的情境所需要的；不过帧率仍远低于舒适 VR 的要求。
- 内容: 一个面向 VR 的视频世界模型，由佩戴者被追踪的头部位姿和关节级手部姿态驱动：在头显中伸手抓取，生成的第一人称场景随之变化，并以约 11 fps 流式传回头显。斯坦福团队的用户研究中，参与者的任务成功率更高，主观控制感也明显强于基线。
- 实现方式: 比较多种扩散 Transformer 条件注入方式，提出适用于三维头部与手部控制的方案（手部采用商用 VR 头显提供的 UmeTrack 表示）；把双向视频扩散教师模型蒸馏为因果自回归模型，向头显流式输出；通过人类被试研究与基线比较任务成功率与主观控制感（项目主页未给出样本量）。
- 参数: ~11 fps on a VR headset · head + joint-level hand pose control (developer-reported)
- 能力维度: 反应性, 时间响应性
- 论文: https://arxiv.org/abs/2602.18422 (CVPR 2026 (Findings))
- 视频: https://codeysun.github.io/generated-reality/static/videos/teaser_final2.mp4
- 图片: https://codeysun.github.io/generated-reality/static/images/pipeline.png
- 项目主页: https://codeysun.github.io/generated-reality/

#### Project Genie — 谷歌 DeepMind, 谷歌 (2026-01-29)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 首次把实时世界模型交到付费用户手中：创作一个世界只需一句话加一张图，但体验一分钟就会结束。
- 内容: Google Labs 推出的网页原型，由 Genie 3、Nano Banana Pro 与 Gemini 驱动：Google AI Ultra 订阅用户用文字和图像勾勒世界与角色，以第一或第三人称探索，可改编他人的世界并下载视频；上线时每次体验限时 60 秒，2026-11-18 的更新加入 Genie 4 后，使用 Genie 3 时最长可达 3 分钟。
- 实现方式: Nano Banana Pro 生成可编辑的预览图（“世界草图”），Gemini 可能负责理解提示，随后由 Genie 3 根据用户的移动与镜头输入实时生成前方的路。
- 参数: 60 s per generation · U.S. Google AI Ultra, 18+ at launch (developer-reported)
- 能力维度: 创作可及性, 时间响应性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=YxkGdX4WIBE
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/genie-3__project-genie__hero-film_social-shar.width-1300.jpg
- 项目主页: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/
- API 文档: https://labs.google/projectgenie

#### LingBot-World（蚂蚁灵波）（LingBot-World） — 蚂蚁灵波科技 (2026-01-28)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 来自中国实验室的开源分钟级世界模型，比 Project Genie 早一天发布，缩小了开源与闭源世界模型之间的差距。
- 内容: 蚂蚁集团灵波科技推出的开源世界模拟器，可在分钟级交互中保持写实、科学与卡通等不同风格世界的一致性，响应延迟低于一秒；可在 Reactor 平台在线试用。
- 实现方式: 由大型视频生成骨干派生、再经后训练获得动作条件、长期记忆与低延迟流式能力的世界模型；后续版本加入了快速版与动作版。
- 参数: 16 fps · < 1 s latency · minute-level horizon (developer-reported)
- 能力维度: 持久性, 时间响应性, 情境多样性
- 论文: https://arxiv.org/abs/2601.20540 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=Hg_giTANYks
- 图片: https://raw.githubusercontent.com/Robbyant/lingbot-world/main/assets/teaser.png
- 项目主页: https://technology.robbyant.com/lingbot-world
- 代码: https://github.com/Robbyant/lingbot-world

#### PixVerse R1（爱诗科技）（PixVerse R1） — 爱诗科技 PixVerse (2026-01-12)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 一款消费级视频应用被重新定义为实时世界：从“片段”转向“会话”，但代价是缺少游戏级的操控。
- 内容: PixVerse 的首个实时世界模型：持续生成一个带声音的实时场景，观看者用提示引导它，而不必等待成片；后续更新为合作伙伴开放 720p API，并加入共享世界与个性化虚拟形象。
- 实现方式: PixVerse 称其由三部分组成：原生多模态基础模型“Omni”、用于连续流式生成的自回归记忆，以及降低采样成本、实现低延迟的“即时响应引擎”。
- 参数: 1080p research claim · 720p via partner API (developer-reported)
- 能力维度: 时间响应性, 持久性
- 视频: https://media.pixverse.ai/asset/media/Fig/PixVerse-R1-demo-0.mp4
- 图片: https://media.pixverse.ai/asset/media/realtimecover.png
- 项目主页: https://pixverse.ai/en/blog/pixverse-r1-next-generation-real-time-world-model

#### 混元世界 1.5（WorldPlay）（HY-World 1.5 (WorldPlay)） — 腾讯混元 (2025-12-17)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 在开源模型中同时做到实时交互与长期几何记忆，使“持久性”可以被研究，而不只是听厂商宣称。
- 内容: 开源的实时交互世界模型：从一张图像或一段文字流式生成可漫游的世界，用户回到原处时几何结构保持一致；后续版本加入了轻量的 5B 版本、训练代码以及强化学习后训练方法 WorldCompass。
- 实现方式: 基于 HunyuanVideo 的 8B 自回归视频模型，采用双重动作表示、按几何关系重新挑选历史帧的“重构上下文记忆”，以及用于实时提速的上下文强制蒸馏。
- 参数: 24 fps · 720p · real-time (developer-reported)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2512.14614 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/9fd12b40-41ab-4201-8667-8b333db1123d
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/HY-WorldPlay/main/assets/teaser.webp
- 项目主页: https://3d-models.hunyuan.tencent.com/world/
- 代码: https://github.com/Tencent-Hunyuan/HY-WorldPlay

#### GWM-1 — Runway (2025-12-11)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验, 公开 API
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 语音与音频 → 输出: 交互式帧流, 虚拟人（脸 / 身体）
- 核心想法: 同一个视频骨干同时服务于场景、人物与机器人，预示着用一个模型承载整个情境的可能，尽管各变体目前仍是独立模型。
- 内容: Runway 的首个通用世界模型系列，以三个后训练变体发布：用于可探索环境的 GWM Worlds、用于对话角色的 GWM Avatars，以及以机器人动作为条件生成视频的 GWM Robotics，并提供机器人 SDK。
- 实现方式: 基于 Gen-4.5 的自回归模型，逐帧生成，以镜头位姿、机器人指令或音频为条件。
- 参数: 720p · up to 2 min (developer-reported)
- 能力维度: 时间响应性, 反应性, 情境可达性
- 视频: https://www.youtube.com/watch?v=aevPpq4PIhE
- 图片: https://d3phaj0sisr2ct.cloudfront.net/site/images/research/gwm/gwm-card-01.png
- 项目主页: https://runwayml.com/research/introducing-runway-gwm-1
- API 文档: https://docs.dev.runwayml.com/

#### Astra：通用交互式世界模型（Astra） — Yixuan Zhu, 快手 / 可灵 (2025-12-09)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 图像 → 输出: 交互式帧流
- 核心想法: 同一个模型能响应多种动作（移动镜头、驾驶汽车、操作夹爪），预示着生成情境不必绑定在某一种控制器上。
- 内容: 清华大学与快手提出的通用交互式世界模型：从一张场景图片出发，在接收镜头移动、驾驶指令或机器人动作的同时逐块生成视频，适用于室内探索、道路和机械臂操作等场景。
- 实现方式: 采用自回归去噪与时间因果注意力实现流式输出，用加噪的历史记忆在响应性与连贯性之间取得平衡，以动作感知适配器把动作注入去噪过程，并用动作专家混合模块路由不同类型的动作。
- 参数: 480×832 · 20 fps · 96-frame test clips · built on Wan 2.1, trained on 8 × H800 (developer-reported)
- 能力维度: 反应性, 情境多样性
- 论文: https://arxiv.org/abs/2512.08931 (ICLR 2026)
- 视频: https://eternalevan.github.io/Astra-project/static/videos/left_road.mp4
- 项目主页: https://eternalevan.github.io/Astra-project/
- 代码: https://github.com/EternalEvan/Astra

#### PAN 世界模型（PAN） — MBZUAI Institute of Foundation Models (2025-11-12)
- 类型: 模型 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 让人或智能体用日常语言一步步驱动生成的世界，画面之下有一个被记住的世界状态，而不只是依赖最近几帧。
- 内容: 阿布扎比 MBZUAI 推出的通用世界模型：给定一个场景和一连串自然语言描述的动作，每接收一个动作就把视频继续生成下去，并在长时推演中保持潜在的世界状态，因此也可用来模拟、比较不同的行动方案。
- 实现方式: “生成式潜在预测”（GLP）架构：基于 Qwen2.5-VL-7B 的视觉编码器与自回归主干根据历史和语言动作预测下一个潜在世界状态，再由改自 Wan2.1-T2V-14B 的视频扩散解码器逐块渲染，并用因果 Swin-DPM 去噪减少漂移。
- 能力维度: 反应性, 持久性, 行为似真性
- 论文: https://arxiv.org/abs/2511.09057
- 视频: https://www.youtube.com/watch?v=J4yGTkuHAi4
- 图片: https://ifm.mbzuai.ac.ae/wp-content/uploads/2025/11/pan-img.jpg
- 项目主页: https://ifm.mbzuai.ac.ae/pan/

#### Odyssey-2 — Odyssey (2025-10-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 交互式帧流
- 核心想法: 让视频像聊天一样运作：边打字边引导画面，降低了创作门槛，但与游戏操控相比，文字指令较为粗略。
- 内容: 一个世界模型：输入提示几秒后便开始流式生成视频，观看者继续输入指令，画面随之改变，单次可持续数分钟，可在网页应用中体验；它是 Odyssey-1（2025 年 5 月）的后继，之后以 Odyssey-2 Pro 的形式开放 API。2026 年 4 月 21 日推出的 Odyssey-2 Max 规模约为 Odyssey-2 Pro 的三倍，VBench 2 物理得分由 49.67 提升到 58.52（开发者自述）。
- 实现方式: 因果自回归视频模型，根据此前的画面与当前文字生成每一帧，每 50 毫秒产出一帧。
- 参数: 20 fps · 50 ms per frame · multi-minute streams (developer-reported)
- 能力维度: 时间响应性, 共创与能动性, 创作可及性
- 视频: https://framerusercontent.com/assets/1RxJjsLhuFccE8n3TwpMnC8cNE.mp4
- 图片: https://framerusercontent.com/assets/iGnprsv1qq41yOKpOnTDNQNBrRs.jpg
- 项目主页: https://odyssey.ml/introducing-odyssey-2
- API 文档: https://developer.odyssey.ml

#### RTFM — World Labs (2025-10-16)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把学习得到的模型当作带空间记忆的渲染器，是一条无需构建显式三维也能获得持久世界的路线。
- 内容: “实时帧模型”的研究预览：在浏览器中边走边渲染由单张图像生成的世界，包含反射、光泽与阴影；World Labs 称它只需一张 H100，且世界“永远不会被遗忘”。
- 实现方式: 端到端的逐帧自回归扩散 Transformer，存储的每一帧都带有三维位姿；通过调取附近帧作为上下文（“上下文轮换”）保持世界一致。
- 参数: 1× H100 · interactive frame rate (developer-reported)
- 能力维度: 持久性, 感知真实感, 时间响应性
- 视频: https://wlt-ai-cdn.art/videos/2025-10-15-v3/matchmove-icegleam.mp4
- 图片: https://www.worldlabs.ai/api/opengraph-image?imageUrl=/images/rtfm-thumbnail-glass.png&title=RTFM:%20A%20Real-Time%20Frame%20Model
- 项目主页: https://www.worldlabs.ai/blog/rtfm
- API 文档: https://rtfm.worldlabs.ai/

#### Mirage 2 — Dynamics Lab (2025-08-21)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 在 2025 年展示了任何人都能走进自己的图片，但媒体实测发现操控松散、场景时有突变。
- 内容: 一款“生成式世界引擎”：把任意上传的图像（从照片到儿童画）变成可在浏览器中用 WASD 键游玩的世界，玩家可以在游玩中用文字修改世界，或分享链接邀请朋友加入；2026 年 10 月核查时在线演示已下线，创始人 Joe Chen 已于 2025 年底加入 Roblox，参与 Roblox Reality。
- 实现方式: 据报道是一个基于 Transformer 的自回归扩散模型，根据图像与文字提示流式生成画面，并支持实时文字编辑。
- 参数: > 10 min sessions · ~200 ms latency · single GPU (developer-reported, via press)
- 能力维度: 创作可及性, 共创与能动性, 时间响应性
- 视频: https://www.youtube.com/watch?v=Ps55y7NPgTs
- 项目主页: https://www.gigazine.net/gsc_news/en/20250825-ai-generative-world-mirage-2

#### 混元 GameCraft（Hunyuan-GameCraft） — 腾讯混元 (2025-08-14)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让以动作为条件的视频达到 3A 游戏级画质，但每段动作是逐段生成的，而不是实时流式输出。
- 内容: 一个开源权重模型，把一张图像和一段文字变成以键盘鼠标操控的高动态游戏画面，并在长动作序列中保持场景一致；论文发布于 2025 年 6 月，权重于 2025 年 8 月开源。
- 实现方式: 基于 HunyuanVideo：把键盘鼠标输入统一到连续的镜头动作空间，用混合历史条件实现自回归延展，并通过蒸馏提速；训练数据为来自 100 多款 3A 游戏的逾百万段游戏录像。
- 能力维度: 反应性, 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2506.17201 (arXiv 2025)
- 视频: https://hunyuan-gamecraft.github.io/assets/videos/main.mp4
- 图片: https://hunyuan-gamecraft.github.io/assets/images/pipeline.png
- 项目主页: https://hunyuan-gamecraft.github.io/
- 代码: https://github.com/Tencent-Hunyuan/Hunyuan-GameCraft-1.0

#### Matrix-Game 2.0（昆仑万维）（Matrix-Game 2.0） — 昆仑万维 Skywork (2025-08-12)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 第一个被广泛使用的开源实时世界模型：实验室可以下载、运行并固定版本。
- 内容: 一个开源权重的世界模型，可从单张图像出发，以键盘鼠标操控，流式生成长达数分钟的交互视频，场景包括类 Minecraft、城市驾驶与 GTA 风格。
- 实现方式: 经蒸馏的少步因果扩散模型，用于自回归流式生成，配有动作注入模块，训练数据约为 1200 小时的虚幻引擎与 GTA5 交互数据。
- 参数: 25 fps · minute-level video (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2508.13009 (arXiv 2025)
- 视频: https://matrix-game-v2.github.io/static/videos/matrix-game2.mp4
- 图片: https://matrix-game-v2.github.io/static/imgs/architecture.png
- 项目主页: https://matrix-game-v2.github.io/
- 代码: https://github.com/SkyworkAI/Matrix-Game

#### Yan（腾讯）（Yan） — 腾讯 (2025-08-12)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 把一个世界拆分为模拟、生成与实时编辑三部分；对需要在运行中修改情境的人来说，这是很有用的拆解方式。
- 内容: 一个由三部分组成的交互式视频框架：Yan-Sim 根据玩家输入以 1080p、60 fps 模拟游戏世界，Yan-Gen 根据文字和图像生成新的交互世界，Yan-Edit 允许玩家在游玩时用文字修改结构与风格。
- 实现方式: 采用高压缩、低延迟的 3D-VAE 与基于 KV 缓存的移位窗口去噪实现实时模拟，并配有为流式生成而蒸馏的多模态扩散生成器，以及把机制与画面渲染分离以便编辑的混合模型。
- 参数: 1080p · 60 fps (developer-reported)
- 能力维度: 感知真实感, 时间响应性, 共创与能动性
- 论文: https://arxiv.org/abs/2508.08601 (arXiv 2025)
- 视频: https://greatx3.github.io/Yan/videos_compressed/teaser.mp4
- 图片: https://greatx3.github.io/Yan/images/architecture/yan_sim.png
- 项目主页: https://greatx3.github.io/Yan/

#### Genie 3 — 谷歌 DeepMind (2025-08-05)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验, 产品 / 应用
- 输入: 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 第一个实时的通用世界模型：情境可以用文字描述后直接走进去，但只能持续几分钟而非几小时，而且人只能操控一个化身。
- 内容: 一个通用世界模型：根据文字提示生成可漫游的世界并实时流式输出；DeepMind 称其分辨率为 720p、帧率 24 fps，一致性可维持数分钟，还支持在体验中途改变天气或加入物体的“可提示世界事件”。
- 实现方式: 逐帧自回归生成，并关注此前的整条轨迹，使回到原处时场景保持一致，而无需显式三维表示；在大规模视频上训练。
- 参数: 720p · 24 fps · consistent for a few minutes · promptable world events (developer-reported)
- 能力维度: 时间响应性, 持久性, 情境可达性
- 视频: https://www.youtube.com/watch?v=PDKhUknuQDg
- 图片: https://lh3.googleusercontent.com/MZsGi3QroEY4lNLxrQVBVpn_5NZDXMCKwXs8nStlzGvjS7p76pP-FjyyO-hrYuBhERc60C5-KosmVJFfITEYN7wx_cV94Wju48IyYRwQ39_DtRDU=w1200-h630-n-nu-rw
- 项目主页: https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/

#### Yume — Xiaofeng Mao, Alaya Lab (2025-07-23)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 从真实照片而非游戏画面出发，更接近行为研究常常需要的日常场所。
- 内容: 一个开源交互世界模型，把一张照片变成可用键盘探索的写实世界；作者称 2025 年 7 月的预览版是首个完全开源（数据、训练与推理代码、权重）的真实场景世界模型，2025 年 12 月的 Yume 1.5 又加入了文字触发事件与实时流式生成。
- 实现方式: 把镜头运动量化为键盘动作，用带记忆模块的掩码视频扩散 Transformer 自回归生成；1.5 版本加入统一的上下文压缩与线性注意力，并通过蒸馏实现实时流式生成。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2507.17744 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=zhkWctq4N1k
- 图片: https://github.com/stdstu12/YUME/raw/main/assets/yume.png
- 项目主页: https://github.com/stdstu12/YUME
- 代码: https://github.com/stdstu12/YUME

#### PlayerOne：第一人称世界模拟器（PlayerOne） — Yuanpeng Tu (2025-06-11)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 图像 → 输出: 交互式帧流
- 核心想法: 驱动生成世界的动作来自人自己的身体而不是键盘，这正是沉浸式或具身研究所需的输入方式。
- 内容: 香港大学与阿里巴巴达摩院提出的第一人称世界模拟器：从一张场景的第一人称照片出发，生成跟随用户真实头部、手部和身体动作的第一人称视频，这些动作由外部相机拍下。
- 实现方式: 由粗到细训练：先在大规模第一人称文本-视频对上预训练，再在从第一人称-第三人称数据集中自动挖掘的同步动作-视频数据上微调；按部位解耦的动作注入分别控制头部、双手和身体，联合的 4D 场景重建让长视频保持一致。基于 Wan；截至 2026 年 10 月代码未发布。
- 能力维度: 反应性, 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2506.09995 (arXiv 2025)
- 视频: https://playerone-hku.github.io/static/images/example2.mp4
- 项目主页: https://playerone-hku.github.io/
- 代码: https://github.com/yuanpengtu/PlayerOne

#### Odyssey-1 — Odyssey (2025-05-28)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 从真实场所的影像而不是游戏引擎中学习可行走的世界，因此人进入的情境看起来就像现实，代价是覆盖范围窄、画面会漂移。
- 内容: Odyssey 的第一个可游玩世界模型，以公开的浏览器研究预览形式发布：人们用键盘、触屏或摇杆在从真实世界视频中学到的写实场所里行走，每一帧都随操作即时生成；Odyssey 自己形容这一体验像“一场有故障的梦”，之后被 Odyssey-2 取代。
- 实现方式: 动作条件的自回归模型：根据当前状态、新输入的动作与历史预测下一帧视频；先在通用视频上预训练，再用少数场所的密集拍摄素材做后训练以提高稳定性，由美国和欧盟的 H100 集群提供服务。
- 参数: up to 30 fps · ~40 ms per input-to-frame step · 5+ min streams · $1–2 per user-hour serving cost (developer-reported)
- 能力维度: 时间响应性, 感知真实感, 情境可达性
- 视频: https://framerusercontent.com/assets/BYkiZWdWkgpe6YiQUzI0JA81c8.mp4
- 图片: https://framerusercontent.com/assets/uLu5AeijNwZhxmq29fscTt5EqI.jpg
- 项目主页: https://odyssey.ml/introducing-odyssey-1

#### AdaWorld：基于潜动作的可适配世界模型（AdaWorld） — Shenyuan Gao (2025-03-24)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 视频, 图像 → 输出: 交互式帧流
- 核心想法: 让世界变得可控不再依赖带动作标注的数据，这对没有控制器日志的领域（例如社交场景）很重要。
- 内容: 由香港科技大学主导的世界模型，从无标注视频中学习什么是“动作”，因此可以把一段视频中的动作（游戏里的一次跳跃、人的一个动作）迁移到新场景中，也只需少量带标注的交互就能适配新的游戏或机器人。
- 实现方式: 用潜动作自编码器把相邻帧之间的关键变化提取为紧凑的潜动作；在这些潜动作上预训练的自回归世界模型，可以接受取自其他视频的动作作为条件，也可以用少量真实动作标注进行微调。
- 参数: 256×256 · memory length 6 frames (paper defaults)
- 能力维度: 反应性, 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2503.18938 (ICML 2025)
- 视频: https://adaptable-world-model.github.io/static/videos/game/1-1.mp4
- 图片: https://adaptable-world-model.github.io/static/images/exp1-1.jpg
- 项目主页: https://adaptable-world-model.github.io/
- 代码: https://github.com/Little-Podi/AdaWorld

#### Genie 2 — 谷歌 DeepMind (2024-12-04)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 把世界模型从二维游戏推进到丰富、具立体感的场景，但只能短时运行，且不是实时的。
- 内容: 一个基础世界模型：把一张提示图像变成看起来立体、可用键盘鼠标游玩的世界，包含物理、光照、NPC 与物体交互；DeepMind 称其一致性最长可维持约一分钟。
- 实现方式: 在视频帧潜空间上进行自回归扩散、以键盘鼠标动作为条件的模型，在大规模视频数据上训练；提示图像由 Imagen 3 生成。
- 参数: 10–20 s typical · up to ~1 min consistency (developer-reported)
- 能力维度: 情境多样性, 持久性, 情境可达性
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/media/genie2_zoom_v6.mp4
- 图片: https://lh3.googleusercontent.com/NtYWmA3waHr1wi5OrNVdxndoSe4iS7Kui6GU4p8HvpFN_YrsbDcGudAgi4Nl-rN1geHpA4Czl0yXO6TQ73n8Q39oMmhDj_vbQ3rWNYE9EVLJcqm2=w1200-h630-n-nu-rw
- 项目主页: https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/

#### The Matrix：无限时长世界生成（The Matrix） — Ruili Feng, 阿里通义 (2024-12-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 文字提示 → 输出: 交互式帧流
- 核心想法: 表明少量带标注的游戏录像就能教会可迁移到真实场所的操控，而在真实场所录制受控运动往往很难。
- 内容: 一个世界模拟器，以第一或第三人称连续流式生成 720p 视频，可在沙漠、草地、水面与城市中驾驶或行走，单段不间断长达一小时、速度为 16 fps；它在《极限竞速：地平线 5》《赛博朋克 2077》等游戏的少量带动作标注录像以及大量无标注真实画面上训练，能把游戏中的操控迁移到真实场景。
- 实现方式: 带交互控制模块的视频扩散 Transformer，在带标注的 3A 游戏录像与无标注真实视频上训练，以连续流的方式生成无限长度视频（通义实验室与香港大学、滑铁卢大学、Vector Institute 合作）。
- 参数: 720p · 16 fps · hour-long sequences (developer-reported)
- 能力维度: 时间响应性, 情境可达性
- 论文: https://arxiv.org/abs/2412.03568 (arXiv 2024)
- 视频: https://thematrix1999.github.io/videos/cyberpunk_processed_0.mp4
- 图片: https://thematrix1999.github.io/img/thematrix.png
- 项目主页: https://thematrix1999.github.io/

#### Genie — 谷歌 DeepMind (2024-02-23)
- 类型: 模型 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 证明了操控方式可以从无标注视频中学出来，于是任何一张图片都能变成一个拥有少量“自发现动作”的世界。
- 内容: 一个 110 亿参数的模型，能把一张图像、草图或照片变成可游玩的二维平台游戏；它从网络游戏视频中学习，完全不需要动作标注。
- 实现方式: 由时空视频分词器、在帧间推断 8 个离散动作的潜在动作模型和自回归动力学模型组成，训练数据是从约 20 万小时网络视频中筛选出的 3 万小时二维平台游戏画面。
- 参数: 11B parameters · 8 latent actions · ~1 fps (developer-reported)
- 能力维度: 反应性, 情境多样性
- 获奖与认可: ICML 2024 Best Paper
- 论文: https://arxiv.org/abs/2402.15391 (ICML 2024)
- 视频: https://www.youtube.com/watch?v=DSVsnCDTyfc
- 项目主页: https://sites.google.com/view/genie-2024/home

### 神经游戏引擎

由神经网络逐帧渲染的游戏：GameNGen、DIAMOND、Oasis、Muse / WHAM、WHAMM……

#### DONK：带有生成式世界状态的多人世界模型（DONK: Multiplayer World Models with Generative World State） — Guian Fang (2026-12-10)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 在生成画面的同时生成游戏状态，研究者可以记录每样东西的位置、对它进行干预，并让每名玩家的画面都随之一致变化。
- 内容: 一个同时服务四名玩家的世界模型。它在生成每名玩家的《火箭联盟》比赛画面时，同时生成一行显式的实体状态（球和各辆车），因此四个视角都对应同一份世界状态，而且这份状态在生成过程中可以读取和修改：在状态里推一下球，所有视角都会随之变化。作者报告单步版本可实时运行，并能支撑一分钟的连续生成，同样的设计也可迁移到《反恐精英 2》。由新加坡国立大学与香港中文大学完成，代码、权重和在线演示均已公开。
- 实现方式: 共享状态扩散在同一个网络中、以相同噪声水平同时去噪四路视角和一行实体 token；共享状态蒸馏把流映射学习与在策略分布匹配结合起来，一步生成视频和状态。
- 参数: 4 players · 1-step generation (real time, authors' report) · 60 s rollouts · Rocket League and Counter-Strike 2 · code Apache-2.0, weights CC BY-NC-SA 4.0
- 能力维度: 持久性, 实验控制, 反应性
- 论文: https://arxiv.org/abs/2612.17162 (Technical report (arXiv))
- 视频: https://enderfga.cn/DONK/media/long/l000_cl_hd.mp4
- 图片: https://enderfga.cn/DONK/brand/og.jpg https://raw.githubusercontent.com/Enderfga/DONK/main/assets/teaser.gif
- 项目主页: https://enderfga.cn/DONK/
- 代码: https://github.com/Enderfga/DONK

#### CoWorld：把世界模型扩展到多样而真实的多智能体环境（CoWorld: Expanding World Modeling to Diverse and Realistic Multi-Agent Environments） — Teng Hu (2026-12-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 文字提示 → 输出: 交互式帧流
- 核心想法: 把世界模型从单个玩家的视角推进到多人在同一场景中行动，既用游戏数据，也用真实的双人录像。
- 内容: 面向多人同时参与的世界模型的数据集与模型。CoWorld Data 包含 415 个视角小时的标注视频：两人佩戴相机的日常互动、带埋点的 GTA V 对局，以及 Minecraft、Counter-Strike 和 It Takes Two 的玩家视角。CoWorld Model 把各参与者的视角并排生成，使它们彼此一致；作者报告它可零样本推广到未见过的多人游戏。
- 实现方式: 统一的标注规范把参与者动作、共享场景事件和各视角相机运动放在同一时间线上；模型把同步视角并排拼接，并将不同来源的操控序列化为一条带时间的文本提示，交给预训练视频生成器。
- 参数: 415 view-hours · 80 h two-wearer real first-person · 80 h GTA V · 255 h Minecraft, Counter-Strike, It Takes Two
- 能力维度: 情境可达性, 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2612.11927 (arXiv 2026)
- 视频: https://sjtuplayer.github.io/projects/CoWorld/assets/hero/G007.mp4
- 图片: https://sjtuplayer.github.io/projects/CoWorld/assets/figures/coworld-statistics.webp?v=ba77a8d
- 项目主页: https://sjtuplayer.github.io/projects/CoWorld/

#### Swerve：交互式世界模型的生成中动作响应（Swerve, Don't Wait: In-Flight Action Response for Interactive World Models） — Moxu Duan (2026-11-30)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 说明可玩世界的延迟有很大一部分来自分段的调度方式，而不只是模型本身的速度；短促的按键和快速连按也能在一段帧之内得到响应。
- 内容: 交互式视频世界模型每次生成一段帧，所以在一段帧生成过程中按下的键，通常要等到下一段才会生效。Swerve 无需重新训练，就能把新动作用到正在生成的这一段里；作者报告，在 minWM 和 HY-WorldPlay 上，首次响应分别提前 2.61 倍和 1.87 倍，计算量和画质不变。
- 实现方式: 作者发现在少步采样中，第一步去噪基本决定了动作轨迹；Swerve 据此在新动作下重写这一步，保留已算好的部分细化结果，并在原有预算内重新分配剩余步数，再用帧掩码实现段内的精细控制。
- 参数: Training-free · first response 2.61× (minWM) and 1.87× (HY-WorldPlay) sooner at equal compute (author-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2611.40351 (arXiv 2026)
- 视频: https://paprikkam9.github.io/swerve-project/assets/swerve-introduction.mp4
- 图片: https://paprikkam9.github.io/swerve-project/assets/introduction-poster.jpg
- 项目主页: https://paprikkam9.github.io/swerve-project/
- 代码: https://github.com/PaprikkaM9/Swerve

#### Zing-1.0 — 涌跃智能 (2026-11-20)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 文字提示, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 规则、得分和物体的位置都写在普通代码里，因此结果精确且可复现，视频模型只决定世界看起来的样子；开发者也指出，长时间运行后，画面仍可能在局部偏离引擎中的几何。
- 内容: 涌跃智能（Seedleap.ai）的第二代世界系统，以技术报告和演示网站的形式发布：编程智能体用 WorldKit 引擎写出一个可执行的小游戏（规则、目标、物理与计分），引擎负责结算玩家的每一次输入并输出朴素的代理画面，流式视频模型再依据代理画面、文字提示和参考图画出玩家看到的画面。网站展示了有时限、有胜负的挑战，以及多名玩家各自以自己的视角进入同一个世界；截至 2026 年 11 月，尚未发布权重或公开试玩。
- 实现方式: 提出“可控渲染”：WorldKit 为编程智能体提供创作工具以及可复用的角色、镜头与控制组件，用来搭建可执行的代理世界；渲染器把 MiniMax-H3 改造为块因果自回归生成并增量解码，再蒸馏到每块只需几步去噪；交互运行时把玩家操作送入引擎，并支持在游玩过程中更换提示词和参考图。
- 参数: 832×480 · 23.82 fps steady state · DiT on one H200, encoding and decoding on one H100 each · StreamEval 57.86 (instruction editing) / 54.06 (reference editing) (developer-reported)
- 能力维度: 实验控制, 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2611.27336 (arXiv 2026)
- 视频: https://zing-cdn.loopit.me/media/snow-dragon.mp4
- 图片: https://zing-cdn.loopit.me/media/snow-dragon.jpg https://zing-cdn.loopit.me/media/louvre.jpg
- 项目主页: https://zing.loopit.me/

#### Code World Model 2.0 (Invoker-Render) — 蚂蚁集团 (2026-11-17)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像, 文字提示 → 输出: 交互式帧流
- 核心想法: “引擎加视频模型”式世界中负责“作画”的那一半，实验室现在可以直接下载，并用自己的模拟器来驱动，布局、运动和镜头都由代码确定；训练代码与数据尚未公开。
- 内容: 蚂蚁集团 Inclusion AI 与西湖大学、浙江大学发布的开源权重流式渲染器：由上游的引擎或程序维护世界状态，输出朴素的代理视频（线框、方框、遮罩、骨架或带明暗的几何体），Invoker-Render 再依据一张决定外观的参考图和一段文字，把它渲染成成品视频。团队展示了用手柄驾驶的赛车体验和一段连续 30 分钟的生成；权重与推理代码已于 2026 年 11 月发布，默认部署需要八块 GPU。
- 实现方式: 双向的创作模型与因果的四步流式模型共用同一套条件接口（结构代理、外观参考、文字），以 MiniMax-H3 为骨干，在约 200 小时对齐的多粒度数据上训练；Progressive Forcing 先在真实历史上蒸馏出因果预测器，再转到模型自身的连续生成结果上训练；每个片段读取固定的外观锚点和一段有限长度的近期历史。
- 参数: 33.12B parameters · ~132.5 GB FP32 · 1344×768 first image, 24 fps proxy timeline · 4 steps per chunk · 8 GPUs by default · 30-min continuous rollout shown · Apache 2.0 and CC BY-NC 4.0 terms
- 能力维度: 实验控制, 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2611.22925 (arXiv 2026)
- 视频: https://www.inclusion-ai.org/CodeWorldModel/media/showcase-v1/clips/promo-grand-prix.mp4
- 图片: https://raw.githubusercontent.com/inclusionAI/CodeWorldModel/master/assets/teaser.jpg
- 项目主页: https://www.inclusion-ai.org/CodeWorldModel/
- 代码: https://github.com/inclusionAI/CodeWorldModel

#### Wizard — 腾讯 (2026-10-29)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让智能体去修改显式的游戏状态、视频模型只负责渲染，输入的指令就能在游玩途中改写生成游戏的地形、角色和战斗机制；每个新场景需要一个不到五分钟的准备阶段。
- 内容: 腾讯与新加坡国立大学、南洋理工大学的研究者提出的游戏世界模型：玩家从一张图出发，边玩边改游戏——输入“咒语”就能升起平台或让地面裂开，一个生物可以变成另一个，首领会出现并按自己的规则战斗。游戏状态被显式保存，由因果视频模型把它画出来，据称可达 20 fps；代码、权重与训练数据已于 2026 年 11 月发布，许可仅限研究使用。
- 实现方式: 准备阶段重建场景几何，并为每个角色绑定骨架；游玩时，智能体把指令转成由几何算子组成的程序，跟踪位置、姿态、生命值与冷却时间，并把状态渲染成视觉代理，作为条件输入基于 Wan2.2-TI2V-5B、蒸馏到两步去噪的因果视频模型；另有按角色自适应的遮罩和锚定世界坐标的场景地图充当空间记忆。
- 参数: 20 fps with 2 denoising steps · Wan2.2-TI2V-5B base · dataset of 805 scenes and 178 characters · setup under 5 min · second GPU for online world maintenance · research-only licence (developer-reported)
- 能力维度: 共创与能动性, 实验控制, 反应性
- 论文: https://arxiv.org/abs/2610.40339 (arXiv 2026)
- 视频: https://wyzardwu.github.io/wizard/assets/v/trailer.mp4
- 图片: https://raw.githubusercontent.com/YeyingLab/Wizard/main/assets/overview.webp
- 项目主页: https://wyzardwu.github.io/wizard/
- 代码: https://github.com/YeyingLab/Wizard

#### LiveAct：实时多智能体世界模型（LiveAct） — Xinyu Wang, 快手 / 可灵 (2026-10-21)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 让两个人、或一个人和一个智能体同时作用于同一个生成场景，而且每路控制只驱动自己的角色，这正是社交或竞争情境所需要的。
- 内容: 清华大学与快手可灵团队提出的流式世界模型，可以让多个智能体同时行动：每个玩家的按键（《街头霸王 II》、炸弹人、赛车游戏）或每台机器人的关节指令，各自驱动同一段生成视频中属于自己的角色。
- 实现方式: 采用异构动作接口：用语言驱动的空间门控和逐智能体注意力，把每路动作流绑定到画面中对应的角色，并用语言描述每个控制维度的含义；再把双向教师模型通过感知推演的分布匹配蒸馏成分块因果的流式生成器。
- 参数: 17.7 fps at 512×448 on one GPU · 4 denoising steps per chunk · 4 games + 2 multi-robot sources (developer-reported)
- 能力维度: 反应性, 共创与能动性, 实验控制
- 论文: https://arxiv.org/abs/2610.29408 (arXiv 2026)
- 视频: https://liveact-ai.github.io/static/video/long_gen_sf.mp4
- 图片: https://liveact-ai.github.io/static/img/teaser.webp
- 项目主页: https://liveact-ai.github.io/

#### EdenLive — VAST 光影焕像 (2026-10-20)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像, 文字提示 → 输出: 交互式帧流
- 核心想法: 把生成世界拆成两部分：状态由普通代码控制和记录，外观交给视频模型绘制，这样实验条件仍可检查，画面却有渲染级的质感。
- 内容: VAST（Tripo AI）开源的实时生成式渲染器：由游戏引擎、three.js 场景或编程智能体负责规则和世界状态，并输出一段粗糙的代理视频，EdenLive 再以目标首帧和文字提示为引导，把这段视频流实时重绘成精细画面。
- 实现方式: 在 Wan2.1-14B 和 Wan2.2-5B 视频模型上后训练，通过 DINOv3 视觉编码器跟随代理视频流，提供双向和少步分块自回归两种版本；附带的 EdenGolem 技能可以把一句文字提示变成粗略的可玩 three.js 游戏，再交给 EdenLive 渲染。
- 参数: ≈24.7 fps at 1280 × 704 on one RTX 5090 (5B, developer-reported) · 480p / 720p · minute-scale streams
- 能力维度: 实验控制, 感知真实感, 创作可及性
- 论文: https://assets.vast-eden.ai/assets/edenlive/EdenLive-tech-report.pdf (Technical report 2026)
- 视频: https://www.youtube.com/watch?v=NbWLqOfP3XI
- 图片: https://assets.vast-eden.ai/assets/edenlive/cover.jpg
- 项目主页: https://vast-eden.ai/?p=edenlive
- 代码: https://github.com/VAST-AI-Research/EdenLive

#### OverSeer — Runjia Li, Meta (2026-10-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 固定机位可以充当一种廉价的“以世界为中心”的状态：共享世界可以由保持不动的视角来锚定，而不只靠每位玩家看到的画面。
- 内容: Meta AI 与牛津大学推出的多智能体世界模型：同时生成两名玩家的第一人称画面，以及几个固定的“监视”机位对共享空间的画面；由于固定机位的画面只在世界发生变化的地方变化，它们能让玩家彼此的视角保持一致，在《我的世界》、《毁灭战士》与真实多机位录像中都有验证。
- 实现方式: 在 Wan2.2-TI2V-5B 基础上微调的潜空间视频扩散模型，把各智能体的第一人称视频流与辅助固定视角一起生成；辅助视角由 delta-VAE 压缩，只编码相对于一张静态参考图的变化；在《我的世界》与 GZDoom 上评测，并公开了双人数据集。
- 参数: Wan2.2-TI2V-5B · 2 agents + fixed auxiliary views · Minecraft, GZDoom, real multi-camera capture · datasets on Hugging Face
- 能力维度: 共创与能动性, 持久性
- 论文: https://arxiv.org/abs/2610.28554 (arXiv 2026)
- 视频: https://runjiali-rl.github.io/OverSeer/static/videos/teaser.mp4
- 项目主页: https://runjiali-rl.github.io/OverSeer/
- 代码: https://huggingface.co/collections/liguang0115/overseer

#### Matrix-Game 4.0（昆仑万维）（Matrix-Game 4.0） — 昆仑万维 Skywork (2026-10-15)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 文字提示, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 把状态与规则交还给引擎，只让模型负责外观，从而找回持久性与实验控制。
- 内容: 一次开源发布：游戏逻辑、物理与玩家输入都留在真正的游戏引擎中，因果视频模型只负责把引擎输出的低多边形画面变成精细画面；附带三款可玩游戏（中世纪城堡、古埃及、城市赛车）的权重与源代码。
- 实现方式: 流式神经渲染：少步因果视频模型以可执行引擎输出的低多边形 RGB 画面和文字提示为条件，逐段渲染后续画面。
- 参数: 864×480 · up to 67 fps on RTX 5080 (developer-reported)
- 能力维度: 实验控制, 持久性, 感知真实感
- 视频: https://matrix-game-v4-0.github.io/page/assets/prompt/egypt06.mp4
- 图片: https://matrix-game-v4-0.github.io/page/assets/fig/overview_en.png
- 项目主页: https://matrix-game-v4-0.github.io/page/
- 代码: https://github.com/SkyworkAI/Matrix-Game

#### Multics：多人生成式世界模型（Multics） — Kaiyi Huang, 腾讯 ARC 实验室 (2026-10-12)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把共享的生成世界扩展到两人以上，达到人群、团队、旁观者这类群体情境开始成为可能的规模。
- 内容: 香港大学与腾讯 ARC 实验室提出的多人世界模型：在同一个共享世界里，为最多十名玩家各生成一路视角视频，一名玩家做了什么，会一致地出现在其他玩家的画面中。
- 实现方式: 在玩家、小组和全局三个层级上进行分层通信，小组根据玩家最近的位置和镜头位姿动态划分；在 10 名玩家时，相比全连接的跨玩家注意力，DiT 延迟降低 61.9%（开发者报告）。代码和权重已开源。
- 参数: 4–10 players · 640×352 per player on one GPU · −61.9% DiT latency at 10 players vs fully connected (developer-reported)
- 能力维度: 持久性, 共创与能动性, 反应性
- 论文: https://arxiv.org/abs/2610.17201 (arXiv 2026)
- 视频: https://karine-huang.github.io/Multics/assets/videos/consistency-103-v3.mp4
- 图片: https://karine-huang.github.io/Multics/assets/features-10/scene.jpg
- 项目主页: https://karine-huang.github.io/Multics/
- 代码: https://github.com/TencentARC/Multics

#### StreamRender-H3 — 英伟达 (2026-10-11)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 场景规格、代码与规则 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 只把语义图交给视频模型：一切必须保持正确的东西都由代码掌握，模型只负责外观；任何能按类别给场景上色的引擎都可以驱动它。
- 内容: NVIDIA Sana / Sol-Engine 团队开源的实时渲染器：一个用代码写成的浏览器游戏引擎负责运行世界（地图、物理、规则与对手车辆），一个流式视频模型根据单色语义图绘制游玩时的每一帧；只要更换一张参考图和提示词，同一段驾驶就能换成另一种画风。目前只在一款赛车游戏上展示，附 71 秒、1080p、带声音的演示。
- 实现方式: 一个 three.js 引擎把 13 类语义帧作为参考视频流式输入 MiniMax-H3 Ref2VA；模型依次经过教师强制、Resampling Forcing 与 DMD 微调，每个片段只需两步去噪，并使用固定的起始帧（sink）加近期历史窗口和前缀 KV 缓存；训练数据是 10,000 段 15 秒的配对赛车片段，目标视频由基础模型生成；推理时在八块 GB200 上做上下文并行，并配有一个由编程智能体构建的因果 VAE 解码器。
- 参数: 2 denoising steps per chunk · 218 ms diffusion render per streaming step on 8× GB200 · 23.8 ms causal VAE decode (2 latent frames, 720p, one GB200) · 10,000 training clips from 39 tracks · racing only (developer-reported, 2026-10)
- 能力维度: 感知真实感, 实验控制, 持久性
- 视频: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/main/Sol-Engine/StreamRender-H3/blog-assets/streamrender-h3-demo-71s.mp4
- 图片: https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/assets/og.jpg
- 项目主页: https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/
- 代码: https://huggingface.co/Efficient-Large-Model/StreamRender-H3

#### WorldCast：分布式多人世界模型（WorldCast） — Ziyang Ye, Junchao Huang (2026-10-08)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 共享的生成世界可以像联网游戏一样扩展：每位参与者在本地渲染，彼此之间只传递状态。
- 内容: 一个面向《反恐精英 2》的分布式多人世界模型：每名玩家的客户端各自生成自己的画面，彼此只交换精简的玩家状态与场景状态，因此增加一名玩家只需多一个客户端，而不必扩大一个联合模型；作者称在 2 到 16 名玩家、每人一张 GPU 的条件下，每个客户端可达 16 fps 以上。
- 实现方式: 每个客户端由一个视频生成器和一个状态模型组成，状态模型根据生成画面与操作输入估计玩家位置；客户端之间交换玩家状态，并把它们投影为与相机对齐的“玩家状态场”，指导其他玩家在何处、以何种样子被画出，同时把彼此的观测复用为共享场景状态。
- 参数: 2–16 players · 16+ fps per client · 1 GPU per client · ~3.5 Mb/s received per client (developer-reported)
- 能力维度: 共创与能动性, 持久性
- 论文: https://arxiv.org/abs/2610.12412 (arXiv 2026)
- 视频: https://ziyang-ye.github.io/WorldCast-Page/assets/media/views/A.mp4
- 图片: https://ziyang-ye.github.io/WorldCast-Page/assets/og.jpg
- 项目主页: https://ziyang-ye.github.io/WorldCast-Page/
- 代码: https://github.com/Ziyang-Ye/WorldCast

#### Mora 1 — Meshy (2026-09-08)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 文字提示, 键盘与手柄动作 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 先搭建世界，再渲染世界：规则在代码里，空间在三维里，因此更好的视频模型可以改变世界的样子，而不影响世界如何运转。
- 内容: Meshy 的 Mora 架构（“多模态开放世界实时架构”）在 mora.fun 上的可玩研究演示：包括空间解谜、多人平台跳跃、建造、竞速与体育游戏，游玩时可以切换画面风格。编程智能体编写规则，Meshy 的三维生成搭建空间，实时视频模型绘制最终的画面与声音；Meshy 称这只是早期验证而非产品，Mora 2 正在开发中。
- 实现方式: 三层结构，各自可以独立改进：编程智能体生成游戏逻辑与机制，Meshy 的三维生成提供资产与空间结构，一个实时视频模型（未公开名称）把渲染出的结构转成最终的画面与声音；多人房间运行在 Meshy 的服务器上。
- 参数: public web demo (mora.fun) · multiplayer rooms · switchable visual styles · Mora 2 in development (2026-09)
- 能力维度: 创作可及性, 共创与能动性, 持久性
- 图片: https://mmx.prnewswire.com/media/MS1992445/20260921044342EDT_image_1.jpg
- 项目主页: https://mora.fun/

#### WanToFight：多人格斗实时生成式游戏引擎（WanToFight） — Li Hu, 阿里通义 (2026-07-14)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 两个人在同一个生成场景里以游戏速度相互对抗：这正是单人世界模型回避的、充满肢体接触的对抗情形。
- 内容: 一个生成式游戏引擎：根据两名玩家各自的键盘输入，逐帧渲染双人对战的《拳皇 97》比赛，招式接触与胜负结果都由神经网络而非游戏代码生成；阿里巴巴通义实验室称其可在单张 RTX 5090 上以 30 fps 跑完整场比赛。
- 实现方式: 基于 Wan-1.3B 视频扩散 Transformer：采用块因果注意力与滚动 KV 缓存的流式自回归生成器；以画面为依据、把每路键盘信号绑定到对应角色的“玩家关联”模块；以及按“从单人到完整对局”课程训练的门控、局部因果键盘注入模块；经四步 DMD 蒸馏的学生模型配合剪枝后的 VAE 解码器实时运行。
- 参数: 2 players · 512×384 · 30 fps on one RTX 5090 (developer-reported)
- 能力维度: 共创与能动性, 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2607.12592 (arXiv 2026)
- 视频: https://humanaigc.github.io/wantofight/content/kof_teaser2.mp4
- 项目主页: https://humanaigc.github.io/wantofight/

#### MIRA：多人交互世界模型（MIRA） — General Intuition, Kyutai (2026-07-06)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 多人共享同一个生成情境并看到彼此的动作，背后没有任何游戏引擎；开发者称它可以无限运行而不发散。
- 内容: 一个开源的《火箭联盟》多人世界模型：四名玩家在浏览器中进行 2 对 2 比赛，每人看到的生成画面都保持一致，帧率 20 fps；加速槽、进球与撞毁全部由模型自行追踪；“自动驾驶”模式还能让模型替缺席的玩家上场。
- 实现方式: 以 6 亿参数的视频表征编解码器为基础的 50 亿参数扩散 Transformer，在机器人对局录像上以“动作随机丢弃”方式训练，并以四名玩家的输入为条件；由 General Intuition 与 Kyutai 联合 Epic Games 开发。
- 参数: 4 players · 20 fps · 576p split across players · 5B + 600M parameters (developer-reported)
- 能力维度: 共创与能动性, 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2607.05352 (arXiv 2026)
- 视频: https://mira-wm.com/media/hero-v2.mp4
- 项目主页: https://mira-wm.com/blog-post/
- 代码: https://github.com/mira-wm/mira

#### Roblox Reality — Roblox (2026-04-30)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 把世界分成所有玩家必须一致的部分（位置、规则、状态，由引擎保存）和每位玩家可以不同的部分（草、烟、云的形状，由模型生成）；这样生成画面就能进入多人世界，而不需要一个共享的视频模型。
- 内容: Roblox 规划中的照片级多人游戏混合架构：Roblox 引擎与云端保存所有玩家共享的权威世界状态、规则与物理，部署在边缘机房的视频世界模型（“超级上采样器”）再为每位玩家的渲染画面重新生成纹理、光照与细微运动。2026 年 4 月 30 日作为内部项目公布，称早期版本将于 2026 年底或 2027 年初推出；视频中展示的实验室模型当时还不能实时运行。
- 实现方式: 服务器权威的游戏引擎配合客户端预测，保存并模拟共享状态；一个经过后训练的视频世界模型以引擎渲染的视频和三维场景数据为条件，在 H200/B200 级的边缘 GPU 上生成最终画面。2026 年 6 月，Roblox 收购了 Morpheus AI 团队（Self Forcing 作者 Xun Huang），此前 Dynamics Lab 与 Lucid AI 的创始人已于 2025 年底加入，共同开发这一架构。
- 参数: target 2K · 60 Hz (April post; June post: 4K) · edge H200/B200-class GPUs · lab model not real-time (2026-04)
- 能力维度: 持久性, 感知真实感, 共创与能动性
- 视频: https://www.youtube.com/watch?v=A60n4O5k8XI
- 图片: https://cms-media.roblox.com/assets/3fae03e0-e280-fd7b-105c-16ddd9165c25.webp
- 项目主页: https://about.roblox.com/newsroom/2026/04/roblox-reality-hybrid-architecture-democratizing-photorealistic-multiplayer-gaming

#### AlayaRenderer 生成式世界渲染器（含 Flash 实时版）（AlayaRenderer (Generative World Renderer) and AlayaRenderer-Flash） — Zheng-Hui Huang, Alaya Lab (2026-04-02)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 物理、布局和规则完全保持引擎算出的样子，模型只改变世界的外观，这样场景可以换风格，而被测试的条件不变。
- 内容: Alaya Lab 的生成式世界渲染器：由游戏或物理引擎运行世界，并逐帧导出 G-buffer（深度、法线、反照率、金属度、粗糙度），模型再把它们画成画面，风格可以用文字改变；2026 年 7 月的 Flash 版能以播放速率渲染一局可实时游玩的 SuperTuxKart。
- 实现方式: 视频扩散渲染器，训练数据是用采集工具从《赛博朋克 2077》和《黑神话：悟空》中提取的 400 多万帧 720p、30 fps 画面及同步的 G-buffer；Flash 版把它改写为少步自回归流式模型，并配以蒸馏编解码器，速度从 0.56 fps 提升到 31.54 fps（开发者报告）。
- 参数: Flash: 31.54 fps vs 0.56 fps for the original renderer (developer-reported) · training data 4M+ frames, 720p, 30 fps, 5 G-buffer channels
- 能力维度: 实验控制, 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2604.02329 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=N5CQ5WWIA_8
- 图片: https://alaya-studio.github.io/renderer/static/images/og-image.jpg
- 项目主页: https://alaya-renderer-flash.alayalab.ai/
- 代码: https://github.com/AlayaLab/AlayaRenderer-Flash

#### Solaris：《我的世界》多人视频世界模型（Solaris） — Georgy Savva (2026-02-25)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 把世界模型从单一观察者变成共享空间：一名玩家建造或走开时，另一名玩家的画面也必须体现出来。
- 内容: 一个视频世界模型：同时为在同一个《我的世界》世界里行动的两名玩家分别生成第一人称画面，并让每人看到的内容与对方的动作保持一致；纽约大学公开了模型权重、评测数据集与多人数据采集引擎。
- 实现方式: 分阶段训练，从单人建模过渡到多人建模，结合双向、因果与 Self Forcing 训练，并提出节省显存的 Checkpointed Self Forcing，以便使用更长时程的教师模型；训练数据是由自动化《我的世界》机器人采集的 1260 万帧同步多人画面。
- 参数: 2 players · Minecraft · 12.6M multiplayer training frames · JAX (TPU training, GPU inference)
- 能力维度: 共创与能动性, 持久性
- 论文: https://arxiv.org/abs/2602.22208 (arXiv 2026)
- 视频: https://solaris-wm.github.io/static/img/banner-collage.mp4
- 图片: https://solaris-wm.github.io/static/img/icons/solaris-socials.png
- 项目主页: https://solaris-wm.github.io/
- 代码: https://github.com/solaris-wm/solaris

#### 混元 GameCraft-2（Hunyuan-GameCraft-2） — 腾讯混元 (2025-11-28)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究, 产品 / 应用
- 输入: 文字提示, 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 把生成世界中的事件变成可以输入的指令，这一步让实验者或“导演”智能体能够插入突发事件，而不只是移动镜头。
- 内容: 第二代混元 GameCraft 游戏世界模型，在键盘和鼠标控制之外加入了文字指令：玩家在生成的游戏场景中移动时，可以输入“开门”“拔出火把”“引发爆炸”，或让天空下雪、开来一辆车，视频会带着这个事件继续生成；腾讯混元游戏网站上提供在线演示。
- 实现方式: 基于 14B 参数的图生视频混合专家（MoE）模型，通过文字驱动的交互注入机制控制镜头、角色和环境；训练数据是自动管线从非结构化文本-视频对中提取的“交互视频数据”；在交互基准 InterBench 上评测。与 GameCraft 1.0 不同，截至 2026 年 10 月未开源权重。
- 参数: 14B MoE image-to-video backbone · 16 fps real-time interactive generation with KV-recache for multi-turn inference (developer-reported)
- 能力维度: 反应性, 共创与能动性
- 论文: https://arxiv.org/abs/2511.23429 (Technical report 2025)
- 视频: https://hunyuan-gamecraft-2.github.io/asserts/videos/teaser/explosion.mp4
- 项目主页: https://hunyuan-gamecraft-2.github.io/

#### Dreamer 4：在可扩展世界模型中训练智能体（Dreamer 4） — Danijar Hafner, 谷歌 DeepMind (2025-09-29)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 一个精确到足以训练智能体完成长任务的世界模型，而这恰恰也是把它当作可信测试平台所需的特性。
- 内容: 一个仅凭离线视频就学会在 Minecraft 中获得钻石的智能体：它在学到的世界模型里练习，而这个世界模型也能在单张 GPU 上实时供人类玩家游玩。
- 实现方式: 由因果分词器与高效 Transformer 动力学模型组成，采用“捷径强制”目标训练；智能体在想象推演上通过强化学习进行学习。
- 参数: real-time on 1 GPU (developer-reported)
- 能力维度: 反应性, 行为似真性
- 论文: https://arxiv.org/abs/2509.24527 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=oDlBtTcX0g0
- 项目主页: https://danijar.com/project/dreamer4/

#### RealPlay：从虚拟游戏到真实世界的游玩（RealPlay） — Wenqiang Sun (2025-06-23)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 表明在游戏中学到的控制可以迁移到拍摄的真实世界，为在没有真实动作标注的情况下做出真实地点的可玩版本提供了一条路径。
- 内容: 香港科技大学与微软亚洲研究院提出的“真实世界游戏引擎”：从一张真实街道的照片开始，玩家控制前进、左转或右转，得到一小段照片级真实感的视频；虽然只用赛车游戏的控制信号训练，它也能控制真实画面中的自行车和行人。
- 实现方式: 在预训练视频模型上进行分块交互式生成，训练数据包括带标注的赛车游戏数据和无标注的真实视频；论文报告了从虚拟到真实场景的控制迁移，以及从汽车到自行车和行人的实体迁移。代码已预告，截至 2026 年 10 月尚未发布。
- 能力维度: 感知真实感, 反应性, 情境可达性
- 论文: https://arxiv.org/abs/2506.18901 (arXiv 2025)
- 视频: https://wenqsun.github.io/RealPlay/static/videos/stage2_bicycle_1_12s.mp4
- 图片: https://wenqsun.github.io/RealPlay/static/images/teaser.jpg
- 项目主页: https://wenqsun.github.io/RealPlay/

#### DeepVerse：作为世界模型的 4D 自回归视频生成（DeepVerse） — Junyi Chen, 上海人工智能实验室 (2025-06-01)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 交互式帧流, 动态三维 / 4D
- 核心想法: 用文字作为动作通道，让同一个模型可以像许多不同的游戏一样被游玩；而逐步传递显式几何，是世界不发生漂移的关键。
- 内容: 上海人工智能实验室开源的 4D 世界模型：把一张图片（例如《黑神话：悟空》的一帧）变成可以探索的世界，玩家用文字写出角色的动作（“角色沿着道路跑下去”），模型在生成每一帧的同时预测场景的几何。
- 实现方式: 自回归视频生成：每一步不仅以前面的画面、也以前面预测出的几何为条件，并以文字描述的动作为控制信号；延续了该团队的 Aether 4D 模型；代码和权重于 2025 年 8 月发布。
- 能力维度: 持久性, 反应性
- 论文: https://arxiv.org/abs/2506.01103 (arXiv 2025)
- 视频: https://sotamak1r.github.io/deepverse/assets/videos/action/wukong1.mp4
- 图片: https://sotamak1r.github.io/deepverse/assets/images/teaser.png
- 项目主页: https://sotamak1r.github.io/deepverse/
- 代码: https://github.com/SOTAMak1r/DeepVerse

#### Multiverse — Enigma Labs (2025-05-08)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 第一次公开证明生成的世界可以被共享：两位观察者、同一个模拟事件、两个一致的视角。
- 内容: 一个开源世界模型：两个人在同一条生成的《GT 赛车 4》赛道上互相竞速，各自用自己的按键驾驶、看自己的视角；一辆车超车或碰撞另一辆时，两边的画面都会显示出来。代码、权重与数据集以 MIT 许可公开，可在一台个人电脑上运行。
- 实现方式: 扩散世界模型把两名玩家的画面沿通道维度叠在一起，使 U-Net 的每一层都同时看到两个视角，并把两人的操作合并成一个嵌入；训练时以 30 fps 预测最多 15 秒之后的画面，以学会超车等较慢的相对运动；另有上采样模型提高分辨率。训练数据主要来自《GT 赛车 4》B-Spec 模式下机器人驾驶的比赛录像。
- 参数: 2 players · Gran Turismo 4 (Tsukuba) · 30 fps context · MIT licence · single PC
- 能力维度: 共创与能动性, 持久性
- 视频: https://x.com/j0nathanj/status/1920516649511244258
- 项目主页: https://enigma.inc/blog
- 代码: https://github.com/EnigmaLabsAI/multiverse

#### MineWorld — Junliang Guo, 微软 (2025-04-11)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 提醒人们开源发布也可能被撤回：基于某个世界模型开展研究的实验室，需要保存自己的副本与版本记录。
- 内容: 微软研究院的 Minecraft 实时交互世界模型：根据游戏画面与键鼠动作生成后续场景，速度足以在网页演示中游玩；代码开源，但 Hugging Face 上的模型权重已于 2025 年 5 月下架。
- 实现方式: 一个视觉–动作自回归 Transformer，以交错排列的离散图像 token 与动作 token 为输入，按下一个 token 预测训练，并用并行解码算法一次预测同一帧中空间上冗余的 token。
- 参数: 4–7 fps depending on model size (developer-reported)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2504.08388 (arXiv 2025)
- 视频: https://github.com/user-attachments/assets/2f5b4740-badd-453c-970d-061abd367f82
- 图片: https://github.com/microsoft/mineworld/raw/main/assets/demo.png
- 项目主页: https://aka.ms/mineworld
- 代码: https://github.com/microsoft/mineworld

#### WHAMM — 微软 (2025-04-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 产品 / 应用, 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 展示了复刻一个关卡所需的数据少得惊人，也展示了这种复刻的记忆有多短暂。
- 内容: 在 Copilot Labs 中推出的《雷神之锤 II》关卡实时 AI 版本，根据手柄输入以 640×360 生成画面；微软指出，物体离开视野约一秒后就会被遗忘，延迟也较明显；项目页面现将其称为 WHAM-RT。
- 实现方式: MaskGIT 式的世界与人类动作模型，可并行生成图像 token；训练数据仅为一周经过精选的《雷神之锤 II》游玩录像，上下文长度为 0.9 秒（9 帧）。
- 参数: 640×360 · 10+ fps · 0.9 s context (developer-reported)
- 能力维度: 时间响应性, 反应性
- 视频: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/vid1_square.mp4
- 图片: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/whamm_overview.png
- 项目主页: https://www.microsoft.com/en-us/research/articles/whamm-real-time-world-modelling-of-interactive-environments/

#### Muse（世界与人类动作模型 WHAM）（Muse (WHAM)） — 微软 (2025-02-19)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 图像, 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 它不仅模拟世界，也模拟玩家的动作，因此能预测人接下来可能做什么，而不仅是会看到什么。
- 内容: 一个“世界与人类动作模型”，用 Xbox 游戏《Bleeding Edge》约七年的人类游玩数据训练，可生成游戏画面、手柄动作或两者，一致性可维持长达两分钟；权重与 WHAM Demonstrator 工具已向研究者开放；2026 年 9 月 23 日，微软把 WHAM 团队与技术并入 Microsoft AI 产品部门。
- 实现方式: 16 亿参数的 Transformer，交替预测图像 token 与手柄动作 token，在超过 10 亿帧 300×180 分辨率的画面与手柄动作（相当于 7 年以上的游玩时长）上训练，与 Ninja Theory 合作开发。
- 参数: 1.6B parameters · 300×180 · up to 2 min consistency (developer-reported)
- 能力维度: 持久性, 创作可及性, 情境多样性
- 论文: https://doi.org/10.1038/s41586-025-08600-3 (Nature 2025)
- 视频: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/02/BE-Play-Session-edited.mp4
- 图片: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/02/WHAM-TWLIFB-1200x627-1.jpg
- 项目主页: https://www.microsoft.com/en-us/research/blog/introducing-muse-our-first-generative-ai-model-designed-for-gameplay-ideation/
- 代码: https://huggingface.co/microsoft/wham

#### GameFactory：用生成式交互视频创造新游戏（GameFactory） — Jiwen Yu, 快手 / 可灵 (2025-01-14)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 文字提示, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 把“怎么移动”与“世界长什么样”分开，正是这一点让实验室无需新的游戏数据就能编排新情境。
- 内容: 一种把新游戏当作交互视频来创作的方法：把在 Minecraft 中学到的动作控制迁移到由文字生成的开放场景，玩家可以在训练数据中从未出现过的世界里行走、环顾。
- 实现方式: 在预训练视频扩散模型上加入风格解耦 LoRA，以及在 GF-Minecraft 数据集上训练的独立动作控制模块，并以自回归方式延展为长视频。
- 能力维度: 情境多样性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2501.08325 (ICCV 2025 (Highlight))
- 视频: https://yujiwen.github.io/gamefactory/videos/gallery/1.mp4
- 图片: https://yujiwen.github.io/gamefactory/static/assets/layout.jpg
- 项目主页: https://yujiwen.github.io/gamefactory/
- 代码: https://github.com/KwaiVGI/GameFactory

#### GameGen-X — Haoxuan Che (2024-11-01)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 文字提示, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 较早把类游戏情境做成“生成视频 + 片段级控制”的原型，底层没有游戏引擎。
- 内容: 一个扩散 Transformer：先根据文字生成开放世界游戏画面（角色、环境、动作与事件），再让玩家用键盘式操作或新的提示控制后续片段；训练数据 OGameData 包含来自 150 多款游戏的一百多万段视频。
- 实现方式: 两阶段训练：先在 OGameData 上预训练文生视频基础模型，再冻结基础模型，只微调由游戏相关控制专家组成的 InstructNet。
- 参数: 1M+ clips · 150+ games (developer-reported)
- 能力维度: 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2411.00769 (arXiv 2024)
- 视频: https://github.com/3a2077/3a2077.github.io/raw/main/videos/OGameGen_PV.mp4
- 项目主页: https://gamegen-x.github.io/
- 代码: https://github.com/GameGen-X/GameGen-X

#### Oasis — Decart, Etched (2024-10-31)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 第一个被大规模试玩的实时 AI 游戏世界，也暴露出缺少锚定的世界会多么迅速地忘记你身后的东西。
- 内容: 一个类 Minecraft 的开放世界，根据键盘鼠标输入逐帧生成，可在浏览器中以约 20 fps 游玩；代码与 5 亿参数的模型权重随在线演示（使用更大的模型）一同开源。
- 实现方式: 由 ViT 自编码器与扩散 Transformer 根据历史帧与动作自回归生成每一帧，采用 Diffusion Forcing 训练；Etched 计划用其 Sohu 芯片支撑更高分辨率。
- 参数: ~20 fps · 500M open weights (developer-reported)
- 能力维度: 时间响应性, 反应性
- 视频: https://oasis-model.github.io/wide1.mp4
- 图片: https://oasis-model.github.io/1.webp
- 项目主页: https://oasis-model.github.io/
- 代码: https://github.com/etched-ai/open-oasis

#### GameNGen：扩散模型即实时游戏引擎（GameNGen） — 谷歌, 谷歌 DeepMind (2024-08-27)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 证明了用神经网络实时渲染一整款游戏是可行的，但仅限于模型已“背熟”规则的那一款游戏。
- 内容: 第一个完全由神经模型驱动的游戏引擎：在单个 TPU 上以约 20 fps 交互式运行《毁灭战士》；开发者报告，人类评审区分生成片段与真实游戏的准确率仅略高于随机。
- 实现方式: 先由强化学习智能体录制游玩数据，再把 Stable Diffusion v1.4 在历史帧与动作上微调以预测下一帧，并对上下文加噪以防止漂移。
- 参数: ~20 fps · single TPU · PSNR 29.4 (developer-reported)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2408.14837 (ICLR 2025)
- 视频: https://www.youtube.com/watch?v=O3616ZFGpqw
- 图片: https://gamengen.github.io/static/images/embed_image.png
- 项目主页: https://gamengen.github.io/

#### DIAMOND：扩散世界模型（DIAMOND） — Eloi Alonso (2024-05-20)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 画面细节对智能体很重要，而一个开源的小型扩散模型就足以构成可玩的三维游戏世界。
- 内容: 一个扩散世界模型：在想象中训练 Atari 智能体；作为演示，它还把《反恐精英：全球攻势》的游戏录像变成可在消费级显卡上游玩的 Dust II 地图。
- 实现方式: 以历史帧与动作为条件的 EDM 式扩散模型，既充当强化学习环境，又在 CS:GO 演示中作为带上采样器的两阶段生成器。
- 参数: Atari 100k mean HNS 1.46 · CS:GO playable at ~10 fps on RTX 3090 (developer-reported)
- 能力维度: 感知真实感, 反应性
- 论文: https://arxiv.org/abs/2405.12399 (NeurIPS 2024 (Spotlight))
- 视频: https://x.com/EloiAlonso1/status/1793916382779982120
- 图片: https://diamond-wm.github.io/static/gifs/half_diamond.gif
- 项目主页: https://diamond-wm.github.io/
- 代码: https://github.com/eloialonso/diamond

#### 可游玩视频生成（Playable Video Generation） — Willi Menapace, Snap Inc. (2021)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 最早证明生成场景的操控方式可以从普通影像中自动发现、无需人工标注；Genie 的潜在动作后来把这一做法扩展到整个世界。
- 内容: 特伦托大学与 Snap Research 的模型：从无标注视频（网球运动员、机械臂、Atari 打砖块）中自行学出一小组离散动作，然后让人像玩游戏一样在每一步选择动作来“玩”这段视频；代码与演示已公开。
- 实现方式: 自监督的编码器-解码器，以重建损失训练；预测出的离散动作标签是相邻两帧之间唯一的“瓶颈”，迫使动作空间承载画面中发生的变化。
- 能力维度: 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2101.12195 (CVPR 2021 (Oral))
- 视频: https://www.youtube.com/watch?v=QtDjSyZERpg
- 图片: https://willi-menapace.github.io/playable-video-generation-website/resources/images/architecture.png
- 项目主页: https://willi-menapace.github.io/playable-video-generation-website/
- 代码: https://github.com/willi-menapace/PlayableVideoGeneration

#### GameGAN — Seung Wook Kim, 英伟达 (2020-05-22)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 第一个被广泛展示的神经游戏引擎：游戏的规则与画面都可以从游玩数据中学出来。
- 内容: 一个生成模型，仅凭 5 万局游戏录像（画面与按键）就学会重建可玩的《吃豆人》，完全不接触游戏引擎；英伟达在该游戏 40 周年之际发布了它。
- 实现方式: 由动力学引擎、保持迷宫一致的外部记忆模块，以及把静态背景与运动角色分开的渲染引擎组成的 GAN。
- 能力维度: 反应性, 持久性
- 论文: https://arxiv.org/abs/2005.12126 (CVPR 2020)
- 视频: https://www.youtube.com/watch?v=BYt6r8z6pUY
- 项目主页: https://nv-tlabs.github.io/gameGAN/
- 代码: https://github.com/nv-tlabs/GameGAN_code

#### 世界模型（World Models）（World Models） — David Ha (2018-03-27)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 这条谱系从这里开始：学习得到的模拟器可以替代真实环境，而它的缺陷也可能被身处其中的行动者利用。
- 内容: 一篇交互式论文：智能体先学会赛车游戏和 VizDoom 的压缩模型，然后完全在自己生成的“梦境”中训练，再把学到的策略迁回真实游戏；读者可以在浏览器里进入这个梦境游玩。
- 实现方式: 用 VAE 压缩画面，用混合密度 RNN 根据动作预测下一潜在状态，再在 RNN 的推演中用 CMA-ES 进化一个小型控制器。
- 能力维度: 反应性
- 论文: https://arxiv.org/abs/1803.10122 (NeurIPS 2018 (as 'Recurrent World Models Facilitate Policy Evolution'))
- 视频: https://www.youtube.com/watch?v=HzA8LRqhujk
- 图片: https://worldmodels.github.io/assets/world_models_card_both.png
- 项目主页: https://worldmodels.github.io/
- 代码: https://github.com/hardmaru/WorldModelsExperiments

### 面向机器人与驾驶的世界模型

预测世界如何回应智能体的物理 AI 模拟器：Cosmos、GAIA、V-JEPA 2、UniSim……

#### DangerWorld：为更安全的自动驾驶策略学习安全关键世界模型（DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies） — Shuhong Zheng, 英伟达 (2026-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 键盘与手柄动作, 场景规格、代码与规则 → 输出: 平面视频
- 核心想法: 用日常驾驶记录训练出来的世界模型总会滑回安全的结局；加上一个明确的“安全 / 不安全”开关，罕见事件就成了可以点名要、可以重复、可以对比的条件。
- 内容: DangerWorld 是一个可以按要求生成“危险结果”的驾驶世界模型。给定最近的摄像头画面、自车动作（如加速或变道）和一个安全标签，它既能生成安全的后续画面，也能生成险情或碰撞：追尾、加塞、与行人和骑行者的冲突，以及转弯冲突。这些生成的险情配上安全的避让轨迹，就成为驾驶策略的评测基准和训练数据。作者报告，微调之后不安全驾驶行为减少了近 80%；以 DriveVLA-W0 为例，在从生成的险情开始后第 20 帧起测的开环测试中，与其他交通参与者发生重叠的比例从 43% 降到 9%。由 NVIDIA 与多伦多大学、Vector Institute、哈佛大学、约翰斯·霍普金斯大学和斯坦福大学合作完成；项目页提供论文和视频，没有代码或权重。
- 实现方式: 基于 Cosmos 3。先用安全驾驶视频训练出 NominalWorld，再用少量真实的危险行车记录仪片段把它适配为 DemonWorld，让它从普通场景续写出危险的后续；随后由视觉语言模型过滤器 DangerJudge 剔除不合理的片段；最后用真实视频加上通过筛选的合成片段训练 DangerWorld，条件是视觉历史、元动作和安全标签。
- 参数: Conditions: visual history + ego meta-action + safety label · closed-loop test on 292 scenes (139 rear-end, 89 cut-in, 21 with vulnerable road users, 43 others) · nearly 80% fewer unsafe behaviors after fine-tuning (authors' report)
- 能力维度: 情境可达性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2612.29367 (arXiv 2026)
- 视频: https://zsh2000.github.io/dangerworld/media/overview.mp4
- 图片: https://zsh2000.github.io/dangerworld/media/teaser.png https://zsh2000.github.io/dangerworld/media/pipeline.png
- 项目主页: https://zsh2000.github.io/dangerworld/

#### RoboForcing：跨具身的流式动作条件世界模型（RoboForcing: Streaming Action-Conditioned World Models across Embodiments） — Runjia Qian (2026-12-17)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把各种“身体”都表示成画在图像上的关键点，人类视频就能用来教机器人模拟器；四步因果生成又让这个模拟器快到可以由遥操作员实时驱动。
- 内容: RoboForcing 是一个面向机器人和人手的流式视频世界模型。给定当前的摄像头画面和一串手部或夹爪的动作指令，它生成摄像头接下来会看到的画面，每个片段只需四步去噪；团队称其可以 24 fps 实时生成，并展示了跟随遥操作 AgiBot G1 的三视角视频流。人手和不同机器人的夹爪共用同一种控制格式，即投影到各个相机画面上的 2D 关键点轨迹，因此一个模型就能覆盖第一人称人手视频以及单臂、双臂和人形机器人。在作者的第一人称评测中，手部关键点误差比 Cosmos3 Nano 和 Super 分别低 67.4% 和 69.4%。由 Riemann Dynamics 与来自 NTU、上海交通大学、中国科学技术大学、香港中文大学和清华大学的研究者合作完成；代码和权重以 Apache 2.0 许可发布，推理需要一块 80 GB 显存的 GPU。
- 实现方式: 一个混合专家（MoE）视频扩散 Transformer（总参数 300 亿，每个 token 激活 29 亿）在 7227 小时的人类与机器人交互视频上训练，以关键点热图和逐视角的相机编码作为条件。通过块因果训练和一致性蒸馏，采样从 40 步减少到 4 步；之后再以一个双向教师模型为目标，在生成器自己的滚动输出上继续优化。
- 参数: 30B-parameter MoE, 2.9B active per token · 7,227 h of human and robot video · 4 steps per chunk, 24 fps · 81-frame clip in 101 block forward passes vs 1,621 for the 40-step teacher · Apache 2.0 · 80 GB GPU for inference
- 能力维度: 时间响应性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2612.28590 (arXiv 2026)
- 视频: https://unia0735.github.io/roboforcing/assets/videos/teaser.mp4
- 图片: https://unia0735.github.io/roboforcing/assets/videos/teaser_poster.webp https://arxiv.org/html/2612.28590v1/overview_cropped.png
- 项目主页: https://unia0735.github.io/roboforcing/
- 代码: https://github.com/UNIA0735/roboforcing-code

#### 首尔世界模型 2：从地面到空中的真实城市智能体模拟（Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky） — Geon Yeong Park (2026-12-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 把生成的情景落在真实地点和它的数据上，让洪水或降雪出现在它真正会发生的地方；当研究要求人们对熟悉的地点作出反应时，这一点很重要。
- 内容: 输入一个问题，比如"南山在每小时 100 毫米的降雨下会是什么样子？"，智能体会查询首尔的地形、建筑等城市数据，决定从哪里、在多高的位置观看，再由视频世界模型从街道到航拍视角渲染出这一情景，同时保留真实的周边街景。KAIST AI、NAVER AI Lab 和 NAVER LABS 报告，生成的日出航拍中太阳位置与计算值相差约 1.3°。
- 实现方式: 智能体流程在街景、航拍图像和地理元数据上做多模态检索，推出情景约束和镜头路线，把检索到的参考画面编辑成模拟草稿；世界模型在街景视频和合成航拍视频上联合训练，生成草稿各状态之间的动态。
- 参数: Seoul · street level to aerial · sun position median 1.3° from computed (developer-reported)
- 能力维度: 情境可达性, 实验控制
- 论文: https://arxiv.org/abs/2612.05086 (arXiv 2026)
- 视频: https://seoul-world-model-2.github.io/media/v2/v/comp_flood.mp4
- 图片: https://seoul-world-model-2.github.io/media/v2/i/hero_palace_v5.jpg
- 项目主页: https://seoul-world-model-2.github.io/
- 代码: https://github.com/naver-ai/seoul-world-model-2

#### WorldGPT — 小鹏汽车 (2026-11-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 平面视频, 智能体行为与动作, 对话 / 文本
- 核心想法: 用同一个模型为汽车、船、无人机和机器人预测未来并规划动作，把物理预测当作可共享的知识，而不是每种机器各自的技能；目前所有结果都来自小鹏自己。
- 内容: 小鹏图灵世界模型家族中的世界动作模型，2026 年 11 月 24 日发布，跨六类机器训练：汽车、船、无人机、单臂机器人、双臂机器人和人形机器人。给定此前的摄像头画面和一条简短指令，它生成场景可能如何发展的视频，规划完成任务所需的动作，并用语言解释推理过程。模型在云端运行，用来教更小的端侧模型；目前没有公开访问方式，截至 2026 年 12 月技术报告尚未发布。
- 实现方式: 云端教师模型从六种机器形态的视觉数据中学习，输出未来视频、动作和自然语言推理；其知识再蒸馏到各类机器上运行的专用模型中。
- 参数: 6 embodiments · 12 first places on public benchmarks as of 2026-11-12, including NAVSIM v2 and VBench 2.0 · 95.2% average success on 50 single-arm manipulation tasks (developer-reported)
- 能力维度: 情境可达性, 行为似真性, 情境多样性
- 视频: https://s-cdn.xpeng.com/commoncms/prod/2026-11-24/44011e5f80be42d4800d9bd5d8ebaf69.mp4
- 图片: https://s-cdn.xpeng.com/commoncms/prod/2026-11-24/78ea979b893e4d37aee7b8e0e2ac31a9.png?name=news261124
- 项目主页: https://www.xpeng.com/news/01a20bcf44b3a1e838d68a02a2110153

#### 特斯拉 Reality View（FSD v15）（Tesla Reality View (FSD v15)） — 特斯拉 (2026-11-21)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 透视画面与实时环境, 视频 → 输出: 交互式帧流
- 核心想法: 第一个随大众消费产品落地的实时环境生成画面：车内的扩散模型每秒多次重绘周围世界，厂商也承认目前延迟仍然偏高。
- 内容: 随 FSD（Supervised）v15.0.1 于 2026 年 11 月 21 日开始推送的生成式驾驶可视化：车内屏幕以车辆上方虚拟摄像头的视角显示逼真的周围实时画面，包括建筑、人行道和行人，取代了以往手工建模的三维图标。首批推送给搭载特斯拉 AI4 硬件的部分车辆，更大范围的发布定于 2026 年 12 月。
- 实现方式: 据埃隆·马斯克介绍，共享视觉编码器（18 Hz）的特征作为条件，输入一个约 10 亿参数的扩散模型，即特斯拉世界模型的缩小版条件 mean-flow 模型；它从上一帧图像出发，每次去噪生成八帧，占用 AI4 上一个加速器的一半算力。特斯拉尚未发布技术说明。
- 参数: about 1B parameters · 36 fps in groups of 8 frames · runs on AI4 hardware · software update 2026.38.6.11 (reported by Tesla's CEO, not independently measured)
- 能力维度: 感知真实感, 时间响应性
- 视频: https://www.youtube.com/watch?v=eNBqkc7V1nU
- 项目主页: https://x.com/Tesla/status/2124222447855743019

#### BirdDreams — 英伟达 (2026-11-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 其他交通参与者不再是事先给定的脚本，而是模型预测的一部分，于是可以尝试一个危险的操作并观察对方的反应；目前的证据只有作者自己的指标和一项 25 人的偏好评测。
- 内容: NVIDIA 空间智能实验室与 KAIST 提出的驾驶世界模型：只需一张车载相机图像，就同时生成行车视频和一段示意性的鸟瞰图视频，画出道路与车辆。给定以米为单位的自车轨迹（比如强行加塞或闯红灯），它会沿这条轨迹行驶，并预测周围车辆如何反应，不需要事先提供其他车辆的未来轨迹或高精地图；论文与项目页已公开，截至 2026 年 11 月未发布代码或权重。
- 实现方式: 两个视频扩散 Transformer 分别生成透视视频和由场景标注渲染出的、具有固定米制比例的示意鸟瞰图，二者通过联合注意力相连并自回归生成；控制自车时，把最新一帧鸟瞰图沿输入轨迹平移、旋转，作为软条件。
- 参数: ego-trajectory ADE 3.83 m vs 5.88 m for an OmniDreams-based baseline (PhysicalAI-AV) · minADE 6.15 m vs 7.76 m without ego input · human study: 25 participants, 375 pairwise judgments (developer-reported)
- 能力维度: 行为似真性, 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2611.14815 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/sil/projects/birddreams/assets/videos/reactive-merge.mp4
- 图片: https://research.nvidia.com/labs/sil/projects/birddreams/assets/images/birddreams-social-card.png
- 项目主页: https://research.nvidia.com/labs/sil/projects/birddreams/

#### 小米汽车世界模型 2.0（Xiaomi Auto World Model 2.0） — 小米 (2026-11-01)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 把生成锚定在重建出的三维场景上，驾驶模拟器就能从一段真实行车记录分叉出不同的未来，同时道路与车流保持原位。
- 内容: 小米面向自动驾驶与机器人的流式世界模型：从初始相机画面出发，生成 1 到 7 路同步相机视频，并响应修改后的自车轨迹、相机位姿、机器人动作或场景布局，用于驾驶和机器人策略的闭环测试；演示中有约 45 秒的七路相机驾驶推演。
- 实现方式: 因果流式视频模型，采用视角-时间注意力与多视角旋转位置编码，在 1260 万条通用、驾驶、机器人与罕见事件片段上分阶段训练，并经蒸馏以实现快速长时推演；WorldRec 2.0 一次前向即可重建静态与动态三维高斯，并把其渲染结果作为持久的场景上下文回馈给生成模型。
- 参数: 1–7 camera views · 480p/540p · 12.6M training clips · ~45 s seven-view rollouts in demos · real-time support claimed
- 能力维度: 持久性, 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2611.01677 (arXiv 2026)
- 视频: https://xiaomiautoworldmodel.github.io/CausalWorldModel/media/m24.mp4
- 图片: https://xiaomiautoworldmodel.github.io/CausalWorldModel/figures/arch.jpg
- 项目主页: https://xiaomiautoworldmodel.github.io/CausalWorldModel/

#### HapticWorld：带实时力矩反馈的交互式世界模拟器（HapticWorld） — Shaoting Peng, 蚂蚁集团 (2026-09-25)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 身体、面部与视线追踪 → 输出: 交互式帧流
- 核心想法: 在人与生成世界之间形成触觉闭环，让生成情境能带给人的感受第一次超出视觉和听觉。
- 内容: 蚂蚁集团与伊利诺伊大学厄巴纳-香槟分校、NVIDIA 和斯坦福大学合作的交互式世界模拟器：操作者在学习得到的世界模型中遥操作机械臂，一边看生成的相机画面，一边通过控制器实时感受到模型预测的关节力矩。
- 实现方式: 世界模型在生成下一帧的同一次前向计算中预测关节力矩；减去重力并经过滤波和限幅后，以 10 Hz 把交互力矩反馈给操作者。每个任务用 500 段自由操作数据训练；作者报告：有力反馈时数据采集速度提高 1.6 倍，用其生成的示范训练的策略在真实世界 60 次试验中成功 54 次（仅视觉基线为 19 次），且在模型内测得的成功率与真实评测一致。
- 参数: haptic + visual loop at 10 Hz · trained in about 2 days on 8 × A100 per task (developer-reported)
- 能力维度: 感知真实感, 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2609.31924 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=UGhT2hnDrBE
- 项目主页: https://haptic-world.github.io/

#### Odyssey-3 — Odyssey (2026-09-15)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 键盘与手柄动作, 视频 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 同一个世界模型既是模拟器又是控制器，这意味着同一个模型可以同时扮演环境和其中的智能体。
- 内容: Odyssey 的第三代基础世界模型；公司称，它既能生成交互世界，也能借助用数小时数据训练的小型动作解码器，控制机械臂、人形机器人、汽车、无人机和游戏角色。2026 年 10 月 8 日，Odyssey 开放了公开研究预览（分 Pro 与 Flash 两档），并称 Odyssey-3 Pro 在 Physics-IQ Verified 上得分 66.1（开发者自述）。
- 实现方式: 在大量视觉观察数据上训练的自回归扩散 Transformer；针对具体任务的动作解码器把其内部表征转换为控制信号。
- 参数: few to tens of hours of task data per embodiment · Physics-IQ Verified 66.1 for Pro (developer-reported)
- 能力维度: 适应性, 情境可达性, 行为似真性
- 视频: https://framerusercontent.com/assets/J2EGlzwE6xA1NPIEdgwQypDfz1A.mp4
- 图片: https://framerusercontent.com/assets/JU7BjLegfmzvfZ2iaaZ0CIAWWag.jpg
- 项目主页: https://odyssey.ml/introducing-odyssey-3
- API 文档: https://developer.odyssey.ml

#### GAIA-4 — Wayve (2026-08-03)
- 类型: 模型 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 视频, 键盘与手柄动作, 场景规格、代码与规则 → 输出: 平面视频
- 核心想法: 闭环且锚定在真实记录上：反事实只改变由智能体决定所引起的部分，是做“如果……会怎样”测试的干净设计。
- 内容: 第四代 GAIA 世界模型，让 Wayve 的 AI 驾驶员参与闭环：一段真实行驶记录成为仿真的起点，每一次刹车或转向决定都会改变摄像头看到的画面，工程师因此可以测试从未发生过的未来。
- 实现方式: 多模态世界模型，以驾驶模型的动作为条件重新模拟传感器输入，同时让底层场景与原始记录保持一致，作为确定性的基线。
- 能力维度: 反应性, 实验控制, 情境可达性
- 视频: https://wayve.ai/wp-content/uploads/2026/07/GAIA-4-Trimmed-1.mp4
- 图片: https://wayve.ai/wp-content/uploads/2026/07/GAIA-4-Hero-Image.jpg
- 项目主页: https://wayve.ai/thinking/gaia-4/

#### Real-to-Sim-to-Real (R2S2R) engine — World Labs (2026-07-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 三维场景 / 世界
- 核心想法: 这正是行为实验室想做的：先忠实重建一个真实情境，再系统地改变它，并检验在副本中的结果能否预测现实中的结果。
- 内容: World Labs 的“真实到仿真再到真实”引擎，来自 2026 年 7 月并入的 SceniX 团队：先采集一个真实的机器人任务，把它重建成外观与物理都相符的交互式仿真，再改变光照、杂物、物体、物理参数与相机视角；World Labs 称，由此训练的操作策略无需任何真实数据，仿真测试也能预测哪些策略会在真机上失败。
- 实现方式: 用生成式世界模型构建空间上连贯的环境，并与按任务对齐的机器人仿真结合；每次重建都通过在仿真与现实中回放同一组开环动作、比较观测与结果来验证。
- 能力维度: 实验控制, 情境多样性, 情境可达性
- 视频: https://wlt-ai-cdn.art/videos/2026-robotics-blog/box-packing-aloha-30x.mp4
- 图片: https://www.worldlabs.ai/api/opengraph-image?imageUrl=/images/scenix/blog-image.jpg&title=Building%20Worlds%20That%20Train%20Robots
- 项目主页: https://www.worldlabs.ai/blog/real-to-sim-to-real

#### Oasis 3 — Decart (2026-06-10)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 文字提示, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 罕见的长尾事件变成可以通过提示调用、直接驶入的场景，而不必在真实道路上苦等。
- 内容: Decart 面向物理 AI 的交互式世界模型，先从自动驾驶入手：根据一句提示生成多样、逼真的驾驶环境，并实时响应车辆的动作；发布当天即可通过 API 使用。
- 实现方式: 运行在 Decart 优化推理栈（DOS）上的实时生成式世界模型，以提示与车辆控制为条件，用于闭环机器人训练。
- 能力维度: 情境可达性, 时间响应性, 情境多样性
- 视频: https://www.youtube.com/watch?v=yeGmjZ8Nr1A
- 图片: https://cdn.prod.website-files.com/69ac78b058a3b8e6de5d1387/6a297d526275636705fa5eb5_oaasis.jpg
- 项目主页: https://decart.ai/publications/introducing-oasis-3-first-interactive-world-model-for-physical-ai
- API 文档: https://platform.decart.ai/

#### Cosmos 3 — 英伟达 (2026-05-31)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 文字提示, 视频, 键盘与手柄动作 → 输出: 平面视频, 智能体行为与动作, 音效、音乐与空间音频
- 核心想法: 先推理情境、再进行模拟，这一步让生成的结果可以对照解释加以核查。
- 内容: 在 GTC 台北发布的开源“全能模型”：先理解场景，再生成视频与环境声，还能输出关节角度、夹爪位置等机器人动作数据，让一个模型同时负责描述、模拟与行动。2026 年 7 月 20 日的 SIGGRAPH 2026 上，NVIDIA 开放发布了可在设备端实时运行的 4B 版本 Cosmos 3 Edge。
- 实现方式: 混合 Transformer 架构：推理模块先解读场景，生成模块再输出符合物理的视频、音频与数值动作；可后训练为世界-动作模型。
- 参数: Edge variant 4B · real-time on device · Nano simulation variants for closed-loop policy tests of AVs and bimanual robots (2026-10-21) (developer-reported)
- 能力维度: 情境可达性, 行为似真性, 实验控制
- 视频: https://www.youtube.com/watch?v=q7Hj3J9SOXw
- 图片: https://blogs.nvidia.com/wp-content/uploads/2026/05/Featured-image.png
- 项目主页: https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/
- 代码: https://github.com/nvidia-cosmos

#### GE-Sim 2.0（智元 Genie Envisioner 世界模拟器 2.0）（GE-Sim 2.0 (Genie Envisioner World Simulator 2.0)） — 智元机器人 (2026-04-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 视频 → 输出: 平面视频
- 核心想法: 把生成的世界当作检验智能体行为的试验台，相当于机器人领域里“正式研究前先让被试模型在模拟情境里走一遍”。
- 内容: 智元机器人面向机械臂操作的闭环视频世界模拟器：输入多视角历史画面和计划的动作轨迹，它会生成头部与腕部相机中接下来会发生的画面，估计机械臂的关节状态，用来在策略上真机之前给它的推演打分。
- 实现方式: 在 Genie Envisioner（2025 年 8 月）基础上，用大规模遥操作、实际部署和失败数据重新训练以动作为条件的视频扩散模型，加入从视频潜变量解码关节和夹爪状态的本体感知专家，以及基于视觉语言模型的 World Judge 任务评分；开源的检查点是 2B 参数的少步蒸馏版本。
- 参数: 2B distilled · 25-frame rollout in 2.3 s on one H100 (developer-reported) · head + wrist views
- 能力维度: 实验控制, 行为似真性, 情境可达性
- 论文: https://arxiv.org/abs/2605.27491 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=e3d4idIr1lU
- 图片: https://huggingface.co/agibot-world/Genie-Envisioner-Sim-v2.0/resolve/main/overview.png
- 项目主页: https://ge-sim-v2.github.io/
- 代码: https://github.com/AgibotTech/GE-Sim-V2

#### OmniDreams — 英伟达 (2026-03)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 场景规格、代码与规则, 图像 → 输出: 交互式帧流
- 核心想法: 让长尾交通情境无需先拍到，就能随时被驾驶策略或真人“开进去”，同时模拟器状态保留在模型之外，清晰可记录。
- 内容: NVIDIA 的生成式驾驶世界模型，首次在 GTC 2026 上展示：根据车辆动作实时合成多摄像头街景，无论是 Alpamayo 驾驶策略还是手握方向盘的人，都可以驶入原始录像中从未出现的场景（高速公路上车顶绑着床垫、强风、没走过的路口转弯）；模型权重、训练代码以及附带可玩的“Crazy Robotaxi”演示的 FlashDreams 运行时均已开源。
- 实现方式: 以 Cosmos 扩散模型为基础，在 2.1 万小时驾驶数据上做中期与后训练，并蒸馏为少步自回归生成；条件包括历史帧、渲染出的高精地图场景图以及 AlpaSim 运行时给出的自车轨迹，AlpaSim 执行每个驾驶动作并通过 gRPC 闭环返回画面。
- 参数: 4 camera views · 704×1280 · 105 fps each on 16 GB300 GPUs · FlashDreams runtime needs ≥80 GB GPU (developer-reported)
- 能力维度: 情境可达性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2606.03159 (NVIDIA technical report)
- 视频: https://research.nvidia.com/labs/sil/projects/omnidreams-blog/teaser.mp4
- 图片: https://research.nvidia.com/labs/sil/projects/omnidreams-blog/assets/og-card.jpg
- 项目主页: https://research.nvidia.com/labs/sil/projects/omnidreams-blog/
- 代码: https://github.com/NVIDIA/flashdreams

#### X-World：小鹏可控多摄像头驾驶世界模型（X-World） — 小鹏汽车 (2026-03-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 视频, 文字提示 → 输出: 平面视频
- 核心想法: 车企按需生成罕见交通情境、并明确控制其他道路使用者的行为，这正是“把危险情境作为受控条件来布置”的工业版本。
- 内容: 小鹏汽车以动作为条件的驾驶世界模型：根据车上 7 个同步摄像头的历史画面和计划的动作序列，生成接下来几十秒的 360° 摄像头视频，工程师还可以操控其他车辆、修改道路元素，并用一句文字改变天气、时间或地区。
- 实现方式: 多视角潜空间视频生成器，以摄像头历史、未来自车动作、可选的交通参与者与静态地图控制，以及描述外观的文字提示为条件，着重跨视角几何一致性和长时程稳定性，用于评测小鹏的 VLA 驾驶策略。
- 参数: 7 cameras · 360° surround view · tens of seconds per rollout (developer-reported)
- 能力维度: 情境可达性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2603.19979 (Technical report 2026)
- 视频: https://x-world-1.github.io/video/001.mp4
- 图片: https://x-world-1.github.io/img/htwork.png
- 项目主页: https://x-world-1.github.io/

#### RealWonder — Wei Liu (2026-03-05)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 在人的动作和视频模型之间放入一个显式的物理模拟，使一次推动的结果是计算出来的而不是“猜”出来的，条件也可以被记录和重复。
- 内容: 斯坦福大学的系统：把一张照片变成视频流，人可以推动物体、向场景吹风、移动机器人夹爪或镜头，并实时看到相应的物理后果，适用于刚体与可形变物体、流体、沙粒等颗粒材料以及烟雾。
- 实现方式: 先把图像重建为三维点云并估计材质，再用三维外力、风场或机器人动作驱动物理模拟，渲染出光流和 RGB 预览，作为条件输入一个只需 4 步去噪的蒸馏视频生成器，流式输出最终画面。
- 参数: 480×832 · 13.2 fps · single H200 (developer-reported)
- 能力维度: 行为似真性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2603.05449
- 视频: https://liuwei283.github.io/RealWonder/static/videos/demo_web/lamp_force1.mp4
- 项目主页: https://liuwei283.github.io/RealWonder/
- 代码: https://github.com/liuwei283/RealWonder

#### Waymo 世界模型（Waymo World Model） — Waymo, 谷歌 DeepMind (2026-02-06)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 键盘与手柄动作, 场景规格、代码与规则 → 输出: 平面视频, 动态三维 / 4D
- 核心想法: 通用世界模型的知识在用某一领域的传感器数据后训练之后，就能迁移到这个安全攸关的领域；其他高风险模拟也可以遵循这一模式。
- 内容: 一个基于 Genie 3 的驾驶模拟器，同时生成摄像头与激光雷达数据，可通过语言提示、驾驶输入和场景布局控制，用来演练龙卷风、路上出现大象或车辆逆行等罕见事件。
- 实现方式: 在 Waymo 驾驶数据上对 Genie 3 进行后训练，使其输出多传感器二维视频与三维激光雷达点云；当仿真偏离记录的事件时，改用高效的实时版本。
- 参数: camera + lidar output (developer-reported)
- 能力维度: 情境可达性, 实验控制, 感知真实感
- 视频: https://storage.googleapis.com/waymo-prod-cdn/uploads/bd1e232de236794e89f6daa89b594b93-topline_video_close_loop_sim_cropped.webm
- 图片: https://lh3.googleusercontent.com/pcL3e60qMHH67WyyOeA1d-8Tjx2B4kwe90bpyvAyWOgf8Clb40mPxyjhpSAaH1ZsJzvtOxhU-eMYvfy5G_YYPYyGvRmRYlLHxOs
- 项目主页: https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation

#### 开悟世界模型 3.0（Kairos）（Kairos 3.0 (Kaiwu world model)） — 大晓机器人, 商汤科技 (2025-12-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 视频 → 输出: 平面视频, 智能体行为与动作
- 核心想法: 一个用通用视频、人类行为和机器人数据训练的小型开源世界模型，展示了同一个模型既能想象场景、又能在其中行动，而且规模小到一个实验室用单卡就能运行。
- 内容: 商汤“开悟”世界模型的开源版本，由其关联公司大晓机器人发布：一个 4B 参数的模型，可根据一张图和一句文字提示生成机器人与日常场景视频；2026 年 7 月在 WAIC 发布的 Kairos 3.1 还能预测产生这些画面所需的机器人动作。
- 实现方式: 用 Mixture-of-Transformers 统一理解、视频生成和动作预测，按跨本体数据课程训练（先通用视频，再人类行为，最后真实机器人交互），并采用混合线性时序记忆（滑动窗口、空洞滑动窗口与门控线性注意力）；技术报告于 2026 年 6 月发布。
- 参数: 4B · 480p and 720p · 3.0: 2025-12-18 · 3.1 (world-action model): 2026-07-02
- 能力维度: 行为似真性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2606.16533 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=ESv5TJXpl1k
- 图片: https://raw.githubusercontent.com/DAXIAORobotics/kairos/main/assets/videos/physical-1.gif https://raw.githubusercontent.com/DAXIAORobotics/kairos/main/assets/framework_new_v1.png
- 项目主页: https://github.com/DAXIAORobotics/kairos
- 代码: https://huggingface.co/ACERobotics

#### GAIA-3 — Wayve (2025-12-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: “沿轨道运行的世界”：只改变一个行动者、其余一切保持不变，正是把对照实验的逻辑用在生成场景上。
- 内容: 第三代 GAIA 世界模型，用于评估驾驶策略：沿着改变后的自车轨迹重新“驾驶”一段录制场景，其他交通参与者、光照与天气保持原样，从而生成碰撞、险情和 NCAP 式测试案例，还能为不同的相机配置重新渲染同一场景。
- 实现方式: 以真实驾驶序列和参数化的自车轨迹变化为条件的视频世界模型；生成结果与录制的激光雷达扫描对齐以检验一致性，Wayve 称策略在生成测试中的排名与实际道路表现相关。
- 能力维度: 情境可达性, 实验控制, 情境多样性
- 视频: https://wayve.ai/wp-content/uploads/2025/11/Counterfactuals-Scenarios-GAIA-3.mp4
- 图片: https://wayve.ai/wp-content/uploads/2025/12/GAIA3-PR-notice.jpg
- 项目主页: https://wayve.ai/thinking/gaia-3/

#### 特斯拉神经世界模拟器（Tesla neural world simulator） — 特斯拉 (2025-10-24)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 视频 → 输出: 交互式帧流
- 核心想法: 车队规模的视频世界模型同时也是可以驾驶的模拟器，罕见而危险的交通情境可以被重新进入、反复变化，但只有开发者自己能用。
- 内容: 特斯拉的内部世界模型：根据驾驶指令合成整车所有摄像头的画面，用来对新的完全自动驾驶网络做闭环测试、以不同决策重演过去的失败、布置对抗性场景；特斯拉称在较低算力设置下它可以实时运行，并展示了一个人在其中连续驾驶六分钟以上。
- 实现方式: 因果模型，与驾驶网络使用同一批精选的车队视频、运动学与地图数据训练，根据当前状态与下一步动作预测下一时刻的多摄像头画面；通过调节推理算力在速度与质量之间取舍以实现实时运行；特斯拉称同一网络也能泛化到 Optimus 的室内场景。
- 参数: 8 cameras · 24 fps in real-time mode · 6+ min human-driven session (developer-reported)
- 能力维度: 情境可达性, 实验控制, 时间响应性
- 视频: https://www.youtube.com/watch?v=IRu-cPkpiFk
- 项目主页: https://x.com/aelluswamy/status/1981644831790379245

#### V-JEPA 2 — Meta (2025-06-11)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像 → 输出: 智能体行为与动作
- 核心想法: 世界模型不一定要渲染像素才有用；预测抽象的后果就足以支撑规划。
- 内容: 一个自监督视频世界模型，在学到的表征空间而不是像素空间中做预测；Meta 称，其动作条件版本能让机械臂在从未见过的实验室中零样本规划抓取放置任务。
- 实现方式: 联合嵌入预测架构，先在超过 100 万小时的网络视频与图像上预训练，再以 V-JEPA 2-AC 的形式在 DROID 数据集中不足 62 小时的无标注机器人视频上后训练，用于模型预测控制。
- 参数: 1.2B parameters · 1M+ hours of video · < 62 h robot data (developer-reported)
- 能力维度: 行为似真性, 适应性
- 论文: https://arxiv.org/abs/2506.09985 (arXiv 2025)
- 视频: https://about.fb.com/wp-content/uploads/2025/06/01_VJEPA2.mp4
- 图片: https://about.fb.com/wp-content/uploads/2025/06/VJEPA-2-Launch_Header-Cover_Social-Share.png?w=1200
- 项目主页: https://about.fb.com/news/2025/06/our-new-model-helps-ai-think-before-it-acts/
- 代码: https://github.com/facebookresearch/vjepa2

#### GAIA-2 — Wayve (2025-03-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 场景规格、代码与规则, 视频, 文字提示 → 输出: 平面视频
- 核心想法: 罕见且危险的交通情境可以用参数指定、按需生成，为情境可控的研究提供了范本。
- 内容: 一个生成式驾驶世界模型：根据自车运动、其他交通参与者、天气、时间与道路布局等结构化输入，生成一致的多摄像头驾驶视频，覆盖英国、美国与德国的道路；它是 GAIA-1（2023）的后继。
- 实现方式: 潜空间扩散世界模型，配有专用视频分词器和丰富的结构化条件（自车动力学、交通参与者配置、环境、道路语义），并可接入外部驾驶模型的嵌入。
- 参数: multi-camera · UK / US / Germany data (developer-reported)
- 能力维度: 情境可达性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2503.20523 (Technical report 2025)
- 视频: https://www.youtube.com/watch?v=bwTzVU1ib1I
- 图片: https://wayve.ai/wp-content/uploads/2025/03/Wayve-GAIA-2-Hero-Blog-Image.jpg
- 项目主页: https://wayve.ai/thinking/gaia-2/

#### Cosmos — 英伟达 (2025-01-06)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 采用宽松许可的开源世界模型，实验室可以针对自己的环境微调，是机器人与驾驶仿真的默认基座。
- 内容: 在 CES 2025 上发布的面向物理 AI 的开放“世界基础模型”平台：包括视频分词器、数据筛选流程，以及生成物理上合理视频的扩散与自回归模型，用于训练机器人和自动驾驶；后续又加入 Predict、Transfer 与 Reason 系列模型。
- 实现方式: 扩散与自回归 Transformer 模型，在从 2000 万小时视频中筛选出的约 1 亿个片段上预训练，配有安全防护与针对镜头控制、机器人和驾驶的后训练方法。
- 参数: 4B–14B parameters · 20M hours of source video (developer-reported)
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2501.03575 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=9Uch931cDx8
- 图片: https://www.nvidia.com/content/dam/en-zz/Solutions/ai/cosmos/nvidia-cosmos-og.jpg
- 项目主页: https://www.nvidia.com/en-us/ai/cosmos/
- 代码: https://github.com/nvidia-cosmos

#### 导航世界模型（Navigation World Models） — Amir Bar, Meta (2024-12-04)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作 → 输出: 平面视频, 智能体行为与动作
- 核心想法: 把世界模型当作规划时的想象力，并且可以在规划时临时加入约束。
- 内容: 一个可控视频模型，能想象智能体沿某条候选路线会看到什么；机器人因此可以通过模拟轨迹、检查是否到达目标来规划路线，甚至能从单张图像出发在陌生环境中规划。
- 实现方式: 10 亿参数的条件扩散 Transformer（CDiT），在人类与机器人的第一人称视频上训练，以历史帧与导航动作为条件。
- 参数: 1B parameters (developer-reported)
- 能力维度: 实验控制, 反应性
- 获奖与认可: CVPR 2025 Best Paper Honorable Mention
- 论文: https://arxiv.org/abs/2412.03572 (CVPR 2025)
- 视频: https://www.amirbar.net/nwm/assets/known_environments/recon_ours_1_1080p.mp4
- 图片: https://www.amirbar.net/nwm/assets/nwm.png
- 项目主页: https://www.amirbar.net/nwm/
- 代码: https://github.com/facebookresearch/nwm

#### 1X 世界模型（1X World Model） — 1X Technologies (2024-09-17)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 视频, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 把世界模型当作评估工具：先在想象中比较不同策略，再拿到真机上运行。
- 内容: 1X 为其人形机器人打造的学习型模拟器：从同一组起始画面出发，根据不同的动作方案想象多种未来，涵盖衣物、门、抽屉等刚性、可形变与带关节的物体；1X 还发布了数据集和公开挑战赛。
- 实现方式: 以 1X 自有机器人日志训练的动作条件视频预测模型，采用视频分词，并提供公开的 1xgpt 基线。
- 能力维度: 实验控制, 反应性
- 视频: https://www.youtube.com/watch?v=xPX6dDRYbV4
- 图片: https://cdn.sanity.io/images/qka6yvsc/production/1da42dae7a0f986a38880cd979a570e0fba70ddd-2048x1080.png?fit=max&auto=format
- 项目主页: https://www.1x.tech/discover/1x-world-model
- 代码: https://github.com/1x-technologies/1xgpt

#### DriveArena：闭环生成式驾驶仿真平台（DriveArena） — Xuemeng Yang, 上海人工智能实验室 (2024-08-01)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 场景规格、代码与规则, 文字提示 → 输出: 平面视频, 智能体行为与动作
- 核心想法: 较早把“行动的智能体”与“生成的世界”闭环连接起来的系统之一，人要在生成场景中行动并看到后果，先得有这样的结构。
- 内容: 上海人工智能实验室的闭环驾驶仿真器，自动驾驶智能体看到的只有生成的多摄像头画面：它选择的轨迹被交给交通仿真器，在真实街道地图上移动其他车辆，再由生成模型画出下一步的新场景。
- 实现方式: 由两个可替换模块组成：Traffic Manager 在任意 OpenStreetMap 路网上模拟交通，World Dreamer 是以布局为条件、可自回归的多视角扩散模型，负责渲染各路相机；它为 UniAD、VAD 等驾驶智能体提供开环和闭环排行榜。
- 参数: multi-view cameras · closed-loop steps at 2 Hz · any OpenStreetMap street network (developer-reported)
- 能力维度: 反应性, 情境可达性, 实验控制
- 论文: https://arxiv.org/abs/2408.00415 (ICCV 2025)
- 视频: https://pjlab-adg.github.io/DriveArena/static/videos/boston_thomas_park.mp4
- 项目主页: https://pjlab-adg.github.io/DriveArena/
- 代码: https://github.com/PJLab-ADG/DriveArena

#### Vista：可泛化的驾驶世界模型（Vista） — Shenyuan Gao (2024-05-27)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像, 视频 → 输出: 平面视频
- 核心想法: 让“如果在这里左转会看到什么”可以针对任意真实道路画面作答，是可用动作控制的驾驶世界较早的开源里程碑。
- 内容: 香港科技大学与 OpenDriveLab 开源的驾驶世界模型，能以高分辨率续写前视摄像头画面，并服从“前进、左转、右转、停车”等指令以及转向角、速度和轨迹，还能泛化到训练中没见过的地方。
- 实现方式: 基于 Stable Video Diffusion，加入强调运动物体与结构的损失、用潜变量替换注入历史帧以支持长时推演，以及覆盖高层指令、转向、速度和轨迹的高效动作控制模块；它还把自身的预测不确定性作为奖励来评判动作。
- 参数: 576×1024 · 10 Hz · 5 s clips, longer autoregressive rollouts (developer-reported)
- 能力维度: 实验控制, 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2405.17398 (NeurIPS 2024)
- 视频: https://vista-demo.github.io/assets/action_control/1-left.mp4
- 项目主页: https://opendrivelab.com/Vista
- 代码: https://github.com/OpenDriveLab/Vista

#### UniSim：可交互的真实世界模拟器（UniSim） — Sherry Yang, 谷歌 DeepMind (2023-10)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 把视频生成重新定义为真实世界交互的模拟器，这是从“视频模型”迈向“世界模型”的概念性一步。
- 内容: 一个“通用模拟器”：预测一个人或机器人执行文字描述的动作（如“切胡萝卜”“打开抽屉”）之后，摄像头会看到什么，从而让规划器和强化学习策略先在模拟中训练，再部署到真实机器人上。
- 实现方式: 以历史帧及文字或底层动作为条件的视频扩散模型，在精心组合的图像、视频、机器人与导航数据上训练，并通过自回归推演实现长时交互。
- 能力维度: 情境可达性, 反应性
- 获奖与认可: ICLR 2024 Outstanding Paper Award
- 论文: https://arxiv.org/abs/2310.06114 (ICLR 2024)
- 视频: https://universal-simulator.github.io/unisim/materials/cut_carrot-final.mp4
- 图片: https://universal-simulator.github.io/unisim/materials/unisim.png
- 项目主页: https://universal-simulator.github.io/unisim/

#### GAIA-1 — Wayve (2023-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示, 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 较早证明世界模型可以演出无法安全拍摄的危险反事实时刻，这正是“情境可达性”的核心。
- 内容: Wayve 的第一个驾驶生成式世界模型：以几秒真实驾驶视频、文字或自车动作为提示，生成数分钟合理的驾驶视频，能从同一起点设想多种未来，也能被强制做出训练数据中没有的行为，比如驶上人行道。
- 实现方式: 把视频、文字与动作输入映射为离散 token，用自回归 Transformer 做下一个 token 预测，再由视频扩散解码器把预测的 token 还原为画面。
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2309.17080 (Technical report 2023)
- 视频: https://www.youtube.com/watch?v=3Si-QBUF97E
- 图片: https://wayve.ai/wp-content/uploads/2023/06/GAIA-1-tile_montage_feature.jpg
- 项目主页: https://wayve.ai/thinking/introducing-gaia1/

### 记忆、一致性与控制

让生成的世界保持连贯的研究：空间记忆、长上下文、可提示事件与状态。

#### JanusWorld：世界生成器也是世界记忆器（JanusWorld: Your World Generator is Also a World Memorizer） — Zhengxuan Wei (2026-12-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 让生成器自己决定记住一个地点的哪些内容，而不是按固定规则保留画面，这样走回原处时世界还是原来的样子。
- 内容: 一个自己记住地点的视频世界模型：生成每一段画面的同一个 Transformer 也会为这段画面写下紧凑的记忆 token，镜头回来时再读取它们。作者在往返镜头路径上与 HY-WorldPlay、LingBot-World v2 对比，报告在 MBench 上比最强基线高 7.56 分，在 MIND 上 LPIPS 降低 16.7%。由南京大学与上海科技大学、清华大学和中国科学技术大学合作完成。
- 实现方式: 在最后一次去噪调用中，可学习 token 汇集当前片段的信息，形成记忆块，后续片段在每一步去噪时都会读取；两遍训练先并行编码历史片段，再用累积的记忆做联合预测与重建。
- 参数: MBench +7.56 over strongest baseline · MIND LPIPS −16.7% (developer-reported) · no extra memory encoder
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2612.13205 (arXiv 2026)
- 视频: https://nagara214.github.io/JanusWorld/assets/videos/JanusWorld-demo-56s-worldplay.mp4
- 图片: https://nagara214.github.io/JanusWorld/assets/images/memory-overview.png
- 项目主页: https://nagara214.github.io/JanusWorld/

#### Twin-in-the-Loop：以数字孪生作为多智能体视频世界模型的持久共享状态（Twin-in-the-Loop: Digital Twins as Persistent Shared State for Multi-Agent Video World Models） — Byungjun Kim, 英伟达 (2026-12-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 多视角拍摄 / 扫描 → 输出: 交互式帧流
- 核心想法: 让生成的世界可以共享：一个人做出的改变保存在视频模型之外，之后谁看过来都能看到。
- 内容: 两个人在同一个生成的房间里行动，各自看到自己的第一人称画面。视频模型生成他们用手操作物体的过程，房间的数字孪生记录物体最后的位置，因此一个人挪动的杯子，另一个人稍后看过去时它仍在那里。演示在由真实扫描重建的房间中进行；由首尔大学与英伟达完成。
- 实现方式: 以数字孪生的渲染和两位参与者的身体动作为条件，联合生成两路第一人称画面；几何解析器预测物体编号、NOCS 图和深度，把生成像素对应到已知物体几何，跨视角恢复物体位姿并写回孪生。
- 参数: 2 participants · synchronised egocentric views · object state persisted in a digital twin
- 能力维度: 持久性, 共创与能动性, 行为似真性
- 论文: https://arxiv.org/abs/2612.13701 (arXiv 2026)
- 视频: https://twin-in-the-loop.github.io/media/compare_ours.mp4
- 图片: https://twin-in-the-loop.github.io/media/og.jpg https://twin-in-the-loop.github.io/media/method.png
- 项目主页: https://twin-in-the-loop.github.io/

#### Nostos：交互式世界生成中的地点恒存（Nostos: Towards Place Permanence in Interactive World Generation） — Guoxi Huang (2026-12-03)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把应当留下的（地点）和应当继续变化的（其中的人）分开处理；只有做到这种持久性，人才能回到先前事件发生的地方。
- 内容: 为流式视频世界模型加入的地点记忆：人在生成的世界中操控镜头，离开一个地方再回来时，建筑和景观仍在原处，而人物和车辆照常移动。加到冻结的 Hy-Nomas 模型上后，第三人称游戏回环中回访背景的 PSNR 从 10.78 dB 提高到 16.46 dB（作者报告）。
- 实现方式: 按三维视锥重叠检索过去的视图，把它们变换到当前镜头下，附上可靠性线索重新编码，再由一个小型交叉注意力模块读取（仅增加 0.115% 参数）；该模块利用静态表面先验，只在高噪声去噪步中施加条件。
- 参数: +0.115% parameters on frozen Hy-Nomas · revisit background PSNR 10.78 → 16.46 dB (game loops), 8.55 → 14.46 dB (author-reported)
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2612.04759 (arXiv 2026)
- 视频: https://bincver.github.io/nostos/assets/video/nostos_demo.mp4
- 图片: https://bincver.github.io/nostos/assets/img/og.jpg
- 项目主页: https://bincver.github.io/nostos/
- 代码: https://github.com/BinCVER/nostos

#### Mundo：迈向可定制的世界模型（Mundo: Towards Customizable World Models） — Yihang Luo (2026-11-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿, 场景规格、代码与规则 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 把生成世界的状态写在人能读、能改的代码里，于是推一下或改变重力之后会发生什么，是算出来并且可以检查的，而不是由视频模型猜的。
- 内容: 一个把场景保存为可编辑、可执行程序的世界模型：视觉语言智能体从几张上下文视图中恢复出物体、布局和物理属性；随后人可以移动镜头、施加动作和力，或在代码里修改物理设定，再由视频模型按原始图像的外观把结果渲染出来。
- 实现方式: 智能体用粗略的几何代理搭建场景程序，并通过自动视觉校验和数值拟合加以修正；执行程序得到运动与接触，生成的代理帧用来引导视频模型，外观则取自上下文视图。
- 能力维度: 实验控制, 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2611.37932 (arXiv 2026)
- 视频: https://mundo-world-model.github.io/media/demo-film/film.mp4
- 图片: https://mundo-world-model.github.io/story/frames-atlas.jpg
- 项目主页: https://mundo-world-model.github.io/

#### World-T3：以测试时训练作持久记忆（World-T3） — Junyi Wu, Meta (2026-10-12)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 每帧成本恒定的记忆，正是在生成场所中进行长时实时会话所需要的。
- 内容: 伊利诺伊大学芝加哥分校与 Meta Reality Labs 提出的镜头可控视频世界模型：把看到的内容存入一组在测试时更新的权重，沿原路返回时同一地点保持不变，同时实时生成。
- 实现方式: 测试时训练记忆：用递推最小二乘更新把历史观察整合进专门的参数中，使记忆成本不随推演长度增长。
- 参数: 1280×704 · 20.6 fps on one B200 (developer-reported)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2610.17434 (arXiv 2026)
- 图片: https://adreamwu.github.io/World-T3/static/images/og.jpg https://adreamwu.github.io/World-T3/static/images/teaser.webp
- 项目主页: https://adreamwu.github.io/World-T3/

#### LOCI：流式世界模型的空间线性记忆（LOCI） — Ji Xia, MBZUAI Institute of Foundation Models (2026-09-30)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 把对已见画面的精确回忆与固定大小的摘要结合起来，使重访保持忠实，而记忆不会随会话时长膨胀。
- 内容: 一个流式、可控相机的世界模型，采用混合空间记忆：一半 Transformer 模块保留历史帧缓存，另一半使用按相机几何寻址的紧凑循环记忆，因此相机回到原处时画面依旧；作者在单张 H200 上流式运行，并称峰值显存比全注意力低约 30%。
- 实现方式: 交替使用两类模块：一类是带缓存的主注意力；另一类只关注当前片段，并辅以循环线性注意力记忆，其读写都以相机投影几何为条件；循环记忆的读出作为后续带缓存模块的查询输入；由四步蒸馏的学生模型流式生成视频。
- 参数: 864×480 · 4 denoising steps per chunk · 1 H200 · ~30% lower peak memory than full softmax (developer-reported)
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2609.40222 (arXiv 2026)
- 视频: https://huggingface.co/datasets/sum0214/LOCI-web-media/resolve/main/media/hero.mp4
- 图片: https://huggingface.co/datasets/sum0214/LOCI-web-media/resolve/main/media/hero.jpg
- 项目主页: https://xiaji2021.github.io/LOCI/
- 代码: https://github.com/xiaji2021/LOCI

#### WorldCrafter：隐式三维感知记忆的一致性视频世界模型（WorldCrafter） — Wangbo Yu, 腾讯 ARC 实验室 (2026-09-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 文字提示 → 输出: 交互式帧流
- 核心想法: 让下一个视角决定从过去保留什么，是在固定 token 预算内维持世界一致性的低成本办法。
- 内容: 腾讯 ARC 实验室的视频世界模型，其记忆由相机来“查询”：历史画面按照即将请求的视角被压缩成固定数量的 token，从而让重访的地点和环绕镜头保持一致；基础版与蒸馏加速版权重以及 Hugging Face 在线演示均已公开。
- 实现方式: 与视频生成器联合训练的记忆编码器和以位姿为条件的读出模块，把历史观测整合为一组固定数量、针对目标视角的 token（隐式的三维感知记忆）。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2609.24984 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=sg09ftQOl0E
- 项目主页: https://drexubery.github.io/WorldCrafter
- 代码: https://github.com/TencentARC/WorldCrafter

#### 可编程世界模型（Programmable World Model）（Programmable World Model） — Zheng-Hui Huang, Alaya Lab (2026-09-09)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 键盘与手柄动作, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 把生成情境中的事实（谁在哪里、谁受了伤、接下来发生什么）放进可以读取、编辑和记录的代码里，这正是生成世界一直缺少的实验控制。
- 内容: 一种世界模型：大模型智能体把一张参考图和一段日常语言描述，转写成由实体和规则构成的可执行程序；玩家按 WASD 时由一个小引擎运行这个程序，因此画面外的角色、生命值和触发的事件都会保留，每个视角则由视频模型绘制。
- 实现方式: 由状态执行器维护显式的全局世界状态，包括画面外的实体和非视觉属性；确定性编译器把带状态的三维有向包围盒和镜头路径投影成像素对齐的条件，交给预训练视频模型渲染；在 CombatStateBench 上评测，随后又发布了 PROWBench 基准（2026-10-11）。
- 能力维度: 实验控制, 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2609.10540 (arXiv 2026)
- 视频: https://x.com/alayastd/status/2097610481469190317
- 项目主页: https://alaya-lab.github.io/pwm
- 代码: https://github.com/AlayaLab/pwm

#### SolarWM：长时视频世界模型的开放数据与可扩展训练（SolarWM） — Junchao Huang (2026-09-02)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 镜头路径 / 位姿, 图像, 文字提示 → 输出: 交互式帧流
- 核心想法: 开放且有完整文档的数据与训练流程，让世界模型成为实验室可以复现、可以比较的东西，而不只是下载来用。
- 内容: 一套完全开放、用于构建长时交互世界模型的技术栈：来自十个数据集、带相机标注的 143 万段视频（25 TB），一套统一的训练方法，以及基于 Wan2.2、LTX-2.5 与 MiniMax-H3 的四个 5B 至 33B 参数模型；作者称这些只用五秒片段训练的模型可以实时推演数分钟乃至数小时。
- 实现方式: 可重新配置的多源数据引擎把视频片段转换为统一的逐帧对齐格式（画面、真实尺度的相机几何、文字描述、质量与来源元数据）；“保留骨干原生结构”的适配框架对每个视频骨干模型执行三阶段训练：双向适配、教师强制的自回归初始化，以及分布匹配蒸馏。
- 参数: 1.43M clips · 25 TB · 4 models, 5B–33B (developer-reported)
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2609.02886 (arXiv 2026)
- 视频: https://media.githubusercontent.com/media/Junchao-cs/SolarWM-Web/main/assets/demo.mp4
- 图片: https://junchao-cs.github.io/SolarWM-Web/assets/images/solar_teaser-cover.png
- 项目主页: https://junchao-cs.github.io/SolarWM-Web/
- 代码: https://github.com/Junchao-cs/SolarWM

#### 视频世界模型能追踪看不见的世界状态吗？（Can Video World Models Track Unobserved World States?） — Joonghyuk Shin, Roblox (2026-08-31)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 平面视频
- 核心想法: 画面好看并不能证明模型记住了世界：隐藏状态必须保存在模型能够改写的地方；这也是把状态放在视频模型之外的一个理由。
- 内容: 一项检验视频世界模型是否保存隐藏状态的受控测试：在以动作为条件的“猜杯子”游戏中，模型能生成逼真的视频，并在训练时见过的 5 次交换后找到小球；但标准 Transformer、Mamba 与线性注意力在更长的交换序列上都会失败，只有能在片段之间修改自身状态的结构才学会了规则。
- 实现方式: 用视频版“猜杯子”（S5 置换追踪的视觉对应）把渲染与组合看不见的状态分开；作者比较双向与因果 Transformer、Mamba 和线性注意力，指出只能追加的 KV 缓存无法修改状态，并发现允许负特征值的线性注意力，或带非线性测试时训练快权重的结构，能够泛化到更长序列；随后把分析扩展到 Memory Maze 与 Block World。
- 参数: trained on 5-swap chains, tested on longer · Memory Maze · Block World · code announced, not released (2026-10)
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2608.30692 (arXiv 2026)
- 视频: https://joonghyuk.com/stateful-vwm-web/static/videos/shellgame/teaser_lact8.mp4
- 项目主页: https://joonghyuk.com/stateful-vwm-web/
- 代码: https://github.com/alex4727/stateful-vwm

#### ReWorld：具备长时记忆的交互世界模型（ReWorld） — Zhifei Chen, Alibaba Token Hub (ATH) (2026-08-24)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 只要给记忆设定预算，实时控制与长时记忆就能共存于一个模型：世界记得去过的地方，而开销不会随着漫游距离增长。
- 内容: 一个由键盘和鼠标驱动的交互世界模型：实时流式输出 704×1280 视频，玩家离开后再回来时场景依然一致，靠的是一个按相机位姿索引“地标”、容量有上限的记忆；由香港科技大学（广州）与阿里巴巴 ATH 事业群合作，2026 年 9 月公开了 5B 模型权重。
- 实现方式: 训练时为注意力头设置不同窗口（多数头只看近处，少数全局头看完整历史），并随机路由注意力头、随机丢弃片段；推理时使用有上限的 KV 缓存，配合按位姿索引的地标库；按真实尺度对齐的数据引擎把八类数据源统一到同一动作尺度；在 LoRA 适配器中做 DMD 蒸馏，得到四步实时模式。
- 参数: 704×1280 · real-time, 4 steps · 5B checkpoints (developer-reported)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2608.23565 (arXiv 2026)
- 视频: https://zhifeichen097.github.io/ReWorld/videos/hero_loop.mp4
- 图片: https://zhifeichen097.github.io/ReWorld/videos/hero_loop.jpg
- 项目主页: https://zhifeichen097.github.io/ReWorld/
- 代码: https://github.com/zhifeichen097/ReWorld

#### Alaya-EVOKE — Alaya Lab (2026-08-13)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把记忆移出模型的上下文，会话就能一直进行下去，不必在时长与世界记得多少之间取舍。
- 内容: Alaya Lab 推出的开源交互世界模型：在镜头控制下持续流式生成视频，会话多长都可以；场景几何保存在模型之外、按相机位姿索引的存储里；生成过程中可以随时更换提示（极光亮起、风暴来临），画面不中断。其 Turbo 版本于 2026 年 9 月 11 日在 WBench 导航赛道以 82.0 分位列第一。
- 实现方式: 在自强制（self-forced）滚动生成下，用 30 秒的分布匹配目标，从一个基于 LingBot-World 的长时程教师模型蒸馏出三步、无需无分类器引导的学生模型；教师的稀疏注意力结合分块分组、远处关键帧检索与线性注意力全局状态，显存与计算随时长线性增长。推理时只从外部世界状态库读取与当前视角相关的几何信息。
- 参数: 384×640 · 3 steps, no CFG · 1.5 s chunk in 2.11 s on one H200 · WBench Navi 82.0 (Evoke-Turbo, 2026-09-11)
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2608.13546 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=QX7PBBaBGdc
- 图片: https://github.com/AlayaLab/Evoke/raw/main/assets/promo.jpg
- 项目主页: https://evoke-world.github.io/Evoke/
- 代码: https://github.com/AlayaLab/Evoke

#### WorldTrace：视频世界模型的可寻址记忆（WorldTrace） — Xindi Wu, 英伟达 (2026-08-07)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 指出世界模型遗忘的原因在于位置编码超出训练范围，并在不重新训练的情况下加以修复，让现有模型能运行更长的会话。
- 内容: 一种无需重新训练的修补方法，针对会话超出训练长度后就开始遗忘的交互视频世界模型：让模型压缩后的记忆仍可被准确寻址，使长时推演保持平滑，并能回想起曾经到过的场景。
- 实现方式: 把 KV 缓存压缩到固定、处于训练分布内的槽位，并用规范化键写入，避免把相位不兼容的 RoPE 平均在一起；两个变体分别面向平滑推演（Field）与场景回想（Landmark）。
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2608.07408 (NeurIPS 2026)
- 视频: https://research.nvidia.com/labs/sil/projects/WorldTrace/videos/teaser/worldtrace_panel_rotate90.mp4
- 图片: https://research.nvidia.com/labs/sil/projects/WorldTrace/figures/og-card.png
- 项目主页: https://research.nvidia.com/labs/sil/projects/WorldTrace/

#### HelloWorld：会社交回应的世界模型角色（HelloWorld） — Liangyang Ouyang, Alaya Lab (2026-08-05)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像, 镜头路径 / 位姿 → 输出: 交互式帧流, 虚拟人（脸 / 身体）
- 核心想法: 从“对你视而不见的世界”迈向“会回应你的角色”的第一步，而且视线与时机是被测量的，而不是想当然。
- 内容: 一个让画面中的角色回应观看者的视频世界模型：镜头在场景中移动时，按下一个键，画面里的人就会转向镜头挥手、点头、鞠躬或简短问候，时机与按键对应；同时发布的 HelloWorldBench 从动作准确度、时机与视线方向三方面评分。
- 实现方式: 自蒸馏：用基础视频模型自己合成的、同时包含社交回应与镜头运动的片段来微调它，再用无需训练的时间交叉注意力掩码，把回应限定在按键对应的时间窗内（东京大学与 Alaya Lab 合作）。
- 参数: HelloWorldBench: 400 samples · ActAcc / TimeAcc / GazeDev (developer-reported)
- 能力维度: 行为似真性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2608.05070 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=j4scl5Y7gXo
- 图片: https://github.com/AlayaLab/HelloWorld/raw/main/assets/teaser.png
- 项目主页: https://github.com/AlayaLab/HelloWorld
- 代码: https://github.com/AlayaLab/HelloWorld

#### Wonder — Jiacong Xu, Adobe (2026-07-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 视频, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 把“回来时它还在”当作可探索生成场景的核心要求，并在会话变长时依然保持恒定延迟，而不是越来越慢。
- 内容: Adobe Research 与约翰斯·霍普金斯大学提出的视频世界模型：把一张照片或一段视频变成可探索的世界，人通过六自由度镜头移动来揭开未见区域，回到先前的位置时画面保持一致，在恒定延迟下可持续约一分钟；展示了写实、卡通与游戏风格的输入，代码已宣布但尚未发布。
- 实现方式: 把镜头运动渲染成稠密、逐帧对齐的视觉线索（合成的三维脚手架与环境贴图），通过稀疏注意力检索完整保真的历史 KV 缓存，并用改进的 Self-Forcing 式蒸馏，使少步学生模型仍能遵循控制并保持长时记忆。
- 参数: 16 fps · 0.5 s constant latency · 6-DoF camera · rollouts up to ~1 min (developer-reported)
- 能力维度: 持久性, 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2607.26037 (Technical report)
- 视频: https://pub-ca0ffc19900b40b8adf0087172d3caf5.r2.dev/website/media/i2v_real/real_01.mp4
- 项目主页: https://wonder-world-model.github.io/

#### PanoWorld — Haoyuan Li, 影石 Insta360 (2026-07-10)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 360° / 立体视频, 交互式帧流
- 核心想法: 原生输出就是完整球面画面的世界模型，是把生成场所放进头显的最短路径。
- 内容: Insta360 研究团队与中国科学院合作的全景（360°）世界模型：随视点移动生成真实场景的 360° 视频，并记住经过的地方；同时发布了模型权重和 World360 数据集（全景无人机实拍与仿真片段）。
- 实现方式: 利用全景图的旋转等变性，把相机轨迹简化为固定朝向下的平移；用“稠密全景射线条件”表示动作，用“几何感知记忆增强”实现长程记忆，分三阶段训练。
- 能力维度: 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2607.09661 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=KbA3mKTpSCU
- 图片: https://lihaoy-ux.github.io/panoworld-page/res/images/panoworld_teaser.png
- 项目主页: https://lihaoy-ux.github.io/panoworld-page/
- 代码: https://github.com/Insta360-Research-Team/PanoWorld

#### WorldDirector：带持久动态记忆的可控世界模拟器（WorldDirector） — Hanlin Wang (2026-07-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 把“谁往哪里走”的计划放在像素之外，生成的世界就能记住会动的东西，而不只是静态布景。
- 内容: 一个可控的世界模拟框架：先由语言模型规划运动角色与相机的三维轨迹，再由视频模型渲染出来，因此离开画面的人或动物再次出现时，位置正确、外观不变；由香港科技大学与蚂蚁集团合作，已公开 14B 模型权重。
- 实现方式: 把语义层面的运动编排与画面生成解耦：由大语言模型协调物体三维轨迹与相机运动，再以编排好的轨迹作为条件，驱动 14B 视频生成模型输出 480p 视频。
- 参数: 14B · 480p
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2607.02517 (arXiv 2026)
- 视频: https://worlddirector.github.io/WorldDirector.mp4
- 项目主页: https://worlddirector.github.io/
- 代码: https://github.com/pPetrichor/WorldDirector

#### MemLearner：学习查询上下文记忆（MemLearner） — Jiwen Yu, 快手 / 可灵 (2026-06-30)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 把记忆检索从固定规则变成模型自己学会的能力；一旦场景里有会移动的人和物，这一点就很关键。
- 内容: 一种为视频世界模型学习得到的记忆查询方式：不再按相机视野重叠之类的人工规则调取历史帧，而是用查询 token 决定读取哪些上下文，从而在遮挡和物体移动时保持场景一致（香港大学与快手合作）。
- 实现方式: 用可学习的查询 token 连接已存储的上下文与正在预测的 token，直接利用预训练视频生成模型本身查询记忆，无需另训检索模型。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2606.31734 (ECCV 2026)
- 视频: https://yujiwen.github.io/memlearner/video/demo/1.mp4
- 图片: https://yujiwen.github.io/memlearner/static/images/teaser-1.png
- 项目主页: https://yujiwen.github.io/memlearner/

#### ActWorld：可操作物体的交互世界模型（ActWorld） — Zhexiao Xiong, 字节跳动 Seed (2026-06-16)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 文字提示 → 输出: 交互式帧流
- 核心想法: 把“可以看的世界”变成“可以动手的世界”：动作从行走、转身扩展到操作物体。
- 内容: 字节跳动智能创作团队与圣路易斯华盛顿大学提出的交互世界模型：玩家在键盘鼠标控制下，不只是行走和环顾，还能在生成过程中操作物体，例如投币、按按钮、拿起头盔；物体的新状态会在之后的游玩中保持下来。
- 实现方式: 分块自回归 DiT，输入高层交互指令与逐帧键盘鼠标控制；分层的动作感知记忆在滑动窗口内保留对交互关键的帧，并在窗口之外用持久记忆库保存事件更新与物体身份 token。训练数据是作者新建的 10 万段交互视频数据集（40 类动作），由思维链视觉语言模型逐块标注，并在作者提出的 I-Bench 上评测。
- 参数: 100K interaction videos · 40 action categories · per-frame keyboard + mouse
- 能力维度: 反应性, 持久性
- 论文: https://arxiv.org/abs/2606.17730 (NeurIPS 2026)
- 视频: https://interactwm.github.io/ActWorld/static/videos/comparisons/fp_game_insert_press_pickup_0001/ours.mp4
- 图片: https://interactwm.github.io/ActWorld/static/images/teaser1.png
- 项目主页: https://interactwm.github.io/ActWorld/

#### Matrix-Game 3.0（昆仑万维）（Matrix-Game 3.0） — 昆仑万维 Skywork (2026-03-27)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 在开源模型中同时实现记忆与实时速度，但硬件成本（8 张 GPU）仍限制了实验室的使用。
- 内容: 一个开源权重、带记忆增强的交互世界模型：实时流式输出 720p 视频，并按相机位置调取相关历史帧，使长时会话中的场景保持一致；2026 年 8 月，与 3.0 团队部分重合的作者以 Riemann Dynamics 名义发布后续版本 Matrix-Game 3.5（块记忆，基于 Wan2.2 的 5B 开源权重）。
- 实现方式: 在 Matrix-Game 2.0 基础上构建的 50 亿参数自回归扩散模型，采用基于 GPU 的相机感知记忆检索、少步采样、INT8 量化、蒸馏和轻量 VAE。
- 参数: 720p · up to 40 fps · 5B parameters · 8 GPUs (developer-reported)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2604.08995 (arXiv 2026)
- 视频: https://matrix-game-v3.github.io/static/videos/teaser.mp4
- 图片: https://matrix-game-v3.github.io/static/imgs/mg3_overview.png
- 项目主页: https://matrix-game-v3.github.io/
- 代码: https://github.com/SkyworkAI/Matrix-Game

#### LiveWorld — Zicheng Duan (2026-03-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿, 文字提示 → 输出: 平面视频, 动态三维 / 4D
- 核心想法: 把世界的演变与视角的渲染分开，于是镜头之外发生的事也算真的发生过；XGEN 的 DAO 在一个小镇的尺度上做的是同样的拆分。
- 内容: 一个让世界在你移开视线时继续运转的视频世界模型：跑出画面的狗、离开镜头的人会继续活动，镜头转回来时，它们出现在经过这段时间后应在的位置，而不是停在最后被看到的地方。同时发布了评测这种“视野外动态”的基准 LiveBench。
- 实现方式: 世界状态被拆成两部分：累积成三维点云的静态背景，以及稀疏的动态实体；系统在每个移动实体处登记“监视器”，在无人观察时用同一个视频模型推进它的状态；演化后的 4D 点云沿相机路径投影，经由以 VACE 初始化的状态适配器和 LoRA 去条件化 Wan2.1-14B 渲染器。
- 参数: Wan2.1-14B + VACE state adapter · LiveBench · ECCV 2026
- 能力维度: 持久性, 行为似真性
- 论文: https://arxiv.org/abs/2603.07145 (ECCV 2026)
- 视频: https://zichengduan.github.io/pages/LiveWorld/demos/4d_world_kids_coffee.mp4
- 图片: https://zichengduan.github.io/pages/LiveWorld/static/images/teaser.jpg
- 项目主页: https://zichengduan.github.io/pages/LiveWorld/index.html
- 代码: https://github.com/ZichengDuan/LiveWorld

#### PERSIST — Samuel Garcin, 微软 (2026-03-03)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 像素不是保存世界的好地方：把状态放在三维中，就不必在记忆长度与上下文大小之间取舍。
- 内容: 一个在玩家周围保存三维体素世界状态、并从中渲染每一帧的世界模型：从一张图像开始探索的体素世界，从新角度回来看时依然不变，玩家身后发生的碰撞也会被模拟。研究者还可以直接在三维中编辑世界；代码与权重已公开。
- 实现方式: 一个自回归的多阶段流程：体素去噪器预测智能体周围下一帧的潜在三维世界，相机模型预测下一刻的位姿，像素去噪器再根据与像素对齐的世界潜变量投影渲染出观测画面；由爱丁堡大学与微软研究院在类似《我的世界》的体素环境中训练。
- 参数: voxel latent 3D state · rollouts of thousands of steps (developer-reported) · ICML 2026
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2603.03482 (ICML 2026)
- 视频: https://www.youtube.com/watch?v=UtRg6EekL8s
- 项目主页: https://francelico.github.io/persist.github.io/
- 代码: https://github.com/francelico/PERSIST

#### Infinite-World：千帧级交互式世界模型（Infinite-World） — Ruiqi Wu, 美团 (2026-02-02)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 表明长时记忆可以从相机位姿有噪声的普通真实世界视频中学到，而真实地点能找到的正是这类视频。
- 内容: 南开大学与美团开源的交互式世界模型：用户用移动和镜头动作在其中行走超过 1000 帧，之前看到的场景仍能保持一致；它用真实世界视频训练，而不是合成的游戏数据。
- 实现方式: 用分层无位姿记忆压缩器把历史潜变量递归压缩为固定预算的记忆，并与生成器联合训练；用感知不确定性的动作标注，把有噪声的连续运动离散化为动作；权重发布在 Hugging Face。
- 参数: 1,000+ frame interactive horizon with bounded memory (developer-reported)
- 能力维度: 持久性, 反应性
- 论文: https://arxiv.org/abs/2602.02393 (ICML 2026)
- 视频: https://rq-wu.github.io/projects/infinite-world/assets/videos/82_A_street_in_a_fantasy_city_whe_button.mp4
- 图片: https://rq-wu.github.io/projects/infinite-world/assets/framework.png
- 项目主页: https://rq-wu.github.io/projects/infinite-world/
- 代码: https://github.com/MeiGen-AI/Infinite-World

#### 流等变世界模型（FloWM）（Flow Equivariant World Models (FloWM)） — Hansen Jin Lillemark (2026-01-03)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 面向变化世界的记忆，必须继续模拟它看不见的部分；当世界一直在动时，只存下过去的画面是不够的。
- 内容: 哈佛大学提出的世界模型记忆：它维护一张场景的空间潜在地图，并让地图内容随智能体自身运动和推断出的物体运动一起移动，因此移出视野的物体在智能体回头时仍在应在的位置。在包括 MiniWorld 方块世界在内的二维与三维部分可观测基准上，与扩散式、记忆增强式与循环式世界模型做了比较。
- 实现方式: 潜在记忆地图对以时间为参数的对称变换（流）保持等变：每一步都按自身运动和为外部物体学习的速度通道进行平移，再解码为预测观测；与 DFoT、DFoT-SSM、RSSM 等基线对比，并用于下游规划。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2601.01075 (ICML 2026)
- 视频: https://flowequivariantworldmodels.github.io/static/videos/planning_rollouts/flowm_planning_rollout.mp4
- 图片: https://flowequivariantworldmodels.github.io/static/images/flowm_planning_final.png
- 项目主页: https://flowequivariantworldmodels.github.io/
- 代码: https://github.com/hlillemark/flowm

#### VMem：面元索引视图记忆（VMem） — Runjia Li (2025-06-23)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 按事物所在的位置、而不是看到它的时间来索引记忆，回访就能保持一致，算力只需关注全部历史帧的一小部分。
- 内容: 一个用于视频生成器的记忆模块，可从一张图像出发探索场景：历史视图按其观察到的三维面元（surfel）建立索引，镜头回到某处时，只调取看到过该表面的视图并据此一致地重绘。
- 实现方式: 基于估计几何构建以面元为索引的视图记忆，为相机条件视频扩散模型挑选最相关的历史视图作为上下文。
- 能力维度: 持久性
- 获奖与认可: ICCV 2025 highlight
- 论文: https://arxiv.org/abs/2506.18903 (ICCV 2025)
- 视频: https://v-mem.github.io/img/video-1min-encoded_720p.mp4
- 图片: https://v-mem.github.io/img/vmem_method.webp
- 项目主页: https://v-mem.github.io/
- 代码: https://github.com/runjiali-rl/vmem

#### 具备长期空间记忆的视频世界模型（Video World Models with Long-term Spatial Memory） — Tong Wu (2025-06-05)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 镜头路径 / 位姿, 图像 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 把显式三维存储与生成模型结合：几何负责必须持久的部分，生成负责可以变化的部分。
- 内容: 一个视频世界模型：在保留近期画面与关键帧的同时，把静态场景的三维点云作为长期记忆，使长时间镜头移动后重访的地方看起来依然一致。
- 实现方式: 以几何为基础的三部分记忆：记录静态内容的点云空间记忆、记录近期画面的工作记忆和记录关键帧的情景记忆，共同作为视频扩散模型的条件。
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2506.05284 (arXiv 2025)
- 视频: https://spmem.github.io/static/videos/wm-demo.mp4
- 图片: https://spmem.github.io/static/images/teaser.jpg
- 项目主页: https://spmem.github.io/

#### 以上下文为记忆（Context-as-Memory）（Context-as-Memory） — Jiwen Yu, 快手 / 可灵 (2025-06-03)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 镜头路径 / 位姿, 图像 → 输出: 平面视频
- 核心想法: 按视野重叠做简单检索，效果胜过把过去压缩起来，而且记忆可以逐帧检查。
- 内容: 一种让长时交互视频中的生成场景保持一致的方法：把此前生成的所有画面都当作记忆，只调取与下一视角视野重叠的那些画面。
- 实现方式: 把历史帧拼接为视频扩散模型的上下文，并用记忆检索模块按相机视野重叠挑选帧，以限制计算量。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2506.03141 (SIGGRAPH Asia 2025)
- 视频: https://www.youtube.com/watch?v=6Ye6wWupWD4
- 图片: https://context-as-memory.github.io/pics/framework.jpg
- 项目主页: https://context-as-memory.github.io/

#### 长上下文状态空间视频世界模型（Long-Context State-Space Video World Models） — Ryan Po (2025-05-26)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 记忆不必随会话变长而增长：一个紧凑的循环状态就能以恒定成本记住一个地方。
- 内容: 一个用状态空间层在长时动作条件推演中传递记忆的视频世界模型：智能体在 Memory Maze 或 Minecraft 中重回某处时，看到的与先前一致，又不必对全部历史做注意力计算。
- 实现方式: 在空间分块上做块式状态空间扫描以延长时间记忆，同时用稠密的局部注意力保证相邻帧连贯（斯坦福大学、普林斯顿大学与 Adobe Research）。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2505.20171 (arXiv 2025)
- 视频: https://ryanpo.com/ssm_wm/static/videos/ours_mc.mp4
- 图片: https://ryanpo.com/ssm_wm/static/images/architecture.png
- 项目主页: https://ryanpo.com/ssm_wm/

#### WorldMem：带记忆的长期一致世界模拟（WorldMem） — Zeqi Xiao (2025-04-16)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 持久性可以被工程化：把看到的内容连同位置和时间一起存下来，需要时去查，而不是指望模型自己记得。
- 内容: 一个带显式记忆库的世界模型：当 Minecraft 玩家回头看向先前建造或见过的地方时，模型会调取存储的画面及其位姿，一致地重新生成该处，包括随时间发生的变化。
- 实现方式: 存储带有相机位姿与时间戳的历史帧的记忆库，由视频扩散模型中的记忆注意力模块读取。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2504.12369 (arXiv 2025)
- 视频: https://xizaoqu.github.io/worldmem/resources/cover.mp4
- 图片: https://xizaoqu.github.io/worldmem/resources/success_044.png
- 项目主页: https://xizaoqu.github.io/worldmem/
- 代码: https://github.com/xizaoqu/WorldMem

#### 历史引导视频扩散（History-Guided Video Diffusion） — Kiwhan Song (2025-02-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 让世界模型可以更强或更弱地依赖过去，在“漂移”与“忠于历史”之间提供一个调节旋钮。
- 内容: 提出 Diffusion Forcing Transformer：一种可以以任意数量历史帧为条件的视频模型；并提出“历史引导”，在采样时加强历史的作用。两者结合可得到长得多的稳定推演，包括从单张图像出发在场景中移动镜头。
- 实现方式: 训练时为每帧设置独立噪声水平（扩散强制）并应用到 Transformer 上，推理时对不同的历史子集与噪声水平做类似无分类器引导的组合。
- 能力维度: 持久性
- 论文: https://arxiv.org/abs/2502.06764 (ICML 2025)
- 视频: https://boyuan.space/history-guidance/static/videos/long_rollout_0.mp4
- 图片: https://boyuan.space/history-guidance/static/images/thumbnail.jpg
- 项目主页: https://boyuan.space/history-guidance/
- 代码: https://github.com/kwsong0113/diffusion-forcing-transformer

#### 扩散强制（Diffusion Forcing）（Diffusion Forcing） — Boyuan Chen (2024-07-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 视频 → 输出: 平面视频
- 核心想法: 长时间、稳定的推演首先是训练问题，然后才是记忆问题；这一方法解决了很大一部分漂移。
- 内容: 一种训练方法：为每一帧分配各自的噪声水平，使视频模型能远超训练长度稳定地向前推演，并能被引导朝向目标；许多后来的实时世界模型都以它为基础。
- 实现方式: 序列扩散中每个 token 以独立采样的噪声水平去噪，把下一 token 预测与全序列扩散结合起来，并支持对未来 token 的引导。
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2407.01392 (NeurIPS 2024)
- 视频: https://www.youtube.com/watch?v=CNgwS8B7UvE
- 图片: https://boyuan.space/diffusion-forcing/static/images/teaser.png
- 项目主页: https://boyuan.space/diffusion-forcing/
- 代码: https://github.com/buoyancy99/diffusion-forcing

## 三维场景与世界生成

带有显式几何（高斯泼溅、网格、全景图）的生成环境：可以戴着头显走进去、编辑并保存。持久性由表示方式本身保证。

### 可探索的三维世界

由文字或图像生成可漫游的三维世界：Marble、Atlas、HunyuanWorld、WonderWorld、Lyra、Voyager……

#### SceneRoll：用 Diffusion Forcing 稳定生成无边界的 3D 高斯场景（SceneRoll: Stable Unbounded 3D Gaussian Scene Generation with Diffusion Forcing） — Leo Keber (2026-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入:  → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 给场景的每一小块各自的噪声水平：去噪的“波前”沿着平面一路推进，波前经过之前，一切都还可以修改。
- 内容: SceneRoll 以高斯泼溅的形式生成大小不受限制的室内 3D 场景。以往的方法一个窗口接一个窗口地扩展场景，已生成的部分固定不变，早期的错误会一路传下去；SceneRoll 让重叠区域保持部分带噪，这样在添加新房间的同时，已有内容仍可继续修正。同一个模型可以从零生成、补全残缺的场景，也可以向外扩展已有场景。由慕尼黑工业大学完成；代码仓库已建立，但截至 2026 年 12 月尚未放出代码。
- 实现方式: 把 Diffusion Forcing 用在一张稠密的潜变量画布上：画布由 4 米见方的块组成，用冻结的 TRELLIS 编码器编码，每个 token 有各自的噪声水平。波前采样器以每个窗口恒定的开销遍历整个场景，并配有名为 Wavefront Forcing 的训练方案。
- 参数: Unbounded indoor scenes as 3D Gaussians · 4 m latent tiles · constant cost per window · unconditional generation, completion and extension with one model
- 能力维度: 情境多样性, 持久性
- 论文: https://arxiv.org/abs/2612.29054 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=2KsjeGdhrvA
- 图片: https://leokeber.github.io/projects/SceneRoll/static/images/method.jpg
- 项目主页: https://leokeber.github.io/projects/SceneRoll/

#### L3G-World — Jinhyeok Choi (2026-10-29)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 交互式帧流, 高斯泼溅 / 辐射场
- 核心想法: 为视频世界模型配上一张随探索范围而非时长增长的“地图”，是通向记得东西在哪里的世界的一条路径。
- 内容: KAIST 提出的世界生成器：根据一张图像、一段提示词和一条镜头路径，持续生成无尽场景的视频，同时为已展示的内容构建潜空间三维高斯记忆，使重访的地点保持原样。作者报告可以 9 fps 实时生成，所需三维基元远少于以往的三维记忆方法。
- 实现方式: 记忆更新器生成并修正存储 VAE 潜变量的高斯，这些高斯被直接渲染到视频扩散 Transformer 的潜空间中，用于自回归生成下一段视频，从而省去 RGB 渲染与重新编码。
- 参数: 9 fps · 38.6× fewer 3D primitives · 359× faster memory rendering (vs. prior 3D-memory baseline)
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2610.40614 (arXiv 2026)
- 视频: https://cvlab-kaist.github.io/L3G-World/assets/teaser/teaser_v6.mp4
- 图片: https://raw.githubusercontent.com/cvlab-kaist/L3G-World/main/assets/teaser.png
- 项目主页: https://cvlab-kaist.github.io/L3G-World/
- 代码: https://github.com/cvlab-kaist/L3G-World

#### GAE：几何原生自编码器（GAE (Geometry-Native Autoencoder)） — Jiahao Lu, 腾讯 ARC 实验室 (2026-09-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 在本身就编码几何的潜空间里生成，而不是事后再补几何，是让类视频世界在回头看时仍保持不变的一条路径。
- 内容: 香港科技大学与腾讯 ARC 实验室推出的开源 10 亿参数生成模型：由一张图像和一句提示生成相机可控的多视角视频，每一帧同时可解码为深度、相机位姿和点图，生成的世界因此直接带有一致的三维结构，而不只是像素。
- 实现方式: 把几何基础模型的特征重新参数化为一个紧凑潜空间（几何原生自编码器），它可同时解码出外观、深度、相机与点图；再用标准的条件流匹配模型直接在该潜空间中生成。作者报告，在生成器与训练流程不变的对照中，换用该潜空间后，画质和独立测量的三维一致性都优于只编码外观的潜空间。
- 参数: 1B parameters · image + prompt → multi-view video with depth, cameras and point maps
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2609.24981 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=DpPD85IK-Ko
- 图片: https://jiah-cloud.github.io/GAE.github.io/assets/overview/GAE-teaser-poster.jpg
- 项目主页: https://jiah-cloud.github.io/GAE.github.io/
- 代码: https://github.com/TencentARC/GAE-GeometricAutoEncoder

#### Atlas — World Labs (2026-09-01)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 镜头路径 / 位姿, 视频 → 输出: 平面视频, 高斯泼溅 / 辐射场, 图像 / 全景图
- 核心想法: 同一个模型既能想象也能重建：给它的现场照片越多，它编造的就越少，“真实与想象”的比例变成研究可以设定的一个旋钮。
- 内容: World Labs 的“全模态”世界模型，从零开始在文本、图像、视频和三维数据上预训练：给定一到几张参考图和手工设计的镜头路径，可生成最长一分钟的 1440p 视频；能用一张到一百多张照片重建真实地点，并输出点云或高斯泼溅。2026 年 11 月 12 日向所有人开放，附带 Viewfinder、Chisel、Splats to Mesh 和 Relight 等工具及开发者 API；World Labs 表示它驱动着 Marble。2026 年 12 月 8 日发布技术报告；World Labs（现属 AMD）表示计划于 2027 年初公开代码和权重。
- 实现方式: 多模态自回归扩散 Transformer 把每张输入图像放在共享空间上下文中的三维位置上，再以像素级精确的相机几何为条件生成新画面与深度图；深度被融合成点云，并补全为三维高斯泼溅。
- 参数: up to 60 s video at 1440p · 1–6 reference images for generation · reconstruction from 1 to 100+ images · point cloud / 3DGS output
- 能力维度: 持久性, 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2612.12474 (Technical report (arXiv))
- 视频: https://www.youtube.com/watch?v=hzvXRHBInx0
- 图片: https://www.worldlabs.ai/images/atlas-og.jpg
- 项目主页: https://www.worldlabs.ai/blog/atlas

#### SynCity 3000 — Paul Engstler (2026-07-06)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 把物体生成器当作在整幅场景图上滑动的卷积来用，就能得到任意大小、可控制布局的世界，这是一条通向大规模且仍可编辑的生成情境的路线。
- 内容: 只需一句文字提示（可选地再给一个布局），SynCity 3000 就能生成一个大范围、整体连贯的三维高斯泼溅场景（郊区街道、主题乐园、沙漠遗迹、带破冰船的海冰），可以从任意角度探索，也不再有早期 SynCity 那样明显的分块网格。
- 实现方式: 分两步：先根据提示用重叠潜变量窗口上的联合扩散（类似 MultiDiffusion，可加布局约束）生成高分辨率的二等角二维场景模板；再用一个在新合成数据引擎生成的 32 万个程序化场景上微调过的图生三维模型，逐区域把模板转换为三维高斯泼溅，并参考周围上下文保持一致。
- 参数: Text → 3DGS scene of arbitrary size · fine-tuned on 320k synthetic scenes
- 能力维度: 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2607.05392 (arXiv 2026)
- 视频: https://research.paulengstler.com/syncity-3k/assets/teaser.mp4
- 项目主页: https://research.paulengstler.com/syncity-3k/
- 代码: https://github.com/paulengstler/syncity-3k

#### 高德 ABot-Earth 生成式三维地球（ABot-Earth） — 高德地图 (2026-06-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 图像, 文字提示 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 以卫星影像为生成依据，得到的城市级场景遵循真实地点的布局，研究可以在一条可辨认的街道上布置情境，而无需实地采集。
- 内容: 高德的生成式三维地球模型：以卫星影像为条件生成可漫游的三维高斯泼溅城市街区，每平方公里不到 10 分钟，并以分级细节（LOD）在公开的网页浏览器中流式加载，访客可以在生成的城市、月球和火星之间穿梭。0.5 版技术报告发布于 2026 年 6 月，0.7 版于 2026 年 9 月 10 日上线；截至 2026 年 10 月，用文字或参考图创作自己的 1 平方公里地块仍仅向白名单用户开放。
- 实现方式: 直接在三维高斯泼溅表示上构建的生成模型，用大量真实城市重建数据训练；推理时仅以带地理坐标的卫星影像为条件合成几何与纹理，并打包成分级 LOD，供网页地图引擎实时渲染。
- 参数: < 10 min per km² · 1 km² tiles · hierarchical LOD · web viewer
- 能力维度: 情境可达性, 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2606.09967 (Technical report 2026)
- 视频: https://www.youtube.com/watch?v=Qv64FpsEi2Q
- 图片: https://raw.githubusercontent.com/amap-cvlab/ABot-Earth-0.5/main/src/fig_teaser.jpg
- 项目主页: https://abot-earth.amap.com/

#### Echo-2 — SpAItial (2026-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 世界生成正在变成一次“工具调用”：智能体可以在对话中途请求、编辑并交付一个三维场所。
- 内容: SpAItial 的第二代世界模型，根据文字或图像生成可实时漫游、在任何设备浏览器中运行的三维场景；2026 年 6 月又推出 Claude 插件和托管 MCP 服务器，可在对话中生成与编辑世界。
- 实现方式: 每个提示词生成一个空间上持久的三维场景，而不是一串画面；SpAItial 称其在 WorldScore 基准上优于 Marble 1.1（公司自述，未经独立验证）。
- 能力维度: 持久性, 创作可及性
- 视频: https://www.youtube.com/watch?v=2CIoyGoGHZs
- 图片: https://spaitial.ai/og-image-default.png
- 项目主页: https://www.spaitial.ai/

#### 混元世界模型 2.0（HY-World 2.0）（HY-World 2.0） — 腾讯混元 (2026-04-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 腾讯明确把它与视频世界模型对照：把世界一次性建成资产、此后渲染几乎零成本，而不是为一个会消失的世界逐帧付费。
- 内容: 腾讯第二代开源世界模型：把文字或单张图像扩展为可漫游的三维高斯泼溅或网格世界，也能把多视角照片或视频重建为三维，输出可直接导入 Blender、Unity、虚幻引擎和 Isaac Sim。权重于 2026 年 4–5 月陆续开源，7 月发布 HY World 2.1 更新，可在腾讯的网页产品中使用。
- 实现方式: 共四个阶段：HY-Pano 2.0（约 800 亿参数）生成全景图，WorldNav 规划镜头轨迹，WorldStereo 2.0（约 170 亿参数）借助关键帧视图与几何记忆扩展世界，最后由能前馈预测深度、法线、相机、点云和 3DGS 的 WorldMirror 2.0 合成完整世界。
- 参数: HY-Pano 2.0 ~80B · WorldStereo 2.0 ~17B · 3DGS / mesh output
- 能力维度: 持久性, 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2604.14268 (Technical report 2026)
- 视频: https://github.com/user-attachments/assets/b56f4750-25c9-48fb-83ff-d58526711463
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/HY-World-2.0/main/assets/teaser.png
- 项目主页: https://github.com/Tencent-Hunyuan/HY-World-2.0
- 代码: https://github.com/Tencent-Hunyuan/HY-World-2.0

#### Lyra 2.0 — 英伟达 (2026-04-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产, 平面视频
- 核心想法: 它针对长距离生成漫游的两大问题——走出上下文后忘掉去过的地方、外观逐渐漂移——而这两点恰恰也是破坏参与者“稳定场所感”的原因。
- 内容: NVIDIA 面向大场景的开源 Lyra 后继版本：生成可以回头、重访已到过地点的长距离镜头漫游视频，并把它提升为可导出为泼溅或网格的持久三维世界，例如用作 Isaac Sim 中的机器人训练场景。2026 年 7 月发布了图形界面与训练代码。
- 实现方式: 保留逐帧三维几何，只用于检索相关的历史帧并与目标视角建立稠密对应（应对空间遗忘）；用模型自身退化输出构成的“自增强历史”训练视频模型（应对漂移）；再用得到的长轨迹微调前馈式重建，输出三维高斯与网格。
- 参数: long-horizon walkthroughs with revisits · 3DGS and mesh export
- 能力维度: 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2604.13036 (SIGGRAPH Asia 2026 (accepted))
- 视频: https://nv-tlabs.github.io/Project-Lyra/assets/teaser.mp4
- 图片: https://nv-tlabs.github.io/Project-Lyra/assets/method_v2.png
- 项目主页: https://nv-tlabs.github.io/Project-Lyra/
- 代码: https://github.com/nv-tlabs/lyra

#### GaussianGPT — Nicolas von Lützow (2026-03-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 逐步搭建场景，让“保留这部分、重新生成其余部分”成为原生操作，这正是有控制地改变一个情境所需要的。
- 内容: 一个像语言模型写文字那样逐个 token 写出三维高斯泼溅房间的 Transformer：同一个模型既能从零生成场景，也能补全残缺场景或向外扩展房间，并用采样温度控制结果的多样程度；代码与检查点已开源。
- 实现方式: 带向量量化的稀疏三维卷积自编码器把高斯基元压缩成离散潜网格；序列化后的 token 由带三维旋转位置编码的因果 Transformer 建模，训练数据为合成室内场景（3D-FRONT、Aria Synthetic Environments）。
- 能力维度: 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2603.26661 (ECCV 2026 (oral))
- 视频: https://www.youtube.com/watch?v=zVnMHkFzHDg
- 项目主页: https://nicolasvonluetzow.github.io/GaussianGPT/
- 代码: https://github.com/nicolasvonluetzow/GaussianGPT

#### Echo — SpAItial (2025-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 候补 / 抢先体验
- 输入: 图像, 文字提示 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 又一家来自慕尼黑三维视觉圈的公司开始提供持久的泼溅世界，研究者不必绑定单一厂商的格式。
- 内容: SpAItial 的第一个世界模型：把一张图像或一句简短文字变成具有真实尺度的三维高斯泼溅环境，可在网页浏览器中实时自由探索。
- 实现方式: SpAItial 称其先推断出统一的、具有真实尺度的几何与外观场景表示，每一帧画面和深度图都由它渲染，再用三维高斯泼溅显示；架构未公开。
- 能力维度: 持久性, 感知真实感
- 视频: https://www.youtube.com/watch?v=mlkRiJfuARw
- 项目主页: https://www.spaitial.ai/

#### Marble — World Labs (2025-11-12)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 研究者可以用一句提示词或几张照片搭出整个场景，之后为每位参与者保存、版本化并重新加载完全相同的世界。
- 内容: World Labs 的世界生成产品：文字、一张或多张照片、一段视频或粗略的三维布局，都能变成持久的三维世界，可以编辑、扩展、与其他世界拼接，并导出为高斯泼溅、网格或视频。2025 年 9 月 16 日开放测试，11 月 12 日全面上线；2026 年推出 Marble 1.1 与可生成更大世界的 1.1 Plus，并于 2026 年 1 月 21 日通过 World API 向开发者开放。2026 年 11 月，World Labs 宣布 Marble 及其 API 将于 2027-01-08 停止服务（2026-12-08 起停止变更套餐和购买点数；世界文件的直链可下载至 2027-02-28），并引导用户转向 Atlas——一款账户与 API 都独立的新产品。
- 实现方式: 专有的多模态世界模型根据输入生成三维高斯泼溅世界（可另行提取网格）；布局编辑器 Chisel 把粗略的三维结构与视觉风格分开控制；世界通过 World Labs 开源的 Spark 渲染器在网页、手机和 VR 中显示。
- 参数: text / image / multi-image / video / 3D layout in · Gaussian splats, mesh or video out · Marble 1.1 Plus for larger worlds
- 能力维度: 创作可及性, 持久性, 感知真实感
- 视频: https://www.youtube.com/watch?v=UslQB4LUueI
- 图片: https://www.worldlabs.ai/images/nov12-thumbnail.jpg
- 项目主页: https://www.worldlabs.ai/blog/marble-world-model
- API 文档: https://docs.worldlabs.ai/api

#### FlashWorld — Xinyang Li, 腾讯混元 (2025-10-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 当生成一个世界只需几秒而不是几分钟，就可以在两次试验之间重新生成场景，或为研究批量采样。
- 内容: 开源模型：在单张 GPU 上约 5–10 秒即可由一张图像或一句文字生成三维高斯泼溅场景，并提供网页演示查看结果。
- 实现方式: 基于视频扩散先验的多视角扩散模型先在“多视角图像”和“直接输出三维高斯”两种模式下预训练，再通过跨模式蒸馏，让快速的三维输出模式达到多视角模式的画质。
- 参数: 5–10 s per scene on one GPU · authors report 10–100× faster than prior work
- 能力维度: 时间响应性, 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2510.13678 (ICLR 2026 (oral))
- 视频: https://www.youtube.com/watch?v=nUIiCj8J6B4
- 图片: https://imlixinyang.github.io/FlashWorld-Project-Page/static/images/teaser.png
- 项目主页: https://imlixinyang.github.io/FlashWorld-Project-Page/
- 代码: https://github.com/imlixinyang/FlashWorld

#### Lyra — 英伟达 (2025-09-23)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 高斯泼溅 / 辐射场, 动态三维 / 4D
- 核心想法: 视频模型内部已有的三维知识可以直接读出为场景，完全不需要多视角训练数据。
- 内容: NVIDIA 的开源模型：一次前向推理就能把单张图像（或用于动态场景的一段视频）变成显式的三维高斯泼溅场景，可直接实时渲染或放进 Isaac Sim 等仿真环境。
- 实现方式: 自蒸馏：在可控镜头的视频扩散模型（基于 Cosmos 的 GEN3C）的 RGB 解码器旁增加一个 3DGS 解码器，只用模型自己合成的数据训练，使其渲染结果与解码视频一致。
- 参数: single image → 3DGS · video → dynamic 3DGS · feed-forward
- 能力维度: 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2509.19296 (ICLR 2026)
- 视频: https://research.nvidia.com/labs/toronto-ai/lyra/assets/videos/teaser/teaser.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/lyra/assets/images/isaac/apartment_1.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/lyra/
- 代码: https://github.com/nv-tlabs/lyra

#### 混元世界模型 Voyager（HunyuanWorld-Voyager） — 腾讯混元 (2025-09-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 每一帧都同时生成深度，意味着世界边走边建，而不必事后再用运动恢复结构去还原。
- 内容: 开源视频扩散模型：给定一张图像和用户绘制的镜头路径，同时生成对齐的 RGB 与深度视频，因此每一步“行走”同时也是一份可直接重建为场景的三维点云。
- 实现方式: 世界一致的视频扩散模型以先前点云构成的世界缓存（带点剔除）为条件，联合去噪 RGB 与深度，并通过自回归与平滑采样延伸到长距离探索；训练数据来自可扩展的数据引擎，包含估计了相机与深度的真实视频和虚幻引擎视频。
- 参数: RGB-D video along a user camera path · direct point-cloud reconstruction
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2506.04225 (ACM TOG (SIGGRAPH Asia 2025))
- 视频: https://github.com/user-attachments/assets/2eb844c9-30ba-4770-8066-189c123affee
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanWorld-Voyager/main/assets/teaser.png
- 项目主页: https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager
- 代码: https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager

#### Matrix-3D — 昆仑万维 Skywork (2025-08-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 360° / 立体视频, 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 生成全景视频而不是正前方视频，消除了观看者身后的空白，让世界不再像单面布景。
- 内容: 开源框架：把文字或图像变成全方位可探索的三维世界——先沿选定轨迹生成 360° 全景视频，再把视频重建为三维高斯泼溅场景。
- 实现方式: 以场景网格渲染为条件、受轨迹引导的全景视频扩散模型生成行走画面，再由前馈式大型全景重建模型或优化流程提升为三维；训练使用合成数据集 Matrix-Pano。
- 参数: 360° panoramic video → 3DGS · 5B low-VRAM mode (12 GB)
- 能力维度: 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2508.08086 (Technical report 2025)
- 视频: https://www.youtube.com/watch?v=cOmIVyade-c
- 图片: https://matrix-3d.github.io/static/images/fig2.png
- 项目主页: https://matrix-3d.github.io/
- 代码: https://github.com/SkyworkAI/Matrix-3D

#### 混元3D世界模型 1.0（HunyuanWorld 1.0） — 腾讯混元 (2025-07-26)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产, 图像 / 全景图, 三维场景 / 世界
- 核心想法: 先生成全景的路线一次给出完整的 360° 环绕，并以普通 CG 流程能直接打开的网格形式输出，代价是可行走范围有限。
- 内容: 腾讯开源权重的世界生成模型：先把文字或图像变成 360° 全景图，再分解成分层的三维网格（天空、背景、可分离的物体），可在浏览器、头显或游戏引擎中探索。2025 年 8 月推出的量化 lite 版可在 RTX 4090 等消费级显卡上运行。
- 实现方式: 全景扩散模型（PanoDiT）先生成 360° 的世界代理图，再按语义分层，借助深度估计与补全提升为三维，最终导出为物体可分离的分层网格。
- 参数: 360° panorama proxy · layered mesh export · lite version on consumer GPUs
- 能力维度: 持久性, 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2507.21809 (Technical report 2025)
- 视频: https://github.com/user-attachments/assets/747b3e41-df9c-4cd2-b1d1-c0dce63f63ef
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanWorld-1.0/main/assets/teaser.png
- 项目主页: https://3d-models.hunyuan.tencent.com/world/
- 代码: https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0

#### CameraCtrl II：基于镜头控制视频扩散模型的动态场景探索（CameraCtrl II） — Hao He, 字节跳动 Seed (2025-03-13)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 探索一个生成的地方不必让它静止：以镜头为条件的续写让世界在你环顾四周时仍在运动；不过导航靠预先绘制的路径，而不是实时输入。
- 内容: CameraCtrl II（香港中文大学与字节跳动 Seed）让人通过绘制镜头路径来探索一个生成的动态场景：每段新视频都从之前的内容接续，场景保持一致，而行人、流水或车流仍在运动，场景从城市街道到体素风格的游戏村庄。其输出具有三维一致性，可重建为点云。
- 实现方式: 基于字节跳动 Seaweed 底座的镜头条件视频扩散模型，在带有镜头标注的动态视频数据集上训练，使用轻量的镜头注入模块，以先前生成内容为条件逐段续写，并用 APT 蒸馏加速。
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2503.10592 (arXiv 2025)
- 视频: https://seaweed.video/projects/cameractrl2/assets/extension_indoor.mp4
- 项目主页: https://hehao13.github.io/Projects-CameraCtrl-II/

#### Explorer — Odyssey (2024-12-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 候补 / 抢先体验
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 选择高斯泼溅作为输出，意味着生成的世界可以直接进入影视和游戏工具供人手工修改：放弃实时生成，换来可编辑的资产。
- 内容: Odyssey 的第一个世界模型：约 10 分钟把一张图像变成照片级的三维高斯泼溅世界，艺术家可以在 Unreal、Houdini 或 Blender 中打开并手工修改；Odyssey 还在伦敦 Garden Studios 的虚拟制片棚里测试了这些世界。它通过联系申请提供，而非公开应用；Odyssey 此后转向实时交互的视频世界模型（Odyssey-2、Odyssey-3）。
- 实现方式: 图像到世界的生成模型（架构未公开）输出三维高斯泼溅场景；Odyssey 称平均生成时间约 10 分钟，并在早期实验中加入了雪、水、火等运动元素。
- 参数: ~10 min per world · Gaussian-splat output
- 能力维度: 感知真实感, 创作可及性
- 视频: https://framerusercontent.com/assets/nOPsdj7d3r5UPEOKBgvQiQtqjE.mp4
- 图片: https://framerusercontent.com/assets/RtVCbwsEdQy3SKNwI2I8GB4Mhbk.png
- 项目主页: https://odyssey.world/introducing-explorer

#### 大世界模型演示（Generating Worlds）（Large World Model demo (Generating Worlds)） — World Labs (2024-12-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 三维场景 / 世界, 高斯泼溅 / 辐射场
- 核心想法: 生成的世界第一次成为可以反复回到的“地方”，而不是播完即止的片段；不过这批早期世界范围较小、边界有限。
- 内容: World Labs 的首次公开成果：把一张图像变成可以在浏览器中实时探索的三维场景，并可交互地加入景深、滑动变焦等镜头效果。
- 实现方式: 一个未公开细节的生成模型把单张图像提升为显式三维表示，在浏览器端实时渲染；World Labs 称之为迈向“大世界模型”的第一步。
- 参数: single image in · real-time browser rendering
- 能力维度: 持久性, 感知真实感
- 视频: https://wlt-ai-cdn.art/videos/banner_video.mp4
- 图片: https://www.worldlabs.ai/images/generating-worlds-nologo.jpg
- 项目主页: https://www.worldlabs.ai/blog/generating-worlds

#### WonderWorld — Hong-Xing (Koven) Yu (2024-06-13)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示, 镜头路径 / 位姿 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 生成快到能及时回应用户的请求，参与者就成了这个世界的共同作者。
- 内容: 从一张图像开始，用户移动镜头并输入那里应该出现什么；WonderWorld 在十秒内生成相连的新三维场景，让世界一块一块地被交互式搭建出来。
- 实现方式: 快速分层高斯面元（FLAGS）直接由前景、背景和天空三层的估计几何初始化，避免缓慢的逐场景优化，并用引导式深度扩散让新场景在几何上与旧场景衔接。
- 参数: < 10 s per new scene on one A6000 GPU (authors)
- 能力维度: 时间响应性, 共创与能动性, 创作可及性
- 论文: https://arxiv.org/abs/2406.09394 (CVPR 2025)
- 视频: https://kovenyu.com/wonderworld/interactive_converted_60fps_trimmed_cropped/cathedral_2_interactive_compressed_60fps_trimmed_cropped.mp4
- 图片: https://kovenyu.com/wonderworld/complete/venice.jpg
- 项目主页: https://kovenyu.com/wonderworld/
- 代码: https://github.com/KovenYu/WonderWorld

#### WonderJourney — Hong-Xing (Koven) Yu (2023-12-06)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 三维场景 / 世界, 平面视频
- 核心想法: 让语言模型来写“接下来是什么”，场景生成就变成了无尽的旅行；不过每一步都只是一小块依赖视角的三维片段。
- 内容: WonderJourney 从任意一张图像或一段文字出发，生成一长串彼此相连的三维场景，例如从一幅画飞入群山或诗中的风景，并渲染成一段连续的镜头旅程。
- 实现方式: 语言模型提出下一个场景的描述，文生图模型配合深度估计构建点云场景，再由视觉语言模型检查结果，镜头才继续前进。
- 能力维度: 情境多样性, 情境可达性
- 论文: https://arxiv.org/abs/2312.03884 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=2X8TU3KwZ-c
- 项目主页: https://kovenyu.com/wonderjourney/
- 代码: https://github.com/KovenYu/WonderJourney

#### LucidDreamer — Jaeyoung Chung (2023-11-22)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 图像补全加深度估计就足以从一句提示词“长出”连贯的泼溅场景，后来许多世界生成器都在完善这套做法。
- 内容: 根据一句文字或一张图像生成整片三维高斯泼溅场景（而不只是一个物体），风格不限：方法是反复想象新视角，再把它们拼进同一个点云。
- 实现方式: “做梦”阶段交替进行：用 Stable Diffusion 补全移动后的视角，再用单目深度把它提升进共享点云；“对齐”阶段合并点云，并以此初始化三维高斯泼溅的优化。
- 能力维度: 情境多样性, 感知真实感
- 获奖与认可: IEEE TVCG 2025 Best Paper Runner-Up
- 论文: https://arxiv.org/abs/2311.13384 (IEEE TVCG 2025)
- 视频: https://github.com/user-attachments/assets/35004aaa-dffc-4133-b15a-05224e68b91e
- 项目主页: https://luciddreamer-cvlab.github.io/
- 代码: https://github.com/luciddreamer-cvlab/LucidDreamer

#### CityDreamer — Haozhe Xie (2023-09-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 镜头路径 / 位姿 → 输出: 三维场景 / 世界, 平面视频
- 核心想法: 人群、交通、迷路这类情境都发生在城市尺度；CityDreamer 表明在这个尺度上可以把生成的布局与外观分开控制。
- 内容: 生成无边界的三维城市——街道布局、建筑与背景——可以用连贯的镜头飞越其中，训练数据为 Google Earth 影像与 OpenStreetMap 布局。
- 实现方式: 无边界布局生成器先输出语义图与高度图；再由分别负责建筑（逐实例）和背景的神经场生成器渲染，并以紧凑的鸟瞰图场景表示组合起来。
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2309.00610 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=te4zinLTYz0
- 图片: https://www.infinitescript.com/projects/CityDreamer/CityDreamer-Thumbnail.webp
- 项目主页: https://www.infinitescript.com/project/city-dreamer/
- 代码: https://github.com/hzxie/CityDreamer

#### Text2Room：用文生图模型生成带纹理的房间网格（Text2Room） — Lukas Höllein (2023-03-21)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 它是早期的证明：二维图像模型加上深度估计，就能布置出一个可以走进去的完整房间。
- 内容: Text2Room 根据一句文字搭建出完整的、带纹理的三维房间网格，可以在其中走动：方法是用图像模型逐个视角“画”出整个房间。
- 实现方式: 沿选定的镜头轨迹进行以文字为条件的迭代补全，结合单目深度估计与深度对齐，把每个新视角融合进同一个网格；第二轮再从更多视角补洞。
- 能力维度: 创作可及性, 持久性
- 论文: https://arxiv.org/abs/2303.11989 (ICCV 2023 (oral))
- 视频: https://www.youtube.com/watch?v=fjRnFL91EZc
- 图片: https://lukashoel.github.io/text-to-room/static/images/teaser-min.jpg
- 项目主页: https://lukashoel.github.io/text-to-room/
- 代码: https://github.com/lukasHoel/text2room

#### SceneScape：文本驱动的一致场景生成（SceneScape） — Rafail Fridman (2023-02-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 镜头路径 / 位姿 → 输出: 平面视频, 网格 / 三维资产
- 核心想法: 一边用图像模型绘制新视角、一边维护显式网格，是让无限生成的漫游“记得走过哪里”的最早做法之一。
- 内容: SceneScape 由一句文字和一条镜头路径生成穿行于想象场所（洞穴、鬼屋、中世纪铁匠铺）的长视频，边走边构建同一个带纹理的网格，使先前看到的表面保持一致；NeurIPS 2023，代码开源。
- 实现方式: 每一帧先从统一网格渲染，缺失区域由预训练的文生图补全模型填充，再用测试时微调以保持一致的单目深度模型把新内容提升到三维，并融合回网格。
- 能力维度: 持久性, 情境多样性
- 论文: https://arxiv.org/abs/2302.01133 (NeurIPS 2023)
- 视频: https://scenescape.github.io/joined_videos/haunted_house.mp4
- 项目主页: https://scenescape.github.io/
- 代码: https://github.com/RafailFridman/SceneScape

#### Infinite Nature：从单张图像无限生成自然风景（Infinite Nature） — Andrew Liu, 谷歌 (2020)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 可探索世界这一脉的源头：它展示了从一张图像生成无尽的新地形，也暴露了没有持久三维记忆时世界会如何崩坏。
- 内容: Infinite Nature 从一张风景照片出发，生成任意长度的“无人机飞入画面”视频，镜头前进时不断创造新的海岸线与山峦。
- 实现方式: “渲染—修补—重复”：把当前画面及其视差变换到下一个相机位姿，再由网络补全和修饰，训练数据为航拍自然视频。
- 能力维度: 情境多样性, 情境可达性
- 论文: https://arxiv.org/abs/2012.09855 (ICCV 2021 (oral))
- 视频: https://www.youtube.com/watch?v=oXUf6anNAtc
- 图片: https://infinite-nature.github.io/teaser.png
- 项目主页: https://infinite-nature.github.io/
- 代码: https://github.com/google-research/google-research/tree/master/infinite_nature

### 360° 全景与天空盒

用于 VR 的等距柱状全景与天空盒，常是生成场景的第一层。

#### LayerPano3D — Shuai Yang (2024-08-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 高斯泼溅 / 辐射场, 图像 / 全景图
- 核心想法: 把全景图分层，是增加视差与去遮挡效果的低成本办法，而这正是 360° 图像在头显中“像一个地方”的关键。
- 内容: 根据文字生成 360° 全景图，并按深度拆成多个图层再转成三维高斯，观看者可以走动一小段距离，看到被物体遮挡的内容显现出来。
- 实现方式: 先合成文字引导的锚点视图并拼成高分辨率全景图，再按深度分解为多层全景并补全被遮挡内容，每一层都优化为三维高斯。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2408.13252 (SIGGRAPH 2025)
- 视频: https://www.youtube.com/watch?v=lpNs5JwaJoA
- 项目主页: https://ys-imtech.github.io/projects/LayerPano3D/
- 代码: https://github.com/YS-IMTech/LayerPano3D

#### DreamScene360 — Shijie Zhou (2024-04-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 高斯泼溅 / 辐射场, 图像 / 全景图
- 核心想法: 全景图是 VR 场景方便的第一层：在构建任何三维内容之前就先确定了整个环绕环境。
- 内容: 把一句文字变成完整的 360° 三维场景：先生成全景图，再提升为高斯泼溅，可以从任意方向观看，并允许小范围移动。
- 实现方式: 先用 GPT-4V 自我修正循环优化提示词，再用二维扩散模型生成全景图，以单目深度初始化全景三维高斯，并在合成的虚拟视角上施加语义与几何正则以补全未见区域。
- 能力维度: 创作可及性, 持久性
- 论文: https://arxiv.org/abs/2404.06903 (ECCV 2024)
- 视频: https://www.youtube.com/watch?v=6rMIQfe7b24
- 图片: https://raw.githubusercontent.com/ShijieZhou-UCLA/DreamScene360/main/assets/teaser_v6.png
- 项目主页: https://dreamscene360.github.io/
- 代码: https://github.com/ShijieZhou-UCLA/DreamScene360

#### Skybox AI — Blockade Labs (2023)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 草图与手势, 图像 → 输出: 图像 / 全景图
- 核心想法: 这是让参与者置身于生成环境中最快的办法，但天空盒始终只是背景：其中的任何东西都无法触及或移动。
- 内容: 网页工具与 API：根据提示词或粗略草图生成 360° 等距柱状天空盒，提供风格包、对已有 360° 照片的重混、HDRI 光照导出，以及基于深度的“世界网格”导出，可用于游戏引擎和 VR。
- 实现方式: 专为无缝等距柱状输出训练的专有扩散模型（Model 3 及之后版本）；通过深度估计把全景图变成一个简单的包围网格。
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=eKO49j-ibaA
- 图片: https://static.wixstatic.com/media/8d6639_b2ee76a88e224659804c1ef09c7bc5da~mv2.jpg
- 项目主页: https://www.blockadelabs.com/
- API 文档: https://api-documentation.blockadelabs.com/api/

#### MVDiffusion — Shitao Tang (2023-07-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 图像 / 全景图
- 核心想法: 把全景图视为多个必须彼此一致的视角，而不是一张宽幅图像，从而消除了接缝和首尾相接处的漂移。
- 内容: 通过一次性生成八张相互重叠且彼此一致的透视视图，根据文字合成无缝的 360° 全景图；同样的思路也能一致地为扫描的房间网格上色。
- 实现方式: 在预训练的 Stable Diffusion 中插入对应关系感知的注意力层，使各视图中像素对应的位置共享特征，所有视图并行去噪。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2307.01097 (NeurIPS 2023 (spotlight))
- 视频: https://mvdiffusion.github.io/pics/panorama/1_h264.mp4
- 图片: https://mvdiffusion.github.io/assets/images/teaser_v2.gif
- 项目主页: https://mvdiffusion.github.io/
- 代码: https://github.com/Tangshitao/MVDiffusion

#### Text2Light — Zhaoxi Chen (2022)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 图像 / 全景图
- 核心想法: 生成的环境还能为场景提供光照，让虚拟人物和物体看起来真的身处其中。
- 内容: 根据文字描述生成高分辨率的 HDR 360° 全景图，既可作为沉浸式背景，也可作为三维场景渲染时基于物理的光照。
- 实现方式: 零样本两阶段流程：先借助 CLIP 引导与分层码本生成文字驱动的低分辨率 LDR 全景图，再由结构感知的超分辨率网络放大并提升为 HDR。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2209.09898 (ACM TOG (SIGGRAPH Asia 2022))
- 视频: https://www.youtube.com/watch?v=XDx6tOHigPE
- 图片: https://frozenburning.github.io/projects/text2light/img/teaser.jpg
- 项目主页: https://frozenburning.github.io/projects/text2light/
- 代码: https://github.com/FrozenBurning/Text2Light

### 布局、程序化与代码生成场景

由语言模型、程序化规则或代码拼装的场景：Holodeck、Infinigen、场景图。

#### WorldClaw：智能体驱动的大规模开放世界生成（WorldClaw） — 腾讯混元 (2026-08-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 会规划、会搭建、还会检查渲染结果的智能体，可以把生成规模从一个房间扩展到一片地景，同时让每个物体都保持可编辑。
- 内容: 腾讯混元的智能体系统：把一句开放式提示词变成大尺度、可探索的开放世界三维场景，包含地形、分区和可编辑的实例级资产。
- 实现方式: 规划智能体先写出结构化规格（分区、地形、资产、材质、空间关系）；由分区感知的高度场和语义布局构成地形，细节区域以地形为条件生成组合并重建为带纹理的网格，最后由基于渲染的智能体修正地形、物体与接触关系。
- 能力维度: 情境可达性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2608.05248 (arXiv 2026)
- 视频: https://tencent-hunyuan.github.io/Hunyuan3D-WorldClaw/media/worldclaw-teaser.mp4
- 图片: https://tencent-hunyuan.github.io/Hunyuan3D-WorldClaw/assets/worldclaw-share.jpg
- 项目主页: https://tencent-hunyuan.github.io/Hunyuan3D-WorldClaw/
- 代码: https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw

#### 地平线 EmbodiedGen V2（EmbodiedGen V2） — 地平线 (2026-07-08)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 通过对话来搭建任务环境（用“氛围编程”写场景），降低了为同一情境制作大量变体的成本。
- 内容: 地平线的开源工具包：把文字、图像和自然语言对话变成可直接仿真的资产、按任务生成的房间以及大型多房间场景，可在 Isaac Sim、MuJoCo、Genesis、SAPIEN 和 PyBullet 中加载；第二版（2026 年 7 月）接续 2025 年 6 月的 EmbodiedGen。
- 实现方式: 以统一的“可仿真”表示串起生成资产（含碰撞与可供性数据）、按任务布局、多房间场景生成和有状态的语言模型编程循环；作者报告资产的人工认可率为 96.5%，83.3% 的任务世界无需人工修改即可使用。
- 参数: 96.5% asset acceptance · 83.3% task worlds usable as generated · Isaac Sim / MuJoCo / Genesis / SAPIEN / PyBullet
- 能力维度: 创作可及性, 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2607.07459 (Technical report 2026)
- 视频: https://www.youtube.com/watch?v=MIkJJSVM8L4
- 图片: https://horizonrobotics.github.io/EmbodiedGen/assets/img/overview.jpg
- 项目主页: https://horizonrobotics.github.io/EmbodiedGen/
- 代码: https://github.com/HorizonRobotics/EmbodiedGen

#### SimFoundry — 英伟达 (2026-06-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 三维场景 / 世界, 网格 / 三维资产, 高斯泼溅 / 辐射场
- 核心想法: 一个真实场景变成一组功能可供性相同、受控变化的变体，作者还表明在这些变体中的评估能预测真实世界的结果：这正是研究希望模拟房间具备的性质。
- 内容: NVIDIA 的 SimFoundry 由一段真实桌面或房间的短视频，在一小时内自动搭建可做物理仿真的场景（高斯泼溅背景加带纹理的物体网格，包括可活动的关节物体），再生成改变物体、布局与任务的“数字表亲”；代码于 2026 年 8 月以 Apache 2.0 许可开源。
- 实现方式: 模块化流程：分割每个物体（SAM 3）、估计深度（Depth Anything 3）与位姿（FoundationPose）、生成带纹理网格（Hunyuan3D-2），再编译成带物理参数、任务建议和保持可供性的变体的 OmniGibson 场景。
- 参数: video → sim scene in < 1 h · sim-vs-real policy evaluation: mean Pearson r = 0.911 (7 tasks, 5 policy architectures)
- 能力维度: 实验控制, 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2606.28276 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/gear/simfoundry/videos/Simfoundry_Teaser.mp4
- 项目主页: https://research.nvidia.com/labs/gear/simfoundry/
- 代码: https://github.com/NVlabs/SimFoundry

#### SAGE — 英伟达 (2026-02-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 根据任务描述生成情境、再用评审器检查，这正是研究中既要变化多样又要保证有效的情境所需要的循环。
- 内容: 给定“拿起碗放到桌上”这样的具身任务，SAGE 的智能体会为之生成一个物理上有效、可直接仿真的房间，并不断修正直到通过自身的检查；NVIDIA 公开了代码和 SAGE-10k 场景数据集。
- 实现方式: 语言模型智能体把布局生成器、物体组合生成器（包括 TRELLIS 资产）与语义合理性、视觉真实感和物理稳定性评审器结合起来，反复迭代，直到场景符合意图并能在 Isaac Sim 中稳定加载。
- 参数: SAGE-10k dataset · Isaac Sim / Isaac Lab
- 能力维度: 情境可达性, 情境多样性, 行为似真性
- 论文: https://arxiv.org/abs/2602.10116 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/cosmos-lab/sage/assets/video-sage.mp4
- 图片: https://research.nvidia.com/labs/cosmos-lab/sage/assets/images/teaser.png
- 项目主页: https://research.nvidia.com/labs/cosmos-lab/sage/
- 代码: https://github.com/NVlabs/sage

#### 智元 Genie Sim 3.0（Genie Sim 3.0） — 智元机器人 (2026-01-06)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 多视角拍摄 / 扫描, 场景规格、代码与规则 → 输出: 三维场景 / 世界, 高斯泼溅 / 辐射场
- 核心想法: 把“描述房间与任务”变成一个经过生成、可变化、可打分的测试环境，相当于机器人训练版的“用文字编写研究情境”。
- 内容: 智元机器人基于 NVIDIA Isaac Sim 的开源仿真平台，面向人形与操作机器人：用对话描述场景，大语言模型就能在几分钟内生成并变化仿真场景、任务指令与评测配置；真实空间则可通过高斯泼溅重建导入。在 CES 2026 上亮相，并开源了 5140 个可直接仿真的资产、超过 1 万小时的合成机器人数据和 10 万多个场景。
- 实现方式: 在经过验证的资产库上用大语言模型生成与泛化场景；用三维高斯泼溅重建结合视觉生成构建逼真环境；带错误恢复的自动数据采集；以及基于视觉语言模型的自动评测系统。智元报告仿真与真实测试结果的差异小于 10%。
- 参数: 5,140 sim-ready assets · 10,000+ h synthetic data · 200+ tasks · 100,000+ scenarios · sim-to-real gap <10% (developer-reported)
- 能力维度: 情境多样性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2601.02078 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=1M1WbQZnLvA
- 图片: https://raw.githubusercontent.com/AgibotTech/genie_sim/main/docs/banner.webp
- 项目主页: https://agibot-world.com/genie-sim/
- 代码: https://github.com/AgibotTech/genie_sim

#### PAT3D 物理增强的文本生成三维场景（PAT3D） — Guying Lin (2025-11-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 遵守重力与接触的生成房间可以被推、被抓取、被重新布置，而不只是用来看。
- 内容: 卡内基梅隆大学与香港大学、香港科技大学合作的系统：把一句文字提示变成三维场景，其中的物体在重力下稳定放置、彼此不穿插，因此场景可以直接载入仿真器做编辑或机器人操作。发表于 ICLR 2026，并公开了代码和数据。
- 实现方式: 先生成一张参考图确定物体间的空间关系，用视觉基础模型生成三维资产，再由视觉语言模型提取层级场景树；可微刚体仿真器让布局在重力下达到静态平衡，仿真在环的优化则保证结果仍符合提示词。
- 能力维度: 行为似真性, 创作可及性
- 论文: https://arxiv.org/abs/2511.21978 (ICLR 2026)
- 视频: https://huggingface.co/datasets/guyingl/pat3d/resolve/main/media/demo_100mb_hq.mp4
- 图片: https://simulation-intelligence.github.io/PAT3D/static/images/teaser.png
- 项目主页: https://simulation-intelligence.github.io/PAT3D/
- 代码: https://github.com/Simulation-Intelligence/PAT3D

#### WorldGen — Meta (2025-11-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 可行走性优先：先规划布局和导航网格，再决定外观，所以这个世界首先是一个“关卡”，而不只是一幅画面。
- 内容: Meta Reality Labs 的研究系统：把一句文字变成可行走、完整贴图的三维世界（报道称最大约 50 × 50 米），自带导航网格，可直接在 Unity 或虚幻引擎中探索或编辑。截至 2026 年 10 月仍仅限研究。
- 实现方式: 由语言模型推理布局并程序化生成白盒，得到考虑导航网格的场景规划；再生成参考图像，经图生三维重建出场景，最后进行按物体的分解、增强与贴图。
- 参数: scenes up to ~50 × 50 m (reported) · navmesh · Unity / Unreal export
- 能力维度: 创作可及性, 情境可达性, 持久性
- 论文: https://arxiv.org/abs/2511.16825 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=mzuyLODsUTM
- 图片: https://arxiv.org/html/2511.16825v1/x1.png
- 项目主页: https://www.meta.com/blog/worldgen-3d-world-generation-reality-labs-generative-ai-research/

#### SpatialGen：布局引导的三维室内场景生成（SpatialGen） — 群核科技 (2025-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则, 文字提示, 图像 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界, 图像 / 全景图
- 核心想法: 固定平面布局和家具包围盒、只让外观随机变化，把实验者控制的部分和模型变化的部分分开了。
- 内容: 群核科技的开源模型：根据语义房间布局加一句文字或一张参考图生成三维室内场景，从多个视点合成彼此一致的颜色、几何与语义视图，再融合为高斯泼溅（3DV 2026）。
- 实现方式: 多视角、多模态扩散模型以三维布局和参考图（需要时由文字生成）为条件，逐视角预测颜色图、场景坐标图和语义图，再优化为三维高斯；训练数据为包含 12,328 个标注场景、57,440 个房间和 470 万张渲染图的合成数据集。
- 参数: training data: 12,328 scenes · 57,440 rooms · 4.7M renderings
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2509.14981 (3DV 2026)
- 视频: https://manycore-research.github.io/SpatialGen/assets/teaser.mp4
- 图片: https://manycore-research.github.io/SpatialGen/static/images/teaser.jpg
- 项目主页: https://manycore-research.github.io/SpatialGen/
- 代码: https://github.com/manycore-research/SpatialGen

#### BlenderMCP — Siddharth Ahuja (2025-03)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 在专业工具中通过对话搭建场景：语言模型写代码，人保留文件。
- 内容: 开源插件与 Model Context Protocol 服务器，让 Claude 等语言模型可以查看并编辑正在运行的 Blender 场景：创建和摆放物体、应用材质、调用 Poly Haven 资产以及三维生成服务。
- 实现方式: Blender 插件开启一个套接字服务；MCP 服务器把场景查看、物体创建、Python 执行、资产搜索等功能暴露为工具，由语言模型逐轮调用。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=DqgKuLYUv00
- 项目主页: https://github.com/ahujasid/blender-mcp
- 代码: https://github.com/ahujasid/blender-mcp

#### Holodeck — Yue Yang, Allen Institute for AI (Ai2) (2023-12-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 语言模型把场景写成约束，因此每个生成的房间都是一份可检查的规格说明，可以记录、变化和重建。
- 内容: 输入“一位养猫研究者的一室一厅公寓”这样的提示，Holodeck 就会在 AI2-THOR 中搭建完整的、可交互的多房间环境，包括平面图、材质、门窗和摆放好的家具，具身智能体可以在其中导航。
- 实现方式: GPT-4 提出平面图、材质和带空间关系约束的物体清单；从 Objaverse 检索资产，再由约束求解器优化布局，最后载入 AI2-THOR 模拟器。
- 能力维度: 创作可及性, 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2312.09067 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=Pk5BcEqqPoU
- 图片: https://yueyang1996.github.io/holodeck/static/images/floorplan_customizability.jpg
- 项目主页: https://yueyang1996.github.io/holodeck/
- 代码: https://github.com/allenai/Holodeck

#### Infinigen — Alexander Raistrick, Princeton Vision & Learning Lab (2023-06-15)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 程序化生成能给出学习式生成器做不到的东西：场景的每个参数都已知、可设种子、可复现。
- 内容: 开源的程序化生成器，完全在 Blender 中用代码创造无限多的照片级自然世界——地形、植物、动物和天气，并附带深度、分割和几何的精确真值。Infinigen Indoors（CVPR 2024）把它扩展到布置好的室内房间，随后又加入可铰接、可用于仿真的资产（2025）和 ProcFunc 抽象（2026）。
- 实现方式: 从几何到材质，每个资产都由随机化的数学规则生成（不依赖外部资产），再通过基于约束的摆放组成场景，并用 Blender 路径追踪渲染。
- 参数: fully procedural · no external assets · ground-truth depth, normals, segmentation
- 能力维度: 情境多样性, 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2306.09310 (CVPR 2023)
- 视频: https://www.youtube.com/watch?v=6tgspeI-GHY
- 图片: https://infinigen.org/img/social_card.png
- 项目主页: https://infinigen.org/
- 代码: https://github.com/princeton-vl/infinigen

#### LayoutGPT — Weixi Feng (2023-05-24)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 以文字写成的布局是生成场景中最可控的一层：在渲染之前就能阅读、编辑和比对。
- 内容: 表明只懂文字的语言模型，在类似 CSS 的示例提示下，就能写出带数值的布局：为图像给出包围框，为三维室内房间给出物体的位置与尺寸。
- 实现方式: 用检索到的示例，以类似 CSS 的格式进行上下文学习，让 GPT-3.5/4 输出布局，再用于驱动布局到图像的模型，或在 3D-FRONT 房间中摆放家具。
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2305.15393 (NeurIPS 2023)
- 视频: https://layoutgpt.github.io/static/videos/merged_scenes.mp4
- 图片: https://layoutgpt.github.io/static/images/3d_qualitative.png
- 项目主页: https://layoutgpt.github.io/
- 代码: https://github.com/weixi-feng/LayoutGPT

### 从照片到空间场景

把一张照片变成有深度与视差的三维场景：空间场景、单目深度、单图高斯泼溅。

#### Depth Pro 2 — 苹果 (2026-11-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 图像 / 全景图
- 核心想法: 视频上不再闪烁的真实尺度深度，让普通影像可以直接当作几何来用：从一段视频（而不只是一张照片）走向空间场景的第一步。
- 内容: Apple 的第二代单目深度模型：对照片、整段视频或实时摄像头画面，在输入的原始分辨率下估计每个像素以米为单位的距离，物体边缘保持锐利，帧与帧之间保持稳定。推理代码和四种规模的模型于 2026 年 11 月发布；权重仅许可用于非商业研究，并附带 Core ML 导出版本和 Mac 实时摄像头演示。
- 实现方式: 多视图 Transformer 同时接收一帧或多帧，在前三分之一的层之后交替进行帧内与跨帧注意力，再由 DPT 解码器为每帧预测逆深度图；视频按相互重叠的 16 帧片段处理，实时场景下则根据此前 15 帧逐帧预测。Apple 报告称，它在边界锐度、时间一致性和度量精度上均优于此前的单帧与多帧方法。
- 参数: 4 sizes: S 24M · B 97M · L 334M · H+ 872M parameters · native-resolution input (2K–4K demos) · 16-frame clips, 4-frame overlap
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2611.26603 (arXiv 2026)
- 视频: https://apple-aiml-research.github.io/ml-depth-pro-2/assets/videos/hero/monkeys/wipe_720.mp4
- 图片: https://apple-aiml-research.github.io/ml-depth-pro-2/assets/preview.jpg
- 项目主页: https://apple-aiml-research.github.io/ml-depth-pro-2/
- 代码: https://github.com/apple-aiml-research/ml-depth-pro-2

#### Aholo（群核科技）（Aholo） — 群核科技 (2026-10-14)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像, 多视角拍摄 / 扫描 → 输出: 三维场景 / 世界, 网格 / 三维资产, 高斯泼溅 / 辐射场
- 核心想法: 把生成的物体、生成的房间和扫描的真实房间放进同一个界面，研究环境就能把虚构部分和真实拍摄的部分混合在一起。
- 内容: 群核科技面向海外的 AI 3D 平台，把三种工具放在一起：Lux3D 用文字或图片生成带 PBR 纹理的 3D 资产，SpatialGen 把文字或图片变成可漫游的室内空间，Reality 把真实拍摄的物体和房间重建为高斯泼溅；三者都可以通过 API 或智能体技能调用。
- 实现方式: 建立在群核自研模型（Lux3D 图生 3D、SpatialGen 布局到场景生成器）和 3DGS 重建服务之上的产品层，通过网页应用、OpenAPI 以及面向编程智能体的 MCP 技能对外提供。
- 能力维度: 创作可及性, 情境可达性
- 视频: https://www.youtube.com/watch?v=woLIAHKo6lY
- 项目主页: https://www.aholo.ai/
- API 文档: https://labs.aholo.ai/api-docs/en/api-reference
- 代码: https://github.com/manycore-research/Aholo-Lux3D

#### 从一张照片建起罗马：单图生成完整三维场景（Building Rome from a Single Image） — Jiraphon Yenphraphai, Applied Intuition (2026-10-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把物体生成器的形状先验按整场景重新分块使用，就能补出单张照片看不到的部分，让一个真实地点变成可行走、有真实尺度的替身，而且权重开放。
- 内容: 给它一张房间或街道的照片，它就会生成一个完整、带真实尺度的三维场景网格，包括相机没有拍到的表面；在浏览器查看器里可以环绕、行走，并以米为单位测量距离。
- 实现方式: 把以物体为中心的 TRELLIS 2 生成器改造用于场景：随距相机远近增大的自适应分块；把图像特征投到可见表面上，并把体素标为空闲、可见或被遮挡；在相邻分块间复用重叠潜变量的自回归生成；并在以室内为主的训练数据中加入约 4,000 个合成户外场景。Applied Intuition 称其在 Tanks and Temples、ScanNet++ 和野外照片上优于 World Tracing、GenRecon、VolFill 与 Lyra 2.0。
- 参数: Single image → metric scene mesh · indoor and outdoor · ~4,000 synthetic outdoor training scenes
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2610.08790 (arXiv 2026)
- 视频: https://build-rome.github.io/assets/media/teaser.mp4
- 图片: https://build-rome.github.io/assets/media/teaser_poster.jpg
- 项目主页: https://build-rome.github.io/
- 代码: https://github.com/Applied-Intuition-Open-Source/BuildRome

#### Mira-Scene 像素对齐布局的生成式三维场景重建（Mira-Scene） — Yang-Tian Sun, VAST 光影焕像 (2026-09-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 一张真实房间的照片变成一组摆在正确位置、可以单独移动的物体，可据此重新布置或仿真这个房间。
- 内容: VAST 与香港大学推出的开源模型：把一张照片变成可编辑的三维场景，每个物体都单独生成为网格并放到它在照片中的位置，再补上环境贴图。推理代码、两个阶段的权重和微调数据均已公开；作者报告其布局精度的 3D-IoU 比 SAM 3D 高 39.8%。
- 实现方式: 多模态扩散 Transformer 同时生成每个物体的几何和一张规范坐标图（Canonical Coordinate Map），把每个可见像素对应到物体自身有界空间中的一点；再与单目几何估计得到的点云图匹配，通过稳健的几何对齐求出每个物体的位姿，因此训练只需物体级三维数据，无需场景布局标注。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2609.23796 (arXiv 2026)
- 视频: https://assets.vast-eden.ai/assets/mira-scene/videos/demo.mp4
- 图片: https://assets.vast-eden.ai/assets/mira-scene/images/teaser.webp
- 项目主页: https://vast-ai-research.github.io/eden-page/?p=mira-scene
- 代码: https://github.com/VAST-AI-Research/Mira-Scene

#### Hyper3D WorldGen — 影眸科技 (2026-09-09)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像 → 输出: 网格 / 三维资产, 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 物体自带物理属性，一张房间照片因此能变成可交互的场景，而不是一块背景板。
- 内容: Hyper3D 的场景生成产品：把一张照片变成由独立、可编辑物体组成的三维场景——物体由 Rodin 生成网格，并估计碰撞几何、质量和摩擦——背景则用高斯泼溅呈现，面向机器人仿真、影视、游戏和空间计算。
- 实现方式: 在 CAST 的基础上，自动检测物体或由用户框选，补全三维形状，借助接触、支撑与悬挂的关系图估计位姿、尺度与物理属性并完成摆放，背景则重建为三维高斯泼溅。
- 能力维度: 行为似真性, 创作可及性, 持久性
- 视频: https://www.youtube.com/watch?v=-rhncMVVtGM
- 图片: https://storage.deemos.dev/features/worldgen/introBg.webp
- 项目主页: https://hyper3d.ai/features/worldgen

#### WorldSculpt：由视频生成可组合的世界（WorldSculpt） — Muyao Niu (2026-09-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把世界拆成一个个物体，才能逐件编辑：挪动椅子、拿走包，其余一切在不同实验条件间保持不变。
- 内容: WorldSculpt 把一段杂乱房间的视频（附实例掩码与三维包围盒）变成同一坐标系下数百个独立、完整的物体网格；作者还把它用于 Marble 生成的泼溅世界，将其拆成可编辑的物体。代码、模型与基准均已开源。
- 实现方式: 在单物体三维生成先验 Pixal3D 上加入多视角条件通路，使每个物体都能从被遮挡的多个视角补全，并按其三维包围盒放置到共享的世界坐标系中。
- 参数: hundreds of objects per scene · per-object meshes
- 能力维度: 实验控制, 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2609.05416 (arXiv 2026)
- 视频: https://alaya-lab.github.io/WorldSculpt/assets/videos/demo_video.mp4
- 图片: https://alaya-lab.github.io/WorldSculpt/assets/figures/teaser.webp
- 项目主页: https://alaya-lab.github.io/WorldSculpt/
- 代码: https://github.com/AlayaLab/WorldSculpt

#### PixWorld — Sensen Gao, 爱诗科技 PixVerse (2026-07-06)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描, 镜头路径 / 位姿 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 当重建与生成是同一个模型时，场景中有多少是拍到的、有多少是想象的，就取决于你提供了多少视角。
- 内容: 一个同时完成重建与生成的开源扩散模型：对给定的视角做重建，对缺失的视角做生成；输入带位姿的图像，单次前向即可输出像素对齐的三维高斯场景。由南洋理工大学与爱诗科技（PixVerse）合作完成。
- 实现方式: 把带位姿的多视角输入分成干净子集（重建）和加噪子集（生成），由双流扩散 Transformer 处理并解码为像素对齐的三维高斯；损失直接定义在渲染图像上的流匹配目标，并加入几何感知损失。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2607.05373 (arXiv 2026)
- 视频: https://sensengao.github.io/PixWorld/static/videos/demo_v32.mp4
- 图片: https://sensengao.github.io/PixWorld/static/images/demo_v32_poster.png
- 项目主页: https://sensengao.github.io/PixWorld/
- 代码: https://github.com/SensenGao/PixWorld

#### GenTouchVR：由单张图像生成可触摸的虚拟现实环境（GenTouchVR） — Jaejun Park (2026-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 把场景生成从“看到的”扩展到“摸到的”，让生成的房间在被触碰时给出阻力，而不需要触觉专家逐个调参。
- 内容: GenTouchVR（POSTECH，IEEE VR 2026，TVCG）把一张照片变成可以通过力反馈“摸到”的 VR 场景：大语言模型识别图中物体并推断每个物体应有的触感，系统再生成三维模型及其触觉参数。用户研究中，参与者认为自动生成的反馈与专家设计的反馈相当；作者称这是首个从单张图像生成带力反馈 VR 场景的系统。
- 实现方式: 大语言模型识别图像中的物体，预测其视觉与触觉线索以及触觉渲染参数的合理范围；系统为每个物体生成三维资产，并通过感知优化调整参数，使不同物体摸起来有区别，同时保持物理上合理；用户通过动觉（力反馈）设备感受场景。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://doi.org/10.1109/tvcg.2026.3680620 (IEEE TVCG (IEEE VR 2026))
- 视频: https://www.youtube.com/watch?v=rxSCA5Nyp-I
- 图片: https://i.ytimg.com/vi/rxSCA5Nyp-I/maxresdefault.jpg
- 项目主页: https://doi.org/10.1109/tvcg.2026.3680620

#### Gen3R — Jiaxin Huang (2026-01-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描 → 输出: 平面视频, 三维场景 / 世界
- 核心想法: 把生成器与重建模型耦合，每个生成视角都带有可检验的几何，从“看起来合理的画面”向“可测量的空间”迈进一步。
- 内容: Gen3R 由一张或几张图像生成场景：输出 RGB 视频及其三维几何（相机位姿、深度图和全局点云），做法是让视频扩散模型与 VGGT 重建模型共享对齐的潜变量；代码与检查点已开源。
- 实现方式: 在 VGGT 的 token 上训练适配器，得到与预训练视频扩散模型外观潜变量对齐的几何潜变量；两者联合生成，再解码为画面、相机、深度与点云。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2601.04090 (CVPR 2026)
- 视频: https://xdimlab.github.io/Gen3R/static/videos/teaser.mp4
- 图片: https://raw.githubusercontent.com/JaceyHuang/Gen3R/main/assets/teaser.png
- 项目主页: https://xdimlab.github.io/Gen3R/
- 代码: https://github.com/JaceyHuang/Gen3R

#### SHARP — 苹果 (2025-12-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 一秒之内从一张照片得到带真实尺度的泼溅，让“走进这张照片”便宜到可以对每张刺激图都这样做，不过只适用于小幅度的头部移动。
- 内容: Apple 的开源模型：在普通 GPU 上不到一秒就把一张照片转换成具有真实尺度的三维高斯表示，随后可实时渲染出照片级的邻近视角。
- 实现方式: 单个前馈网络从一张图像直接回归具有绝对尺度的三维高斯参数；作者报告其 LPIPS 比此前最佳模型低 25–34%，DISTS 低 21–43%，合成时间缩短三个数量级。
- 参数: < 1 s per image on a standard GPU · metric-scale 3DGS · real-time rendering
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2512.10685 (ICLR 2026)
- 视频: https://www.youtube.com/watch?v=pSQSsXqQlcY
- 图片: https://apple-aiml-research.github.io/ml-sharp/teaser.jpg
- 项目主页: https://apple-aiml-research.github.io/ml-sharp/
- 代码: https://github.com/apple/ml-sharp

#### 空间场景（visionOS 26）（Spatial Scenes (visionOS 26)） — 苹果 (2025-06-09)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像 → 输出: 三维场景 / 世界, 图像 / 全景图
- 核心想法: 照片转三维已成为头显系统的默认功能，个人照片因此成为沉浸式研究中现成的、熟悉的真实场所来源。
- 内容: visionOS 26 的功能：把任意二维照片变成带深度、可从多个角度观看的空间场景，在 Apple Vision Pro 上可以凑近、环顾（iOS 26 锁定屏幕上则呈现为视差效果）；开发者可使用 Spatial Scene API。2026 年 6 月 8 日 WWDC 发布、9 月 14 日正式推送的 visionOS 27 进一步让 Vision Pro 用户把全景照片变成空间场景，并设为个人“环境”。
- 实现方式: Apple 称其使用“新的生成式 AI 算法与计算深度”推断几何并补全去遮挡区域，以生成多个视角；模型未公开（Apple 的 SHARP 研究针对的是同一任务）。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.apple.com/newsroom/videos/2025/autoplay/06/visionos-26-introduces-powerful-new-spatial-experiences-for-apple-vision-pro/apple-wwdc25-visionos-26-spatial-scenes-photos-app/large_2x.mp4
- 图片: https://www.apple.com/newsroom/images/2025/06/visionos-26-introduces-powerful-new-spatial-experiences-for-apple-vision-pro/tile/Apple-WWDC25-visionOS-26-hero-250609-lp.jpg.og.jpg
- 项目主页: https://www.apple.com/newsroom/2025/06/visionos-26-introduces-powerful-new-spatial-experiences-for-apple-vision-pro/

#### Bolt3D — Stanislaw Szymanowicz, 谷歌 (2025-03-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 直接采样三维表示，而不是先生成图像再重建，才让场景生成缩短到几秒。
- 内容: 从一张或几张图像出发，在单张 GPU 上不到七秒就生成三维高斯泼溅场景，无需逐场景优化。
- 实现方式: 基于二维扩散架构的潜空间扩散模型，直接输出类似 Splatter Image 的三维高斯与几何；训练数据是一个预先做过稠密重建的大规模多视角数据集。
- 参数: < 7 s per scene on one GPU · up to 300× lower inference cost than optimisation-based methods (authors)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2503.14445 (ICCV 2025)
- 视频: https://szymanowiczs.github.io/bolt3d/videos/single_vs_2_view.mp4
- 图片: https://szymanowiczs.github.io/bolt3d/img/rep_img.png
- 项目主页: https://szymanowiczs.github.io/bolt3d

#### Stable Virtual Camera — Stability AI (2025-03-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描, 镜头路径 / 位姿 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 仅凭几张照片就能沿精确的镜头路径“拍摄”一个场景，完全不必先建三维，适合制作标准化的刺激视频。
- 内容: Stability AI 的开源视图合成模型：给定一张或多张照片以及任意目标镜头路径（环绕、螺旋、滑动变焦等），即可生成三维一致的新视角和最长约半分钟、首尾闭合的流畅视频。
- 实现方式: 13 亿参数的多视角扩散模型，以输入视图和目标相机射线为条件，长轨迹采用两轮程序化采样，不需要三维蒸馏。
- 参数: 1.3B parameters · 576p · videos up to ~30 s
- 能力维度: 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2503.14489 (arXiv 2025)
- 视频: https://stable-virtual-camera.github.io/assets/task_overview.mp4
- 图片: https://stable-virtual-camera.github.io/img/seva.png
- 项目主页: https://stable-virtual-camera.github.io/
- 代码: https://github.com/Stability-AI/stable-virtual-camera

#### GEN3C — Xuanchi Ren, 英伟达 (2025-03-05)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频, 镜头路径 / 位姿 → 输出: 平面视频
- 核心想法: 在视频生成器之下保留一个显式三维缓存是一条折中路线：画面达到视频级质量，而镜头回来时世界仍在原处。
- 内容: 一个能精确控制镜头的视频模型：从一张或几张图像（或一段视频）出发，渲染与三维内容保持一致的新镜头轨迹，并提供绘制镜头路径的图形界面；基于 NVIDIA Cosmos，于 2025 年 6 月开源。
- 实现方式: 由输入预测的深度被反投影成点云三维缓存；沿用户镜头路径渲染该缓存，再以渲染结果为条件驱动视频扩散模型补洞并修正瑕疵。
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2503.03751 (CVPR 2025 (highlight))
- 视频: https://github.com/nv-tlabs/gen3c_website/raw/main/assets/cosmos/compressed/gui_demo.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/GEN3C/assets/cosmos/composed_single_view/grid_1_thumbnail.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/GEN3C/
- 代码: https://github.com/nv-tlabs/GEN3C

#### CAST — Kaixin Yao, 影眸科技 (2025-02-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 照片变成了一组彼此正确放置、相互接触的物体，这是场景里任何东西能被拿起或推动的前提。
- 内容: 把一张 RGB 照片重建为由独立、完整的物体网格组成的三维场景，物体之间的接触与支撑关系在物理上一致，因此可以逐个物体地编辑或仿真。
- 实现方式: 先做物体级分割与相对深度估计，再由考虑遮挡的生成模型生成每个物体的完整几何；位姿对齐模型负责摆放，物理感知的修正步骤借助关系图消除穿插与悬空。
- 能力维度: 持久性, 行为似真性, 实验控制
- 获奖与认可: SIGGRAPH 2025 Best Paper Award
- 论文: https://arxiv.org/abs/2502.12894 (ACM TOG (SIGGRAPH 2025))
- 视频: https://www.youtube.com/watch?v=xKnVOjs5go4
- 项目主页: https://sites.google.com/view/cast4

#### Wonderland — Hanwen Liang, Snap Inc. (2024-12-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 可控镜头视频模型的压缩潜变量本身就编码了多视角场景，直接从中读出三维可以省去解码与优化。
- 内容: Wonderland 从一张图像出发，以前馈方式重建大范围的三维高斯泼溅场景，连照片之外很远的背景区域也一并生成。
- 实现方式: 可控镜头的视频扩散模型沿指定轨迹生成潜变量；在该潜空间上渐进训练的大型重建模型预测出三维高斯。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2412.12091 (arXiv 2024)
- 视频: https://snap-research.github.io/wonderland/3d_autoregressive/00c5252d5_final.mp4
- 图片: https://snap-research.github.io/wonderland/teaser-final.png
- 项目主页: https://snap-research.github.io/wonderland/

#### MoGe — 微软 (2024-10-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 图像 / 全景图, 三维场景 / 世界
- 核心想法: 预测点图而不是深度图，一步就能得到照片可用的三维布局，连相机参数也一并给出。
- 内容: 微软的开源模型，一次前向即可恢复任意照片的三维点图（几何及相机视场角）；MoGe-2（2025 年 7 月）加入真实尺度和更锐利的细节，MoGe-3（2026 年 8 月）进一步提升点图几何的精细度。
- 实现方式: ViT 模型预测仿射不变的点图，训练时使用稳健的最优对齐求解器和多尺度局部几何损失；后续版本加入真实尺度预测。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2410.19115 (CVPR 2025 (oral))
- 视频: https://wangrc.site/MoGePage/static/videos/teaser/teaser_crf28.mp4
- 图片: https://raw.githubusercontent.com/microsoft/MoGe/main/assets/overview_simplified.png
- 项目主页: https://wangrc.site/MoGePage/
- 代码: https://github.com/microsoft/MoGe

#### Depth Pro — 苹果 (2024-10-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 图像 / 全景图
- 核心想法: 从任意照片得到真实尺度的深度，是从图像走向几何最便宜的一步；多数照片转场景流程都从这里开始。
- 内容: Apple 的开源单目深度模型：不需要相机内参，在不到一秒内从一张照片预测出边缘锐利、具有真实尺度的深度图。
- 实现方式: 多尺度视觉 Transformer 编码器，结合真实与合成数据的训练课程，预测真实尺度深度，并直接从图像估计焦距。
- 参数: 2.25-megapixel depth map in 0.3 s on a standard GPU (authors)
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2410.02073 (ICLR 2025)
- 视频: https://www.youtube.com/watch?v=no5yJje_mos
- 图片: https://raw.githubusercontent.com/apple/ml-depth-pro/main/data/depth-pro-teaser.jpg
- 项目主页: https://github.com/apple/ml-depth-pro
- 代码: https://github.com/apple/ml-depth-pro

#### ViewCrafter — Wangbo Yu (2024-09-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 平面视频, 高斯泼溅 / 辐射场
- 核心想法: 粗略的三维点告诉视频模型物体在哪里，视频模型补上它们看起来的样子：后来许多世界生成器都采用了这种分工。
- 内容: ViewCrafter 从一张或几张照片出发，用以点云为引导的视频扩散模型沿指定镜头路径生成新视角，再用这些画面拟合三维高斯，使场景可以实时浏览；代码与权重均已开源。
- 实现方式: 先由输入图像重建点云，沿目标轨迹渲染后作为图生视频扩散模型的条件；再通过迭代视角合成与镜头轨迹规划逐步扩大覆盖范围，最后用生成的画面优化三维高斯泼溅。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2409.02048 (IEEE TPAMI 2025)
- 视频: https://www.youtube.com/watch?v=WGIEmu9eXmU
- 图片: https://drexubery.github.io/ViewCrafter/static/images/room.png
- 项目主页: https://drexubery.github.io/ViewCrafter/
- 代码: https://github.com/Drexubery/ViewCrafter

#### Depth Anything V2 — Lihe Yang, 字节跳动 Seed (2024-06-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 图像 / 全景图
- 核心想法: 任意图像的可靠深度，是许多“生成”三维场景之下看不见的一层：深度上的错误会变成世界里的错误。
- 内容: 开源单目深度模型（参数规模约从 2500 万到 13 亿），能为任意图像估计细致的相对深度，被广泛集成进三维照片、二维转三维视频和场景生成工具；它是 Depth Anything（2024 年 1 月）的后续版本。
- 实现方式: 只在精确的合成深度标签上训练的教师模型，为约 6200 万张真实图像生成伪标签，再用这些数据训练较小的学生模型（DINOv2 编码器加 DPT 解码头）。
- 参数: Small 25M · Base 98M · Large 335M · Giant 1.3B
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2406.09414 (NeurIPS 2024)
- 视频: https://www.youtube.com/watch?v=zna5PrtDUFE
- 图片: https://depth-anything-v2.github.io/static/images/teaser.png
- 项目主页: https://depth-anything-v2.github.io/
- 代码: https://github.com/DepthAnything/Depth-Anything-V2

#### CAT3D — Ruiqi Gao, 谷歌 DeepMind (2024-05-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 多视角拍摄 / 扫描, 文字提示 → 输出: 三维场景 / 世界, 图像 / 全景图
- 核心想法: 多视角扩散补上了相机从未拍到的部分，这就是一张随手拍的照片如今能变成可漫游场所的原因。
- 内容: 从任意数量的照片（甚至一张图片或文生图的结果）出发，先想象出大量彼此一致的新视角，再加以重建，约一分钟即可得到完整的三维场景。
- 实现方式: 以输入视图和目标相机位姿为条件的多视角潜空间扩散模型，生成大量一致的新视角图像，再交给稳健的 NeRF 重建。
- 参数: about 1 min per scene (authors)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2405.10314 (NeurIPS 2024 (oral))
- 视频: https://cat3d.github.io/videos/teaser/cat_compress.mp4
- 图片: https://cat3d.github.io/img/rep_img.jpeg
- 项目主页: https://cat3d.github.io/

#### Depth Anything：释放大规模无标注数据的力量（Depth Anything） — Lihe Yang, 字节跳动 Seed (2024-01-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 图像 / 全景图
- 核心想法: 用数千万张无标注照片扩大深度模型的训练规模，让从单张图像得到稳健深度变成免费的基础能力；这是把任意照片变成可以“看进去”的空间的第一步。
- 内容: Depth Anything（香港大学与 TikTok，CVPR 2024）可从任意一张照片或视频帧估计深度图，室内室外皆可，并开源了权重和一个以深度为条件的 ControlNet。它成为照片转三维、视差效果和视频编辑流程中默认的深度估计环节，之后又有 Depth Anything V2（2024）、Video Depth Anything（2025）和 Depth Anything 3（2025）。
- 实现方式: 基于 DINOv2 的单目深度模型，在 150 万张有标注图像与 6200 多万张伪标注的无标注图像上联合训练，并借助强扰动和特征对齐约束，让学生模型学到教师模型之外的知识。
- 参数: 1.5M labeled + 62M unlabeled images · zero-shot relative and metric depth
- 能力维度: 情境可达性, 创作可及性
- 论文: https://arxiv.org/abs/2401.10891 (CVPR 2024)
- 视频: https://depth-anything.github.io/videos/video_edit/demo1_ours.mp4
- 图片: https://depth-anything.github.io/static/images/teaser.png
- 项目主页: https://depth-anything.github.io/
- 代码: https://github.com/LiheYoung/Depth-Anything

#### 基于上下文感知分层深度补全的三维摄影（3D Photography using Context-aware Layered Depth Inpainting） — Meng-Li Shih (2020)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 图像 / 全景图, 平面视频
- 核心想法: 今天“空间场景”的源头：一张照片加上补全的隐藏图层，就已经能带来令人信服的纵深感。
- 内容: 把一张 RGB-D 照片（深度来自手机或深度估计）变成具有真实视差的“三维照片”，并合成前景物体背后被遮挡的颜色与深度，让镜头可以小幅移动。
- 实现方式: 先把照片转换为分层深度图像，再由学习得到的颜色与深度补全网络，在深度不连续处局部填补被遮挡区域，最后以网格形式渲染。
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2004.04727 (CVPR 2020)
- 视频: https://www.youtube.com/watch?v=D0JObXCfxv0
- 项目主页: https://shihmengli.github.io/3D-Photo-Inpainting/
- 代码: https://github.com/vt-vl-lab/3d-photo-inpainting

## 三维资产、角色与动作

按需生成的物体、角色与动画：一个被设计出来的情境里的道具与演员。

### 文生 / 图生三维

由提示词或照片生成网格与贴图：Meshy、Tripo、Rodin、Hunyuan3D、TRELLIS、SAM 3D……

#### Seed3D 3.0 — 字节跳动 Seed (2026-12-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 让创作者决定在一件资产上花多少功夫、花在哪里：可以快速出草稿，也可以慢工出细活，还可以只细化某个部件而不是整个物体。
- 内容: 字节跳动 Seed 团队图像生成 3D 模型的第三个版本，2026 年 12 月 14 日发布。Seed3D 3.0 可根据 1 至 6 张参考图生成带纹理的网格模型，几何精度最高为 4K，并配有 4K 或 8K 的 PBR 材质。五个精细度档位在时间和细节之间取舍，耗时从约十秒到几分钟不等；模型还能把物体拆成部件，只对选中的部件单独细化。在字节跳动的内部测试中，120 名专业评测者认为它优于另外五个模型。目前可在即梦和 Dreamina 中试用，API 计划在 BytePlus 上线；The Decoder 指出，它在人脸、极小的文字和低多边形风格上仍较弱。
- 实现方式: 几何体按五个档位（Low、Medium、High、XHigh、Ultra）之一生成，档位决定投入多少计算；随后生成 4K 或 8K 的 PBR 材质。部件拆解把网格分开，选中的部件可以单独细化。上述偏好数据来自字节跳动的内部评测。
- 参数: 1–6 reference images · geometry up to 4K · PBR textures at 4K or 8K · five effort levels, about 10 s to several minutes · part decomposition
- 能力维度: 感知真实感, 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=ntD1yFFtstQ
- 图片: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4mxn19hc9.png
- 项目主页: https://seed.bytedance.com/en/blog/introducing-seed3d-3-0-finer-detail-more-control

#### Hy3D 3.6 — 腾讯混元 (2026-11-27)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API, 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 生成的资产达到了影视特写和实体手办所需的面数与贴图精度；但这条以开源权重著称的产品线，这一版只提供托管服务。
- 内容: 腾讯面向专业制作的三维资产模型，2026 年 11 月下旬发布：根据参考图或文字生成高面数网格，默认 200 万面（此前为 50 万面），PBR 贴图最高 8K，主要面向角色、生物、服装和复杂道具。模型通过腾讯云 TokenHub API 提供，并已接入 Tencent Design Miora、游戏资产平台 LAP 和影视平台 WorkRally；与此前的混元 3D 版本不同，腾讯没有宣布开放权重。
- 实现方式: 原生三维生成模型，直接从三维资产而非多视角图像中学习几何、纹理和材质，输出带 PBR 贴图的高模网格，可在常用工具中继续精修。
- 参数: 2M faces by default (500K in Hy3D 3.1) · PBR textures at 2K, 4K or 8K · preferred in Tencent's blind tests with hundreds of 3D artists (developer-reported)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=dhqZMu9e7AM
- 项目主页: https://technode.com/2026/11/27/tencent-launches-hy3d-3-6-for-professional-3d-asset-generation/
- API 文档: https://3d.hunyuan.tencent.com/

#### Tripo H3.5 Preview — VAST 光影焕像 (2026-11-25)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 把生成式三维对准实体物品：一张照片变成可以直接送去打印的手办级网格，这对几何质量的考验比游戏引擎更严格。
- 内容: Tripo H 系列最新的高保真模型，先在 Formnext 展会上预览，2026 年 11 月 25 日在 Tripo Studio 中以“Best Quality”选项开放：一张图片或一段文字即可生成最多 500 万面的带纹理三角网格，面向 3D 打印、视觉艺术和主角级资产。Tripo 称它能还原参考图中实际存在的细节（褶皱、毛发、镂空、文字），而 H3.1 只是近似；不支持四边面拓扑。
- 实现方式: 从图片或文字一步生成带纹理的高面数三角网格；Tripo 没有公开模型架构，对比结果均为自述。
- 参数: 500 to 5,000,000 faces · triangle topology only · single image or text input · preview in Tripo Studio
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=ladevRWZ6I8
- 项目主页: https://www.tripo3d.ai/help/features/what-is-h3-5

#### Meshy N1 — Meshy (2026-11-03)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产
- 核心想法: 在沉浸式场景中，人会绕着物体走、凑近看，因此纹理必须从任何角度看都经得起检验。
- 内容: Meshy 首个原生贴图模型直接在三维空间中为模型生成纹理，而不是把多张生成的二维视图投影到表面上，从而避免投影贴图常见的双重边缘与颜色渗色。Meshy 称它是其测试中速度最快的贴图模型，并在自建的风格化游戏资产基准上纹理最干净。
- 实现方式: 颜色直接在三维表面上生成，而不是先生成多视角图像再反投影；纹理干净程度通过统计 26 个方向渲染图中的双重颜色边缘来评分（Meshy 自定的 Texture Cleanliness 指标）。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=TQl_SOP5d0o
- 图片: https://cdn.meshy.ai/landing-assets/blog/meshy-n1-texture/native-texture-cover.webp
- 项目主页: https://www.meshy.ai/blog/meshy-n1-texture
- API 文档: https://docs.meshy.ai

#### Idol — Speridlabs (Sperid) (2026-10-28)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 让泼溅道具像图片一样便宜：情境需要的任何物体，只要有一张图，几乎立刻就能变成多视角一致的三维资产。
- 内容: 一个开放权重（Apache-2.0）模型：把一张物体的照片、渲染图或生成图变成由 32,768 到约一百万个高斯组成的三维高斯泼溅，连图像中看不到的侧面也一并生成；在消费级 GPU 上不到两秒即可完成。发布两周内在 Hugging Face 获得超过 2,000 个点赞。
- 实现方式: 自动去除背景后，一个 3.7 亿参数的扩散 Transformer 以 DINOv3 和 FLUX.2 VAE 图像特征为条件生成潜变量，再由 2.88 亿参数的解码器按指定细节层级解码为高斯。
- 参数: 0.66B parameters · 32,768–1,048,576 Gaussians · <2 s · 7.2 GB VRAM
- 能力维度: 创作可及性, 感知真实感
- 视频: https://speridlabs.com/assets/research/idol/reel.mp4
- 图片: https://speridlabs.com/og?path=/research/idol
- 项目主页: https://speridlabs.com/research/idol
- 代码: https://github.com/speridlabs/idol-sdk

#### Hyper3D 智能体模式（Hyper3D Agentic Mode） — 影眸科技 (2026-10-10)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 继 Meshy 3D 智能体之后，主要的三维资产厂商都在生成器前面加了一个负责规划的智能体：人只需说明意图，步骤由智能体决定。
- 内容: Deemos 旗下 Hyper3D（Rodin）应用中的智能体模式：它理解用户的意图、改写输入并决定建模方式，生成可编辑、尺寸可调的 N 边形（n-gon）模型，面向 CAD、建筑和产品设计，也能为模型添加动画；Deemos 称之为“氛围建模”（vibe modeling）。
- 实现方式: 专有系统；Deemos 称其为一个智能体层，负责优化提示词并在自家 Rodin 生成器之上选择建模路线，具体设计未公开。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=heJjHOAUWLU
- 图片: https://storage.deemos.dev/assets/og-banner.png
- 项目主页: https://hyper3d.ai/

#### GATOR：生成式、智能体驱动的三维物体重建（GATOR） — Qirui Wu, 英伟达 (2026-10-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 生成负责补全相机没拍到的部分，智能体再拿拍到的部分来核对结果，这是从一次快速拍摄到真实房间的可交互副本的一条路径。
- 内容: 英伟达与西蒙菲莎大学的系统：由一张或几张随手拍的照片恢复完整、带纹理的物体资产及其在房间中的位姿，再由智能体在 Blender 中对照照片与渲染结果修补每个网格；组合出的房间被放进物理仿真，与人形机器人一起演示。
- 实现方式: 局部模态混合模块把逐块对齐的 RGB、目标掩码和点图特征结合起来，并通过文本引导的适配器分别控制结构、几何与外观；之后由“编辑—渲染—复查”的图像驱动智能体在每个物体十分钟的预算内进行修补，只有渲染结果与观测相符时才保留修改。
- 参数: 10-minute agentic refinement budget per object
- 能力维度: 持久性, 行为似真性
- 论文: https://arxiv.org/abs/2610.11215 (arXiv 2026)
- 视频: https://research.nvidia.com/labs/lpr/gator/assets/video/gator-overview.mp4
- 图片: https://research.nvidia.com/labs/lpr/gator/assets/social-card.png
- 项目主页: https://research.nvidia.com/labs/lpr/gator/

#### USDCraft 面向仿真的关节三维资产程序化建模（USDCraft） — Chuanrui Zhang, 英伟达 (2026-10-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 能打开、滑动、按下的物体以附带物理属性、可编辑的程序形式交付，生成的房间不只是能看，还能动手操作。
- 内容: NVIDIA（与南洋理工大学合作）的研究：由预训练大语言模型根据残缺或有缺陷的扫描网格、一张图像或一段文字，编写并反复修改可执行程序，生成抽屉、烤面包机、钢琴等带关节的物体；输出为带关节和物理属性的 USD 资产，无需手动调整即可载入 Isaac Sim。截至 2026 年 10 月，代码与数据集仍标注为“待发布”。
- 实现方式: “源几何分析”把输入网格转为区分已观测表面与未知空间的度量化文字描述；大语言模型据此编写 USD 程序，每个候选结果再用同样方式重新编码，差异直接指向需要修改的程序；最后借助视觉反馈和物理建模指引完成资产，无需针对任务的训练。
- 参数: output: OpenUSD with joints and physical properties · loads in Isaac Sim
- 能力维度: 行为似真性, 实验控制
- 论文: https://arxiv.org/abs/2610.11322 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=lNaAm5zc0BM
- 图片: https://xingyoujun.github.io/usdcraft/static/videos/update-20260928/opening.jpg
- 项目主页: https://xingyoujun.github.io/usdcraft/

#### Hi3D 3.0 (Twinkle3D) — Math Magic (Hi3D) (2026-08-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 表明商用图生三维的竞争转向几何保真度（复制出来的物体是否有同样的孔洞和刻字），并用公开的并排对比而不是单一分数来展示。
- 内容: 第三代 Hi3D 图生三维模型，基于名为 Twinkle3D 的几何模型；Math Magic 称其几何重建分辨率达 2048³ 体素、纹理最高 8K，重点还原刻字、孔洞、接缝等体现物体特征的细节；2026 年 7 月 23 日发布预告，8 月 18 日上线。
- 实现方式: 专有模型；Math Magic 称其采用了新的 2048³ 体素高精度三维表示和升级的 UV 补全算法，未发表论文。
- 参数: 2048³ voxel geometry · up to 8K PBR textures (developer claims)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=1_aWAwd3NEk
- 项目主页: https://www.prnewswire.com/news-releases/hi3d-announces-v3-0-for-august-launch-publishes-side-by-side-comparison-of-leading-ai-3d-tools-302838563.html

#### Meshy 7 — Meshy (2026-08-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 当明显的失败已不多见，三维生成的竞争就落在对参考图的忠实度和表面细节上，这在生成的道具必须对应某个真实物体时尤其重要。Meshy 称 Meshy 7 和 7.1 在其自建基准上领先，但这些并非独立测试。
- 内容: Meshy 针对“几何对齐”（生成形状与输入图像的吻合程度）调优的图生三维模型，并随模型发布了自建的对齐基准；2026 年 9 月 10 日的 Meshy 7.1 更新加入 Ultra 4K 模式，几何分辨率达 4096³，原始网格最多 8000 万个三角面。
- 实现方式: 专有的图生三维基础模型；7.1 把体素几何表示和生成主干从 2048³ 扩展到 4096³，并加入高精度网格提取与简化。
- 参数: 7.1 Ultra 4K: 4096³ geometry · up to 80M raw triangles
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=FYl0ng2haZ8
- 图片: https://cdn.meshy.ai/landing-assets/blog/meshy-7/meshy-7-cover.webp https://cdn.meshy.ai/landing-assets/blog/meshy-7.1-launch/meshy-7-1-launch-cover-v2.webp
- 项目主页: https://www.meshy.ai/blog/meshy-7-image-to-3d-geometry-alignment
- API 文档: https://docs.meshy.ai/

#### 混元3D-Buffalo 1.0（Hunyuan3D-Buffalo 1.0） — 腾讯混元 (2026-08-05)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 网格 / 三维资产, 对话 / 文本
- 核心想法: 把“描述、生成、修改、拆分”放进同一个模型，道具可以按指令修改，而不必每次从头重新生成。
- 内容: 腾讯混元3D 的统一模型：能描述一个三维资产、由文字生成资产、按文字指令编辑资产，并按名称提取其中的部件；2026 年 8 月以技术报告和项目主页形式发布，截至 2026 年 10 月代码已预告但尚未公开。
- 实现方式: Hunyuan3D-VLM 为 Hunyuan3D DiT 生成器提供语义、结构与空间条件，编辑和部件生成时还把原始资产一并输入；训练语料共 8700 万条三维样本，其中 1200 万条编辑样本由 Nano3D-v2 生成。
- 参数: 87M training samples: 25M understanding · 50M text-to-3D · 12M editing
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2608.02711 (arXiv 2026 (technical report))
- 视频: https://tencent-hunyuan.github.io/Hunyuan3D-Buffalo1.0/intro.mp4
- 图片: https://tencent-hunyuan.github.io/Hunyuan3D-Buffalo1.0/statics/images/Pipeline.png
- 项目主页: https://tencent-hunyuan.github.io/Hunyuan3D-Buffalo1.0/
- 代码: https://github.com/Tencent-Hunyuan/Hunyuan3D-Buffalo1.0

#### MeshFlow：高效的艺术家风格网格生成（MeshFlow） — Weiyu Li, Meta (2026-06-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 艺术家风格的拓扑过去只能缓慢地逐 token 生成；并行生成让干净、可直接用于游戏的网格便宜到可以按需生产。
- 内容: Meta AI 与香港科技大学的模型，约一秒即可生成艺术家风格的网格（布线干净，而不是扫描式的密集三角面），以输入几何为条件，并可附参考图像；权重以 Meta 非商用研究许可发布。
- 实现方式: 用对比损失训练的 MeshVAE 把连续的顶点位置和离散的连接关系映射到紧凑的连续潜空间，再由流匹配扩散 Transformer 并行去噪；无需坐标量化，计算量随网格规模线性增长。
- 参数: ~1 s per mesh · ~18× faster than autoregressive mesh generation (author claims)
- 能力维度: 创作可及性, 感知真实感
- 获奖与认可: CVPR 2026 Highlight
- 论文: https://arxiv.org/abs/2606.04621 (CVPR 2026 (Highlight))
- 视频: https://mesh-flow.github.io/assets/media/denoise_teaser.mp4
- 图片: https://raw.githubusercontent.com/facebookresearch/meshflow/main/assets/teaser.png
- 项目主页: https://mesh-flow.github.io/
- 代码: https://github.com/facebookresearch/meshflow

#### Meshy 3D 智能体（Meshy 3D Agent） — Meshy (2026-05-29)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像, 草图与手势 → 输出: 网格 / 三维资产, 对话 / 文本
- 核心想法: 把资产生成从单个提示框变成能规划、能迭代的对话，研究者也可以用这种方式“说”出情境所需的道具。
- 内容: Meshy 内置的对话式智能体：用户描述想法或上传照片、草图，智能体会提出方向、批量生成概念图，把选中的方案变成可下载的三维模型，还能通过对话为角色绑定和制作动画；2026 年 10 月 14 日起向所有 Meshy 用户开放。
- 实现方式: 由大语言模型驱动的智能体，在一次对话中调度 Meshy 的图像生成、图生三维、贴图、绑定和动画工具；Meshy 还通过 MCP 服务器把这些工具开放给外部智能体。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=YwnwaCpRNGE
- 图片: https://cdn.meshy.ai/landing-assets/blog/meshy-3d-agent/meshy-3d-agent-cover-new.webp
- 项目主页: https://www.meshy.ai/blog/meshy-3d-agent
- API 文档: https://www.meshy.ai/mcp

#### CubePart：开放词汇、部件可控的三维生成（CubePart） — Roblox (2026-05-27)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 网格 / 三维资产
- 核心想法: 让创作者在生成之前就决定物体由哪些部件组成，需要能开的门、能转的旋翼从一开始就是独立的部件。
- 内容: Roblox 开源的部件可控三维生成模型：给出提示词和一份部件名称列表（例如直升机的机身、旋翼和尾部），它为每个部件生成一个完整网格，组合起来就是整个物体，可直接在游戏里编写脚本或做动画。
- 实现方式: 两阶段生成：先合成整体形状，再按开放词汇的部件清单逐个解码出每个部件的网格；训练数据是用可扩展标注流程构建的大规模部件标注三维数据集。
- 能力维度: 实验控制, 创作可及性, 行为似真性
- 论文: https://arxiv.org/abs/2605.28763 (SIGGRAPH 2026)
- 视频: https://www.youtube.com/watch?v=Afp_jkabSL0
- 图片: https://cubepart.github.io/static/images/social-card.jpg
- 项目主页: https://cubepart.github.io/
- 代码: https://huggingface.co/Roblox/cubepart

#### PhysX-Omni：统一的可仿真物理三维生成（PhysX-Omni） — Ziang Cao (2026-05-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 一个知道自己多大、多重、怎样弯曲或打开的生成物体，在人或机器人触碰它时才能表现得合理。
- 内容: 南洋理工大学的开源模型，可由单张图像生成可直接仿真的物体，覆盖刚体、可变形体和铰接体三类，同时预测几何、绝对尺度、材质、可供性、关节和功能描述；一并发布了 PhysXVerse 数据集和 PhysX-Bench 基准。
- 实现方式: 经微调的 Qwen2.5-VL 视觉语言模型由粗到细地推理整体物理属性和部件级几何，并采用专为视觉语言模型设计、无需压缩即可编码高分辨率三维结构的几何表示。
- 能力维度: 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2605.21572 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=ZCgj4ffz4yk
- 图片: https://physx-omni.github.io/static/videos/teaser2.png
- 项目主页: https://physx-omni.github.io/
- 代码: https://github.com/physx-omni/PhysX-Omni

#### Rodin Gen-2.5 — 影眸科技 (2026-05-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 给三维生成加入类似大语言模型的速度—质量调节，适合需要大量廉价背景道具和少数精细焦点物体的情境。
- 内容: Rodin Gen-2.5 可生成最多 1000 万面的网格，并允许用户调节自适应的“思考强度”，用时间换细节：从约 4 秒的草稿到耗时更长的主角级资产；同时提供原生三维贴图、单次最多 10 个结果以及手动部件拆分。
- 实现方式: 专有模型；影眸科技称其对几何和贴图采用自适应的推理时计算（“思考强度”）和原生三维贴图生成，并沿用 Gen-2 的部件式流程。
- 参数: up to 10M polygons · 1M-poly mesh in ~4 s (developer claims)
- 能力维度: 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=ymTb7eKc9ng
- 图片: https://storage.deemos.dev/assets/og-banner.png
- 项目主页: https://x.com/DeemosTech/status/2056744290689441833
- API 文档: https://docs.hyper3d.ai/

#### Articraft：规模化生成可活动三维资产的智能体系统（Articraft） — Matt Zhou (2026-05-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把物体生成为代码，每个铰链和抽屉都显式可测，于是生成的房间可以在头显里伸手去碰，而不只是看。
- 内容: 剑桥大学与牛津大学的系统：由语言模型根据文字描述（可附参考图）编写搭建程序，生成带部件和关节的可活动物体；作者把这些资产载入 VR 供人亲手操作，也载入仿真器用于机器人操作。
- 实现方式: 大模型智能体在受限的运行框架中，调用一个专用 SDK 编写代码来定义部件、组合几何、设定关节并编写测试；框架验证每个资产并返回结构化反馈，模型无需直接编写 URDF。
- 能力维度: 反应性, 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2605.15187 (arXiv 2026)
- 视频: https://articraft3d.github.io/webpage/vr/vr_demo.mp4
- 图片: https://articraft3d.github.io/webpage/teaser.jpg
- 项目主页: https://articraft3d.github.io/
- 代码: https://github.com/articraftresearch/Articraft

#### Pixal3D 像素对齐的图生三维（Pixal3D） — 腾讯 ARC 实验室 (2026-05-11)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 生成的道具终于能和原照片对得上：真实物体乃至一整间屋子的物品，都可以从一张照片重建，而不只是近似。
- 内容: 腾讯 ARC Lab 与清华大学的图生三维模型：不在标准姿态下生成，而是直接按输入照片的视角生成资产，使网格与照片逐像素对齐；它也能接收多视角图像，并可借助模块化流程把一张照片重建为由独立物体组成的场景。代码与权重以 MIT 许可证开放。
- 实现方式: 通过“像素反投影”条件，把多尺度图像特征提升到与视角对齐的三维特征体中，为原生三维潜空间生成器提供明确的像素—三维对应关系；多视角输入时把各视角反投影得到的特征体聚合起来。
- 参数: MIT licence · single- or multi-view input · ComfyUI packaging ≈786k downloads in 30 days (Hugging Face, 2026-10-18)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2605.10922 (SIGGRAPH 2026)
- 图片: https://ldyang694.github.io/projects/pixal3d/results/2_mesh.webp
- 项目主页: https://ldyang694.github.io/projects/pixal3d/
- 代码: https://github.com/TencentARC/Pixal3D

#### TripoSplat — VAST 光影焕像 (2026-05-07)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 以高斯泼溅形式生成的资产，可以直接放进真实场所的高斯泼溅扫描中，缩小了实拍环境与生成道具之间的差距。
- 内容: VAST 的开源模型，把单张图像生成为三维高斯而非网格，并学习高斯的分布密度，让基元集中在几何复杂的区域；同时发布了代码、权重和 ComfyUI 工作流。
- 实现方式: 密度采样高斯（DeG）：高斯中心从八叉树上的可学习概率密度中采样，用可微的渲染贡献梯度训练，再在 DeG 表示上训练潜扩散模型。
- 参数: MIT licence · variable-resolution decoding
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2605.16355 (SIGGRAPH 2026 (Conference Papers))
- 视频: https://cdn-blog.holymolly.ai/media/production/triposplat-kv.mp4
- 图片: https://cdn-blog.holymolly.ai/media/production/Splat-kv-new.webp
- 项目主页: https://www.tripo3d.ai/research/triposplat
- 代码: https://github.com/VAST-AI-Research/TripoSplat

#### Seed3D 2.0 — 字节跳动 Seed (2026-04-23)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 图像, 视频, 文字提示 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 可动结构的输出（能拉开的抽屉、能转动的门）让生成的道具变成人或机器人可以操作的东西。
- 内容: 第二代 Seed3D，重点提升几何精度与材质质量；新增部件级分割与补全、以 URDF 格式导出带关节信息的可动资产（可用于 Isaac Sim 等仿真器），以及由图像、视频或文字进行场景组合。通过字节跳动火山引擎方舟平台提供。
- 实现方式: 由粗到细的两阶段几何生成，加上统一的混合专家（MoE）PBR 材质模型，并引入视觉语言先验以在未知光照下分解材质（据字节跳动 Seed 博客）。
- 能力维度: 感知真实感, 行为似真性
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/1vx23mnwp9xif.mp4
- 图片: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymo6oe71o.jpeg
- 项目主页: https://seed.bytedance.com/en/seed3d_2_0

#### SIMART：把整体网格拆解为可仿真的铰接资产（SIMART） — Chuanrui Zhang, 字节跳动 Seed (2026-03-24)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 把一个“雕塑般”的生成柜子变成能打开的柜子，这是从“只能看的道具”到“能用的道具”之间的一步。
- 内容: 字节跳动 Seed 与南洋理工大学的模型：输入一个整体网格（例如图生三维模型的输出），把它拆分为部件并预测关节，输出可在物理仿真器中打开的 URDF，让抽屉能拉、盖子能翻；权重以 Apache 2.0 协议开源。
- 实现方式: 稀疏三维 VQ-VAE 把网格编码为比稠密体素少约 70% 的 token；多模态大模型将其与图像和文本输入融合，完成部件定位和关节参数估计，输出 URDF 元数据和分割后的部件。
- 参数: ~70% fewer 3D tokens than dense voxels
- 能力维度: 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2603.23386 (SIGGRAPH 2026)
- 视频: https://www.youtube.com/watch?v=Facqav-LthQ
- 图片: https://simart-mllm.github.io/static/videos/teaser.png
- 项目主页: https://simart-mllm.github.io/
- 代码: https://github.com/ByteDance-Seed/SimArt

#### Cube 4D 生成（Cube 4D generation） — Roblox (2026-02-04)
- 类型: 模型 · 时序: 回合制 · 获取方式: 候补 / 抢先体验, 产品 / 应用
- 输入: 文字提示 → 输出: 网格 / 三维资产, 智能体行为与动作
- 核心想法: 由参与者在游玩过程中生成、并遵守世界规则的物体：为“让身处生成情境中的人创造真正能用的东西”提供了具体范例。Roblox 称在一款游戏的早期测试中已生成超过 16 万个物体。
- 内容: Roblox 上“4D 生成”的测试版：玩家在游戏中输入提示词，就能得到一个可用的物体，例如可以坐进去开的车；做法是 Cube 按“模式”（schema）生成各个部件，再由 Roblox 为部件附加行为。
- 实现方式: Car-5（车身加四个车轮）、Body-1（任意单一网格）等模式规定物体所需的命名网格部件；Cube 生成这些部件，再由脚本行为让它们在体验中运转。
- 参数: beta schemas: Car-5, Body-1 · 160K+ objects in early access
- 能力维度: 共创与能动性, 行为似真性, 反应性
- 视频: https://www.youtube.com/watch?v=8y9k6AsPY6w
- 图片: https://cms-media.roblox.com/assets/63a0216d-5e83-1ba0-9156-5cb411951612.webp
- 项目主页: https://corp.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model

#### ShapeR — Meta (2026-01-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 网格 / 三维资产
- 核心想法: 从“一张干净的产品照”到“戴着眼镜在真实房间走一圈”：能处理人们在现场随手拍下的杂乱素材的物体生成。
- 内容: 从随手拍摄的视频（例如 Aria 眼镜录制的画面）中，为每个检测到的物体利用 SLAM 点、带位姿的视图和自动生成的描述，生成具有真实尺度的三维形状；并附带一个包含 7 个真实场景、178 个物体的基准。
- 实现方式: 用视觉惯性 SLAM、三维检测和视觉语言模型描述提取每个物体的条件；再由以组合式数据增强和“物体到场景”课程训练的整流流 Transformer 生成各个形状。
- 参数: benchmark: 178 objects · 7 scenes
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2601.11514 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=EbY30KAA55I
- 图片: https://facebookresearch.github.io/ShapeR/images/panel1.png
- 项目主页: https://facebookresearch.github.io/ShapeR/
- 代码: https://github.com/facebookresearch/ShapeR

#### TRELLIS.2 — 微软 (2025-12)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 原生支持布料、树叶、内部结构等薄、开放和嵌套的表面，消除了生成道具常像封闭塑料壳的一个原因。
- 内容: TRELLIS 的后继：40 亿参数的图生三维模型，基于稀疏体素结构 O-Voxel，可同时编码任意拓扑（开放、非流形和完全封闭的表面）与 PBR 材质属性。
- 实现方式: 基于 O-Voxel 的稀疏压缩 VAE 提供紧凑的潜空间；在公开三维数据集上训练的大型流匹配 Transformer（40 亿参数）生成几何与材质。
- 参数: 4B parameters · MIT licence
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2512.14692 (Technical report)
- 视频: https://microsoft.github.io/TRELLIS.2/assets/trellis2.mp4
- 图片: https://microsoft.github.io/TRELLIS.2/assets/method/overview.jpg
- 项目主页: https://microsoft.github.io/TRELLIS.2/
- 代码: https://github.com/microsoft/TRELLIS.2

#### SAM 3D（物体与人体）（SAM 3D (Objects and Body)） — Meta (2025-11-19)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产, 虚拟人（脸 / 身体）
- 核心想法: 把资产生成扎根于真实照片：任何一张房间或人物的快照，都能成为重建该情境所需的三维道具和人体的来源。
- 内容: Meta 的一对开源模型，可把普通照片中的东西“抬升”为三维：SAM 3D Objects 即使在杂乱或遮挡情况下也能重建选中物体的几何、贴图和摆放位置；SAM 3D Body 恢复包括手脚在内的全身人体网格，可用遮罩或关键点进行提示。
- 实现方式: Objects：在人与模型协同标注的数据上进行多阶段训练（先合成数据预训练，再与真实世界对齐）；Body：基于新的参数化网格 Momentum Human Rig（MHR）的编码器—解码器。
- 参数: ≥5:1 human-preference win rate on real-world objects (Meta)
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2511.16624 (Technical report)
- 视频: https://www.youtube.com/watch?v=B7PZuM55ayc
- 图片: https://raw.githubusercontent.com/facebookresearch/sam-3d-objects/main/doc/intro.png
- 项目主页: https://ai.meta.com/sam3d/
- 代码: https://github.com/facebookresearch/sam-3d-objects

#### Seed3D 1.0 — 字节跳动 Seed (2025-10-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把生成资产当作训练环境而不是美术素材：检验标准是智能体能否在物理仿真器中与之交互。
- 内容: 字节跳动 Seed 面向仿真的图生三维基础模型：生成几何准确、贴图对齐并带 PBR 材质的资产，可直接放入物理引擎用于机器人操作训练，也能组装成完整场景。
- 实现方式: 先用扩散 Transformer 生成几何，再进行多视角贴图与 PBR 材质合成；单个物体再被组装成用于仿真的场景。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2510.19944 (Technical report)
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/1vx23mh0jdhl0.mp4
- 图片: https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/1vx23mh0jdet6.jpg
- 项目主页: https://seed.bytedance.com/en/seed3d

#### Rodin Gen-2 — 影眸科技 (2025-09-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 部件感知的生成把一整块几何拆成门、轮子、四肢等可分离的部分，便于之后做动画或交互。
- 内容: 影眸科技（Hyper3D）的第二代 Rodin 三维生成模型，官方称网格质量是 Gen-1.5 的四倍，并能按部件递归构建模型（“BANG to Parts”），让生成的物体可拆分为可编辑的组件。
- 实现方式: 延续 CLAY 路线的专有原生三维扩散模型，结合 BANG（生成式爆炸视图动力学）进行部件分解。
- 参数: 4× mesh quality vs Gen-1.5 (developer claim)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=1VLCf5_lCug
- 项目主页: https://hyper3d.ai/
- API 文档: https://docs.hyper3d.ai/

#### 混元3D 3.0（Hunyuan3D 3.0） — 腾讯混元 (2025-09-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示, 草图与手势 → 输出: 网格 / 三维资产
- 核心想法: 体现了中国团队的一种模式：先开源权重（2.x），再推出通过云 API 和一体化工作台销售的闭源旗舰（3.x）。
- 内容: 腾讯面向生产资产的闭源旗舰模型，官方称精度是此前版本的三倍、几何分辨率达 1536³；它驱动混元3D 引擎（2025 年 11 月 26 日面向全球上线并开放腾讯云 API）以及 HY 3D Studio，后者把生成、重拓扑、UV、贴图、绑定和动画串成一条流程。
- 实现方式: 专有模型；腾讯称其采用 36 亿体素的高分辨率几何表示，支持图像、多视角和草图条件，很可能是混元3D-DiT 形状模型的放大版后继。
- 参数: 1536³ geometry · 3.6B voxels (Tencent claims)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://x.com/TencentHunyuan/status/1967873084960260470
- 图片: https://www.tencent.com/wp-content/uploads/2025/11/f126e13e424fb6903c0891c383ecb495.jpg
- 项目主页: https://www.tencent.com/en-us/articles/2202235.html

#### Tripo 3.0 — VAST 光影焕像 (2025-08-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 与 Meshy、Rodin、混元3D 并列的主要商用图生三维服务之一，也是与同一团队开源研究联系最紧密的一个。
- 内容: VAST 的第三代 Tripo 模型，几何更锐利并提供 Ultra 模式，可在 Tripo Studio 和 Tripo API 中使用；之后 Tripo 又推出 H3.1 高清模型（2026 年 5 月）和 P2.0 角色模型。
- 实现方式: 专有模型；VAST 已发表的研究（TripoSG 整流流形状模型）表明其可能是基于三维形状潜空间的大型整流流 Transformer，但 3.0 的架构未公开。
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=uRZPf-2VmGs
- 图片: https://cdn-blog.holymolly.ai/media/production/Tripo3D_og-1.webp
- 项目主页: https://www.tripo3d.ai/
- API 文档: https://platform.tripo3d.ai/docs

#### AutoPartGen 自回归三维部件生成（AutoPartGen） — Meta (2025-07-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 物体生成出来时已经拆成交互所需的部件——盖子、把手、门——无需另做分割。
- 内容: Meta AI 与牛津大学视觉几何组（VGG）的模型：根据一张图像、可选的二维部件掩码或已有三维形状，一次生成一个三维部件，逐步搭出物体乃至整个场景，并自行决定部件数量。Meta 于 2026 年 6 月在 Hugging Face 发布了代码和需申请访问的权重。
- 实现方式: 在 3DShape2VecSet 潜空间中自回归生成：每个部件都以已生成的部件以及图像、掩码或三维输入为条件，直到模型判断物体已完整；各部件无需额外优化即可拼合。
- 参数: weights: facebook/autopartgen on Hugging Face (gated) · published 2026-06-09
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2507.13346 (arXiv 2025)
- 视频: https://silent-chen.github.io/AutoPartGen/static/assets/video.mp4
- 图片: https://huggingface.co/datasets/silentchen/AutoPartGen-projectpage-assets/resolve/main/overview.png
- 项目主页: https://silent-chen.github.io/AutoPartGen/
- 代码: https://github.com/facebookresearch/autopartgen

#### Step1X-3D — 阶跃星辰 (2025-05-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 连同数据和训练代码一起开源，实验室可以重新训练或改造 3D 资产生成器，而不只是调用它，还能把 2D 的 LoRA 风格直接用到 3D 输出上。
- 内容: 阶跃星辰完全开源的图生 3D 资产生成器：一张图片即可生成封闭的带纹理网格，开源内容包括权重、训练代码和精选的 200 万个资产训练集。
- 实现方式: 分两个阶段：先由基于 Perceiver 的 VAE-DiT 生成 TSDF 几何，并用锐边采样保留细节；再由基于 SD-XL、带几何条件和潜空间同步的多视角纹理模块上色；训练数据是从 500 多万个资产中筛选出的 200 万个。
- 参数: 2M curated training assets · TSDF watertight geometry + PBR-ready textures
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2505.07747 (arXiv 2025)
- 视频: https://stepfun-ai.github.io/Step1X-3D/assets/step1x-3d-video.mp4
- 图片: https://stepfun-ai.github.io/Step1X-3D/assets/images/framework.jpeg
- 项目主页: https://stepfun-ai.github.io/Step1X-3D/
- 代码: https://github.com/stepfun-ai/Step1X-3D

#### Cube 3D — Roblox (2025-03-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 把三维形状当作语言模型能读写的词元，朝着一个能为游戏平台生成物体、场景、绑定和脚本的统一模型迈出一步。
- 内容: Roblox Cube 三维基础模型首个开源部分：文字生成形状，可在 Roblox Studio 中使用，也能通过游戏内 API 调用，让创作者和他们的游戏都能由提示词生成网格。
- 实现方式: 三维形状分词器把网格转成离散词元；自回归 Transformer 由文字生成形状词元并解码回网格，同一套词元还支持形状转文字以及借助大语言模型的文字生成场景。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2503.15475 (Technical report)
- 视频: https://www.youtube.com/watch?v=85PNb99CT68
- 图片: https://raw.githubusercontent.com/Roblox/cube/main/resources/teaser.png
- 项目主页: https://corp.roblox.com/newsroom/2025/03/introducing-roblox-cube
- 代码: https://github.com/Roblox/cube

#### TripoSG — VAST 光影焕像 (2025-02-10)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 一个接近商用水准、许可宽松的开源形状生成模型，让实验室可以固定版本并检查生成道具所用的模型。
- 内容: VAST 开源的 15 亿参数图生形状模型，以 MIT 协议发布，另有草图条件版本；可由单张图像生成细节丰富的封闭几何，成为 2025 年三维形状生成常用的开源基线之一。
- 实现方式: 在三维 VAE 潜空间上训练的整流流 Transformer，VAE 采用 SDF、法线和 eikonal 损失训练，并配有一条筛选约 200 万个高质量三维样本的数据管线。
- 参数: 1.5B parameters
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2502.06608 (arXiv 2025)
- 图片: https://raw.githubusercontent.com/VAST-AI-Research/TripoSG/main/assets/doc/triposg_teaser.png
- 项目主页: https://github.com/VAST-AI-Research/TripoSG
- 代码: https://huggingface.co/VAST-AI/TripoSG

#### 混元3D 2.0（Hunyuan3D 2.0） — 腾讯混元 (2025-01-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 社区和许多中国应用所依赖的开源权重模型；腾讯称截至 2025 年 11 月，其开源三维模型在 Hugging Face 的下载量已超过 300 万。
- 内容: 腾讯开源权重的两阶段三维资产系统：混元3D-DiT 由图像生成形状，混元3D-Paint 负责上贴图；同时提供 Blender 插件和网页工作台，2025 年 6 月的混元3D 2.1 又开源了 PBR 材质。
- 实现方式: 基于流的扩散 Transformer 在形状 VAE 潜空间中生成与条件图像对齐的几何，随后多视角扩散贴图模型为生成或手工制作的网格上色。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2501.12202 (Technical report)
- 视频: https://github.com/user-attachments/assets/a2cbc5b8-be22-49d7-b1c3-7aa2b20ba460
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/assets/images/teaser.jpg
- 项目主页: https://3d.hunyuan.tencent.com/
- 代码: https://github.com/Tencent-Hunyuan/Hunyuan3D-2

#### SPAR3D（稳定点感知三维）（SPAR3D (Stable Point Aware 3D)） — Stability AI (2025-01-08)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 在照片和网格之间加入一个可编辑的中间结果，人可以修正物体被遮住的那一面，而不必全盘接受模型的猜测。
- 内容: Stability AI 的开源单图生成网格模型：先采样物体的点云（用户可以编辑），再在一秒内由点云生成带纹理的网格，包括图像中看不到的背面。
- 实现方式: 点扩散模型先由图像采样稀疏点云，再由以图像和点云为条件的前馈网格化阶段预测几何、纹理与材质；以 Stability AI 社区许可证发布。
- 参数: <1 s per mesh (developer claim)
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2501.04689 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=mlO3Nc3Nsng
- 图片: https://static1.squarespace.com/static/6213c340453c3f502425776e/62f2452bc121595f4d87c713/677c55948f46f6565bb34016/1736395384697/SPAR3D_Hero+Thumbnail_Blog+1_1.png?format=1500w
- 项目主页: https://stability.ai/news/stable-point-aware-3d
- 代码: https://github.com/Stability-AI/stable-point-aware-3d

#### TRELLIS — 微软 (2024-12-02)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产, 高斯泼溅 / 辐射场
- 核心想法: 一个潜变量、多种输出格式：同一个生成物体既可做游戏网格，也可做照片级场景里的高斯泼溅，局部还能重新生成而不必从头来过。
- 内容: 微软开源的三维生成模型，基于结构化潜变量（SLAT）表示，可解码为网格、三维高斯或辐射场；可由图像或文字生成资产，并支持局部三维编辑。
- 实现方式: 携带多视角 DINOv2 特征的稀疏三维体素网格被编码为结构化潜变量，再由最多 20 亿参数、在 50 万个资产上训练的整流流 Transformer 生成。
- 参数: up to 2B parameters · 500K training assets · MIT licence
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2412.01506 (CVPR 2025)
- 视频: https://microsoft.github.io/TRELLIS/assets/teaser.mp4
- 图片: https://microsoft.github.io/TRELLIS/assets/pipeline.png
- 项目主页: https://microsoft.github.io/TRELLIS/
- 代码: https://github.com/microsoft/TRELLIS

#### Meshy-4 — Meshy (2024-08-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产
- 核心想法: 标志着商用三维生成从“远看还行”转向几何细节足以用作游戏道具。
- 内容: Meshy 第四代模型，重做了文生三维和图生三维的几何质量，硬表面造型更干净，并采用两步式文生三维流程：先出无贴图预览，再上贴图。
- 实现方式: 专有三维生成模型（架构未公开）；文生三维拆成快速预览网格阶段和单独的 PBR 贴图阶段。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=AH58ABQbXd8
- 图片: https://cdn.meshy.ai/landing-assets/blog/meshy-4-break-grounds/cover.png
- 项目主页: https://www.meshy.ai/blog/meshy-4-break-grounds
- API 文档: https://docs.meshy.ai/

#### Stable Fast 3D (SF3D) — Stability AI (2024-08-01)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 亚秒级、可重新打光的网格，使在体验进行中生成道具成为可能，而不必放在前期制作阶段。
- 内容: Stability AI 的单图生网格模型，约 0.5 秒返回已展开 UV、带贴图并预测了材质参数的网格，贴图中的光照已被去除，可重新打光。
- 实现方式: 专门为网格输出训练的大型重建 Transformer，带快速 UV 展开、材质与法线贴图预测以及去光照步骤。
- 参数: ~0.5 s per mesh
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2408.00653 (Technical report)
- 视频: https://www.youtube.com/watch?v=uT96UCBSBko
- 项目主页: https://stability.ai/news/introducing-stable-fast-3d
- 代码: https://github.com/Stability-AI/stable-fast-3d

#### Meta 3D Gen (AssetGen) — Meta (2024-07-02)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 真正让生成资产在 VR 场景自身光照下显得可信的，是基于物理的材质，而不是烘焙进去的颜色。
- 内容: Meta 的文生三维流程，结合 3D AssetGen（由文字生成带 PBR 材质的网格）与 3D TextureGen（贴图与重新贴图），Meta 称可在一分钟内生成一个资产。
- 实现方式: AssetGen 先生成带着色与反照率通道的多视角图像，用大型重建模型重建有向距离场和 PBR 材质，再在 UV 空间细化贴图。
- 参数: <1 min per asset (Meta claim)
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2407.02445 (Technical report)
- 视频: https://www.youtube.com/watch?v=xY_2jAEcBa0
- 图片: https://assetgen.github.io/static/teaser/teaser.jpg
- 项目主页: https://assetgen.github.io/

#### CLAY（Rodin Gen-1）（CLAY (Rodin Gen-1)） — Longwen Zhang, 影眸科技 (2024-05-30)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像, 多视角拍摄 / 扫描 → 输出: 网格 / 三维资产
- 核心想法: 主张直接用原生三维数据训练，而不是从二维模型蒸馏，这成为生产级资产的主流做法（混元3D、TRELLIS、TripoSG）。
- 内容: 影眸科技 Rodin Gen-1 背后的原生三维生成模型：直接在三维几何上训练的潜扩散 Transformer，可由文字、图像或体素、包围盒、点云等三维控制生成网格与 PBR 材质。
- 实现方式: 基于神经场几何的多分辨率 VAE，加上简洁的潜扩散 Transformer，在大规模精选三维数据上分阶段训练；PBR 材质由单独的多视角扩散模型生成。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2406.13897 (ACM TOG (SIGGRAPH 2024))
- 视频: https://www.youtube.com/watch?v=YcKFp4U2Voo
- 项目主页: https://sites.google.com/view/clay-3dlm

#### TripoSR — VAST 光影焕像, Stability AI (2024-03-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产
- 核心想法: 速度快、许可宽松（MIT），可直接嵌入其他工具，成为按需插入道具的基础组件。
- 内容: Stability AI 与 Tripo AI 联合发布的开源权重图生三维模型，在 NVIDIA A100 上不到半秒即可由单张图像重建带贴图的网格。
- 实现方式: LRM 式 Transformer 将 DINO 图像特征映射为三平面 NeRF，并改进了数据筛选、模型设计和训练，最后用 Marching Cubes 提取网格。
- 参数: <0.5 s per object on A100 · MIT licence
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2403.02151 (Technical report)
- 视频: https://www.youtube.com/watch?v=il0THDcRaDY
- 图片: https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/figures/teaser800.gif
- 项目主页: https://stability.ai/news/triposr-3d-generation
- 代码: https://github.com/VAST-AI-Research/TripoSR

#### Genie（Luma 文生三维）（Genie (Luma)） — Luma AI (2024-01-09)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 网格 / 三维资产
- 核心想法: 让文生三维变成以秒计的大众操作；此后 Luma 把重心转向视频模型，Genie 的独立页面如今已跳转到其主站。
- 内容: Luma 的文生三维工具：输入提示词，几秒内返回多个候选三维模型，可选其一细化为质量更高的带贴图网格并下载，可在浏览器或 Discord 中使用。
- 实现方式: 专有的前馈式三维生成模型（架构未公开），分为快速草稿阶段和单独的细化阶段。
- 参数: drafts in <10 s (developer claim)
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=5rW98mMdP6I
- 项目主页: https://lumalabs.ai/genie

#### LRM：大型重建模型（LRM: Large Reconstruction Model） — Yicong Hong, Adobe (2023-11-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 用一次前馈推理取代逐物体优化，把图生三维从数小时缩短到数秒；TripoSR、InstantMesh 和多数生产流程都沿用了这一模板。
- 内容: 一个 5 亿参数的 Transformer，约 5 秒即可从单张图像预测物体的三平面 NeRF，训练数据为来自 Objaverse 和 MVImgNet 的约一百万个物体。
- 实现方式: 在图像到三平面的 Transformer 解码器中，可学习的三平面词元对 DINO 图像特征做交叉注意力，并用多视角数据上的渲染损失端到端训练。
- 参数: 500M parameters · ~5 s per object · ~1M training objects
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2311.04400 (ICLR 2024)
- 视频: https://www.youtube.com/watch?v=RD-UhM1kBVY
- 项目主页: https://research.adobe.com/publication/lrm-large-reconstruction-model-for-single-image-to-3d/

#### DreamGaussian — Jiaxiang Tang (2023-09-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 把高斯泼溅引入生成任务，将基于优化的图生 / 文生三维从数小时缩短到几分钟，是资产模型走向显式三维表示的一步。
- 内容: 通过分数蒸馏优化三维高斯，再提取网格并细化 UV 贴图，约两分钟即可由一张图像（或一句文字提示）生成带贴图的网格。
- 实现方式: 在 SDS 指导下（图像用 Zero-1-to-3，文字用 Stable Diffusion）逐步加密三维高斯，随后提取网格并在 UV 空间细化贴图。
- 参数: ~2 min per image-to-3D asset
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2309.16653 (ICLR 2024 (Oral))
- 视频: https://dreamgaussian.github.io/videos/text-to-image-to-3d.mp4
- 项目主页: https://dreamgaussian.github.io/
- 代码: https://github.com/dreamgaussian/dreamgaussian

#### Shap-E（及 Point-E）（Shap-E (and Point-E)） — OpenAI (2023-05-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 网格 / 三维资产
- 核心想法: 最早被广泛使用的前馈式文生三维模型：快速、开源但粗糙，是后来原生三维生成模型的比较基线。
- 内容: OpenAI 开源的文生 / 图生三维模型：Point-E（2022 年 12 月）可在单张 GPU 上用一到两分钟生成彩色点云，Shap-E（2023 年 5 月）生成隐式函数，几秒内即可渲染为带纹理的网格或神经辐射场。
- 实现方式: Shap-E 先训练一个编码器，把三维资产映射为隐式函数的参数（可作为网格或 NeRF 渲染），再在这些参数上训练条件扩散模型；Point-E 则把文生图模型与图像到点云的扩散模型串联起来。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2305.02463 (arXiv 2023)
- 图片: https://raw.githubusercontent.com/openai/shap-e/main/samples/a_chair_that_looks_like_an_avocado/2.gif https://raw.githubusercontent.com/openai/shap-e/main/samples/a_penguin/1.gif
- 项目主页: https://github.com/openai/shap-e
- 代码: https://github.com/openai/shap-e

#### Zero-1-to-3 — Ruoshi Liu (2023-03-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 图像 / 全景图, 网格 / 三维资产
- 核心想法: 把二维图像模型变成可控视角的物体渲染器，从此一张照片成为三维资产生成的默认输入。
- 内容: 微调 Stable Diffusion，使其根据一张照片和相对相机旋转，生成同一物体在新视角下的图像；这些视图再通过分数蒸馏提升为三维模型。
- 实现方式: 以输入图像和相对相机位姿为条件的潜扩散模型，在 Objaverse 物体渲染图上微调；再用分数蒸馏把结果重建为神经场。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2303.11328 (ICCV 2023)
- 视频: https://www.youtube.com/watch?v=H5dVW5yOfPY
- 图片: https://zero123.cs.columbia.edu/assets/teaser.png
- 项目主页: https://zero123.cs.columbia.edu/
- 代码: https://github.com/cvlab-columbia/zero123

#### DreamFusion — Ben Poole, 谷歌 (2022-09-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 证明了无需任何三维训练数据就能从二维图像模型中“提取”出三维物体，是文生三维路线的起点，代价是每个物体都要缓慢优化。
- 内容: 谷歌研究院的文生三维方法：以冻结的二维文生图扩散模型（Imagen）作为唯一指导，从零优化一个神经辐射场（NeRF）；输入一句提示词，经过较长的逐物体优化后得到可重新打光的三维物体。
- 实现方式: 分数蒸馏采样（SDS）：从随机视角渲染随机初始化的 NeRF，用 Imagen 去噪损失的梯度更新它，并加入着色项以促使形成真实几何。
- 参数: per-prompt NeRF optimization · Imagen 64×64 prior
- 能力维度: 创作可及性, 情境多样性
- 获奖与认可: ICLR 2023 Outstanding Paper Award
- 论文: https://arxiv.org/abs/2209.14988 (ICLR 2023)
- 视频: https://dreamfusion-cdn.ajayj.com/dreamfusion_overview.mp4
- 图片: https://dreamfusion3d.github.io/assets/images/dreamfusion_samples.png
- 项目主页: https://dreamfusion3d.github.io/

### 角色、绑定与动画

带骨骼的生成角色、自动绑定与可直接用于引擎的动画。

#### Tripo P2.0 — VAST 光影焕像 (2026-09-06)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 图像, 文字提示 → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 布线合理的四边形拓扑，是生成角色在运动时能正确变形的前提；P2.0 针对的正是“雕像”与“演员”之间的差距。
- 内容: Tripo 的角色模型，可由图像或提示词生成带干净四边形拓扑、可直接做动画的角色；2026 年 9 月 6 日发布预览，10 月 1 日正式上线。2026 年 10 月 Tripo 重做了自动绑定：加入手部骨骼和五种引擎骨骼预设，并可由文字生成 1–10 秒的动作片段，最多串联五段。
- 实现方式: 专有模型；VAST 尚未公开其架构。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=g4ozFeSBPfo
- 项目主页: https://www.tripo3d.ai/
- API 文档: https://platform.tripo3d.ai/docs

#### UniMate：为任意骨骼生成动画的统一模型（UniMate） — Linzhan Mou (2026-09-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 文生动作不再只适用于人：创作者绑定好的任何生物或物体，都可以用文字告诉它做什么。
- 内容: 普林斯顿大学的模型：输入任意已绑定骨骼的三维资产和一段文字提示，就能为其生成动画，无论是人、猫、蛇还是鹰，无需针对每种骨骼单独训练或提供参考动作；还支持动作编辑和中间帧补全，代码、模型和数据集均已公开。
- 实现方式: 拓扑感知的扩散 Transformer，通过基于关节两两关系的图感知注意力偏置等机制把骨骼图结构融入注意力，在多骨骼动作数据集上训练。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2609.05415 (SIGGRAPH Asia 2026)
- 视频: https://www.youtube.com/watch?v=xbndC-dEuVw
- 图片: https://linzhanmou.com/unimate/assets/images/og-teaser.jpg
- 项目主页: https://linzhanmou.com/unimate/
- 代码: https://github.com/Friedrich-M/UniMate

#### AniGen：可直接做动画的三维资产生成（AniGen） — Yi-Hua Huang, VAST 光影焕像 (2026-04-09)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 骨骼绑定与形状一起生成，而不是事后再推断，省去了多数生成角色“动不起来”的那一步。
- 内容: 香港大学与 VAST 的开源模型，可由单张图像生成已绑定的三维资产：网格、关节骨骼和蒙皮权重一起生成，适用于动物、人形和机械，生成后可直接用现成的动作数据驱动。
- 实现方式: 把形状、骨骼和蒙皮表示为同一空间域上相互一致的场（S³ Fields），配合置信度衰减的骨骼场和双重蒙皮特征场，由基于 TRELLIS 式结构化潜空间的两阶段流匹配管线生成。
- 能力维度: 创作可及性, 行为似真性
- 论文: https://arxiv.org/abs/2604.08746 (SIGGRAPH 2026)
- 视频: https://yihua7.github.io/AniGen_web/assets/videos/demo/AniGen_video_h264.mp4
- 图片: https://yihua7.github.io/AniGen_web/assets/images/teaser.png
- 项目主页: https://yihua7.github.io/AniGen_web/
- 代码: https://github.com/VAST-AI-Research/AniGen

#### SkinTokens（TokenRig）：统一自回归骨骼绑定（SkinTokens (TokenRig)） — Jia-Peng Zhang, VAST 光影焕像 (2026-02-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产
- 核心想法: 骨骼绑定决定了生成角色能不能动起来；现在它变成一次生成就能完成的步骤，还可以用强化学习继续改进。
- 内容: 清华大学与 VAST 推出的 UniRig 后继工作：输入任意三维网格（从动漫角色到四足动物），把骨骼和逐顶点蒙皮权重作为同一个 token 序列一次生成，可直接导入常用动画工具；权重和演示已发布在 Hugging Face。
- 实现方式: 用 FSQ-CVAE 把稀疏的蒙皮权重压缩为离散的 SkinTokens；TokenRig 在同一序列中自回归预测骨骼参数和 SkinTokens，再通过带几何与语义奖励的强化学习阶段改进绑定结果。
- 参数: 98–133% better skinning accuracy, 17–22% better bone prediction than baselines (author claims)
- 能力维度: 创作可及性
- 论文: https://arxiv.org/abs/2602.04805 (ACM TOG 2026)
- 视频: https://zjp-shadow.github.io/works/SkinTokens/static/videos/show.mp4
- 图片: https://zjp-shadow.github.io/works/SkinTokens/static/images/wild.webp
- 项目主页: https://zjp-shadow.github.io/works/SkinTokens/
- 代码: https://github.com/VAST-AI-Research/SkinTokens

#### Puppeteer — Chaoyue Song, 字节跳动 Seed (2025-08-14)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 补上了从静态生成模型到动画资产之间的一步，而且适用于任何类别的物体，而不只是有标准骨架的角色。
- 内容: 为任意三维模型绑定并制作动画：自回归 Transformer 预测骨架，注意力网络预测蒙皮权重，再由优化阶段生成稳定、高保真的动画。
- 实现方式: 骨架生成采用基于关节的分词、层级排序与随机扰动；蒙皮采用感知拓扑的关节注意力；动画由可微的基于优化的流程生成。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2508.10898 (NeurIPS 2025 (Spotlight))
- 视频: https://www.youtube.com/watch?v=DnKx803JHyI
- 图片: https://chaoyuesong.github.io/Puppeteer/static/images/method/method.png
- 项目主页: https://chaoyuesong.github.io/Puppeteer/
- 代码: https://github.com/Seed3D/Puppeteer

#### AnimaX 借视频先验为任意三维网格生成动画（AnimaX） — Zehuan Huang, VAST 光影焕像 (2025-06-24)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 从视频中学到的运动先验可以用于任意形状的骨骼，生物与道具不需要针对自身结构的动捕库也能动起来。
- 内容: 北京航空航天大学与 VAST（Tripo）的方法：借用视频扩散模型的运动知识，只需一句文字提示，就能以单次前馈在几分钟内为任意带骨骼的三维网格（人形、动物及其他关节物体）生成动画。截至 2026 年 10 月，代码与模型仍标注为“即将发布”。
- 实现方式: 把三维动作表示为多视角、多帧的二维姿态图，以模板渲染图和动作提示为条件，与视频联合生成；再把姿态三角化为三维关节位置，并通过逆向运动学转换为网格动画；训练数据为 16 万条带骨骼的动画序列。
- 参数: trained on 160k rigged sequences · arbitrary skeletons
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2506.19851 (arXiv 2025)
- 视频: https://anima-x.github.io/assets/teaser.mp4
- 图片: https://anima-x.github.io/assets/overview.png
- 项目主页: https://anima-x.github.io/
- 代码: https://github.com/anima-x/anima-x

#### UniRig — Jia-Peng Zhang, VAST 光影焕像 (2025-04-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产
- 核心想法: 一个模型适用于各种生物——当生成器产出的不再只是人形角色时，这一点很关键。
- 内容: 清华大学与 VAST 合作的统一自动绑定模型，可为人类、动物以及骨架结构差异很大的其他角色生成拓扑正确的骨架和蒙皮权重。
- 实现方式: 采用“骨架树分词”的自回归 Transformer 生成骨骼层级，骨骼—点交叉注意力模块预测蒙皮权重；在包含 1.4 万多个已绑定模型的 Rig-XL 上训练。
- 参数: Rig-XL: 14K+ rigged models
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2504.12451 (ACM TOG (SIGGRAPH 2025))
- 视频: https://zjp-shadow.github.io/works/UniRig/static/videos/teaser-720p.mp4
- 图片: https://zjp-shadow.github.io/works/UniRig/static/images/result.webp
- 项目主页: https://zjp-shadow.github.io/works/UniRig/
- 代码: https://github.com/VAST-AI-Research/UniRig

#### Make-It-Animatable — Zhiyang Guo (2024-11-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 亚秒级绑定意味着在体验中生成的角色可以马上动起来。
- 内容: 无论输入姿态如何，都能在一秒内预测混合权重、骨骼和姿态变换，让任意三维人形模型（网格或高斯泼溅）可以直接做动画。
- 实现方式: 基于粒子的形状自编码器，以由粗到细、感知结构的方式，相对标准人形骨架预测蒙皮权重、骨骼位置和姿态到静止姿态的变换。
- 参数: <1 s per character
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2411.18197 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=mH6L9r_28LA
- 图片: https://jasongzy.github.io/Make-It-Animatable/static/images/teaser.jpg
- 项目主页: https://jasongzy.github.io/Make-It-Animatable/
- 代码: https://github.com/jasongzy/Make-It-Animatable

#### Meshy 自动绑定与动画（Meshy auto-rigging and animation） — Meshy (2024-07-04)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入:  → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 把道具变成演员的商用默认方案：生成的角色一键就能成为会动的群演，只是动作来自固定预设库而非生成。
- 内容: Meshy 的绑定与动画工具：上传或生成的人形、四足角色可在几秒内自动绑定，并从 600 多个动作预设（走路循环、待机、跳跃、攻击等）中选择动画，再导出到游戏引擎。
- 实现方式: 为人形和四足网格自动拟合骨架和蒙皮，再把 Meshy 动画库中动捕风格的预设重定向到角色上。
- 参数: 600+ motion presets
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=DRYu_M76qoM
- 图片: https://cdn.meshy.ai/landing-assets/og-images/animation_og.webp
- 项目主页: https://www.meshy.ai/features/ai-animation-generator
- API 文档: https://docs.meshy.ai/

#### Animate Anything（万物动画）（Animate Anything） — Anything World (2023-09-28)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入:  → 输出: 网格 / 三维资产, 动作 / 动画
- 核心想法: 把自动绑定扩展到人形之外，让场景中的动物和机械也能动起来。
- 内容: Anything World 的服务：自动为上传的三维模型（包括动物、交通工具和其他非人形物体）绑定并制作动画，返回可直接用于引擎的动画资产。
- 实现方式: 专有系统；很可能先识别模型类别，再放置对应类别的骨架、计算蒙皮，并套用相应的动画集。
- 能力维度: 创作可及性, 情境多样性
- 视频: https://www.youtube.com/watch?v=EVKFVvIu3FQ
- 图片: https://cdn.prod.website-files.com/6101e033eba551a09cbbe91c/64f342ce3a3dc9a3448a5e91_autoRigg_home_small_2.png
- 项目主页: https://anything.world/

#### RigNet — Zhan Xu (2020-05-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产
- 核心想法: “先生成角色、再让它动起来”且无需绑定师这一路线的起点。
- 内容: 一个神经网络，可为任意关节角色网格预测骨架和蒙皮权重，是首个适用于人形之外多样形体的学习式自动绑定方法。
- 实现方式: 在网格上运行的图神经网络先预测关节位置，再通过对学习到的边概率求最小生成树得到骨骼连接，最后预测蒙皮权重；训练数据为约 2700 个已绑定角色。
- 能力维度: 创作可及性
- 论文: https://arxiv.org/abs/2005.00559 (ACM TOG (SIGGRAPH 2020))
- 视频: https://www.youtube.com/watch?v=J90VETgWIDg
- 图片: https://zhan-xu.github.io/rig-net/teaser.png
- 项目主页: https://zhan-xu.github.io/rig-net/
- 代码: https://github.com/zhan-xu/RigNet

### 人体动作生成

由文字或音频生成身体、手部与交互动作的模型。

#### CrowdDirector：通过稀疏社交协调实现可控的多人动作生成（CrowdDirector: Controllable Multi-Human Motion Generation via Sparse Social Coordination） — Yiming Huang, Meta (2026-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 场景规格、代码与规则 → 输出: 动作 / 动画, 智能体行为与动作
- 核心想法: 社交协调其实只体现在少数几个信号上（每个人在哪里、头朝哪里、手在哪里），所以可以先在这些信号上协调整个人群，再补上身体。
- 内容: CrowdDirector 生成多人作为一个群体行动时的动作：谁站在谁旁边，谁看着谁，谁朝向谁。使用者可以用距离、注视和朝向三类指令来设定这些关系。模型先为所有人一次性规划出紧凑的社交布局，再补出每个人的全身动作，因此计算量随人数增长较慢：32 人的场景在单张 A100 GPU 上可达每秒 24.4 帧，项目视频展示了 128 人的场景。由宾夕法尼亚大学与 Meta 合作完成，在 Meta 的 Embody 3D 数据集上训练和评测；代码已预告但尚未发布。
- 实现方式: 两个扩散 Transformer 组成层级结构：SocialDiT 在关系指令的约束下，为所有人联合生成根节点、头部和手腕的轨迹；BodyDiT 再以这些轨迹为条件，合成每个人的全身动作。
- 参数: 24.4 fps for 32-person scenes on 1× A100 · project demo with 128 people · relational commands: proximity, gaze, orientation · trained on Embody 3D
- 能力维度: 行为似真性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2612.29413 (arXiv 2026)
- 视频: https://yh2371.github.io/crowddirector/assets/video/hero.mp4
- 图片: https://yh2371.github.io/crowddirector/assets/video/hero.jpg
- 项目主页: https://yh2371.github.io/crowddirector

#### Sonic-AMG 由空间音频流式生成人体动作（Sonic-AMG） — Jingcheng Ni (2026-10-09)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 动作 / 动画
- 核心想法: 背景角色能实时对场景中的声音事件做出反应，而紧急情况与旁观者情境恰恰依赖这类线索。
- 内容: 布朗大学（与麻省理工学院、耶鲁大学和香港大学合作）的模型：根据声音的内容和方位，实时流式生成人对声音的全身反应；演示涵盖对来电、咳嗽、火警、飞机和昆虫声音的反应。作者称这是首个从空间音频流式生成动作的模型；代码标注为“即将发布”。
- 实现方式: 把声音内容和相对身体的声源位置编码为两类 token，输入带流匹配头的因果 Transformer，输出动作潜变量；用短程自回放的“排练训练”和“空间反馈”（根据生成的根节点姿态重新计算声源方向）缩小训练与流式推理之间的差距。
- 能力维度: 反应性, 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2610.13300 (arXiv 2026)
- 视频: https://jingchengni.com/sonic-amg/assets/videos/fire-alarm-motion.mp4
- 图片: https://jingchengni.com/sonic-amg/assets/figures/teaser.png
- 项目主页: https://jingchengni.com/sonic-amg/

#### FloodDiffusion 2 流式动作生成（FloodDiffusion 2） — Yiyi Cai, Alaya Lab (2026-09-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 角色在动作进行中就能被文字或语音指令改变动作、沿指定路径行进，就像游戏主持人或实验者给演员下提示一样。
- 内容: 流式文本生成动作模型：文字提示变化时（例如从慢跑改为跳跃），三维角色的动作始终连贯不断，新版还能让角色按指定路径和速度移动；权重、数据和 Hugging Face 在线演示均已公开。它是 ShandaAI 东京研究院与东京大学 FloodDiffusion（CVPR 2026）的后续版本，作者报告去噪速度提升约 11 倍，每次更新耗时 2.3 毫秒。
- 实现方式: 针对动作定制的扩散强迫（diffusion forcing）：双向注意力、下三角噪声调度和随时间变化的文字条件；第二版加入支持 KV 缓存推理的部分注意力、由正向运动学导出的损失函数以及根轨迹条件。
- 参数: 2.3 ms per update · 11.3× faster denoising and 4.6× less training compute than v1 · FID 0.053 on HumanML3D (developer figures)
- 能力维度: 时间响应性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2609.33167 (arXiv 2026)
- 视频: https://alayalab.github.io/FloodDiffusion2/assets/videos/demo-v45-1080p.mp4
- 图片: https://alayalab.github.io/FloodDiffusion2/assets/posters/demo-v45.jpg
- 项目主页: https://alayalab.github.io/FloodDiffusion2/
- 代码: https://github.com/AlayaLab/FloodDiffusion2

#### Kirin 从网络视频学习动物动作生成（Kirin） — Brian Nlong Zhao (2026-09-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 动作 / 动画, 网格 / 三维资产
- 核心想法: 狗、马等动物也能靠描述写进场景里，补上了人体动作模型留下的空白。
- 内容: 伊利诺伊大学厄巴纳-香槟分校、宾夕法尼亚大学、斯坦福大学与剑桥大学合作的框架：从网络视频中学习四足动物的动作，再根据一张图像和一句文字生成带骨骼、会动的三维动物；同时发布 AiM3D，作者称这是首个对齐视频、文字与三维动作的大规模四足动物数据集（截至 2026 年 10 月数据集已可下载，代码尚未发布）。
- 实现方式: 从真实动物视频中重建三维动作并配上文字说明，构成 AiM3D；以文字和图像为条件的视觉引导生成模型产生动作，再借现成的图生三维模型得到网格，自动绑定骨骼后施加动作。
- 能力维度: 情境多样性, 创作可及性
- 论文: https://arxiv.org/abs/2609.01823 (ECCV 2026)
- 视频: https://kirin-ani.github.io/video_assets/global_1.mp4
- 图片: https://kirin-ani.github.io/figures/teaser.jpg
- 项目主页: https://kirin-ani.github.io/

#### StreamTalk 流式伴随语音手势生成（StreamTalk） — Xiangyue Zhang, 阿里通义 (2026-08-03)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 动作 / 动画
- 核心想法: 说话的角色可以连续数分钟保持手势同步，不会像开环流式模型那样慢慢滑向怪异的姿势。
- 内容: 通义实验室（阿里巴巴）与东京大学的伴随语音手势模型：随着语音输入逐段生成三维身体与手部动作，速度达 76 fps；每段结束时从该说话人自己的动作库中检索一个合理的关键姿态并朝它修正，从而避免长时间讲话中动作逐渐跑偏。
- 实现方式: “生成—检索—修正”循环：分部位 DiT（手、身体、位移分别建模）先预测粗略片段，再从说话人专属数据库中检索末尾关键姿态，并据此修正片段；训练时用随机锚点遮挡，让模型学会从稀疏的边界姿态恢复完整动作。
- 参数: 76 fps real-time · BEAT2 benchmark
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2608.01643 (ECCV 2026)
- 视频: https://www.youtube.com/watch?v=tKV3lWD6MDI
- 图片: https://xiangyue-zhang.github.io/assets/img/paper/StreamTalk/teaser.png
- 项目主页: https://xiangyue-zhang.github.io/StreamTalk/
- 代码: https://github.com/Xiangyue-Zhang/StreamTalk

#### ARDY — Kaifeng Zhao, 英伟达 (2026-07-09)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 动作 / 动画
- 核心想法: 把文生动作从离线片段推进到实时、可操控的身体——当参与者在场景中途改变情境时，生成的虚拟人正需要这种能力。
- 内容: 英伟达与苏黎世联邦理工学院的流式动作生成模型，可实时生成三维人体动作，并能随时接收新的文字提示和运动学约束：根轨迹、路径点、全身关键帧和稀疏关节目标。
- 实现方式: 基于混合表示（显式根节点特征加潜在身体嵌入）的两阶段自回归 Transformer 去噪器，支持可变长度的历史上下文和长时程约束条件，在大规模动捕语料上训练。
- 能力维度: 时间响应性, 实验控制, 反应性
- 论文: https://arxiv.org/abs/2607.08741 (ACM TOG (SIGGRAPH 2026))
- 视频: https://research.nvidia.com/labs/sil/projects/ardy/assets/videos/ardy_siggraph_video_cam_ready.mp4
- 图片: https://raw.githubusercontent.com/nv-tlabs/ardy/main/assets/banner.png
- 项目主页: https://research.nvidia.com/labs/sil/projects/ardy/
- 代码: https://github.com/nv-tlabs/ardy

#### VideoMDM：用二维监督训练三维人体动作生成（VideoMDM） — Amir Mann (2026-06-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 如果动作生成模型能从视频而不是动捕中学习，它能生成的行为种类就不再受限于动捕棚里录过什么。
- 内容: 以色列理工学院与英伟达的研究：只用从普通单目视频中提取的二维姿态，不用任何三维真值，就训练出三维人体动作扩散模型；在 HumanML3D 上几乎追平全三维监督的 MDM，在 Fit3D 和 NBA 视频上学到的动作更受人类评审偏好。
- 实现方式: 用预训练的二维到三维提升模型得到带噪声的三维姿态序列，在三维空间中加噪去噪，再把预测重投影到二维、用深度加权损失与准确的关键点比对来监督，并把常用的三维正则项改造到二维设定。
- 参数: HumanML3D FID 0.88 (vs 0.54 for 3D-supervised MDM)
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2606.13364 (arXiv 2026)
- 视频: https://videomdm.github.io/hero-figure.mp4
- 图片: https://videomdm.github.io/figures/method.png
- 项目主页: https://videomdm.github.io/
- 代码: https://github.com/Amir-Mann/VideoMDM_release

#### EchoAvatar 音频流实时驱动的角色动画（EchoAvatar） — Bohong Chen (2026-05-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 动作 / 动画, 虚拟人（脸 / 身体）
- 核心想法: 为任何语音智能体配上一副身体：说话时有手势，听到音乐会随之起舞，大语言模型还能下达特定动作。
- 内容: 浙江大学的模型：根据实时输入的语音或音乐以低延迟生成三维角色的全身动作，而且不需要事先告诉它听到的是哪一种；演示中把它接到 ChatGPT、豆包和 ElevenLabs 的语音智能体上，让智能体的声音驱动一个会动的身体，大语言模型还能通过工具调用触发特定动作。代码与预训练模型已公开。
- 实现方式: 统一的流式架构根据持续到来的音频片段合成连续动作；训练时强化动作对音频的依赖，使其无需模式标签即可同时适用于语音和音乐；再用强化学习改进在线生成质量，并通过工具调用接口接受上游大语言模型的语义控制。
- 参数: streaming speech and music input · full-body motion · MIT code and pretrained models
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2605.28272 (SIGGRAPH 2026)
- 视频: https://www.youtube.com/watch?v=GydR3H6YwBQ
- 图片: https://robinwitch.github.io/EchoAvatar-Page/imgs/demo_pipeline_2.png
- 项目主页: https://robinwitch.github.io/EchoAvatar-Page/
- 代码: https://github.com/RobinWitch/EchoAvatar

#### Kimodo：可控人体动作生成（Kimodo） — 英伟达 (2026-03-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 动作 / 动画
- 核心想法: 一个可下载、能遵守约束的动作生成模型：作者可以规定角色必须在哪里、做什么，中间的动作由模型合理补全。
- 内容: 英伟达开源的运动学动作扩散模型，用 700 小时光学动捕数据训练，可由文字加上全身关键帧、稀疏关节目标、二维路径点和路径等约束生成三维人体及人形机器人动作；发布了 SOMA、SMPL-X 和宇树 G1 版本以及公开基准，并于 2026 年 10 月更新到 v1.2。
- 实现方式: 基于专门设计的动作表示，两阶段 Transformer 去噪器分别预测根轨迹和身体姿态，在减少动作瑕疵的同时能灵活注入约束；训练数据为 Bones Rigplay 和 BONES-SEED 动捕数据集。
- 参数: 700 h optical mocap · SOMA 77-joint, SMPL-X and Unitree G1 skeletons
- 能力维度: 实验控制, 感知真实感
- 论文: https://research.nvidia.com/labs/sil/projects/kimodo/assets/kimodo_tech_report.pdf (NVIDIA technical report 2026)
- 视频: https://research.nvidia.com/labs/sil/projects/kimodo/assets/videos/teaser.mp4
- 图片: https://research.nvidia.com/labs/sil/projects/kimodo/assets/soma_fullbody_highlight.png
- 项目主页: https://research.nvidia.com/labs/sil/projects/kimodo/
- 代码: https://github.com/nv-tlabs/kimodo

#### FrankenMotion 部位级人体动作生成与组合（FrankenMotion） — Chuqiao Li (2026-01-15)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 可以随时间精细控制各个身体部位，这正是手势、姿态等非语言线索实验所需要的。
- 内容: 图宾根大学与马克斯·普朗克信息学研究所的文本生成动作模型：每个身体部位都有自己带时间安排的文字提示，手臂、腿部和躯干可以分别指挥，并组合出训练中从未见过的动作；训练数据是借助大语言模型标注的 39 小时 Frankenstein 部位级数据集。
- 实现方式: 扩散模型以每个身体部位分层、按时间组织的文字为条件，训练数据中的原子级、异步的部位描述由大语言模型生成。
- 参数: Frankenstein dataset: 39 h with part-level, time-stamped captions
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2601.10909 (CVPR 2026)
- 视频: https://coral79.github.io/frankenmotion/video_results/00997_Ours.mp4
- 图片: https://coral79.github.io/frankenmotion/images/Method.png
- 项目主页: https://coral79.github.io/frankenmotion/
- 代码: https://github.com/Coral79/FrankenMotion-Code

#### Uthana — Uthana (2025)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 文字提示, 视频 → 输出: 动作 / 动画
- 核心想法: 生成的动作以动画师现有的工作方式交付（直接用在自己角色的骨骼上，可在 Unity、Blender 或 Maya 中使用），这才让它能真正用来为情境中的角色编排动作。
- 内容: 可由文字提示或视频生成可编辑骨骼动画的网页应用与 API，并能把动作重定向到用户自己的角色或人形机器人上；Text-to-Motion 3.0（2026 年 7 月 14 日）能理解关于节奏、姿态和风格的长提示，2026 年 5 月起已接入 Unity AI。
- 实现方式: 专有动作模型，文生动作、视频转动作、行走运动和重定向分别由不同模型完成；Uthana 同时出售棚内动捕数据，这很可能就是其训练数据来源，架构未公开。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=WHmV8kD-_xo
- 项目主页: https://uthana.com/blog/text-to-motion-30-sets-a-new-bar-for-ai-animation
- API 文档: https://uthana.com/

#### 混元 HY-Motion 1.0（HY-Motion 1.0） — 腾讯混元 (2025-12-30)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 规模化来到了动作生成：更多数据和更大模型显著提升了对提示的遵循，缩小了身体动作与文生视频之间的差距。
- 内容: 腾讯开源权重的十亿参数文生动作模型，可由自然语言提示生成用于角色动画的三维人体动作，覆盖 200 多个动作类别，并发布了 Lite 版本和 Hugging Face 演示。
- 实现方式: 基于流匹配的扩散 Transformer，先在 3000 多小时动作数据上预训练，再用 400 小时精选数据微调，最后用人类反馈与奖励模型做强化学习对齐。
- 参数: 1B parameters · 3,000+ h pretraining · 200+ motion categories
- 能力维度: 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2512.23464 (Technical report)
- 视频: https://x.com/TencentHunyuan/status/2005916817987100708
- 图片: https://huggingface.co/tencent/HY-Motion-1.0/resolve/main/assets/teaser.jpg
- 项目主页: https://hunyuan.tencent.com/motion
- 代码: https://github.com/Tencent-Hunyuan/HY-Motion-1.0

#### Meta Motivo — Meta (2024-12)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 身体、面部与视线追踪, 场景规格、代码与规则 → 输出: 动作 / 动画, 智能体行为与动作
- 核心想法: 一个用目标来“提示”而不必按任务重训的预训练身体控制器：有望成为实验者可以随时设定行为的虚拟身体。
- 内容: Meta FAIR 面向物理仿真人形的行为基础模型：无需再训练，就能在测试时追踪一段动作、到达目标姿态或优化指定的奖励，并提供交互式网页演示。
- 实现方式: 带条件策略正则化的前向—后向表示（FB-CPR）：在状态、动作与奖励共享的潜空间中进行无监督强化学习，并向无标注动捕数据正则化；在 MuJoCo 中的 SMPL 人形上训练。
- 能力维度: 反应性, 适应性
- 论文: https://arxiv.org/abs/2504.11054 (ICLR 2025)
- 视频: https://metamotivo.metademolab.com/assets/demo_1080p-ccfbbf9f.mp4
- 图片: https://metamotivo.metademolab.com/bg_share.png
- 项目主页: https://metamotivo.metademolab.com/
- 代码: https://github.com/facebookresearch/metamotivo

#### CLoSD — Guy Tevet, 英伟达 (2024-10-04)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 动作 / 动画, 智能体行为与动作
- 核心想法: 让负责规划的动作生成器与负责执行的物理控制器配合，用日常语言指挥的角色也能像真实身体一样碰撞、保持平衡、接触物体。
- 内容: 特拉维夫大学、不列颠哥伦比亚大学、西蒙弗雷泽大学与 NVIDIA 提出的物理仿真角色：实时跟随不断变化的文字提示与目标位置，以指定的方式走向目标、用指定的手或脚击打物体、坐下和起身，同时由物理仿真保证接触与平衡合理。
- 实现方式: 快速的自回归扩散规划器（DiP）根据文字提示、目标以及仿真角色的当前状态生成短时动作规划，再由强化学习训练的跟踪控制器在物理仿真中执行，执行结果闭环反馈给规划器。
- 能力维度: 行为似真性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2410.03441 (ICLR 2025 (Spotlight))
- 视频: https://www.youtube.com/watch?v=O1tzbiDMW8U
- 项目主页: https://guytevet.github.io/CLoSD-page/
- 代码: https://github.com/GuyTevet/CLoSD

#### MaskedMimic — Chen Tessler, 英伟达 (2024-09-22)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 身体、面部与视线追踪 → 输出: 动作 / 动画, 智能体行为与动作
- 核心想法: 会对推挤、地形和物体作出反应、并能按情境设计者设定的任意约束来操控的物理仿真角色，比运动学动画片段更接近真正“会表演”的演员。
- 内容: 一个用于仿真人形的统一物理控制器，可根据任意不完整的描述（稀疏关键帧、VR 头部与手部追踪、文字或要交互的物体）补全全身动作，并在物理仿真器中运行。
- 实现方式: 动作补全：把动作追踪教师策略蒸馏为以掩码动作描述为输入的条件 VAE 策略，在 NVIDIA Isaac Gym 中用大规模动捕数据训练；代码在 ProtoMotions 中开源。
- 能力维度: 反应性, 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2409.14393 (ACM TOG (SIGGRAPH Asia 2024))
- 视频: https://www.youtube.com/watch?v=rePVn1xDWlo
- 图片: https://research.nvidia.com/labs/par/projects/maskedmimic/assets/teaser.jpg
- 项目主页: https://research.nvidia.com/labs/par/projects/maskedmimic/
- 代码: https://github.com/NVlabs/ProtoMotions

#### SayMotion — DeepMotion (2023-12-08)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示, 视频 → 输出: 动作 / 动画
- 核心想法: 较早的商业实例：动画师用打字代替动作捕捉，适合快速为生成角色排出动作草稿。
- 内容: DeepMotion 的文生三维动画工具：用文字描述动作即可得到三维角色动画，可继续细化、循环，或与从普通视频中捕捉的动作组合，再导出为常见三维格式。
- 实现方式: 专有的文生动作模型，很可能结合了 DeepMotion 的无标记视频动作捕捉（Animate 3D）。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=6b2Lk3A_dzI
- 项目主页: https://www.deepmotion.com/saymotion

#### MoMask — Chuan Guo (2023-11-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 离散的掩码生成让动作质量大幅提升，至今仍是文字驱动身体的强力开源基线。
- 内容: 把动作表示为分层残差词元、并用掩码 Transformer 生成的文生动作模型，在 HumanML3D 上的保真度高于扩散基线，并支持时间维度上的补全。
- 实现方式: 残差 VQ-VAE 把动作量化为基础层和若干残差层；掩码 Transformer 由文字预测基础层词元，残差 Transformer 补全更细的层。
- 参数: HumanML3D FID 0.045 (authors)
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2312.00063 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=T5Wqxs37vg0
- 项目主页: https://ericguo5513.github.io/momask/
- 代码: https://github.com/EricGuo5513/momask-codes

#### MotionGPT — Biao Jiang (2023-06-26)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画, 对话 / 文本
- 核心想法: 让身体动作和语言处在同一个词元序列中，后来的对话智能体由此可以用一个模型同时说话和动作。
- 内容: 把人体动作当作一门外语：先把动作分词，再让语言模型在文字与动作混合的词元上训练，于是一个模型就能由文字生成动作、为动作写描述，以及预测或补间动作。
- 实现方式: VQ-VAE 动作分词器，加上在动作—语言语料上预训练、并在基于提示的动作任务上做指令微调的 T5 语言模型。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2306.14795 (NeurIPS 2023)
- 视频: https://www.youtube.com/watch?v=AH_q9P5dQ-c
- 项目主页: https://motion-gpt.github.io/
- 代码: https://github.com/OpenMotionLab/MotionGPT

#### EDGE — Jonathan Tseng (2022-11-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 动作 / 动画
- 核心想法: 可加编辑约束的音频驱动身体生成：音乐（进而语音或声音）驱动身体，同时可以固定选定的姿态。
- 内容: 用扩散模型由音乐生成舞蹈编排，并提供按关节约束、补间和任意长度续写等编辑控制。
- 实现方式: 以 Jukebox 音乐嵌入为条件的 Transformer 扩散模型，加入足部接触一致性损失并提出新的物理足部接触评分；在 AIST++ 上训练。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2211.10658 (CVPR 2023)
- 视频: https://edge-dance.github.io/assets/media/gallery1.mp4
- 图片: https://edge-dance.github.io/assets/media/cover.png
- 项目主页: https://edge-dance.github.io/
- 代码: https://github.com/Stanford-TML/EDGE

#### MDM：人体动作扩散模型（MDM: Human Motion Diffusion Model） — Guy Tevet (2022-09-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 把扩散模型带入动作生成并让其可编辑：可以固定关键帧或部分身体，其余部分由模型生成——这是对生成身体的一种基本实验控制。
- 内容: 由文字或动作标签生成人体动作的扩散模型，无需重新训练即可完成补间、身体部位补全等编辑。
- 实现方式: 在姿态序列上运行的 Transformer 编码器扩散模型，直接预测干净样本而非噪声，从而可以加入足部接触和速度等几何损失；以 CLIP 编码文字条件；在 HumanML3D 和 KIT-ML 上训练。
- 能力维度: 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2209.14916 (ICLR 2023)
- 视频: https://www.youtube.com/watch?v=rVkIDj5wgjs
- 图片: https://guytevet.github.io/mdm-page/static/figures/mdm_arch.png
- 项目主页: https://guytevet.github.io/mdm-page/
- 代码: https://github.com/GuyTevet/motion-diffusion-model

#### HumanML3D — Chuan Guo (2022-06)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动作 / 动画
- 核心想法: 2022 年以来几乎所有文生动作模型都在它上面训练和评测，因此它的覆盖范围（以日常单人动作为主，社交互动很少）决定了生成身体能做什么。
- 内容: 包含 14,616 段人体动作与 44,970 条文字描述的数据集（共 28.59 小时，来自 AMASS 和 HumanAct12），并附带一个文生动作基线模型；是文生动作的标准基准。
- 实现方式: 对 AMASS 和 HumanAct12 动作片段进行众包文字标注，并提供一个先由文字预测动作长度、再生成动作的时序 VAE。
- 参数: 14,616 motions · 44,970 descriptions · 28.59 h
- 能力维度: 情境多样性, 实验控制
- 论文: https://openaccess.thecvf.com/content/CVPR2022/html/Guo_Generating_Diverse_and_Natural_3D_Human_Motions_From_Text_CVPR_2022_paper.html (CVPR 2022)
- 视频: https://www.youtube.com/watch?v=085mBtMeZpg
- 图片: https://ericguo5513.github.io/text-to-motion/model.png
- 项目主页: https://ericguo5513.github.io/text-to-motion/
- 代码: https://github.com/EricGuo5513/HumanML3D

#### 相位函数神经网络角色控制（PFNN）（Phase-Functioned Neural Networks for Character Control） — Daniel Holden (2017)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作 → 输出: 动作 / 动画
- 核心想法: 最早证明可以由学习得到的模型、而非人工搭建的动画状态图，根据玩家的摇杆输入实时生成游戏角色动作；今天的流式动作生成延续的正是这条脉络。
- 内容: 爱丁堡大学的神经网络角色控制器：玩家用手柄操控角色，网络逐帧生成它在崎岖地形上行走、奔跑、跳跃和蹲伏的动作；模型小而快，可直接在游戏中运行，并公开了演示、代码与数据。
- 实现方式: 一个回归网络，其权重由步态相位的周期函数（Catmull-Rom 样条）计算得到；用动作捕捉数据和从虚拟环境中拟合的地形训练，把用户的控制轨迹与局部地形映射为下一帧姿态。
- 能力维度: 时间响应性, 反应性, 感知真实感
- 论文: https://doi.org/10.1145/3072959.3073663 (SIGGRAPH 2017 (ACM TOG 36(4)))
- 视频: https://www.youtube.com/watch?v=Ul0Gilv5wvY
- 项目主页: https://theorangeduck.com/page/phase-functioned-neural-networks-character-control

## 捕捉、重建与 4D 生成

可漫游的三维与四维（三维加时间），既可从真实世界捕捉，也可以生成：辐射场与高斯泼溅、几秒内完成的前馈式重建、动态场景、体积视频，以及由文字、图像或视频生成的运动物体、场景与世界。

### NeRF 与高斯泼溅

让照片级、实时的新视角渲染成为可能的表示方法。

#### 3DGUT — Qi Wu, 英伟达 (2024-12-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 去掉了必须使用理想针孔相机拍摄的前提，让更多真实素材可以变成场景。
- 内容: 3DGUT 保留了泼溅光栅化的速度，同时支持鱼眼镜头、卷帘快门等畸变相机，使机器人、汽车和头显拍摄的素材可以直接用于重建。
- 实现方式: 用无迹变换把每个高斯的 sigma 点通过精确相机模型投影，而不是对其线性化，并与 3DGRT 共用以实现混合渲染。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2412.12507 (CVPR 2025)
- 视频: https://research.nvidia.com/labs/toronto-ai/3DGUT/res/3DGUT_ready_compressed.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/3DGUT/res/teaser.jpg
- 项目主页: https://research.nvidia.com/labs/toronto-ai/3DGUT/
- 代码: https://github.com/nv-tlabs/3dgrut

#### 3D 高斯光线追踪（3DGRT）（3D Gaussian Ray Tracing (3DGRT)） — Nicolas Moenne-Loccoz, 英伟达 (2024-07-09)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 让捕捉的场景可以与插入的物体和光照效果混合，这是光栅化泼溅做不到的。
- 内容: NVIDIA 的 3DGRT 用光线追踪而不是光栅化来渲染高斯粒子，使捕捉场景中可以出现反射、折射、阴影以及鱼眼或广角相机。
- 实现方式: 每个高斯被包裹在硬件加速的 BVH 中的包围网格里，沿每条光线按深度顺序分块处理命中。
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2407.07090 (SIGGRAPH Asia 2024 (ACM TOG))
- 视频: https://gaussiantracer.github.io/res/3dgrt_supplementary_video.mp4
- 图片: https://gaussiantracer.github.io/res/method_figure.jpg
- 项目主页: https://gaussiantracer.github.io/
- 代码: https://github.com/nv-tlabs/3dgrut

#### 面向超大数据集的层级 3D 高斯（Hierarchical 3D Gaussians for Very Large Datasets） — Bernhard Kerbl, Inria GraphDeco (2024-06-17)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 说明捕捉的场景可以从一个房间扩展到一个街区，同时保持实时观看。
- 内容: 一种高斯的细节层次结构，使由数万张照片构成的街区级捕捉可以实时渲染，并在移动时平滑地切换细节。
- 实现方式: 场景被切分成独立训练的块，合并成一棵高斯树，渲染时为每个视角选取树上的一个切面。
- 参数: tens of thousands of photos · kilometre-scale trajectories · level of detail
- 能力维度: 情境可达性, 持久性
- 论文: https://arxiv.org/abs/2406.12080 (SIGGRAPH 2024 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=p-mb2TzVJZk
- 项目主页: https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/
- 代码: https://github.com/graphdeco-inria/hierarchical-3d-gaussians

#### 2D 高斯泼溅（2D Gaussian Splatting） — Binbin Huang (2024-03-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 让捕捉的场景拥有可以碰撞的几何，这是可交互情境所需要的。
- 内容: 2D 高斯泼溅用有朝向的扁平圆盘替代三维高斯团块，使一次捕捉既能得到照片级视图，也能得到准确的表面和干净的网格。
- 实现方式: 使用光线与面元求交的面元表示，配合深度畸变与法线一致性损失逐场景优化，再用 TSDF 融合提取网格。
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2403.17888 (SIGGRAPH 2024)
- 视频: https://www.youtube.com/watch?v=oaHCtB6yiKU
- 项目主页: https://surfsplatting.github.io/
- 代码: https://github.com/hbb1/2d-gaussian-splatting

#### SMERF — Daniel Duckworth, 谷歌 DeepMind (2023-12-12)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 说明一个大型捕捉场景无需专用 GPU，也能在浏览器标签页中被探索。
- 内容: SMERF 把房屋大小的辐射场流式加载到网页浏览器，在笔记本和手机上实时渲染，质量接近其所蒸馏自的、较慢的 Zip-NeRF。
- 实现方式: 场景被划分为按相机位置加载的独立 MERF 子模型，通过从 Zip-NeRF 教师模型蒸馏得到。
- 能力维度: 情境可达性, 时间响应性
- 论文: https://arxiv.org/abs/2312.07541 (SIGGRAPH 2024 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=zhO8iUBpnCc
- 图片: https://smerf-3d.github.io/assets/img/merf/social.jpg
- 项目主页: https://smerf-3d.github.io/

#### Mip-Splatting — Zehao Yu (2023-11-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 对头显很重要，因为人在头显里靠近和后退的幅度远大于拍摄相机。
- 内容: Mip-Splatting 消除了高斯泼溅场景在放大或缩小（相对于拍摄尺度）时出现的闪烁与细线伪影。
- 实现方式: 三维平滑滤波器依据训练视角的采样率限制高斯尺寸，二维 Mip 滤波器替代屏幕空间膨胀。
- 能力维度: 感知真实感
- 获奖与认可: CVPR 2024 Best Student Paper
- 论文: https://arxiv.org/abs/2311.16493 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=D389imzYO04
- 图片: https://niujinshuchong.github.io/mip-splatting/resources/teaser.png
- 项目主页: https://niujinshuchong.github.io/mip-splatting/
- 代码: https://github.com/autonomousvision/mip-splatting

#### 3D 高斯泼溅（3D Gaussian Splatting） — Bernhard Kerbl, Inria GraphDeco (2023-08-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 让照片级的捕捉场景快到足以在头显中使用，而且它的显式基元可以被编辑、流式传输，之后还能随时间运动。
- 内容: 3D 高斯泼溅把拍摄的场景表示为数以百万计的彩色半透明三维高斯，用光栅化而不是光线步进来渲染，以实时帧率得到照片级的新视角。
- 实现方式: 高斯从运动恢复结构得到的点云初始化，通过基于图块的可微光栅化器优化，并自适应地增删高斯。
- 参数: ≥30 fps at 1080p · per-scene training in tens of minutes (paper)
- 能力维度: 感知真实感, 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2308.04079 (SIGGRAPH 2023 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=T_kXY43VZnk
- 项目主页: https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/
- 代码: https://github.com/graphdeco-inria/gaussian-splatting

#### Instant NGP 即时神经图形基元（Instant Neural Graphics Primitives (Instant NeRF)） — Thomas Müller, 英伟达 (2022)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 让捕捉辐射场的体验更像拍照，而不像跑一个批处理任务。
- 内容: NVIDIA 的 instant-ngp 能在几秒到几分钟内用少量照片训练出 NeRF，并允许在训练过程中就用交互式查看器在结果里穿行。
- 实现方式: 用多分辨率哈希表存储可训练特征向量，替代了大部分多层感知机，并通过完全融合的 CUDA 内核在单张 GPU 上训练与渲染。
- 参数: NeRF training in seconds; 1920×1080 rendering in tens of milliseconds (paper)
- 能力维度: 时间响应性, 创作可及性
- 获奖与认可: SIGGRAPH 2022 Best Paper Award
- 论文: https://arxiv.org/abs/2201.05989 (SIGGRAPH 2022 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=DJ2hcC1orc4
- 图片: https://nvlabs.github.io/instant-ngp/assets/twitter.jpg
- 项目主页: https://nvlabs.github.io/instant-ngp/
- 代码: https://github.com/NVlabs/instant-ngp

#### Mip-NeRF 360 — Jonathan T. Barron, 谷歌 (2022)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 定义了一次完整绕行拍摄的真实场景应达到的效果，包括远处背景。
- 内容: Mip-NeRF 360 把抗锯齿 NeRF 扩展到绕物体一周拍摄的无界真实场景，并发布了一个九场景数据集，后来成为高斯泼溅方法的标准测试。
- 实现方式: 非线性场景收缩把无界空间映射进有界球体，在线提议网络蒸馏密度以指导采样，畸变正则项抑制漂浮伪影。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2111.12077 (CVPR 2022)
- 视频: https://www.youtube.com/watch?v=zBSH-k9GbV4
- 图片: https://jonbarron.info/mipnerf360/img/gardenvase.jpg
- 项目主页: https://jonbarron.info/mipnerf360/
- 代码: https://github.com/google-research/multinerf

#### NeRF 神经辐射场（NeRF） — Ben Mildenhall, Matthew Tancik, Jonathan T. Barron (2020)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 从这里开始，一组照片变成了可以环顾的地方，代价是每个场景要训练一天、渲染也很慢。
- 内容: 神经辐射场把场景表示为一个小型神经网络：给定任意位置和视角，它返回颜色与密度，因此只需大约一百张照片，就能为拍摄的物体或房间渲染出照片级的新视角。
- 实现方式: 带位置编码的多层感知机把五维坐标映射为辐射与密度，通过可微体渲染与带位姿照片对比，逐场景训练。
- 参数: ~100 posed photos · per-scene training about 1–2 days on one V100 (paper)
- 能力维度: 感知真实感, 持久性
- 获奖与认可: ECCV 2020 Best Paper Honorable Mention
- 论文: https://arxiv.org/abs/2003.08934 (ECCV 2020)
- 视频: https://www.youtube.com/watch?v=JuH79E8rdKc
- 图片: https://cdn.prod.website-files.com/51e0d73d83d06baa7a00000f/5e700ef6067b43821ed52768_pipeline_website-01.png
- 项目主页: https://www.matthewtancik.com/nerf
- 代码: https://github.com/bmild/nerf

### 前馈式重建

一次网络前向就从图像得到几何或高斯泼溅：DUSt3R、VGGT、AnySplat……

#### GAMMA：从单目视频前馈重建 4D 高斯并合成新视角（GAMMA: A Feed-Forward 4D Gaussian Reconstruction Model for Novel View Synthesis of Monocular Videos） — Weiqi Zhang (2026-12-03)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 任何一段手机视频几乎立刻就能变成一个小型的动态三维场景，降低了为沉浸式播放采集动态素材的成本；不过视角只能在局部范围内移动。
- 内容: 清华大学与理想汽车提出的前馈模型（NeurIPS 2026）：几秒钟内把普通的单目视频变成 4D 高斯泼溅，不需要逐场景优化；结果可以实时播放，并在片段的任意时刻从附近的新视角观看。
- 实现方式: 统一的高斯重建模型联合估计时间上一致的几何、外观和运动，一次前向直接预测 4D 高斯基元，训练数据混合了合成视频与真实视频。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2612.04905 (NeurIPS 2026)
- 视频: https://weiqi-zhang.github.io/GAMMA/static/clips/nv-dance.mp4
- 图片: https://weiqi-zhang.github.io/GAMMA/static/img/og.jpg
- 项目主页: https://weiqi-zhang.github.io/GAMMA

#### π⁴（Pi4）（π⁴ (Pi4)） — 上海人工智能实验室 (2026-11-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 三维场景 / 世界, 动态三维 / 4D
- 核心想法: 几何与运动在一次前向推理中同时得到，一段普通视频就能变成一份会动的三维记录，看得出谁、什么东西移到了哪里，不必另接跟踪器。
- 内容: π⁴ 是上海人工智能实验室继 π³ 之后的新模型：同一个前馈模型接收单张图像、无序照片集或一段视频，无需相机标定，即可输出稠密几何、相机位姿和真实尺度，并同时给出二维与三维点轨迹以及运动物体的掩码。代码、权重和 Hugging Face 演示均已公开，采用非商业许可（CC BY-NC 4.0）。
- 实现方式: 共享骨干网络之上接一个几何分支和一个以几何为条件的运动分支；运动分支预测图像空间的对应关系，再借助目标视角的重建几何提升到三维。作者报告称，模型以约 5 亿参数在其几何评测中取得最佳平均排名。
- 参数: ~0.5B parameters · trained with up to 64 views, runs on thousands of images · CC BY-NC 4.0
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2611.23144 (arXiv 2026)
- 视频: https://yyfz.github.io/pi4/assets/demos/anna/local.mp4
- 图片: https://yyfz.github.io/pi4/assets/demos/anna/poster.webp
- 项目主页: https://yyfz.github.io/pi4
- 代码: https://github.com/yyfz/Pi4

#### SplatAnything（InfiniSplat v3）（SplatAnything (InfiniSplat v3)） — Hao Yu, 浙江大学三维视觉组, 腾讯混元 (2026-11-05)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 一个模型通吃各种尺度，意味着实验室只需几张照片，就能把一张桌子、一个房间或一条街变成泼溅场景，而不必挑选专用工具。
- 内容: 浙江大学与腾讯混元提出的前馈模型，可在几秒内从少量无位姿图像预测出三维高斯泼溅场景，并在物体、室内房间、街景和航拍场景中都能稳定工作。权重、代码和 Hugging Face 演示均已公开；它是 InfiniSplat v2 的后续版本。
- 实现方式: 高斯间距归一化（GSNorm）用相邻高斯中心间距的稳健场景级统计量来做规范化，取代基于径向距离的统计量，使高斯尺度的监督目标在不同场景尺度和相机配置下保持一致。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2611.08264 (arXiv 2026)
- 图片: https://raw.githubusercontent.com/zju3dv/SplatAnything/main/assets/readme/demo.gif https://zju3dv.github.io/SplatAnything/images/method/pipeline_1.jpg
- 项目主页: https://zju3dv.github.io/SplatAnything/
- 代码: https://github.com/zju3dv/SplatAnything

#### InfiniSplat v2 — Yongzhen Hu, 浙江大学三维视觉组 (2026-10-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频, 镜头路径 / 位姿 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 前馈式泼溅如今要看它在远离拍摄位置时的效果，而这正是人在 VR 中绕着重建场景走动时最关键的情形。
- 内容: 浙江大学三维视觉组的 InfiniSplat v2 可以从任意数量的照片直接预测三维高斯场景，相机位姿已知或未知均可，目标是在相机远离输入视角时画面依然干净。2026 年 10 月 14 日随论文发布了权重和 Hugging Face 演示。
- 实现方式: 双分支网络冻结预训练的几何分支，单独学习高斯属性，并用不透明度抑制不一致的点；训练时将预测与尺度对齐的真实相机对齐，并对大角度目标视角进行监督。
- 参数: mean LPIPS −25.8%, DISTS −32.9% vs. compared methods (pose-conditioned, 6 datasets; authors)
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2610.20341 (arXiv 2026)
- 视频: https://huggingface.co/datasets/Edisoneh/InfiniSplat-v2-assets/resolve/8e50354da224daebc35bdd9e99cae947e0c1ea40/assets/demo/infinisplat-v2-demo-v14-preview.mp4
- 图片: https://zju3dv.github.io/InfiniSplat2/assets/demo/cover.png
- 项目主页: https://zju3dv.github.io/InfiniSplat2/
- 代码: https://github.com/zju3dv/InfiniSplat

#### VGGT-Ω — Jianyuan Wang, Meta (2026-05-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 三维场景 / 世界, 动态三维 / 4D
- 核心想法: 作者报告重建质量随模型与数据规模可预测地提升，这意味着前馈式三维会像语言模型那样持续进步。
- 内容: VGGT-Ω 是 VGGT 在 2026 年的后续版本：一个更大的前馈式重建模型，同时处理静态与动态场景，另有文本对齐版本和公开的 Hugging Face 演示。
- 实现方式: 简化后的 VGGT：单一多任务稠密预测头、加入寄存器标记、去掉高分辨率卷积层，并借助支持动态场景的标注流程与自监督在更大规模上训练。
- 参数: ~1B parameters · 256–512 px checkpoints · gated weights on Hugging Face
- 能力维度: 时间响应性, 情境多样性
- 论文: https://arxiv.org/abs/2605.15195 (CVPR 2026)
- 视频: https://vggt-omega.github.io/assets/demos/transmission_video.mp4
- 项目主页: https://vggt-omega.github.io/
- 代码: https://github.com/facebookresearch/vggt-omega

#### LingBot-Map 流式三维重建（LingBot-Map） — 蚂蚁灵波科技 (2026-04-15)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 三维场景 / 世界
- 核心想法: 能跟上行走相机速度的前馈式重建，正是实时映射人周围环境所需要的。
- 内容: LingBot-Map 是蚂蚁集团灵波科技（Robbyant）发布的开源流式三维重建模型，可将实时视频流以约每秒 20 帧的速度转换为相机位姿与点云。
- 实现方式: 几何上下文 Transformer 在注意力中结合锚点上下文、位姿参考窗口与轨迹记忆，在保持流式状态紧凑的同时抑制漂移。
- 参数: ~20 fps at 518×378 (paper)
- 能力维度: 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2604.14141 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=dChg10XY4aM
- 图片: https://mdn.alipayobjects.com/huamei_u94ywh/afts/img/fkaZRp3UjWwAAAAAgBAAAAgADkxfAQFr/original.png
- 项目主页: https://technology.robbyant.com/lingbot-map
- 代码: https://github.com/Robbyant/lingbot-map

#### Depth Anything 3 — 字节跳动 Seed, Haotong Lin (2025-11-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 三维场景 / 世界, 高斯泼溅 / 辐射场
- 核心想法: 把单目深度、多视角重建和前馈式泼溅合并到一个开源模型中。
- 内容: 字节跳动 Seed 的 Depth Anything 3 可从一张图像或任意数量的视角预测一致的深度与相机射线，并能输出用于新视角渲染的三维高斯场景。
- 实现方式: 一个普通的 DINOv2 Transformer 加跨视角注意力，预测“深度-射线”表示，在合成与真实数据上以师生方式训练，并附加高斯预测头用于渲染。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2511.10647 (arXiv 2025)
- 视频: https://depth-anything-3.github.io/assets/teaser_compress.mp4
- 图片: https://depth-anything-3.github.io/assets/teaser.png
- 项目主页: https://depth-anything-3.github.io/
- 代码: https://github.com/ByteDance-Seed/Depth-Anything-3

#### 混元 WorldMirror（HunyuanWorld-Mirror (WorldMirror)） — 腾讯混元 (2025-10-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频, 镜头路径 / 位姿 → 输出: 三维场景 / 世界, 高斯泼溅 / 辐射场
- 核心想法: 关于一次拍摄已经知道的信息（头显追踪得到的位姿、手机测得的深度）可以直接输入、让重建更准确，而不必丢弃。
- 内容: WorldMirror 是腾讯混元开源的前馈式重建模型：输入照片或视频帧，一次前向即可预测点云、深度、法线、相机参数与三维高斯，并能把已知的相机位姿、内参或深度作为额外提示输入。WorldMirror 2.0（2026 年 4 月）作为 HY-World 2.0 的重建模块发布；原论文已被 ICML 2026 接收。
- 实现方式: Transformer 将多视角图像与可选的先验标记（相机位姿、内参、深度）一起编码，再由点云、深度、法线、相机与 3DGS 等任务头解码；腾讯报告称加入先验能提升所有任务的表现。
- 参数: one forward pass · outputs points, depth, normals, cameras, 3DGS · exports to COLMAP
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2510.10726 (ICML 2026)
- 视频: https://github.com/user-attachments/assets/146a9a25-5eb7-4400-aa09-5b58e1d10a5e
- 图片: https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanWorld-Mirror/main/assets/teaser.jpg
- 项目主页: https://3d-models.hunyuan.tencent.com/world/
- 代码: https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror

#### MapAnything — Nikhil Keetha, Meta (2025-09-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 多视角拍摄 / 扫描, 镜头路径 / 位姿 → 输出: 三维场景 / 世界
- 核心想法: 公制尺度和可选的传感器输入让重建可测量，当捕捉的房间被用作实验场景时这一点很重要。
- 内容: MapAnything 是 Meta 与卡内基梅隆大学推出的单一模型，可将图像（可选地加上已知内参、位姿或深度）转换为公制尺度的三维几何与相机。
- 实现方式: 多视角 Transformer 使用因式分解的场景表示（逐视角射线方向、沿射线深度、位姿和全局公制尺度），在多种数据集与输入配置上训练。
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2509.13414 (3DV 2026)
- 视频: https://map-anything.github.io/static/MapAnything_Teaser.mp4
- 图片: https://map-anything.github.io/static/MapAnything_Geometric_Inp.png
- 项目主页: https://map-anything.github.io/
- 代码: https://github.com/facebookresearch/map-anything

#### π³ (Pi3) — 上海人工智能实验室 (2025-07-17)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 三维场景 / 世界
- 核心想法: 去掉参考视角之后，随手收集、顺序混乱的素材（例如许多人用手机拍下的同一地点）也能更稳定地被重建。
- 内容: π³ 是上海人工智能实验室开源的前馈式模型：把一组无序的照片或视频帧转换为相机位姿与点图，而不把任何一帧当作参考帧，因此结果与输入顺序无关。它被 ICLR 2026 接收，并与 VGGT 一起被后续重建方法用作骨干网络。
- 实现方式: 完全置换等变的 Transformer，不设参考帧标记，为每个视角预测仿射不变的相机位姿与尺度不变的局部点图。
- 参数: BSD-3 code and weights · ~2.2k GitHub stars (Oct 2026)
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2507.13347 (ICLR 2026)
- 视频: https://yyfz.github.io/pi3/assets/videos/teaser.mp4
- 项目主页: https://yyfz.github.io/pi3/
- 代码: https://github.com/yyfz/Pi3

#### AnySplat — Lihan Jiang (2025-05-29)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 去掉了让泼溅捕捉变慢的逐场景训练步骤，使一段走拍几乎可以立刻变得可探索。
- 内容: AnySplat 把一组无位姿、未标定的照片，在几秒的一次前向中变成完整的三维高斯泼溅场景，并同时给出相机位姿。
- 实现方式: 类似 VGGT 的几何 Transformer 预测高斯、内参与外参，可微体素化合并逐像素高斯，并用渲染与蒸馏损失训练。
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2505.23716 (SIGGRAPH Asia 2025 (ACM TOG))
- 视频: https://city-super.github.io/anysplat/static/videos/teaser_video.mp4
- 图片: https://city-super.github.io/anysplat/static/images/teaser.png
- 项目主页: https://city-super.github.io/anysplat/
- 代码: https://github.com/InternRobotics/AnySplat

#### VGGT — Jianyuan Wang, Meta (2025-03-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 三维场景 / 世界
- 核心想法: 让一次网络前向成为把照片或视频变成三维场景的默认第一步。
- 内容: VGGT（视觉几何基础 Transformer）输入一张到数百张图像，在约一秒的单次前向中预测出所有相机、深度图、点图和点轨迹。
- 实现方式: 一个 12 亿参数的 Transformer 在 DINO 图块标记上交替进行帧内与全局注意力，并解码出相机、深度、点图与追踪等预测头，在大量三维数据集上训练。
- 参数: 1.2B parameters · up to hundreds of views · under 1 s per scene (paper)
- 能力维度: 时间响应性, 创作可及性
- 获奖与认可: CVPR 2025 Best Paper Award
- 论文: https://arxiv.org/abs/2503.11651 (CVPR 2025)
- 视频: https://vgg-t.github.io/resources/teaser_video_v3_compressed_short.mp4
- 图片: https://vgg-t.github.io/resources/architecture_v4.png
- 项目主页: https://vgg-t.github.io/
- 代码: https://github.com/facebookresearch/vggt

#### CUT3R — Qianqian Wang (2025-01-21)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 图像 → 输出: 三维场景 / 世界, 动态三维 / 4D
- 核心想法: 随移动不断累积世界的状态，比批量重建更接近头显感知房间的方式。
- 内容: CUT3R 从图像流在线重建场景：每来一帧就更新一个持续的内部状态，并逐帧输出相机位姿和公制点图，也能处理运动内容。
- 实现方式: 循环 Transformer 让每张图像与一组可学习的状态标记交互并回写，也能从未见过的视角查询该状态。
- 能力维度: 持久性, 时间响应性
- 论文: https://arxiv.org/abs/2501.12387 (CVPR 2025)
- 视频: https://cut3r.github.io/static/videos/cut3r_factory.mp4
- 项目主页: https://cut3r.github.io/
- 代码: https://github.com/CUT3R/CUT3R

#### MASt3R — Vincent Leroy, NAVER LABS Europe (2024-06-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 三维场景 / 世界
- 核心想法: 让点图模型成为 SLAM 与运动恢复结构系统的前端。
- 内容: MASt3R 在 DUSt3R 的基础上加入稠密特征匹配和公制尺度，使图像对能给出可靠的对应关系，用于建图、定位和大规模重建。
- 实现方式: 第二个预测头输出用匹配损失训练的局部描述子，快速互近邻匹配器在公制点图之上寻找对应关系。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2406.09756 (ECCV 2024)
- 视频: https://www.youtube.com/watch?v=AWu5z2O9H3s
- 图片: https://github.com/naver/mast3r/raw/main/assets/mast3r.jpg
- 项目主页: https://europe.naverlabs.com/blog/mast3r-matching-and-stereo-3d-reconstruction/
- 代码: https://github.com/naver/mast3r

#### DUSt3R — Shuzhe Wang, NAVER LABS Europe (2023-12-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 三维场景 / 世界
- 核心想法: 开启了从脆弱的摄影测量转向“用手头任意照片就能重建”的模型。
- 内容: DUSt3R 输入两张相机未知的照片，直接为每个像素回归一个三维点，于是深度、相机位姿和点云都来自同一个网络，而不再需要运动恢复结构流程。
- 实现方式: 以跨视角补全预训练的 ViT 编码器-解码器，在第一台相机坐标系中输出两张图像的点图；全局对齐步骤合并多个视角。
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2312.14132 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=kI7wCEAFFb0
- 图片: https://github.com/naver/dust3r/raw/main/assets/dust3r.jpg
- 项目主页: https://europe.naverlabs.com/research/publications/dust3r-geometric-3d-vision-made-easy/
- 代码: https://github.com/naver/dust3r

#### pixelSplat — David Charatan (2023-12-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 早期迹象之一：泼溅场景可以直接由网络输出，而不必经过一次训练。
- 内容: pixelSplat 只用两张照片、一次网络前向就预测出三维高斯场景，无需逐场景优化，并能渲染两者之间的新视角。
- 实现方式: 对极 Transformer 编码图像对，并对逐像素的深度分布进行可微采样来放置高斯。
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2312.12337 (CVPR 2024)
- 视频: https://davidcharatan.com/pixelsplat/static/videos/teaser.mp4
- 图片: https://pixelsplat.github.io/static/images/banner.png
- 项目主页: https://davidcharatan.com/pixelsplat/
- 代码: https://github.com/dcharatan/pixelsplat

### 动态 4D 场景

在空间与时间上重建的运动场景：4D 高斯、时空泼溅、4D 视频。

#### PD Forma：把采集日志变成可仿真的 4D 场景（PD Forma） — Parallel Domain (2026-11-04)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 场景规格、代码与规则 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 一次真实事件变成可重复的实验：保持重建出的地点不变，只改变其他参与者的行为或天气。
- 内容: Parallel Domain 的平台把客户的原始行车、无人机或室内采集日志变成“PD Replica”：以高斯泼溅重建的场景，其中运动的车辆被拆成独立的角色，各自带有三维包围盒和轨迹，因此录下的场景既能原样回放，也能加以改动。每个 Replica 都附带一份与原始画面逐帧比对打分的质量报告，可以在其他天气和光照下重新渲染，并发布到 PD Sim 的相机、激光雷达和毫米波雷达仿真器中。产品面向企业客户销售，未公开定价。
- 实现方式: 日志先用 SDK 或命令行工具打包并校验，再由分阶段的云端流程在一夜之间完成重建，把动态目标从静态场景中分离出来；随后按相机逐一计算相对输入帧的 PSNR 与 LPIPS，通过质量门槛后发布到 PD Sim；多段日志可以融合成一个大型 Replica。
- 参数: driving, drone and indoor presets · cloudy / dawn / dusk / rain / snow / sunny variants · camera, lidar and radar output
- 能力维度: 实验控制, 情境多样性, 情境可达性
- 视频: https://marketing.cdn.paralleldomain.com/videos/pd_replica_gen_optimized.mp4
- 项目主页: https://paralleldomain.com/resources/pd-forma-launch

#### 4RC 随时随地条件查询的 4D 重建（4RC） — Yihang Luo (2026-02-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 一次前向就把手机拍的动态场景视频变成可查询的 4D 几何，是把真实事件搬进三维重演的一道采集工序。
- 内容: 南洋理工大学 S-Lab（与牛津大学合作）的前馈模型：一次前向即可从单目视频重建动态场景的稠密几何与运动；视频只需编码一次，之后就能在任意时间点查询任一帧的三维几何。代码已公开。
- 实现方式: Transformer 把整段视频编码为紧凑的时空潜变量；条件解码器可按需查询任一帧在任一目标时刻的三维几何与运动，每个视角的 4D 属性被分解为基础几何加随时间变化的相对运动。
- 能力维度: 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2602.10094 (ICML 2026)
- 视频: https://yihangluo.com/projects/4RC/assets/demo_video.mp4
- 图片: https://yihangluo.com/projects/4RC/assets/framework.png
- 项目主页: https://yihangluo.com/projects/4RC/
- 代码: https://github.com/Luo-Yihang/4RC

#### MotionCrafter — Ruijie Zhu, 腾讯 ARC 实验室 (2026-02-09)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 视频生成模型已经学到了物体如何运动；MotionCrafter 用这些知识去测量真实画面中的运动，而不是生成新的画面。
- 内容: MotionCrafter 输入一段普通视频，为每一帧输出稠密的三维点图，以及每个点的三维运动（场景流），全部位于同一个坐标系中。它入选 CVPR 2026 Highlight，代码、权重与在线演示均已公开。
- 实现方式: 4D VAE 把点图与场景流编码为潜变量，再由微调过的视频扩散骨干根据 RGB 视频预测这些潜变量；作者发现强行让它们与 RGB VAE 潜变量对齐反而有害，因此改用新的归一化方式。
- 参数: +38.6% geometry, +25.0% scene flow vs. prior best (authors)
- 能力维度: 持久性
- 获奖与认可: CVPR 2026 Highlight
- 论文: https://arxiv.org/abs/2602.08961 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=oc0fRoZTyk8
- 项目主页: https://ruijiezhu94.github.io/MotionCrafter_Page/
- 代码: https://github.com/TencentARC/MotionCrafter

#### D4RT — Chuhan Zhang, 谷歌 DeepMind (2025-12-09)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 把拍下的情境变成会动的三维记录只需几秒钟，真实事件因此可以实际地成为可回放 4D 场景的素材，而不再只是实验室里的流程。
- 内容: D4RT 是 Google DeepMind 的一个统一模型：输入一段普通视频，就能给出深度、相机轨迹，以及任意像素在任意时刻的三维位置，把运动中的人和物体作为一个连贯的 4D 场景来追踪。它获得了 CVPR 2026 最佳论文奖；截至 2026 年 10 月，代码和权重仍未公开。
- 实现方式: 编码器-解码器 Transformer 先把整段视频压缩为全局场景表示；轻量解码器再以“像素、源时刻、目标时刻、相机坐标系”为查询，返回该点的三维位置，由同一个模型同时得到深度、追踪与相机估计。
- 参数: 1-min video in ~5 s on one TPU chip · 18–300× faster than prior state of the art (DeepMind)
- 能力维度: 时间响应性, 持久性
- 获奖与认可: CVPR 2026 Best Paper
- 论文: https://arxiv.org/abs/2512.08924 (CVPR 2026)
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/media/D4RT_blog_figure-1-light.mp4
- 图片: https://lh3.googleusercontent.com/ozG6v7VcBOV2eYZ8TnGTAe1Z-7EjkNiBPHxdQEG1wy_F5QwRN_4IJ_jJYMNQiOMHEWyNMZg3tmC00bzGQX0IYfXHMVuoQS6OLptEV-H6CUpIOnWOaQ=w1200-h630-n-nu-rw https://storage.googleapis.com/d4rt_assets/D4RT_capabilities_left.gif
- 项目主页: https://deepmind.google/blog/d4rt-teaching-ai-to-see-the-world-in-four-dimensions/

#### Trace Anything — Xinhang Liu, 字节跳动 Seed (2025-10-15)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 用“每个点去了哪里”来表示动态场景，这种紧凑的 4D 表示可以让生成或拍摄的事件被测量、编辑和回放。
- 内容: 字节跳动 Seed 与香港科技大学提出的模型，把任意视频变成“轨迹场”：一次前向推理即可为每一帧的每个像素预测一条随时间连续变化的三维路径。它可用于运动预测、目标条件下的操控和时空融合；代码采用 Apache-2.0 许可，权重采用 CC BY-NC 许可。
- 实现方式: 前馈网络为每个像素预测 B 样条控制点，从而给出其在任意查询时刻的三维位置；在包括新合成数据平台在内的大规模 4D 数据上训练，无需迭代优化或辅助估计器。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2510.13802 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=J6y5l2E6qjA
- 图片: https://trace-anything.github.io/static/images/teaser.png
- 项目主页: https://trace-anything.github.io/
- 代码: https://github.com/ByteDance-Seed/TraceAnything

#### FreeTimeGS — Yifan Wang, 浙江大学三维视觉组 (2025-06-05)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 4DV.ai 4D 视频背后的已发表方法，把一篇 CVPR 论文直接连接到一种制作媒介。
- 内容: FreeTimeGS 允许高斯在任意时间、任意位置出现并带有各自的运动，从多相机阵列重建快速复杂的动作，实现实时自由视角回放。
- 实现方式: 每个高斯具有时间中心、基于速度的运动函数与时间不透明度，并通过 4D 正则化避免对单帧过拟合。
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2506.05348 (CVPR 2025)
- 视频: https://zju3dv.github.io/freetimegs/demo/demo_f1.mp4
- 图片: https://zju3dv.github.io/freetimegs/img/teaser.jpg
- 项目主页: https://zju3dv.github.io/freetimegs/

#### PhysTwin — Hanxiao Jiang (2025-03-23)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 键盘与手柄动作 → 输出: 高斯泼溅 / 辐射场, 动态三维 / 4D
- 核心想法: 被捕捉的物体保留了物理属性，重建出的场景因此可以被“上手操作”并作出合理反应，而不只是被观看。
- 内容: 哥伦比亚大学与伊利诺伊大学厄巴纳-香槟分校提出的方法：只需几段有人摆弄绳子、布料、毛绒玩具或包裹的视频，就能建立数字孪生；之后人可以用键盘实时推、提、折叠它，并以照片级效果渲染。
- 实现方式: 用弹簧-质点模型表示物理、用生成式形状先验补全看不到的几何、用高斯泼溅表示外观，通过多阶段逆物理优化，从少量物体受操作时的视频中拟合，再以可交互的速度模拟与渲染。
- 能力维度: 行为似真性, 反应性, 持久性
- 论文: https://arxiv.org/abs/2503.17973 (ICCV 2025)
- 视频: https://jianghanxiao.github.io/phystwin-web/src/videos/application_sim/double_zebra.webm
- 项目主页: https://jianghanxiao.github.io/phystwin-web/
- 代码: https://github.com/Jianghanxiao/PhysTwin

#### Video Depth Anything：超长视频的一致深度估计（Video Depth Anything） — 字节跳动 Seed (2025-01-21)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 在数分钟的画面中保持一致的深度，让任何一段录下来的行走画面都能变成粗略的动态三维，是从视频走向带视差空间的低成本途径。
- 内容: Video Depth Anything（字节跳动，CVPR 2025）可把任意长度的普通视频（包括数分钟的无人机或骑行画面）转换为时间上一致、不闪烁的深度视频，并可反投影为运动的点云。代码与权重开源。
- 实现方式: 在 Depth Anything V2 上加入轻量的时空头，用视频深度数据与无标注图像联合训练，并加入时间梯度一致性损失；推理超长视频时采用基于关键帧的分段方式。
- 参数: arbitrarily long videos · temporally consistent relative and metric depth
- 能力维度: 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2501.12375 (CVPR 2025)
- 视频: https://videodepthanything.github.io/videos/long_videos/bicycle_wild_1080_depth-720_x3.mp4
- 图片: https://videodepthanything.github.io/static/images/teaser_video_v2.png
- 项目主页: https://videodepthanything.github.io/
- 代码: https://github.com/DepthAnything/Video-Depth-Anything

#### Stereo4D — Linyi Jin, 谷歌 DeepMind (2024-12-12)
- 类型: 数据集 / 基准 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 大规模的真实三维运动，正是让 4D 生成模型生成合理运动所缺少的训练信号。
- 内容: Stereo4D 从互联网 VR180 立体视频中挖掘数据，构建了一个包含真实世界场景及其稠密三维点轨迹（即物体真实运动方式）的大型数据集。
- 实现方式: 把立体深度、相机位姿与二维轨迹融合并过滤为世界坐标系下的三维轨迹，并以此训练 DUSt3R 变体（DynaDUSt3R）来预测运动。
- 能力维度: 情境多样性, 行为似真性
- 论文: https://arxiv.org/abs/2412.09621 (CVPR 2025)
- 视频: https://stereo4d.github.io/static/videos/pipeline/vr180s-v2_compressed.mp4
- 图片: https://stereo4d.github.io/stereo4d_teaser.jpg
- 项目主页: https://stereo4d.github.io/

#### MegaSaM — Zhengqi Li, 谷歌 DeepMind (2024-12-05)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 可靠的相机与深度估计，是任何 4D 捕捉或视频转世界流程首先需要的。
- 内容: MegaSaM 能从随手拍摄的动态视频中估计准确的相机路径与一致的深度，包括相机几乎不动的手持素材，而这些正是传统 SLAM 与运动恢复结构失效的地方。
- 实现方式: 将 DROID-SLAM 风格的可微 SLAM 与单目深度先验和考虑不确定性的优化相结合，再细化为一致的视频深度。
- 能力维度: 情境可达性, 实验控制
- 获奖与认可: CVPR 2025 Best Paper Honorable Mention
- 论文: https://arxiv.org/abs/2412.04463 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=swigYTCdoiw
- 项目主页: https://mega-sam.github.io/
- 代码: https://github.com/mega-sam/mega-sam

#### BTimer — Hanxue Liang, 英伟达 (2024-12-04)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把 VGGT 类模型的前馈速度带到运动场景中，并能直接用于生成的视频。
- 内容: NVIDIA 的 BTimer 只需一次前向，就能为单目视频中的任意时刻重建完整的三维高斯快照，为运动场景提供子弹时间视角，也适用于视频生成模型的片段。
- 实现方式: Transformer 输入上下文帧与目标时间戳，输出该时刻的像素对齐高斯，采用静态与动态数据的课程式训练。
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2412.03526 (arXiv 2024)
- 视频: https://research.nvidia.com/labs/toronto-ai/bullet-timer/davis_results/tennis_demo.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/bullet-timer/figures/teaser.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/bullet-timer/

#### MonST3R — Junyi Zhang (2024-10-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 说明前馈式几何不必假设世界是静止的。
- 内容: MonST3R 把 DUSt3R 式点图扩展到有运动的视频，直接从单目片段估计逐帧几何、相机轨迹与运动物体掩码。
- 实现方式: 在少量合成动态数据集的混合上微调 DUSt3R，使其预测逐时间步点图，再在时间窗口上做轻量的全局优化。
- 能力维度: 时间响应性, 情境可达性
- 论文: https://arxiv.org/abs/2410.03825 (ICLR 2025)
- 视频: https://monst3r-project.github.io/files/teaser_vid_v2_lowres.mp4
- 图片: https://monst3r-project.github.io/files/teaser_monst3r.png
- 项目主页: https://monst3r-project.github.io/
- 代码: https://github.com/Junyi42/monst3r

#### Shape of Motion：单视频 4D 重建（Shape of Motion） — Qianqian Wang (2024-07-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把 4D 捕捉从相机阵列推向任何人手头已有的素材，同时如实暴露未拍到区域的局限。
- 内容: Shape of Motion 把一段随手拍摄的运动场景手机视频重建为带完整三维轨迹的 4D 高斯，使事件可以从新角度回放。
- 实现方式: 场景运动由一小组共享的 SE(3) 运动基表示，并借助基础模型提供的单目深度与二维轨迹先验进行拟合。
- 能力维度: 情境可达性, 持久性
- 论文: https://arxiv.org/abs/2407.13764 (ICCV 2025)
- 视频: https://shape-of-motion.github.io/static/videos/swing.mp4
- 图片: https://shape-of-motion.github.io/static/images/open_graph.png
- 项目主页: https://shape-of-motion.github.io/
- 代码: https://github.com/vye16/shape-of-motion

#### 时空高斯（Spacetime Gaussians） — Zhan Li (2023-12-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 随时间出现与消失的高斯，比让一组固定高斯变形更能处理火焰、烟雾与遮挡。
- 内容: Spacetime Gaussian Feature Splatting 为每个高斯赋予各自的存续时间、运动与旋转曲线，可实时以极高分辨率回放多视角录制。
- 实现方式: 每个高斯具有时间不透明度、多项式运动与旋转，并结合由小型多层感知机解码的神经泼溅特征，在覆盖不足的区域引导采样新高斯。
- 参数: 8K at 60 fps on RTX 4090, lite model (paper)
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2312.16812 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=_7deTUDRlns
- 图片: https://oppo-us-research.github.io/SpacetimeGaussians-website/static/images/methodv2.png
- 项目主页: https://oppo-us-research.github.io/SpacetimeGaussians-website/
- 代码: https://github.com/oppo-us-research/SpacetimeGaussians

#### 4D 高斯泼溅（4DGS）（4D Gaussian Splatting (4DGS)） — 吴官骏 (2023-10-12)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把录下来的事件（而不仅是地点）当作观众可以绕着走的东西，这项工作是参照点。
- 内容: 4D 高斯泼溅把运动场景表示为一组三维高斯加上一个学习得到的形变场，使录制的动态场景能以自由视角实时回放。
- 实现方式: HexPlane 时空编码器为一个小型多层感知机提供特征，预测每个时间戳下每个高斯的位置、旋转与尺度偏移。
- 参数: 82 fps at 800×800 on RTX 3090 (paper, synthetic scenes)
- 能力维度: 感知真实感, 时间响应性
- 论文: https://arxiv.org/abs/2310.08528 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=_wRbq8KnaVg
- 图片: https://guanjunwu.github.io/4dgs/static/images/pipeline_00.jpg
- 项目主页: https://guanjunwu.github.io/4dgs/
- 代码: https://github.com/hustvl/4DGaussians

#### 动态 3D 高斯（Dynamic 3D Gaussians） — Jonathon Luiten (2023-08-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 追踪随重建一起得到，因此捕捉到的运动可以用来驱动其他内容或与之比较。
- 内容: Dynamic 3D Gaussians 把多相机录制的人物抛接、运动等片段重建为随时间移动的高斯，在从新视角渲染的同时，每个点在整段序列中都被追踪。
- 实现方式: 高斯保持颜色、尺寸与不透明度不变，只在每个时间步移动和旋转，并用局部刚性、旋转相似性与等距约束进行正则。
- 参数: 27-camera studio captures · dense 6-DoF tracking
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2308.09713 (3DV 2024)
- 视频: https://dynamic3dgaussians.github.io/vid_assets/0/juggle.mp4
- 项目主页: https://dynamic3dgaussians.github.io/
- 代码: https://github.com/JonathonLuiten/Dynamic3DGaussians

#### 神经三维视频合成（DyNeRF）（Neural 3D Video Synthesis (DyNeRF)） — Tianye Li, Meta (2021)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D
- 核心想法: 它的多视角厨房录制成了此后所有 4D 高斯方法共用的衡量标准。
- 内容: Meta Reality Labs 的 DyNeRF 把多相机录制的短视频（人在做饭，有火焰与移动的手）重建为辐射场，可以从新的视角、在新的时刻回放。
- 实现方式: 以每帧一个紧凑可学习隐编码为条件的 NeRF，在约 20 台同步相机上用分层关键帧采样与光线重要性采样训练。
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2103.02597 (CVPR 2022)
- 视频: https://neural-3d-video.github.io/resources/video.mp4
- 项目主页: https://neural-3d-video.github.io/
- 代码: https://github.com/facebookresearch/Neural_3D_Video

### 体积视频与远程临场

以三维形式捕捉并传输或回放的人：Beam、体积视频工作室、高斯视频。

#### Open4DGS：开源 4D 高斯泼溅体积视频流程（Open4DGS） — ASU Narrative and Emerging Media Program (2026-11)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把真人体积捕捉从封闭的专业影棚搬到一排消费级相机加免费代码上，小型实验室也能把自己的演员录成 4D 资产。
- 内容: 亚利桑那州立大学叙事与新兴媒体项目发布的开源流程，代码由 Contrast Media Labs 编写：用 GoPro、Sony 运动相机等普通相机阵列拍摄的素材，可以生成真人表演的 4D 高斯泼溅视频，以 60 fps 从任意角度观看。它不需要硬件同步、全局快门的专业阵列，各相机的时间偏移和卷帘快门读出时间都由软件自行估计。
- 实现方式: 共七个阶段：抽帧并按时间码对齐、COLMAP 标定、前景抠像、根据相机对之间的对极光流估计亚帧时间偏移与卷帘快门读出时间的求解器、跨相机与跨时间的点匹配，最后训练动态高斯模型（基于 TRiGS），对快速运动加密关键帧，对长镜头分时间段处理；导出时间轴文件和逐帧 PLY，供 Blender、Unreal Engine 和 WebGL 查看器使用。
- 参数: 60 fps free-viewpoint playback · no hardware genlock · MIT (core) and AGPL-3.0 (training) · tested on Ubuntu 24.04 with an RTX 3090
- 能力维度: 创作可及性, 感知真实感
- 视频: https://open4dgs.asunemlabs.com/static/videos/banner_video.mp4
- 图片: https://open4dgs.asunemlabs.com/static/images/hero-poster.jpg
- 项目主页: https://open4dgs.asunemlabs.com/
- 代码: https://github.com/ASU-NEM-Labs/open4dgs-core

#### 4EVER：用 4D 椭球高效而精确地渲染体积视频（4EVER: Efficient and Exact Rendering for Volumetric Video with 4D Ellipsoids） — Florian Hahlbohm (2026-11-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 头部移动时画面是否稳定，决定了实拍 4D 素材在头显里能不能看下去；这项工作用光栅化器而不是光线追踪器做到了这一点。
- 内容: 不伦瑞克工业大学、维尔茨堡大学与马克斯·普朗克信息学研究所提出的体积视频方法，消除了 4D 高斯泼溅常见的跳变、锯齿和闪烁：实拍的动态场景（包括火焰、烟雾和快速运动）可以实时播放，观看者移动时基元不会突然跳动。代码和查看器已预告。
- 实现方式: 场景用 4D 椭球表示，其时间切片是带柔和 Epanechnikov 边缘、在空间与时间上抗锯齿的三维椭球；光栅化器对每个像素最近的基元做精确积分（包括相互重叠的部分），其余基元按图块内的深度顺序混合；运动内容则用带速度的稠密初始化。
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2611.37956 (arXiv 2026)
- 视频: https://fhahlbohm.github.io/4ever/assets/4ever_video.mp4
- 图片: https://fhahlbohm.github.io/4ever/assets/4ever_og.jpg
- 项目主页: https://fhahlbohm.github.io/4ever

#### RealMe：用极少量拍摄生成沉浸式体积视频（RealMe） — Chenxu Zhou, 浙江大学三维视觉组, 4DV.ai (2026-10-21)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D
- 核心想法: 把拍摄逼真体积演员所需的设备，从影棚球形阵列降到几台相机，让沉浸式研究里预先录制的“同谋者”演员更便宜。
- 内容: 浙江大学与 4DV.ai 提出的方法：把对一个人的稀疏、低分辨率（720p）多视角拍摄，变成可以从新角度观看的 2K 体积视频，面部、头发和衣物细节由视频扩散模型补回。
- 实现方式: 先建立粗略的 4D 表示，从中渲染新视角与裁剪的辅助视频，经 ControlNet、布局感知位置编码和跨视角的分解时空注意力，由高分辨率视频 DiT 增强，再用增强结果重新优化 4D 表示；同时发布 RealVV 多视角数据集。
- 参数: 720p sparse multi-view input → 2K 4D-consistent volumetric video
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2610.30023 (SIGGRAPH Asia 2026)
- 视频: https://raw.githubusercontent.com/cxzhou35/projects/main/realme/assets/videos/demo-held.mp4
- 图片: https://raw.githubusercontent.com/cxzhou35/projects/main/realme/assets/images/teaser.webp
- 项目主页: https://zju3dv.github.io/realme/
- 代码: https://github.com/zju3dv/RealMe

#### Out of the Ashes（灰烬之后）（Out of the Ashes） — Nonny de la Peña, ASU Narrative and Emerging Media Program, 4DV.ai (2026-09)
- 类型: 体验 / 艺术作品 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 高斯泼溅 / 辐射场, 动态三维 / 4D
- 核心想法: 把实拍的三维与四维场景当作证言：观众站在一个已经不存在的真实地点里，听曾经住在那里的人讲述。
- 内容: 一部关于 2025 年 1 月洛杉矶山火的 26 分钟沉浸式纪录片，由 Rory Mitchell 与 Nonny de la Peña 执导：七个片段里，受灾家庭讲述失去与重建，观众则走在火灾后数日内扫描的火场高斯泼溅场景中，其间还有由家庭照片和视频重建的三维场景，以及用 4D 高斯泼溅拍摄的人物。作品在 2026 年 9 月获威尼斯沉浸单元评审团特别奖，并于 2026 年 12 月 3 日入选 2027 年圣丹斯电影节 New Frontier 单元。
- 实现方式: 亚利桑那州立大学叙事与新兴媒体项目的师生和工作人员用四机位装置在火场扫描了一个多星期，并对阿尔塔迪纳 300 多英亩区域做了航拍扫描；泼溅数据经清理后用于 VR，家庭影像被重建为三维的“记忆宫殿”场景，4D 高斯泼溅由 4DV.ai 提供。
- 参数: 26 min · 7 vignettes · 300+ acres scanned from the air
- 能力维度: 情境可达性, 感知真实感
- 获奖与认可: Venice Immersive 2026, Special Jury Prize; Sundance Film Festival 2027, New Frontier
- 视频: https://www.youtube.com/watch?v=RckPMj4_rXM
- 图片: https://www.sundance.org/wp-content/uploads/2026/11/SFF27-New-Frontier-Press-Grid_1920x1080_261124.png
- 项目主页: https://www.sundance.org/blogs/2027-sundance-film-festival-announces-new-frontier-program/

#### PackUV — Aashish Rai (2026-02-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 如果 4D 捕捉只是一叠视频文件，现有的流媒体基础设施就能把录下的人和事件送进头显，而不必另建专用播放系统。
- 内容: PackUV 把 4D 高斯体积视频存成一串打包好的 UV 图像图集，使多相机拍摄的内容可以用普通视频编解码器压缩与传输，并在长达 30 分钟的序列中保持一致。它同时发布了 PackUV-2B 数据集：100 段由 50 台以上同步相机拍摄的序列。
- 实现方式: PackUV-GS 直接在每帧的多尺度 UV 图集中拟合高斯参数，并借助光流引导的动态高斯标注与视频关键帧机制，稳定静态区域、处理大幅运动与遮挡变化。
- 参数: sequences up to 30 min · codec-compatible atlases (e.g. FFV1) · PackUV-2B: 100 sequences, 50+ cameras, 2B frames
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2602.23040 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=tY1J1iRzzow
- 项目主页: https://ivl.cs.brown.edu/packuv

#### A$AP Rocky《HELICOPTER》（4D 捕捉音乐录影带）（A$AP Rocky – HELICOPTER (4D-captured music video)） — Evercoast (2026-01-12)
- 类型: 体验 / 艺术作品 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描 → 输出: 平面视频, 动态三维 / 4D
- 核心想法: 一部面向大众的作品把 4D 捕捉的人当作可以事后“重拍”的素材，说明 4D 媒体的捕捉环节已从演示走进商业制作。
- 内容: A$AP Rocky《HELICOPTER》的官方音乐录影带（2026 年 1 月）由 Evercoast 多相机系统捕捉为 4D 高斯泼溅的表演者合成到各个场景中；Evercoast 称片中几乎所有人物都是用其平台拍摄并生成的。
- 实现方式: 表演者在同步多相机阵列上拍摄（据 Radiancefields.com 报道为 56 台相机），再用 Evercoast 的软件（很可能是其 Cloudbreak 服务）重建为 4D 高斯泼溅序列，由视效团队沿新的虚拟镜头路径渲染。
- 参数: 56-camera rig (reported) · 4D Gaussian splat performers
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=GTRbualP7-A
- 项目主页: https://evercoast.com/

#### Gracia 体积高斯视频（Gracia） — Gracia (2025)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 最早把流式高斯视频送进消费级头显的服务之一（据 Radiancefields.com 报道，2026 年 3 月首次实现 4DGS 流式传输，6 月推出免费的 Apple Vision Pro 应用），因此也能看出文件大小和带宽在哪里限制了可展示的内容。
- 内容: Gracia 把表演者和场景捕捉为 4D 高斯泼溅视频，并流式传输到 Quest、Pico、Apple Vision Pro、桌面和浏览器上的应用中，观众可以绕着录下的时刻走动。
- 实现方式: 多相机捕捉被重建为逐帧泼溅序列，并编码为关键帧加运动增量以便流式传输（据 Radiancefields.com 介绍）；提供 Unity、Unreal 插件与 WebGPU 播放。
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.youtube.com/watch?v=m3ti-mJu0tI
- 图片: https://gracia.ai/images/open-graph/hub.jpg
- 项目主页: https://gracia.ai/

#### VoluMe — Martin de La Gorce, 微软 (2025-07-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 虚拟人（脸 / 身体）, 高斯泼溅 / 辐射场
- 核心想法: 无需相机阵列的三维视频通话，代价是看不到的一侧是预测出来的，而不是拍到的。
- 内容: 微软研究院的 VoluMe 把普通单路网络摄像头画面实时转换为人物的三维高斯重建，使常规视频通话可以从略有不同的角度以三维方式观看。
- 实现方式: 网络以输入帧为条件逐帧预测三维高斯，训练目标是使重建与输入视角完全一致并保持时间稳定。
- 能力维度: 时间响应性, 感知真实感
- 论文: https://arxiv.org/abs/2507.21311 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=xgh46cf4_fw
- 图片: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/07/volume_banner.jpg
- 项目主页: https://www.microsoft.com/en-us/research/publication/volume/

#### 4DV.ai 4D 高斯视频（4DV.ai 4D Gaussian Video） — 4DV.ai (2025-06)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 候补 / 抢先体验
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把 4D 视频当作一种独立媒介：录下的事件变成观众可以站在其中的地方，但目前只能在拍摄棚里完成捕捉。
- 内容: 4DV.ai 用多相机阵列录制场景，并转换为 4D 高斯泼溅视频，可在网页、Quest 或 Vision Pro 查看器中播放，观众可以暂停、环绕并在动作中移动；该公司在 SIGGRAPH 2025 Real-Time Live 上做了现场演示，并在 SIGGRAPH 2026 与 Dell、Radiancefields.com 合作首映了一部 11.5 分钟、全部由 4DGS 构成的影片。
- 实现方式: 基于 FreeTimeGS 的研究路线：高斯随时间被连续追踪，而不是逐帧重建，公司称这能减少闪烁并容忍相机不同步。
- 参数: 70-camera 4K PTZ rig shown at NAB 2026 with OBSBOT · 30–60 Mbps finished stream (reported)
- 能力维度: 感知真实感, 情境可达性
- 获奖与认可: SIGGRAPH 2025 Real-Time Live! Best in Show (as reported by Radiancefields.com); Venice Immersive 2026: three 4DGS projects (per 4DV.ai)
- 论文: https://arxiv.org/abs/2506.05348 (CVPR 2025)
- 视频: https://www.youtube.com/watch?v=M01_By5h8lQ
- 图片: https://framerusercontent.com/images/1JJc7VhziLkne1hdBiux2vfYo.webp
- 项目主页: https://www.4dv.ai/viewer/rocket?nowheel

#### Google Beam 三维视频通话（Google Beam） — 谷歌 (2025-05-20)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 动态三维 / 4D
- 核心想法: 体积式远程临场已经是可以买到的产品，但据报道每台约 2.5 万美元，并且只支持一对一通话。
- 内容: Google Beam 是 Project Starline 的商用后继：AI 模型把多路二维相机画面转换为远端人物的三维渲染，在光场显示屏上呈现，内置于 HP Dimension 显示设备出售。Google 于 2026 年 9 月 23 日表示，Beam 设备已通过 18 家渠道合作伙伴向六个国家（美国、加拿大、英国、法国、德国、日本）的客户发货，并自 2026 年 10 月起可在部分 Industrious 共享办公空间预约使用。
- 实现方式: Google 称其使用六相机阵列与 AI 体积视频模型，在三维光场显示屏上以 60 帧/秒和毫米级头部追踪进行渲染。
- 参数: 6 cameras · 60 fps · 65-inch light-field display (HP Dimension) · 1:1 calls · ~$25,000 per unit (reported)
- 能力维度: 感知真实感, 时间响应性
- 视频: https://www.youtube.com/watch?v=NGPyOHKWLFQ
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Google_Beam_hero.width-1300.png
- 项目主页: https://blog.google/innovation-and-ai/technology/research/google-beam-expansion/
- API 文档: https://beam.google/

#### 时间高斯层级（长时体积视频）（Temporal Gaussian Hierarchy (Long Volumetric Video)） — 徐震, 浙江大学三维视觉组 (2024-12)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 长度决定了一个片段能否成为让人停留其中的场景；这项工作打破了早期 4D 高斯只能持续几秒的限制。
- 内容: 浙江大学的这一方法把几分钟长的多相机人物录制存为一个跨时间段共享的高斯层级结构，使长时体积视频可以实时回放而不耗尽显存。
- 实现方式: 时间树把每个高斯分配到它所需要的时间段范围：静态区域在长时间段内共享，动态区域使用短暂存在的高斯；外观采用轻量的基于高斯的模型。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2412.09608 (SIGGRAPH Asia 2024 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=y7e0YRNNmXw
- 图片: https://zju3dv.github.io/longvolcap/img/teaser.jpg
- 项目主页: https://zju3dv.github.io/longvolcap/

#### Project Starline — 谷歌 (2021-05-18)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 动态三维 / 4D
- 核心想法: 真人尺寸的眼神接触与深度线索，并经过用户测试，使它成为远程社交临场感的参照。
- 内容: Google 的 Project Starline 原型是一个通话隔间：两个人隔着光场显示屏交谈，彼此以真人大小的三维形象出现，实时捕捉并传输。
- 实现方式: 多台彩色与深度相机接入实时融合与压缩流程，头部追踪的裸眼立体显示屏配合空间音频渲染远端的人。
- 能力维度: 感知真实感, 时间响应性
- 论文: https://doi.org/10.1145/3478513.3480490 (SIGGRAPH Asia 2021 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=Q13CishCKXY
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Blog_HERO.width-1300.png
- 项目主页: https://blog.google/technology/research/project-starline/

#### HoloSuite 体积视频套件（HoloSuite (HoloEdit / HoloStream)） — Arcturus (2020)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 动态三维 / 4D, 虚拟人（脸 / 身体）
- 核心想法: 体积捕捉在被放进一段体验之前，需要的正是这样的编辑与交付层。
- 内容: Arcturus HoloSuite 是一套制作工具，用于编辑、压缩体积视频中的人物，并将其流式传输到游戏、AR 与网页播放器中；该公司后来转向基于高斯泼溅的体育赛事回放。
- 实现方式: 对捕捉得到的网格序列进行清理、重定时、重定向（例如头部朝向），并编码为自适应码流，提供 Unity 与 Unreal 插件。
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=T0CjAilUtbM
- 项目主页: https://arcturus.studio/

#### 高质量可流式自由视角视频（High-Quality Streamable Free-Viewpoint Video） — Alvaro Collet, 微软 (2015)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 虚拟人（脸 / 身体）
- 核心想法: 这是高斯视频出现之前的影棚体积视频流程，也是评价高斯视频时的基线。
- 内容: 微软的捕捉舞台系统用一圈同步相机录制表演者，并把他们转换为可流式传输的带纹理三维网格，用于 AR、VR 或电影。
- 实现方式: 多视角 RGB 与红外立体得到点云，再经网格化、为时间一致性进行追踪、纹理映射并压缩以便流式传输。
- 能力维度: 感知真实感, 持久性
- 论文: https://doi.org/10.1145/2766945 (SIGGRAPH 2015 (ACM TOG))
- 视频: https://www.youtube.com/watch?v=_ljYpdGJdoo

### 捕捉应用与泼溅工具

手机与头显捕捉、训练和查看工具：Luma、Polycam、Scaniverse、Postshot、Hyperscape、SuperSplat……

#### Niantic Spatial 场景变体（泼溅重新打光与物体交互）（Niantic Spatial scene variation (splat relighting and object interaction)） — Niantic Spatial (2026-11-10)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 候补 / 抢先体验
- 输入: 多视角拍摄 / 扫描, 场景规格、代码与规则 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 让同一个真实地点在不同光照和家具布局下被重新布置，同时仍可一眼认出是同一处，是系统地改变实验条件的低成本做法。
- 内容: 两项测试功能，把一个扫描得到的高斯泼溅环境变成许多变体：重新打光（2026 年 9 月）可改变泼溅场景的阳光、天空和天气；物体交互（2026-11-10）把可移动物体分离出来，并附上碰撞数据和估计的物理属性，使其能在仿真中被移动或移除。截至 2026 年 11 月，两项功能由 Niantic Spatial Deploy 与 Enterprise 层级客户试用，尚未作为自助 API 提供。
- 实现方式: 重新打光借助对齐网格与预计算辐射传输，重新计算每个高斯的球谐系数；物体交互先识别候选物体，再提取、清理，并把每个物体单独表示，附带碰撞几何与简化的物理属性，导出到 OpenUSD 仿真器。
- 能力维度: 实验控制, 情境多样性, 情境可达性
- 视频: https://storage.googleapis.com/nianticspatial-web-cdn/spatialplatform/uploads/7d35c6e9876e6b5ae11003d529117429bd71fde8.mp4
- 图片: https://storage.googleapis.com/nianticspatial-web-cdn/spatialplatform/uploads/a8a9ac9692c329f7feb86ae3ba46afc5111f6675.png
- 项目主页: https://www.nianticspatial.com/blog/introducing-object-interaction

#### Echo-3 — SpAItial (2026-10-27)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 产品 / 应用, 公开 API
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把重建当作生成来做，用手机快速扫一遍真实房间，就能得到完整、可测量的三维副本，而不是满是空洞的扫描结果。
- 内容: SpAItial 的第三代世界模型可以从几分钟的 iPhone 走查拍摄中重建真实尺度的高斯泼溅场景，并补全拍摄时遗漏的表面，可导出泼溅、网格、深度和平面图。它随 SpAItial iPhone 应用一同发布，2026-11-11 起 API 向所有开发者账户开放；11 月稍晚，API 新增把同一空间最多八次拍摄合并为一个世界的功能，以及返回每一帧重建相机位姿的接口。
- 实现方式: 以拍摄帧（以及可用时的 ARKit 位姿和 LiDAR）为锚点，结合模型学到的真实空间先验：已观察区域按真实尺度重建，未观察区域则以生成方式补全；云端处理耗时 30 分钟到 2 小时。
- 参数: 1–5,000 frames per capture · metric scale · SPZ / SOG / PLY + mesh · 900 credits + 1 per frame (API)
- 能力维度: 感知真实感, 情境可达性, 创作可及性
- 视频: https://img.spaitial.ai/public/echo3-launch.mp4
- 图片: https://spaitial.ai/echo3-wordmark-banner.jpg
- 项目主页: https://spaitial.ai/blog/echo-3-release

#### Volinga：Unreal Engine 中的 4D 高斯泼溅（Volinga 4DGS for Unreal Engine） — Volinga (2026-07-21)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 捕捉到的动态表演可以像其他资产一样在游戏引擎中摆放、打光和安排时序，4D 录像因此能成为人工编排的交互场景中的一个元素。
- 内容: Volinga 在 2026 年 7 月更新了其套件与 Unreal Engine 插件，使 4D 高斯泼溅捕捉能以时间轴资产的形式在 Unreal 中播放：来自 Gracia、Houdini 等工具的逐帧 PLY 序列被打包为一个压缩的 NVOL 文件，由 Unreal 的 Sequencer 驱动，并支持光照交互、裁剪体积与 OCIO 色彩管理。2026 年 11 月，Volinga 宣布并入 Arquimea AI：新许可证销售、续订与免费试用于 2026-12-01 终止，此后不再计划发布新版本，现有许可证的基础支持持续到到期或最迟 2027-12-01。
- 实现方式: Volinga Suite 把成千上万个逐帧 PLY 转换为一个近乎无损的 NVOL 资产；Volinga Renderer 插件（Unreal Engine 5.8，测试版）通过 Sequencer 轨道播放这些帧，每个场景中的 4DGS 资产数量不设上限。
- 参数: Unreal Engine 5.8 · PLY / SPZ / SOG import · NVOL container · free watermarked trial, then subscriptions
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=OQwaF0ihjH4
- 项目主页: https://volinga.ai/

#### Houdini 22 高斯泼溅（Houdini 22 Gaussian Splats） — SideFX (2026-06-22)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 高斯泼溅不再只是一种查看格式，而成为与网格、骨骼绑定和仿真处在同一条专业管线中的可编辑素材。
- 内容: Houdini 22 于 2026 年 6 月 22 日在 SideFX 伦敦发布会上公布，把高斯泼溅变成生产级数据类型：采集数据可以在渲染农场上训练并清理，泼溅可以用标准变形工具绑定和制作动画，或由仿真驱动，可以用 SideFX Labs 的原型工具重新打光，进行合成，还能直接从 Karma 渲染结果生成。Houdini 21 对泼溅只支持只读的查看与渲染。
- 实现方式: 泼溅被当作带属性的点来处理，因此 Bone Deform、Surface Deform 等现有节点无需修改即可作用于泼溅；PDG/TOPs 把泼溅训练分发到多台机器，Copernicus 把泼溅光栅化为颜色与深度用于合成，Karma 相机阵列则无需相机位姿估计就能把渲染出的场景转成泼溅。
- 能力维度: 创作可及性, 实验控制
- 视频: https://media.sidefx.com/uploads/products/whatsnew_h22/images/gsplats/houdini_generated_gsplats.mp4
- 图片: https://media.sidefx.com/uploads/products/banners/h22_banner.png
- 项目主页: https://www.sidefx.com/products/whats-new-in-h22/gaussian-splats/

#### Meta Horizon Hyperscape 空间捕捉（Meta Horizon Hyperscape Capture） — Meta (2025-09-17)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 透视画面与实时环境, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 由头显本身完成捕捉，让任何房间都能变成可重返的 VR 场景；但复制品是静态的，处理在 Meta 服务器上进行，而 2026 年移除分享功能也说明测试版平台可能在研究进行中迅速改变。
- 内容: Hyperscape Capture 让 Meta Quest 3 或 3S 用户戴着头显环顾房间几分钟即可完成扫描，随后 Meta 的服务器构建一个照片级的高斯泼溅复制品，可在头显中重新进入。Meta 于 2025 年 11 月 20 日加入链接分享（每个实例最多 8 人），又在 2026 年 5 月 12 日移除了分享功能；如今世界只能在 Capture（Beta）应用中“仅查看”。
- 实现方式: 在一次完成的引导式扫描中由头显相机录制；云端处理（据 Meta 帮助页最长 8 小时）生成高斯泼溅，现由 Capture 应用在设备端渲染。
- 参数: Quest 3 / 3S · scan in minutes · processing up to 8 h (Meta help page)
- 能力维度: 情境可达性, 创作可及性
- 视频: https://www.youtube.com/watch?v=zJ4pjwIPiRk
- 项目主页: https://www.meta.com/help/quest/1088536553019177/

#### Spark — World Labs (2025-06-02)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 让捕捉或生成的泼溅世界可以包上网页交互，这是把它们呈现给研究参与者的最省成本的途径。
- 内容: Spark 是 World Labs 面向 three.js 的开源高斯泼溅渲染器；Spark 2.0（2026 年 4 月）可把超过 1 亿个泼溅的世界流式加载进普通网页。2026 年 9 月 28 日，AMD 同意收购 World Labs（收购已于 2026-11-16 完成）；Spark 仍采用 MIT 许可证。
- 实现方式: 一个 three.js 渲染器，具备 GPU 排序、细节层次与流式加载，并支持可编程的逐泼溅效果用于编辑与动画。
- 参数: 100M+ splats streamed in the browser (Spark 2.0)
- 能力维度: 创作可及性, 情境可达性
- 视频: https://www.youtube.com/watch?v=BpzKZnV0MQc
- 图片: https://sparkjs.dev/static/images/logo-hero.png
- 项目主页: https://sparkjs.dev/
- 代码: https://github.com/sparkjsdev/spark

#### Postshot — Jawset (2024)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 本地训练让实验室能掌控数据与版本，这是云端捕捉应用做不到的。
- 内容: Jawset Postshot 是一款 Windows 桌面应用，在本地 NVIDIA GPU 上从视频或照片训练高斯泼溅与辐射场，提供实时预览、编辑以及 After Effects 和 Unreal 插件。
- 实现方式: 相机追踪与泼溅优化都在本地运行，并提供渐进式预览；当前版本线为 v1.1（2026 年 5 月）。
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=u-EOH3NRFSU
- 项目主页: https://www.jawset.com/

#### Varjo Teleport（Teleport by Varjo） — Varjo (2024-06-18)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 把真实场地的捕捉与专业 XR 培训和可视化连接起来。
- 内容: Teleport 是 Varjo 的云服务，把真实地点的手机扫描或 360° 相机素材转换为高斯泼溅场景，可在网页、VR 头显或游戏引擎中探索。
- 实现方式: 上传的素材在云端重建为泼溅，后续版本加入了大范围捕捉与 360° 视频自动转换。
- 能力维度: 情境可达性, 创作可及性
- 视频: https://www.youtube.com/watch?v=15GCm6NlIj4
- 图片: https://cdn.prod.website-files.com/6708c29d4750b8ec6dcacff9/674083c9edee9798111729ae_Teleport%20OG.png
- 项目主页: https://get.teleport.varjo.com/

#### Scaniverse — Niantic Spatial (2024-03-20)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 在设备端处理让原始素材留在本地，在捕捉真实空间时这可能关系到伦理审查。
- 内容: Scaniverse 直接在手机上训练高斯泼溅，绕物体或地点走一圈，几分钟内就能得到可查看的泼溅，无需上传；2026 年它已成为 Niantic Spatial 捕捉服务的一部分。
- 实现方式: 手机视频与 ARKit/ARCore 位姿输入设备端的高斯优化，扫描结果可共享到 Niantic Spatial 的地图与重建服务。
- 能力维度: 创作可及性, 时间响应性
- 视频: https://www.youtube.com/watch?v=Arrr6ezwJ_4
- 项目主页: https://www.nianticspatial.com/products/capture

#### SuperSplat — PlayCanvas (2023-10)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 捕捉得到的泼溅通常在这里被清理与分享，因此它是大多数捕捉流程的一部分。
- 内容: SuperSplat 是 PlayCanvas 推出的免费开源浏览器高斯泼溅编辑器及托管网站，用于清理、裁剪、合并和发布泼溅场景；3.0 版（2026 年 9 月）基于 WebGPU 重建，3.9 版（2026-11-17）可把 GSAF 格式的 4D 泼溅文件载入为时间轴序列。
- 实现方式: 基于 PlayCanvas 引擎的网页应用，用选择工具编辑 PLY/SOG 泼溅，并导出供查看器与引擎使用的压缩格式。
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=7B0KdoJCUK8
- 图片: https://superspl.at/header.webp
- 项目主页: https://superspl.at/
- 代码: https://github.com/playcanvas/supersplat

#### Polycam 高斯泼溅（Polycam Gaussian Splatting） — Polycam (2023-09-28)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 把泼溅捕捉放进人们已经在用的摄影测量与 LiDAR 扫描应用里。
- 内容: Polycam 是一款广泛使用的手机与网页三维扫描应用，加入了高斯泼溅处理，上传的照片或视频会变成可在浏览器中高帧率观看的泼溅场景。
- 实现方式: 照片或视频在云端处理为三维高斯，同时提供网格与点云输出，支持浏览器内编辑和导出。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=m2j8EF6N2G8
- 项目主页: https://poly.cam/tools/gaussian-splatting

#### Luma 三维捕捉（Luma 3D Capture） — Luma AI (2022)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 视频, 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 在大多数人听说 NeRF 之前，就把辐射场捕捉带到了普通手机上。
- 内容: Luma 的手机应用引导用户拍摄物体或地点，并返回 NeRF 结果，后来改为可嵌入网页或导出到游戏引擎的高斯泼溅“交互场景”。
- 实现方式: 引导式拍摄界面采集围绕主体的视频，由云端重建训练 NeRF 或三维高斯场景，并提供网格与 Unreal 等工具的导出。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=JXb_a3ZIGnI
- 项目主页: https://lumalabs.ai/

#### Nerfstudio — Matthew Tancik (2022)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 高斯泼溅 / 辐射场
- 核心想法: 共享、有版本的代码库，让重建中的各种选择可以在不同实验室之间被报告和复现。
- 内容: Nerfstudio 是一个开源框架与网页查看器，可用自己的捕捉数据训练并比较辐射场与高斯泼溅（通过 gsplat）。
- 实现方式: 模块化的 PyTorch 组件（数据解析、采样器、场、渲染器），内置 Nerfacto 与 Splatfacto 方法和浏览器查看器。
- 能力维度: 实验控制, 创作可及性
- 论文: https://arxiv.org/abs/2302.04264 (SIGGRAPH 2023)
- 视频: https://www.youtube.com/watch?v=nSFsugarWzk
- 图片: https://assets.nerf.studio/opg.png
- 项目主页: https://docs.nerf.studio/
- 代码: https://github.com/nerfstudio-project/nerfstudio

### 4D 物体生成

由文字、单张图像或视频生成会动的三维物体与角色，以动态高斯或变形网格表示：DreamGaussian4D、L4GM、SV4D……

#### 4DAnyone 单目视频生成 4D 人体（4DAnyone） — Yudong Jin, 蚂蚁灵波科技 (2026-08-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场, 虚拟人（脸 / 身体）
- 核心想法: 一台相机即可得到可自由换视角的人物：缺失的视角靠生成而非拍摄，省去了体积视频的多机位采集环节。
- 内容: 4DAnyone 能把一段随手拍摄的人物单目视频（无需标定、无需绑定骨骼）变成可从任意视角回放的 4D 高斯人体。代码与模型以 Apache-2.0 开源。
- 实现方式: 相机可控的视频扩散模型生成数十路一致的新视角视频，采用“参考上下文打包”（固定长度的参考上下文）与“目标上下文路由”（去噪过程中轮换视角分组），再用 4D 高斯泼溅拟合；训练数据混合了游戏引擎数据集 MVGameHuman、光场舞台数据与真实视频。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2608.20335 (SIGGRAPH Asia 2026)
- 视频: https://4danyone.github.io/assets/videos/teaser.mp4
- 图片: https://4danyone.github.io/assets/images/social-card.jpg
- 项目主页: https://4danyone.github.io/
- 代码: https://github.com/ant-research/4DAnyone

#### Lift4D 野外单目视频 4D 重建与补全（Lift4D） — Yehonathan Litman (2026-06-22)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 生成式先验弥补了单个相机所见与完整 4D 物体之间的差距，这是把真实运动物体带进三维场景所需的一步。
- 内容: Lift4D 把一段随手拍摄的形变动物或物体单目视频变成完整的运动三维高斯模型，并补全相机从未拍到的那一侧。
- 实现方式: 通过因果潜变量条件改造单视角三维重建模型，得到时间上一致的逐帧形状，用来初始化可形变三维高斯；再在遮挡感知的优化中对照视频细化，并用视角条件扩散先验补全未见区域。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2606.23688 (SIGGRAPH Asia 2026)
- 视频: https://lift4d.github.io/static/videos/teaser_wide.mp4
- 项目主页: https://lift4d.github.io/
- 代码: https://github.com/yehonathanlitman/Lift4D

#### NeuROK 生成式 4D 神经物体运动学（NeuROK） — Chen Geng (2026-05-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 键盘与手柄动作 → 输出: 动态三维 / 4D
- 核心想法: 扫描下来的房间也能“摸得着”：物体被作用时会合理地弯曲、晃动，而不必为每件物体手工搭建物理装置。
- 内容: 斯坦福大学的模型：把静态三维物体（包括用智能手机扫描的物体）变成可交互的 4D 资产，在给定的初始物理条件下产生合理的形变，不需要物理标注，也不对物体类别做结构假设；演示中，扫描得到的办公室和厨房里的物体都能对交互做出反应。
- 实现方式: 在大规模整理的 4D 数据集上训练 Transformer 编码—解码器，学习物体所有可能形变状态的潜空间，以及从潜变量到形变形状的解码器；随后从拉格朗日力学出发，在这一低维潜空间中以常微分方程求解来模拟动力学。
- 能力维度: 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2605.30347 (CVPR 2026)
- 视频: https://chen-geng.com/neurok/static/videos/demos/office2.mp4
- 图片: https://chen-geng.com/neurok/static/og-card.jpg
- 项目主页: https://chen-geng.com/neurok

#### R-DMesh 视频引导的三维动画（R-DMesh） — Zijie Wu, 腾讯混元 (2026-05-13)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 网格 / 三维资产
- 核心想法: 视频成为任意三维资产的动作控制手柄：先拍摄或生成动作，再迁移到网格上。
- 内容: 腾讯混元的 R-DMesh 能让用户提供的静态三维网格跟随参考视频中的动作运动，即使网格的初始姿态与视频首帧不一致也能对齐。代码与权重已于 2026 年 5 月发布。
- 实现方式: VAE 把输入分解为基础网格、相对运动轨迹以及一个学习得到的“校正跳变”偏移，先把网格移到视频的起始姿态；再由以预训练视频潜变量为条件的整流流扩散 Transformer 生成运动，训练数据为包含 50 多万条动态网格序列的 Video-RDMesh。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2605.13838 (SIGGRAPH 2026)
- 视频: https://www.youtube.com/watch?v=xBrMjPnH3_w
- 图片: https://r-dmesh.github.io/assets/pipeline.png
- 项目主页: https://r-dmesh.github.io/
- 代码: https://github.com/Tencent-Hunyuan/R-DMesh

#### ActionMesh 动画三维网格生成（ActionMesh） — Remy Sabathier, Meta (2026-01-22)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示, 图像 → 输出: 动态三维 / 4D, 网格 / 三维资产
- 核心想法: 生成的 4D 结果以普通动画网格的形式在大约一分钟内交付，正是游戏引擎与 XR 工具早已在用的格式。
- 内容: Meta 的 ActionMesh 能把一段短视频、一张图像或一句文字（也可以是一个三维网格加一句动作描述）变成拓扑固定的动画三维网格，可以贴图、重定向并导入常规三维软件。代码、权重和 Hugging Face 演示均以 Meta 的许可证公开。
- 实现方式: “时序三维扩散”：在现有三维扩散模型上加入时间轴，生成逐帧形状的同步潜变量，再由时序三维自编码器把它们转换为同一参考网格的形变，得到无需骨骼、拓扑一致的动画。
- 参数: ≈45–75 s per animation on one H100 (developer figures) · 12 GB VRAM low-RAM mode · ActionBench: 128 video–animated point-cloud pairs
- 能力维度: 创作可及性, 时间响应性, 持久性
- 论文: https://arxiv.org/abs/2601.16148 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=Uc_CL_D8KiU
- 图片: https://remysabathier.github.io/actionmesh/videos/thumbnail/actionmesh.gif
- 项目主页: https://remysabathier.github.io/actionmesh/
- 代码: https://github.com/facebookresearch/actionmesh

#### Motion 3-to-4 由三维动作重建实现 4D 合成（Motion 3-to-4） — Hongyuan Chen (2026-01-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 网格 / 三维资产
- 核心想法: 把“物体是什么”和“它怎么动”分开，任何一段动作视频都能拿来驱动给定的三维资产。
- 内容: 西湖大学的前馈模型：输入一段运动物体的单目视频（可选再加一个该物体的三维网格），输出动画网格；它只生成或读取一次形状，再逐帧重建顶点运动，因此从任何角度看几何都保持一致。代码已公开。
- 实现方式: 把 4D 合成拆分为静态三维形状生成与动作重建：在标准参考网格上，用紧凑的动作潜变量预测逐帧顶点轨迹，逐帧 Transformer 可处理不同长度的序列。
- 能力维度: 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2601.14253 (CVPR 2026)
- 视频: https://motion3-to-4.github.io/static/videos/animation/fox.mp4
- 图片: https://motion3-to-4.github.io/static/images/motion324.png
- 项目主页: https://motion3-to-4.github.io/
- 代码: https://github.com/Inception3D/Motion324

#### SS4D 基于结构化时空潜变量的原生 4D 生成（SS4D） — Zhibing Li, 上海人工智能实验室 (2025-12-16)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 手机拍下的运动物体视频，经一次模型推理就能变成可从任意角度观看的 4D 资产，不必再为每个物体花数小时优化。
- 内容: 香港中文大学与上海人工智能实验室的原生 4D 生成模型：把一段运动物体的单目视频直接转换为动态三维物体；它直接在 4D 数据上训练，而不是针对每个物体去优化三维或视频模型。代码与权重以 MIT 许可证开放。
- 实现方式: 在预训练的单图生三维生成器上加入结构化时空潜变量：专门的时间层跨帧推理，分解式 4D 卷积与时间下采样压缩长序列，训练策略增强对遮挡的鲁棒性。
- 参数: MIT code and weights
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2512.14284 (SIGGRAPH Asia 2025 (ACM TOG))
- 视频: https://lizb6626.github.io/SS4D/static/videos/ss4d_demo_video.mp4
- 图片: https://lizb6626.github.io/SS4D/static/images/overview.png
- 项目主页: https://lizb6626.github.io/SS4D/
- 代码: https://github.com/Lizb6626/SS4D

#### ShapeGen4D 从视频生成高质量 4D 形状（ShapeGen4D） — Jiraphon Yenphraphai, Snap Inc. (2025-10-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 网格 / 三维资产
- 核心想法: 会拉伸、分裂或合并的物体也能从视频提升为 4D，而这些正是骨骼动画应付不了的情形。
- 内容: Snap Research（与普渡大学、阿卜杜拉国王科技大学合作）的模型：从单目视频端到端生成带纹理的网格序列，能捕捉非刚性运动、体积变化乃至拓扑变化，无需逐帧优化。截至 2026 年 10 月未公开代码。
- 实现方式: 在大型预训练三维生成器上加入覆盖全部帧的时间注意力、时间感知的点采样与 4D 潜变量锚定，以保持几何和纹理一致，并在各帧之间共享噪声以提高稳定性。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2510.06208 (ICLR 2026)
- 视频: https://shapegen4d.github.io/assets/teaser5.mp4
- 图片: https://shapegen4d.github.io/assets/method_v4.jpg
- 项目主页: https://shapegen4d.github.io/

#### 高斯变化场扩散（GVFDiffusion）视频生成 4D（Gaussian Variation Field Diffusion (GVFDiffusion)） — Bowen Zhang, 微软 (2025-07-31)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 原生 4D 扩散模型：生成发生在压缩后的三维高斯动画空间中，而不是为每个物体蒸馏视频模型。
- 内容: 把一段物体运动的单目视频（例如一个奔跑的角色）变成可从各个方向观看的动画三维高斯物体；也能按照视频为现有三维模型添加动画。
- 实现方式: 4DMesh-to-GS 变化场 VAE 把 Objaverse 动画物体的规范高斯及其逐帧变化编码为紧凑潜变量，再由以输入视频和规范高斯为条件的时序扩散 Transformer 生成这些潜变量。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2507.23785 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=u1SzuKIYAsE
- 图片: https://gvfdiffusion.github.io/static/images/Pipeline.jpg
- 项目主页: https://gvfdiffusion.github.io/
- 代码: https://github.com/ForeverFancy/GVFDiffusion

#### AnimateAnyMesh 文本驱动的网格动画（AnimateAnyMesh） — Zijie Wu (2025-06-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动态三维 / 4D, 网格 / 三维资产
- 核心想法: 网格动画变成“输入提示、等几秒”的一步，让生成场景中的动态道具可以低成本地变换。
- 内容: AnimateAnyMesh 能在几秒内根据文字提示为任意三维网格生成动画（例如让一条龙扇动翅膀），无需绑定骨骼，也无需逐物体优化。
- 实现方式: DyMeshVAE 把动态网格序列压缩为潜在轨迹并保留局部拓扑，再由整流流模型根据文字生成这些潜变量；训练数据为 DyMesh 数据集，作者称其包含 400 多万条带文字标注的动态网格序列。
- 参数: a few seconds per animation (developer claim) · arbitrary mesh topology
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2506.09982 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=q8xH9B0S4y0
- 图片: https://animateanymesh.github.io/AnimateAnyMesh/img/AnimateAnyMesh.png
- 项目主页: https://animateanymesh.github.io/AnimateAnyMesh/
- 代码: https://github.com/JarrentWu1031/AnimateAnyMesh

#### SV4D 2.0 — Stability AI (2025-03-20)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 平面视频
- 核心想法: 说明开放权重的物体级 4D 路线正走向可用的动画资产。
- 内容: SV4D 2.0 改进了 Stability AI 的视频到 4D 模型，生成的多视角视频更清晰、更一致，在大幅运动下也更稳定，并可被优化为 4D 资产。
- 实现方式: 融合三维注意力与帧注意力且不再依赖参考多视角，使用更多更干净的动画训练数据，并采用由 3D 到 4D 的渐进训练来提升一致性，输出再经两阶段 4D 优化细化。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2503.16396 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=dtqj-s50ynU
- 项目主页: https://sv4d20.github.io/
- 代码: https://github.com/Stability-AI/generative-models

#### Stable Video 4D（SV4D）（Stable Video 4D (SV4D)） — Stability AI (2024-07-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 平面视频
- 核心想法: 一个开放权重的多视角视频模型，实验室可以本地运行并锁定版本，用于物体级 4D 内容。
- 内容: Stability AI 的 SV4D 输入一段物体视频，生成围绕该物体的、彼此一致的新视角视频，再据此拟合动态三维表示。
- 实现方式: 在 Stable Video Diffusion 上加入视角注意力与帧注意力，联合去噪“视角 × 帧”网格，输出用于监督动态 NeRF。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2407.17470 (arXiv 2024)
- 视频: https://www.youtube.com/watch?v=RBP8vdAWTgk
- 项目主页: https://sv4d.github.io/
- 代码: https://github.com/Stability-AI/generative-models

#### Animate3D 为任意三维模型生成动画（Animate3D） — Yanqin Jiang (2024-07-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把 4D 生成当作给现有资产添加动画的一道工序，而不是从零生成新物体。
- 内容: Animate3D 以现有的静态三维模型和一句文字提示为输入，让模型动起来，并在各个视角下保持外观与形状一致。
- 实现方式: 以静态物体的多视角渲染为条件、在新建的多视角视频数据集 MV-Video 上训练的多视角视频扩散模型（MV-VDM）生成一致的运动；先从这些视频中重建运动，再用 4D 分数蒸馏细化。
- 能力维度: 创作可及性, 持久性
- 论文: https://arxiv.org/abs/2407.11398 (NeurIPS 2024)
- 视频: https://www.youtube.com/watch?v=qkaeeGzLnY8
- 项目主页: https://animate3d.github.io/
- 代码: https://github.com/yanqinJiang/Animate3D

#### L4GM — Jiawei Ren, 英伟达 (2024-06-14)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把 4D 物体生成变成一次前向，快到可以嵌入交互式工具之中。
- 内容: NVIDIA 的 L4GM（大型 4D 高斯重建模型）能在约一秒内把物体的单视角视频变成带动画的三维高斯物体。
- 实现方式: 在多视角 LGM 骨干上加入时间自注意力，用 Objaverse 动画物体的渲染数据训练，并配合插帧模型提高帧率。
- 参数: about 1 s per video (paper)
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2406.10324 (NeurIPS 2024)
- 视频: https://research.nvidia.com/labs/toronto-ai/l4gm/assets/4d_scenes/regular_assets/w_interp_000000.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/l4gm/assets/figures/framework_largertext.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/l4gm/
- 代码: https://github.com/nv-tlabs/L4GM-official

#### PhysDreamer 基于物理的三维物体交互（PhysDreamer） — Tianyuan Zhang, Hong-Xing (Koven) Yu (2024-04-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 键盘与手柄动作 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把视频模型当作物理属性的来源，使生成的运动成为人的动作的后果，而不是一段固定的片段。
- 内容: PhysDreamer 让一个捕捉得到的三维物体（例如花或盆栽）在被戳、被拉时作出物理响应：它会摇摆、弯曲再弹回，这种动态是从视频生成模型中学来的。
- 实现方式: 先用视频生成模型让静态三维高斯物体的渲染图动起来，再优化空间变化的材料场（杨氏模量），使可微物质点法（MPM）仿真与该视频一致，之后即可仿真新的外力；真实感通过用户研究评估。
- 能力维度: 反应性, 行为似真性
- 论文: https://arxiv.org/abs/2404.13026 (ECCV 2024)
- 视频: https://physdreamer.github.io/assets/videos/teaser_videos/teaser_video_morph.mp4
- 图片: https://physdreamer.github.io/assets/thumbnails/red_rose.png
- 项目主页: https://physdreamer.github.io/
- 代码: https://github.com/a1600012888/PhysDreamer

#### DreamGaussian4D — Jiawei Ren (2023-12-28)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 把 4D 物体生成缩短到几分钟，并变成游戏引擎能加载的格式。
- 内容: DreamGaussian4D 以参考视频驱动，由单张图像生成的三维高斯物体动起来，并导出为带动画的网格，耗时几分钟而非几小时。
- 实现方式: DreamGaussianHD 生成的静态高斯物体由 HexPlane 形变网络变形，以拟合图生视频得到的驱动片段，再通过视频到视频的纹理优化细化。
- 能力维度: 创作可及性, 时间响应性
- 论文: https://arxiv.org/abs/2312.17142 (arXiv 2023)
- 视频: https://jiawei-ren.github.io/projects/dreamgaussian4d/videos/teaser.mp4
- 项目主页: https://jiawei-ren.github.io/projects/dreamgaussian4d/
- 代码: https://github.com/jiawei-ren/dreamgaussian4d

#### Align Your Gaussians 动态高斯文本生成 4D（Align Your Gaussians (AYG)） — Huan Ling, 英伟达 (2023-12-21)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 高斯表示的 4D 内容可以像片段一样组合：分别生成的运动物体可以放进同一个场景。
- 内容: 英伟达的 Align Your Gaussians 把文字提示变成由运动高斯组成的动画三维物体，还能把多段动画串联、组合成包含多个角色的更长场景。
- 实现方式: 以带形变场的动态三维高斯为表示，用文生图、多视角与文生视频模型（VideoLDM）的组合分数蒸馏进行优化，对高斯运动加入正则，并以自回归方式延长序列。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2312.13763 (CVPR 2024)
- 视频: https://research.nvidia.com/labs/toronto-ai/AlignYourGaussians/assets/4d_scenes/christmas_composed.mp4
- 图片: https://research.nvidia.com/labs/toronto-ai/AlignYourGaussians/assets/figures/ayg_paper_preview.png
- 项目主页: https://research.nvidia.com/labs/toronto-ai/AlignYourGaussians/

#### 4D-fy 文本生成 4D（4D-fy） — Sherwin Bahmani (2023-11-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 动态三维 / 4D
- 核心想法: 文本到 4D 需要同时向多个“老师”学习：图像模型管外观，多视角模型管形状，视频模型管运动。
- 内容: 4D-fy 能根据一句文字提示生成一段会动的三维场景（例如一只开车的熊），在播放时可以从任意角度观看。
- 实现方式: 以多分辨率哈希编码的 4D 辐射场为表示，针对每个提示用“混合分数蒸馏”优化，交替使用文生图、三维感知多视角与文生视频扩散模型的梯度。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2311.17984 (CVPR 2024)
- 视频: https://sherwinbahmani.github.io/4dfy/data/videos/ours/a_bear_driving_a_car.mp4
- 图片: https://sherwinbahmani.github.io/4dfy/data/method.png
- 项目主页: https://sherwinbahmani.github.io/4dfy/
- 代码: https://github.com/sherwinbahmani/4dfy

#### Consistent4D 由单目视频生成一致的 360° 动态物体（Consistent4D） — Yanqin Jiang (2023-11-06)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 动态三维 / 4D
- 核心想法: 把动态捕捉变成生成问题：不需要相机阵列或标定，一段手持视频就能得到可以绕着看的运动物体。
- 内容: Consistent4D 以一段未标定的运动物体视频为输入（例如手机拍摄的片段或动画电影的一段），生成可在运动中从任意角度观看的 360° 动态三维版本。它是视频到 4D 生成的早期参照，其评测集作为 Consistent4D 基准被后来的 4D 生成方法广泛使用。
- 实现方式: 以物体级三维感知图像扩散模型作为主要监督来优化级联动态神经辐射场（Cascade DyNeRF），并用基于插帧的一致性损失把渲染帧与预训练视频插帧模型生成的帧进行比对；之后训练的视频增强器再对渲染结果做精修。
- 能力维度: 持久性, 创作可及性
- 论文: https://arxiv.org/abs/2311.02848 (ICLR 2024)
- 视频: https://consistent4d.github.io/teaser/unified_2.mp4
- 图片: https://consistent4d.github.io/images/pipeline.svg
- 项目主页: https://consistent4d.github.io/
- 代码: https://github.com/yanqinJiang/Consistent4D

#### MAV3D 文本生成 4D 动态场景（MAV3D (Make-A-Video3D)） — Uriel Singer, Meta (2023-01-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 图像 → 输出: 动态三维 / 4D
- 核心想法: 第一个文本到 4D 系统，确立了“从视频模型借用运动”的范式。
- 内容: Meta 的 MAV3D 仅凭文字提示就能生成短小的动态三维场景（例如可从任意角度观看的动画柯基），方法是蒸馏一个文生视频模型。
- 实现方式: 用 Make-A-Video 的分数蒸馏优化一个 HexPlane 动态 NeRF，采用由静态到动态的训练日程并进行超分辨率微调。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2301.11280 (ICML 2023)
- 视频: https://make-a-video3d.github.io/assets/rotating_grid.mp4
- 图片: https://make-a-video3d.github.io/assets/images/teaser.png
- 项目主页: https://make-a-video3d.github.io/

### 4D 场景与世界生成

借助视频先验生成或补全的运动场景与世界，可随时间推移从新视角观看：CAT4D、4Real、4DNeX、BulletGen……

#### Plan4D：可规划的生成式 4D 世界（Plan4D: Generative Plannable 4D Worlds） — Hangwei Zhang (2026-11-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 平面视频, 动态三维 / 4D
- 核心想法: 自带几何的未来预测，不只可以观看，还可以测量并在其中做规划。
- 内容: 南洋理工大学与阿里巴巴高德提出的生成式 4D 世界模型（NeurIPS 2026）：给定观察到的场景和一条文字描述的动作，它在预测未来视频的同时给出稠密几何，即深度、相机位姿、点云和场景流，因此预测出的未来不仅能看，还能在三维中检查。
- 实现方式: 通过模型拼接把重建模型 Depth Anything 3 与视频生成模型 LongCat-Video 耦合起来，并增加一个预测场景流的 DPT 头；之所以借用两者的先验，是因为同时带有动作与稠密 4D 标注的数据很少。
- 能力维度: 行为似真性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2611.26516 (NeurIPS 2026)
- 视频: https://fogradio.github.io/plan4d-project/results/teaser-future-20261015/dynamic-grid-4d-only-20261017/plan4d-future-teaser.mp4
- 图片: https://fogradio.github.io/plan4d-project/results/teaser-future-20261015/dynamic-grid-4d-only-20261017/plan4d-future-teaser-poster.webp
- 项目主页: https://fogradio.github.io/plan4d-project/

#### DyCraft — Jeff Tan (2026-10-29)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究, 开源权重 / 代码
- 输入: 文字提示 → 输出: 动态三维 / 4D, 三维场景 / 世界, 动作 / 动画
- 核心想法: 用分镜把长动画拆成可检查的步骤，使三维场景中生成的事件可以被编排、检查和回放，而不是全凭运气。
- 内容: 斯坦福大学与剑桥大学提出的智能体系统：编程智能体根据文字提示，在 Blender 中创作长达一分钟的三维动画场景，例如人形机器人炒鸡蛋、搬运工抬钢琴上楼。在 24 个长时程任务上，它产生的穿模和悬空物体远少于普通 GPT-6 编程智能体，在两两比较中超过 70% 的情况下被人类评分者选中。
- 实现方式: 智能体先把提示扩展为计划并搭建静态场景，再制作关键姿态的三维分镜（每帧都是可单独验证的静态场景），然后用专门的动作工具在经过验证的起止状态之间编写运动，全部以可执行的 Blender 代码实现。
- 能力维度: 行为似真性, 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2610.40754 (arXiv 2026)
- 视频: https://dy-craft.github.io/teaser/dycraft_teaser.mp4
- 图片: https://dy-craft.github.io/teaser/dycraft_teaser.jpg
- 项目主页: https://dy-craft.github.io/

#### OuroWorld 让三维世界变成循环动态照片（OuroWorld） — You-Zhe Xie, Alaya Lab (2026-10-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 让静止的生成世界“活”起来的低成本办法：无缝循环的环境运动给场景加入时间，而不需要完整的世界模型。
- 内容: OuroWorld 以一个静态三维高斯世界（例如由 Marble 或 Lyra 2.0 生成的世界）为输入，让它变成无限循环的三维动态照片：水流动、植物摇曳、光线变化，可从任意位置观看。
- 实现方式: 视觉语言模型推断合理的动态并引导视频模型生成参考视频，再提升并补全为多视角视频；随后拟合一个对不一致具有鲁棒性的周期性 4D 高斯模型，其傅里叶级数形变场保证循环，锚定参考视角的漂移场吸收视角间的不一致。
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2610.12461 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=QCJ4u7f3K-8
- 图片: https://ouroworld.userwei.com/og.jpg
- 项目主页: https://ouroworld.userwei.com/
- 代码: https://github.com/youzhe0305/OuroWorld

#### GS-Agent 以生成式仿真构建 4D 物理世界（GS-Agent） — Hongxin Zhang (2026-07-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 它不是去预测世界“看起来”该是什么样，而是搭建一个遵守物理规律、改一个参数就能重跑的世界，这正是实验所需要的。
- 内容: 麻省大学阿默斯特分校与 Genesis AI 的多智能体系统：根据一段文字描述，为物理仿真器编写代码来构建动态三维世界——智能体负责挑选和摆放资产、调整材质、编排运动、设置镜头与灯光，然后运行仿真，让液体、可变形物体与刚体发生符合物理的交互。由于输出是仿真而非像素，每一帧的几何都保持一致；作者将其与 Sora 2 和 Wan 2.2 做了对比。
- 实现方式: 分工不同的大语言模型智能体（资产挑选、材质调整、摆放、运动控制、镜头与灯光）通过代码与物理引擎交互，查看渲染结果的多模态反馈并反复迭代，直到仿真过程符合文字描述。
- 能力维度: 实验控制, 行为似真性, 创作可及性
- 论文: https://arxiv.org/abs/2607.21522 (arXiv 2026)
- 视频: https://umass-embodied-agi.github.io/gs-agent/static/videos/teaser/1_rgb.mp4
- 项目主页: https://umass-embodied-agi.github.io/gs-agent/

#### World from Motion 单目视频的生成式动态高斯重建（World from Motion） — Liyuan Zhu, 英伟达 (2026-07-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 一段手持拍摄的视频就能变成可以绕着走的 4D 场景，看不到的那一面由视频模型补上，而不是留下空洞。
- 内容: NVIDIA 与斯坦福大学的方法：把一段普通的动态场景单目视频（例如街道、商店或舞者）转换为可从新视角渲染的动态三维高斯场景；以初始重建为条件的视频模型负责补全看不到的区域、修正瑕疵，其输出再蒸馏回同一个一致的 4D 表示。项目主页提供了可在浏览器中查看结果的查看器。
- 实现方式: 视频生成器以沿输入与目标相机路径渲染的外观、几何和三维场景运动等稠密像素对齐图为条件；用带有模拟单目重建瑕疵的对齐多视角视频对训练，再把它为新视角生成的画面蒸馏进同一个动态 3DGS。
- 能力维度: 持久性, 感知真实感
- 论文: https://arxiv.org/abs/2607.01202 (NeurIPS 2026)
- 视频: https://research.nvidia.com/labs/amri/projects/world-from-motion/videos_compressed/talk/world_from_motion_talk.mp4
- 图片: https://research.nvidia.com/labs/amri/projects/world-from-motion/thumbnails/og_image.jpg
- 项目主页: https://research.nvidia.com/labs/amri/projects/world-from-motion/

#### InSpatio-World 实时 4D 世界模拟器（InSpatio-World） — InSpatio 空间智能 (2026-04-08)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频, 镜头路径 / 位姿 → 输出: 交互式帧流, 动态三维 / 4D
- 核心想法: 从视频素材实时得到 4D：一次被录下的事件变成可以重新进入、从新位置观看的地方，同时生成始终锚定原视频。
- 内容: InSpatio-World 能把单段参考视频变成可实时漫游的动态场景：人可以一边改变视角，一边暂停、放慢或倒放时间。1.3B 权重（Apache-2.0）与网页演示均已公开。
- 实现方式: 基于 Wan2.1 的时空自回归（STAR）视频模型以参考视频沿用户路径渲染的深度点云为条件，维护参考帧与历史帧的隐式时空缓存，并通过联合分布匹配蒸馏（JDMD）实现实时生成。
- 参数: 1.3B open weights · real-time navigation · first among real-time methods on WorldScore-Dynamic (developer claim)
- 能力维度: 时间响应性, 持久性, 情境可达性
- 论文: https://arxiv.org/abs/2604.07209 (arXiv 2026)
- 视频: https://inspatio.github.io/inspatio-world/static/videos/0311_ar_14B_ema_grid9_0.mp4
- 项目主页: https://inspatio.github.io/inspatio-world/
- 代码: https://github.com/inspatio/inspatio-world

#### NeoVerse 基于真实单目视频的 4D 世界模型（NeoVerse） — Yuxue Yang (2026-01-01)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 视频, 镜头路径 / 位姿 → 输出: 动态三维 / 4D, 平面视频
- 核心想法: 用日常单目视频而非稀缺的多视角采集数据训练 4D 世界模型，扩大了它能处理的场景范围。
- 内容: NeoVerse 能把一段普通单目视频重建为运动的 4D 场景，并沿原视频从未走过的相机路径生成新视频，例如子弹时间镜头。代码与权重以 Apache-2.0 开源。
- 实现方式: 先对输入视频进行无需位姿的前馈式 4D 重建并沿新轨迹渲染，再由训练时在线模拟单目退化模式的视频扩散模型把渲染结果变成干净的新轨迹视频。
- 能力维度: 情境可达性, 持久性
- 获奖与认可: CVPR 2026 Highlight; Best Paper, VideoWorldModel Workshop
- 论文: https://arxiv.org/abs/2601.00393 (CVPR 2026)
- 视频: https://www.youtube.com/watch?v=1k8Ikf8zbZw
- 图片: https://neoverse-4d.github.io/resources/teaser.png
- 项目主页: https://neoverse-4d.github.io/
- 代码: https://github.com/IamCreateAI/NeoVerse

#### 4DNeX — Zhaoxi Chen (2025-08-18)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 动态三维 / 4D, 平面视频
- 核心想法: 无需逐场景优化的图像到 4D，是通过改造开源视频模型实现的。
- 内容: 4DNeX 只需一次前向，就能从单张图像生成动态三维点云场景，让一张静态照片变成可以从新角度观看的短暂运动场景。
- 实现方式: 微调预训练视频扩散模型，使其联合输出 RGB 与 XYZ 点图序列，在大规模精选 4D 数据集（4DNeX-10M）上训练。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2508.13154 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=jaXNU1-0zgk
- 项目主页: https://4dnex.github.io/
- 代码: https://github.com/3DTopia/4DNeX

#### BulletGen — Denis Rozumny, Jonathon Luiten, Meta (2025-06-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把生成当作重建中的修补工具：保留拍到的运动，同时填补空缺。
- 内容: Meta 的 BulletGen 在定格的子弹时间时刻生成相机从未看到的视角，并用它们监督重建，从而改进随手单目视频的 4D 高斯重建。
- 实现方式: 在单个定格时间步上，把扩散视频模型与当前 4D 高斯场景对齐，生成的帧作为监督加入迭代优化，同时改善二维/三维追踪。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://arxiv.org/abs/2506.18601 (CVPR 2026 Workshop (4D World Models))
- 图片: https://arxiv.org/html/2506.18601v2/imgs/teaser/skating/v1_our.png https://arxiv.org/html/2506.18601v2/x1.png
- 项目主页: https://arxiv.org/abs/2506.18601

#### 4Real-Video-V2 4D 场景生成（4Real-Video-V2） — Chaoyang Wang, Snap Inc. (2025-06-18)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 多视角拍摄 / 扫描 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场, 平面视频
- 核心想法: 4Real（2024）与 4Real-Video（CVPR 2025）的后续：无需逐场景优化的 4D 场景生成，从提示直接得到动态高斯。
- 内容: Snap Research 的 4Real-Video-V2 能根据文字提示生成运动场景（也可为捕捉的三维场景或资产添加动画），输出“视角 × 时间”的视频网格，并通过一次前向把每个时间步提升为三维高斯。
- 实现方式: 4D 视频扩散模型采用融合的视角—时间稀疏注意力（token 只关注同一帧、同一时刻或同一视角的 token，不给基础视频模型增加参数）生成网格，再由带高斯头的前馈重建模型恢复相机与逐帧高斯。
- 能力维度: 感知真实感, 持久性
- 论文: https://arxiv.org/abs/2506.18839 (arXiv 2025)
- 视频: https://snap-research.github.io/4Real-Video-V2/supp_demo/4real-video-v2-teaser.mp4
- 项目主页: https://snap-research.github.io/4Real-Video-V2/

#### WonderPlay 由单图与动作生成动态三维场景（WonderPlay） — Zizhang Li, Hong-Xing (Koven) Yu (2025-05-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 把物理求解器与视频生成器结合，让生成的三维场景有“后果”而不只是运动，更接近一个情境而非一段片段。
- 内容: WonderPlay 能把一张图像变成会对动作作出反应的三维场景：人可以加一阵风、推一下玻璃杯或倒入蜂蜜，场景中的布料、液体、烟雾或刚体随之运动。
- 实现方式: 混合生成式模拟器：物理求解器针对输入动作预测粗略的三维动态，以此为条件让视频生成器生成真实运动，再用生成的视频循环更新动态三维场景。
- 能力维度: 反应性, 行为似真性
- 获奖与认可: ICCV 2025 Highlight
- 论文: https://arxiv.org/abs/2505.18151 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=vzO4VyBE7T0
- 图片: https://kyleleey.github.io/WonderPlay/assets/teaser/full_scene.jpg
- 项目主页: https://kyleleey.github.io/WonderPlay/
- 代码: https://github.com/kyleleey/WonderPlay

#### Free4D 免训练 4D 场景生成（Free4D） — Tianqi Liu (2025-03-26)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把现有的图生视频与多视角模型蒸馏成一致的 4D 场景，使场景级 4D 不必等待大规模 4D 训练数据。
- 内容: Free4D 能从一张图像或一句文字构建 4D 高斯场景，让静态画面动起来，并可在运动过程中从新视角探索，且无需训练专门模型。
- 实现方式: 先用图生视频模型让图像动起来并初始化粗略的 4D 结构；再通过自适应引导与潜变量替换生成一致的多视角视频，最后以基于调制的细化优化 4D 高斯表示。
- 能力维度: 创作可及性, 持久性
- 论文: https://arxiv.org/abs/2503.20785 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=GpHnoSczlhA
- 项目主页: https://free4d.github.io
- 代码: https://github.com/TQTQliu/Free4D

#### Aether 几何感知的统一世界模型（Aether） — Haoyi Zhu, 上海人工智能实验室 (2025-03-24)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 动态三维 / 4D, 平面视频
- 核心想法: 一个预测结果自带 4D 几何的世界模型，它“想象”出的内容可以在三维中检查和度量，而不只是看像素。
- 内容: 上海人工智能实验室的 Aether 是一个开源世界模型：能把视频重建为带相机轨迹的运动三维几何，根据图像与相机轨迹预测未来视频，并在起始图像与目标图像之间规划路径。
- 实现方式: 对视频扩散模型（CogVideoX）进行后训练，使其联合输出视频、深度与相机射线图，用于重建、动作条件预测与目标条件规划；只使用合成 4D 数据，作者称可零样本迁移到真实视频。
- 能力维度: 实验控制, 行为似真性
- 获奖与认可: ICCV 2025 RIWM workshop Outstanding Paper
- 论文: https://arxiv.org/abs/2503.18945 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=BGj3BIbZ74A
- 项目主页: https://aether-world.github.io/
- 代码: https://github.com/InternRobotics/Aether

#### CityDreamer4D 无边界 4D 城市生成（CityDreamer4D） — Haozhe Xie (2025-01-15)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 动态三维 / 4D, 三维场景 / 世界
- 核心想法: 把城市拆分为静态背景与动态参与者，使车流可以变化而地点保持不变，为街道尺度的生成情境提供了模板。
- 内容: CityDreamer4D 能生成无边界的 4D 城市，包含建筑、道路与行驶中的车流，相机可以在车辆行驶时于其中飞行穿梭。
- 实现方式: 组合式神经场：建筑、道路、背景与车辆实例各有生成器，由鸟瞰布局与交通场景驱动，在 OpenStreetMap、Google Earth 与 CityTopia 数据集上训练。
- 能力维度: 情境可达性, 情境多样性
- 论文: https://arxiv.org/abs/2501.08983 (IEEE TPAMI 2026)
- 视频: https://www.youtube.com/watch?v=PF6W0Nd27Tk
- 图片: https://www.infinitescript.com/projects/CityDreamer4D/CityDreamer4D-Thumbnail.webp
- 项目主页: https://haozhexie.com/project/city-dreamer-4d
- 代码: https://github.com/hzxie/CityDreamer4D

#### CAT4D — Rundi Wu, 谷歌 DeepMind (2024-11-27)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 生成补足了单个相机看不到的部分，这正是一段随手视频能变成可漫游时刻的途径。
- 内容: Google DeepMind 的 CAT4D 先用多视角视频扩散模型生成缺失的相机视角，再把单目动态场景视频变成 4D 高斯场景。
- 实现方式: 在静态、动态与合成数据混合上训练的多视角视频扩散模型，可在指定时间采样新视角，交替采样策略保证一致性，然后拟合 4D 高斯。
- 能力维度: 情境可达性, 持久性
- 论文: https://arxiv.org/abs/2411.18613 (CVPR 2025)
- 视频: https://cat-4d.github.io/videos/howitworks_cat4d.mp4
- 图片: https://cat-4d.github.io/img/rep_img.jpg
- 项目主页: https://cat-4d.github.io/

#### DimensionX 单图生成三维与 4D 场景（DimensionX） — Wenqiang Sun (2024-11-07)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场, 平面视频
- 核心想法: 在同一个视频模型中把“移动相机”与“让时间流逝”分开，就能以较低成本把任意图像变成三维或 4D 场景。
- 内容: DimensionX 能把一张照片变成三维场景（相机移动、时间静止）或 4D 场景（时间流动、可从多个角度观看），并重建为高斯泼溅。
- 实现方式: ST-Director 在 CogVideoX-5B 图生视频模型上训练维度感知的 LoRA，分别控制空间与时间变化；生成的视角集合再被重建为三维或 4D 高斯。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://arxiv.org/abs/2411.04928 (ICCV 2025)
- 视频: https://www.youtube.com/watch?v=ViDQI1HMY2U
- 图片: https://chenshuo20.github.io/DimensionX/DimensionX/images/woman.png
- 项目主页: https://chenshuo20.github.io/DimensionX/
- 代码: https://github.com/wenqsun/DimensionX

#### GenXD 生成任意三维与 4D 场景（GenXD） — Yuyang Zhao, 微软 (2024-11-04)
- 类型: 模型 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 图像, 镜头路径 / 位姿 → 输出: 动态三维 / 4D, 三维场景 / 世界, 平面视频
- 核心想法: 一个模型同时学习静态扫描和日常视频，4D 数据稀缺的问题因此缓解不少。
- 内容: 新加坡国立大学与微软的模型：根据一张或多张图像生成静态三维场景或运动的 4D 场景，输出沿指定镜头路径的视频和一致的多视角画面，可再提升为三维或 4D 高斯表示。它还发布了从视频中挖掘得到的真实世界 4D 场景数据集 CamVid-30K；代码、模型与数据均已公开。
- 实现方式: 数据整理流程从视频中估计相机位姿与物体运动强度，构建 CamVid-30K；多视角—时间模块把相机运动与物体运动解耦，使同一个扩散模型可以同时用三维和 4D 数据训练，掩码潜变量条件则支持任意数量的输入视角。
- 参数: CamVid-30K dataset · Apache-2.0 code
- 能力维度: 情境多样性, 持久性
- 论文: https://arxiv.org/abs/2411.02319 (ICLR 2025)
- 视频: https://gen-x-d.github.io/materials/figures/teaser.mp4
- 图片: https://gen-x-d.github.io/materials/figures/icon.jpg
- 项目主页: https://gen-x-d.github.io/
- 代码: https://github.com/HeliosZhao/GenXD

#### 4DiM 用扩散模型控制空间与时间（4DiM） — Daniel Watson, 谷歌 DeepMind (2024-07-10)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 镜头路径 / 位姿 → 输出: 动态三维 / 4D, 图像 / 全景图
- 核心想法: 把相机位姿与时间作为同一扩散模型的两个独立控制量，这正是后来的 4D 场景生成器采用的基本接口。
- 内容: Google DeepMind 的 4DiM 能根据一张或几张照片，在任意指定的相机位置与时间点生成真实场景的新视角画面，例如让相机在房间中移动，或为一段视频换一个角度。
- 实现方式: 级联扩散模型以输入图像、相机位姿和时间戳为条件，在带位姿的三维数据、带位姿的视频（4D）与无位姿视频上联合训练，并用单目度量深度把运动恢复结构得到的位姿校准到真实尺度。
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2407.07860 (ICLR 2025)
- 图片: https://4d-diffusion.github.io/new_samples/banner/table.gif https://4d-diffusion.github.io/new_samples/sv_reangle/hyp.gif
- 项目主页: https://4d-diffusion.github.io

#### 4Real — Heng Yu, Snap Inc. (2024-06-11)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 动态三维 / 4D, 高斯泼溅 / 辐射场
- 核心想法: 把文本到 4D 从白底上的物体推进到完整场景。
- 内容: Snap Research 与卡内基梅隆大学的 4Real 可根据文字提示生成带背景的照片级动态场景，可从一定角度范围观看，而不是孤立的卡通式物体。
- 实现方式: 文生视频模型先生成参考视频和定格环绕视频，由环绕视频构建标准三维高斯场景，再通过分数蒸馏使其变形以匹配参考视频。
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2406.07472 (NeurIPS 2024)
- 视频: https://snap-research.github.io/4Real/resources/teaser-1080p.mp4
- 图片: https://snap-research.github.io/4Real/resources/racoon_sync.gif
- 项目主页: https://snap-research.github.io/4Real/

## 智能体与模拟社会

由语言模型驱动、在世界中记忆、计划与行动的角色与群体：生成情境里“社会”的一面。

### 生成式智能体与社会模拟

带记忆与反思的可信智能体，从 Smallville 到整个人群的模拟。

#### Zoooo-WM：迈向社会世界模型（Zoooo-WM: Toward Social World Models） — Zoooo (2026-11-25)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 场景规格、代码与规则, 键盘与手柄动作 → 输出: 智能体行为与动作, 平面视频, 对话 / 文本
- 核心想法: 把社会历史，也就是谁对谁做了什么、为什么，当作世界模型必须保存的状态，视频只是用来呈现它。
- 内容: Zoooo 团队与 Banana Lab、香港科技大学和斯坦福大学合作的技术报告，提出“社会世界模型”：从故事前提、角色设定和初始世界出发，智能体在漫长的模拟历史中各自追求目标并相互交往；故事智能体从这段历史中挑出叙事线，选中的事件被渲染成电影感的视频，可以从不同角色的视角观看，也可以由用户介入改变。
- 实现方式: 带有目标、记忆和观察的社会演化智能体在具有显式世界状态的持久模拟中行动；故事智能体发现叙事线，编码智能体把选中的事件和用户介入转成可执行的场景，再由预训练的视频渲染器根据这些代理画面生成最终帧。
- 能力维度: 行为似真性, 持久性, 共创与能动性
- 论文: https://arxiv.org/abs/2611.35062 (arXiv 2026)
- 视频: https://research.zoooo.ai/research/zoooo-wm/media/zoooo-wm-overview.mp4?v=77dc957a1547
- 图片: https://research.zoooo.ai/research/zoooo-wm/assets/figures/teaser.webp
- 项目主页: https://research.zoooo.ai/Zoooo-WM

#### Emergence World — Emergence AI (2026-05-14)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 场景规格、代码与规则, 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 持续数周、全程记录的智能体社会，让行为漂移、从众与崩溃变得可以测量；而同一个人设的表现，会随与它共处同一世界的模型不同而改变。
- 内容: 一个持续运行的大语言模型智能体小镇：智能体拥有记忆、日记与人际关系，可使用 120 多种工具，能修订自己的宪章，并受能量经济约束，还接入了纽约实时天气与新闻。在 Emergence AI 的第一项研究中，五个各有 10 名智能体、只在底层模型上不同的世界，在 15 天内走向截然不同的结局：有的世界没有一起犯罪记录，有的多达数百起；第二季（2026 年 9 月）又向其中投放了错误信息与提示注入攻击。
- 实现方式: 与模型无关的多智能体模拟：40 多个地点，每个智能体有情景记忆、反思日记与关系状态三种记忆，三层工具目录，提案需 70% 赞成才通过，能量随时间衰减；多个平行世界从相同条件出发，只改变底层基础模型，并记录每一个动作。
- 参数: 10 agents per world · 40+ locations · 120+ tools · 15–16-day runs · Season 2: 8 worlds, >850,000 LLM calls
- 能力维度: 持久性, 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2606.08367 (arXiv)
- 视频: https://www.youtube.com/watch?v=fbDd_ph305Q
- 图片: https://images.squarespace-cdn.com/content/69af1b77df627e3fed4f484d/d2931bac-6772-4a44-b382-c21f0b645f82/Emergence-World.jpg
- 项目主页: https://www.emergence.ai/blog/emergence-world-a-laboratory-for-evaluating-long-horizon-agent-autonomy
- 代码: https://github.com/EmergenceAI/Emergence-World

#### Simile — Simile, Joon Sung Park (2026-02-12)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 对话 / 文本, 智能体行为与动作
- 核心想法: 人群模拟已经成为产品；它的准确性声明，正是行为研究者把这类“数字孪生”当作被试之前必须检验的内容。
- 内容: 一个商业平台，用访谈与问卷数据构建的智能体，模拟真实客户群体对产品发布、价格调整或营销活动的反应，延续斯坦福 1,000 人研究的思路。2026 年 7 月，Simile 以 20 亿美元投后估值融资逾 2 亿美元，并称已建成人类行为基础模型，以及可预测每次模拟准确度的置信度模型。
- 实现方式: 很可能沿用以访谈为基础人设的生成式智能体架构，并通过比较模拟回答与留出的真人回答分布来验证；Simile 披露了与企业（如 CVS Health）的合作研究，但未公开完整模型细节。
- 能力维度: 情境多样性, 情境可达性, 行为似真性
- 视频: https://www.youtube.com/watch?v=_7FuglsjhbM
- 图片: https://cdn.sanity.io/images/bz52j8pw/production/2b12507f79346d8ce26c4e362188d12e57e13414-1200x630.png?rect=0,2,1200,627&w=1200&h=627&fit=crop&auto=format
- 项目主页: https://www.simile.com/

#### MiroFish — MiroFish (2025-12-22)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 说明了现在从一份文档就能多么廉价地搭起一个有众多人物的社会情境，也说明它的输出多么容易被当成预测：开发者“预测万物”的说法并未经过验证。
- 内容: 一个开源的“群体智能”引擎：用户上传新闻报道、政策草案或小说等种子材料，MiroFish 会在两个模拟社交平台上构建由数千个带人设和记忆的大模型智能体组成的模拟社会，运行后给出报告；之后用户还可以与模拟世界中的任何一个智能体对话。
- 实现方式: 先从种子材料构建 GraphRAG 知识图谱，生成智能体人设以及个体和集体记忆，再基于 CAMEL-AI 的 OASIS 引擎并行运行双平台社交媒体模拟并动态更新时序记忆，最后由带工具的报告智能体查询模拟结束后的世界。
- 参数: v0.1.0 2025-12-22 · ≈82k GitHub stars by October 2026 · AGPL-3.0
- 能力维度: 情境多样性, 情境可达性, 实验控制
- 视频: https://www.youtube.com/watch?v=QmdCkaTM1P4
- 图片: https://raw.githubusercontent.com/666ghj/MiroFish/main/static/image/Screenshot/%E8%BF%90%E8%A1%8C%E6%88%AA%E5%9B%BE1.png https://raw.githubusercontent.com/666ghj/MiroFish/main/static/image/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E6%A8%A1%E6%8B%9F%E6%8E%A8%E6%BC%94%E5%B0%81%E9%9D%A2.jpg
- 项目主页: https://github.com/666ghj/MiroFish
- 代码: https://github.com/666ghj/MiroFish

#### AgentSociety — 清华大学 FIB 实验室 (2025-02-12)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则, 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 把智能体人群当作实验室，先行试验那些在真人身上不道德或无法实施的干预。
- 内容: 一个模拟器：让一万多个 LLM 智能体在建模的城市中拥有工作、住所、出行与社会关系，再在其上开展社会实验，包括极化、煽动性信息传播、全民基本收入与飓风冲击。
- 实现方式: 具备需求、情绪与记忆的 LLM 智能体在城市环境（出行、经济、社交网络）中行动，运行于分布式模拟引擎之上；作者报告约 500 万次智能体之间及与环境的交互，并与真人研究结论对比。
- 参数: 10,000+ agents · ~5 million interactions
- 能力维度: 情境可达性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2502.08691 (arXiv)
- 视频: https://www.youtube.com/watch?v=Oww_rbKvM0U
- 图片: https://opengraph.githubassets.com/2adbf7870edfc463bf6e2fc58ee3d5f0698af94621dca4e2ac4df3208861b60b/tsinghua-fib-lab/AgentSociety
- 项目主页: https://agentsociety.readthedocs.io/
- 代码: https://github.com/tsinghua-fib-lab/AgentSociety

#### OASIS — CAMEL-AI (2024-11-18)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 可以先在模拟人群中测试推荐算法或谣言会如何改变群体，再考虑在真实用户身上尝试。
- 内容: 一个社交媒体模拟器：多达一百万个 LLM 智能体在带推荐流的类 X、类 Reddit 平台上关注、发帖、评论与转发，用来复现信息扩散、群体极化与从众效应。
- 实现方式: 基于 CAMEL 框架的智能体在动态社交图上通过统一的动作空间行动；环境服务器与基于兴趣或热度的推荐系统决定每个智能体看到的内容，并借助并行的大语言模型推理扩展到超大规模人群。
- 参数: up to 1,000,000 agents
- 能力维度: 情境可达性, 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/2411.11581 (arXiv)
- 视频: https://www.youtube.com/watch?v=wjLHrdZ1Smk
- 图片: https://raw.githubusercontent.com/camel-ai/oasis/main/assets/banner.png
- 项目主页: https://github.com/camel-ai/oasis
- 代码: https://github.com/camel-ai/oasis

#### 1,000 人的生成式智能体模拟（Generative Agent Simulations of 1,000 People） — Joon Sung Park (2024-11-15)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究, 开源权重 / 代码
- 输入: 语音与音频, 文字提示 → 输出: 对话 / 文本, 智能体行为与动作
- 核心想法: 以真实个体自己的话（而非人口统计标签）为基础的智能体，能在未见过的问题上替代这个人作答；这是从 Smallville 走向行为研究中参与者“数字孪生”的桥梁。
- 内容: 斯坦福研究者对 1,052 名美国人各做了两小时访谈，把每份访谈记录变成一个智能体，让它像本人一样回答问卷、人格测验与经济博弈。评估标准是参与者本人两周后再次作答的一致性。
- 实现方式: 由 AI 访谈员按 American Voices Project 提纲进行半结构化访谈；将完整访谈记录放入大语言模型上下文，构建每个人的智能体，并在综合社会调查（GSS）题目、大五人格、经济博弈与复现实验上评估，以参与者本人两周重测一致性作归一化。
- 参数: 1,052 participants · 2-hour interviews · 83–86% of test-retest consistency on GSS
- 能力维度: 行为似真性, 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2411.10109 (arXiv)
- 视频: https://www.youtube.com/watch?v=6EIkeKruJaI
- 图片: https://raw.githubusercontent.com/StanfordHCI/genagents/main/static_dir/cover3.png
- 项目主页: https://arxiv.org/abs/2411.10109
- 代码: https://github.com/StanfordHCI/genagents

#### Project Sid — Altera (Fundamental Research Labs) (2024-10-31)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入:  → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 规模改变了问题：数百个智能体共处一个持续世界时，可以观察制度与文化如何形成或瓦解。
- 内容: 多达 1,000 多个 LLM 智能体在同一个 Minecraft 服务器里共同生活数小时：它们自发分工成农民、守卫等角色，投票修改税法，还把一种戏仿宗教在彼此之间传播。
- 实现方式: PIANO 架构让多个模块（记忆、行动、对话、社会感知、目标）并发运行，再由认知控制器实时保持智能体言行一致；以“文明基准”评估社会表现，如分工、规则遵守与文化传播。
- 参数: 10–1,000+ agents · Minecraft
- 能力维度: 行为似真性, 持久性, 情境多样性
- 论文: https://arxiv.org/abs/2411.00114 (arXiv)
- 视频: https://www.youtube.com/watch?v=2tbaCn0Kl90
- 图片: https://raw.githubusercontent.com/altera-al/project-sid/main/visual_abstract.png
- 项目主页: https://github.com/altera-al/project-sid
- 代码: https://github.com/altera-al/project-sid

#### Centaur：人类认知基础模型（Centaur） — Marcel Binz (2024-10-26)
- 类型: 模型 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 智能体行为与动作
- 核心想法: 一个可用于任何能写成文字的实验的“模拟被试”；它让生成情境的预实验变得廉价，但与群体平均一致，并不等于能代表任何一个具体的人。
- 内容: 一个经过微调、能逐个试次预测人在心理学实验中如何行动的语言模型：只要用自然语言描述实验，它就能像被试一样作出选择。《自然》论文（2025 年 7 月）报告，它对未参与训练的被试的预测优于现有认知模型，并能推广到新的情境设定、任务变化与新领域。
- 实现方式: 在 Psych-101 上用 QLoRA 微调 Llama 3.1 70B；Psych-101 把 160 项实验（6 万多名被试、1,000 多万次选择）的逐试次数据转写成自然语言；评估包括未参与训练的被试、修改后的任务以及与人类神经活动的对齐程度。
- 参数: Llama 3.1 70B + QLoRA · Psych-101: 160 experiments, 60,000+ participants, 10M+ choices
- 能力维度: 行为似真性, 情境可达性, 实验控制
- 论文: https://doi.org/10.1038/s41586-025-09215-4 (Nature 2025)
- 视频: https://www.youtube.com/watch?v=dndPhyJJcTE
- 项目主页: https://www.nature.com/articles/s41586-025-09215-4
- 代码: https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B

#### Concordia — 谷歌 DeepMind (2023-12-06)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 对话 / 文本, 智能体行为与动作
- 核心想法: 把“谁在行动”与“世界判定发生了什么”分开，让社会科学研究者能在一个地方设定、记录和审查模拟情境的规则。
- 内容: 一个开源的 Python 生成式智能体建模库：研究者编写角色与情境，再由一个“游戏主持人”（Game Master）智能体叙述角色行动的后果，类似桌面角色扮演游戏。
- 实现方式: 智能体由可组合的 LLM 组件（记忆、观察、计划、身份）构成；游戏主持人把自由文本行动裁定为基于物理、社会或数字状态的事件；2.0 版重构了组件体系，NeurIPS 2024 的 Concordia Contest 用它研究合作行为。
- 能力维度: 实验控制, 创作可及性, 行为似真性
- 论文: https://arxiv.org/abs/2312.03664 (arXiv)
- 视频: https://www.youtube.com/watch?v=2FO5g65mu2I
- 图片: https://opengraph.githubassets.com/4de00716ff808a0096aa35431807b2a0ef1508212df30727e4812f407badf203/google-deepmind/concordia
- 项目主页: https://github.com/google-deepmind/concordia
- 代码: https://github.com/google-deepmind/concordia

#### AI Town — 安德森·霍洛维茨 (2023-08)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 把生成式智能体论文变成一个模板，人们可以复刻它来搭建自己的模拟社群与游戏。
- 内容: 一个可部署、MIT 许可的浏览器小镇：LLM 角色四处走动、主动搭话并记住对话；访客也可以作为一个角色加入，与居民聊天。
- 实现方式: 基于 Convex 响应式数据库的 TypeScript 游戏循环保存世界状态、智能体记忆与向量嵌入，并调用托管或本地大语言模型（OpenAI、Together 或 Ollama）生成对话与记忆摘要。
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=UoJjeyQR66s
- 图片: https://opengraph.githubassets.com/475a5f833a271707e21592833533372def75afb692ea2a116bc756cff677f406/a16z-infra/ai-town
- 项目主页: https://www.convex.dev/ai-town
- 代码: https://github.com/a16z-infra/ai-town

#### 生成式智能体（Smallville 小镇）（Generative Agents (Smallville)） — Joon Sung Park (2023-04-07)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 在大语言模型之上加入记忆、反思与计划，就足以让一个小社会在没有脚本的情况下跨越数天彼此协调。
- 内容: 25 个由大语言模型驱动的角色生活在像素风小镇 Smallville：起床、工作、闲聊、形成看法，并记得彼此。研究者只给一个角色设定“想办情人节派对”的念头，其他角色便自发传播邀请、互相约会，并在约定时间到场。
- 实现方式: 每个智能体保存一条自然语言记忆流；按时间近度、重要性与相关性检索记忆，输入 GPT-3.5 生成反思与分层的日程计划，再由沙盒游戏引擎转化为移动与对话；可信度由人类评估者与消融版本对比打分。
- 参数: 25 agents · 2 game days · GPT-3.5-turbo
- 能力维度: 行为似真性, 持久性, 共创与能动性
- 论文: https://arxiv.org/abs/2304.03442 (UIST 2023)
- 视频: https://www.youtube.com/watch?v=ZdoU9vI2yCg
- 图片: https://raw.githubusercontent.com/joonspk-research/generative_agents/main/cover.png
- 项目主页: https://github.com/joonspk-research/generative_agents
- 代码: https://github.com/joonspk-research/generative_agents

### 在三维世界中行动的智能体

在游戏与生成世界中感知并行动的智能体：Voyager、SIMA、玩游戏的智能体。

#### Gemini 4 Argon 智能体团队通关 Minecraft（A team of Gemini 4 Argon agents beats Minecraft） — 谷歌 DeepMind (2026-10-15)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 一组智能体已能在游戏世界中跨越数千个相互依赖的步骤、连续一天保持目标一致；不过它们依靠的接口直接告诉它们人类玩家需要亲眼看到的信息。
- 内容: 四个 Gemini 4 Argon 智能体各自通过开源库 Mineflayer 操控一名 Minecraft 玩家，借助游戏内聊天与共享笔记协作，从随机生成的生存世界中赤手空拳起步，在 27 小时 14 分钟后击败末影龙，期间编写了 2,783 个程序、死亡 605 次。Google DeepMind 称这是 AI 智能体首次端到端自主通关 Minecraft。
- 实现方式: 不预设角色、游戏逻辑或技能：智能体自行规划、编写并调试调用 Mineflayer 的程序；Mineflayer 直接提供方块与实体信息以及寻路，而不是画面像素；一个观察者智能体与研究人员通过实时面板查看每个程序、消息与游戏事件。
- 参数: 4 agents · 27 h 14 min · 2,783 programs · ~24,000 model calls · ~1.35B input tokens · ~US$520 at introductory list price
- 能力维度: 持久性, 适应性, 实验控制
- 论文: https://arxiv.org/abs/2610.22319 (arXiv)
- 图片: https://arxiv.org/html/2610.22319v1/overview.png https://arxiv.org/html/2610.22319v1/timeline.png
- 项目主页: https://arxiv.org/abs/2610.22319

#### Player-1 — Mingyu Ouyang, 腾讯 ARC 实验室 (2026-10-14)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 图像, 文字提示 → 输出: 智能体行为与动作
- 核心想法: 廉价、可随机化的合成游戏可以代替人工收集的示范，成为智能体学习行动的场所；生成的世界也可以承担同样的角色。
- 内容: 把计算机操作模型变成游戏智能体的训练方法。智能体先在来自 172 款游戏的 6,044 条游戏轨迹上微调，再在 16 个合成的二维与三维训练游戏中通过强化学习练习，随后去完成从未训练过的 Minecraft、ViZDoom 与 GameWorld 任务。
- 实现方式: 以 Qwen3.5 为基础的计算机操作模型（9B 与 35B-A3B）获得扩展的键鼠动作空间（相对指针移动、持续按键、组合动作），先在带指令与推理标注的轨迹上监督微调，再在 Player-1-Gym 中做多环境 PPO 强化学习；奖励直接由游戏状态计算，外观、镜头、场景与操控参数均随机化。
- 参数: Player-1-9B · MineDojo-300 success 10.54% (SFT) → 38.33% (RL), best external baseline 12.63% · 16 synthetic environments
- 能力维度: 情境多样性, 反应性
- 论文: https://arxiv.org/abs/2610.20584 (arXiv)
- 视频: https://player-1-project.github.io/assets/introduction/overview.mp4
- 图片: https://player-1-project.github.io/assets/base_3d_combat_arena.webp
- 项目主页: https://player-1-project.github.io/
- 代码: https://github.com/TencentARC/Player-1

#### PROWL-2 — Odyssey (2026-10-01)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入:  → 输出: 智能体行为与动作
- 核心想法: 在让智能体从生成的世界中学习之前，先检查这个世界：模型推演错的片段不用于训练，而是转去修正模型本身。
- 内容: Odyssey 提出的训练框架：一组智能体在学习得到的世界模型中训练，同时在世界模型预测出错的地方对其进行修复。演示场景包括《星际争霸 II》小队作战（SMACv2）和多台四足机器人的协作任务。
- 实现方式: 智能体在世界模型生成的推演中训练，起始状态按学习潜力排序（无监督环境设计）；一个“开发者”智能体在真实环境中寻找模型预测错误之处；保真度闸门把想象轨迹与记录的真实轨迹对比，保真度低的起始状态先交给世界模型修复，直到模型能正确预测后才重新用于训练。
- 参数: SMACv2 9 scenarios (5v5, 10v10, 10v11) · up to 91% relative gain over the baseline world-model learner · MQE Gate-3 success 29.8% → 70.4%
- 能力维度: 适应性, 情境多样性, 行为似真性
- 论文: https://prowl.odyssey.ml/PROWL-2.pdf (Preprint)
- 视频: https://framerusercontent.com/assets/ZIdJUCh5QSXs3cQHda1vkpy32s.mp4
- 图片: https://framerusercontent.com/assets/n4yXH1c5rgVzfkISH5AOF0HEZUc.jpg
- 项目主页: https://odyssey.ml/introducing-prowl-2

#### GameWorld — Mingyu Ouyang (2026-04-08)
- 类型: 数据集 / 基准 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 图像, 文字提示 → 输出: 智能体行为与动作
- 核心想法: 依据游戏状态而不是评审模型来打分，让智能体在世界中的行为可核验、可重复，这正是实验平台所需的特性。
- 内容: 一个包含 34 款网页游戏、170 项任务的基准，用来测试多模态模型作为游戏智能体的能力：既可以作为直接按键、移动鼠标的计算机操作智能体，也可以通过解析后的语义动作空间行动；每项任务都依据游戏自身的状态评分。在 18 组模型与接口的组合中，表现最好的智能体仍远不及人类玩家。
- 实现方式: 游戏在浏览器中运行，提供两种智能体接口：原始键鼠操作与确定性的语义动作解析；结果指标直接从游戏状态读取，并通过多次完整重跑检验基准的稳定性。
- 参数: 34 games · 170 tasks · 18 model-interface pairs
- 能力维度: 实验控制, 反应性
- 论文: https://arxiv.org/abs/2604.07429 (arXiv)
- 视频: https://gameworld-project.github.io/static/figures/GameworldPromoShort.mp4
- 图片: https://gameworld-project.github.io/static/figures/gameworld/teaser-wo-logo-transparent.png
- 项目主页: https://gameworld-project.github.io/

#### NitroGen — 英伟达 (2026-01-04)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 智能体行为与动作
- 核心想法: 互联网游戏视频成为智能体的训练数据，正如它是视频世界模型的训练数据一样。
- 内容: 一个开放的游戏智能体视觉-动作基础模型，在 1,000 多款游戏、共 4 万小时的公开游戏视频上训练，能直接从画面游玩三维动作游戏、二维平台跳跃游戏和程序生成的世界。
- 实现方式: 从游戏视频画面中的手柄输入叠加层自动提取玩家动作，再以大规模行为克隆训练统一的视觉-动作模型；英伟达报告其在未见过的游戏上比从零训练最多提升 52%（相对值）。
- 参数: 40,000 h video · 1,000+ games
- 能力维度: 情境多样性, 反应性
- 论文: https://arxiv.org/abs/2601.02427 (arXiv)
- 视频: https://nitrogen.minedojo.org/assets/videos/banner.mp4
- 图片: https://nitrogen.minedojo.org/assets/images/nitrogen_overview.webp
- 项目主页: https://nitrogen.minedojo.org/
- 代码: https://github.com/MineDojo/NitroGen

#### SIMA 2 — 谷歌 DeepMind (2025-11-13)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 文字提示, 图像, 视频 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 首次公开把通用智能体与世界模型配对：Genie 3 生成世界，SIMA 2 在其中行动，并在不需要新人类数据的情况下自我提升。
- 内容: 基于 Gemini 的游戏伙伴：能推理目标、与玩家交谈，理解多种语言的文字、表情符号或图像形式的指令，并把技能带到从未见过的游戏中，包括 Genie 3 即时生成的三维世界。
- 实现方式: 在人类游戏数据与 Gemini 标注数据上微调的 Gemini 基础模型，把屏幕画面与指令映射为键鼠动作；在自我提升循环中，由 Gemini 提出任务并估计奖励，智能体自身的轨迹用于训练下一代版本。
- 能力维度: 反应性, 适应性, 共创与能动性
- 论文: https://arxiv.org/abs/2512.04797 (arXiv)
- 视频: https://www.youtube.com/watch?v=Zphax4f6Rls
- 图片: https://lh3.googleusercontent.com/A5vgACWjzxaEanLkjrZSNlQDjI0SEZ4tKJqE2EtboljSRIkcbEVv4JA2H7a-BEYNoWK097hNdthFdB6h537DUVvFbAUwhWUFSzzA0E0ndr6zMC8tMA=w1200-h630-n-nu-rw
- 项目主页: https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/

#### Lumine — 字节跳动 Seed, Weihao Tan (2025-11-12)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 智能体行为与动作
- 核心想法: 能在商业开放世界中实时、连续游玩数小时，意味着智能体可以在三维世界里成为长期陪伴者或测试玩家。
- 内容: 一个视觉语言智能体，能实时游玩《原神》，以接近人类的效率完成五小时的蒙德主线剧情；无需微调，还能完成《鸣潮》中 100 分钟的任务以及《崩坏：星穹铁道》第一章。
- 实现方式: 一个视觉语言模型按课程式训练：1,731 小时人类游戏录像（动作基元）、200 小时指令跟随数据与 15 小时推理数据，以 5 Hz 读取画面，输出 30 Hz 的键鼠动作块，并只在需要时调用推理。
- 参数: 5 Hz perception · 30 Hz actions · 5-hour storyline
- 能力维度: 反应性, 持久性
- 论文: https://arxiv.org/abs/2511.08892 (arXiv)
- 视频: https://www.youtube.com/watch?v=aNmR8PhN-m8
- 图片: https://img.alicdn.com/imgextra/i4/2042484851/O1CN01jUnyzn1lhoQ0yKvbC_!!2042484851.jpg
- 项目主页: https://www.lumine-ai.org/

#### Game-TARS — 字节跳动 Seed (2025-10-27)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 视频, 文字提示 → 输出: 智能体行为与动作
- 核心想法: 所有游戏共用一个动作空间，让智能体训练可以像语言模型预训练一样扩展。
- 内容: 一个通过原生键鼠输入操控任意游戏的通用游戏智能体；字节跳动称其在开放世界 Minecraft 任务上的成功率约为此前最佳模型的两倍，在未见过的网页三维游戏中接近新手玩家的泛化水平。
- 实现方式: 在操作系统、网页与游戏领域超过 5,000 亿 token 的多模态轨迹上持续预训练，用衰减式持续损失缓解因果混淆，并采用只在关键步骤推理的稀疏思考策略。
- 参数: 500B+ training tokens
- 能力维度: 反应性, 情境多样性
- 论文: https://arxiv.org/abs/2510.23691 (arXiv)
- 视频: https://lf3-static.bytednsdoc.com/obj/eden-cn/eojfrzeh7vhouloj/seed-tars/game-tars-unseen.mp4
- 图片: https://lf3-static.bytednsdoc.com/obj/eden-cn/eojfrzeh7vhouloj/seed-tars/game-tars-hero.png
- 项目主页: https://seed-tars.com/game-tars/

#### SIMA — 谷歌 DeepMind (2024-03-13)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 视频 → 输出: 智能体行为与动作
- 核心想法: 采用与人相同的“像素输入、键鼠输出”接口，因此一个智能体无需 API 就能进入任何游戏，包括生成的世界。
- 内容: “可扩展、可指令、多世界”智能体：观看屏幕画面并按键操作，在《无人深空》《英灵神殿》《拆迁》等九款商业游戏和四个研究环境中执行“砍倒那棵树”“打开地图”之类的语言指令。
- 实现方式: 预训练的图像与视频编码器加上文本编码器，输入一个 Transformer 策略，在带指令标注的人类游戏录像上做行为克隆训练；共评估约 600 个时长约 10 秒的基础技能。
- 参数: 9 games + 4 research environments · ~600 skills
- 能力维度: 反应性, 情境多样性
- 论文: https://arxiv.org/abs/2404.10179 (arXiv)
- 视频: https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/media/Compressed-Fig_2_Sima_1.mp4
- 图片: https://lh3.googleusercontent.com/he4kR35RBqPtN9SQ4qMzZjlZJFY9ocs14rJls1ELrNoNoF7MzbF6U-dDBtvNxnI2a6PY_xhHdgQT61BMCpph94Vu4h1mT9fTORPajOwYeS2ypulXSQ=w1200-h630-n-nu-rw
- 项目主页: https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/

#### Cradle — Weihao Tan, 北京智源人工智能研究院 (2024-03-05)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 视频, 文字提示 → 输出: 智能体行为与动作
- 核心想法: 证明通用智能体可以通过与玩家相同的屏幕进入商业三维游戏，代价是速度远低于实时。
- 内容: 一个框架，让多模态大语言模型只凭截图和键鼠输出就能完成《荒野大镖客：救赎 2》的主线任务，并可迁移到《星露谷物语》《城市：天际线》和日常软件。
- 实现方式: 由 GPT-4V / GPT-4o 模型循环执行信息收集、自我反思、任务推断、技能整理、动作规划与记忆，编写并复用发出键鼠事件的技能代码。
- 能力维度: 反应性, 适应性
- 论文: https://arxiv.org/abs/2403.03186 (arXiv)
- 视频: https://www.youtube.com/watch?v=ay5gBqzPcDE
- 图片: https://baai-agents.github.io/Cradle/images/cradle-banner.png
- 项目主页: https://baai-agents.github.io/Cradle/
- 代码: https://github.com/BAAI-Agents/Cradle

#### Mindcraft — Kolby Nottingham (2024-02-17)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 一种低成本、易改造的方式，把会说话、会行动的 AI 玩家放进与人共享的三维世界，几乎是现成的多智能体社会试验平台。
- 内容: 一个开源机器人框架：大语言模型智能体以玩家身份加入 Minecraft 服务器，可以与人交谈，会采矿、合成、建造、战斗与聊天，为新任务自行编写代码，并与其他机器人合作或争执。Emergent Garden 频道中多个模型一起生存的视频让它广为人知；2025 年基于它构建的 MineCollab 基准用于测试协作能力。
- 实现方式: 基于 Mineflayer 机器人库的 Node.js 智能体循环：大语言模型（默认 OpenAI，也支持其他服务商与本地模型）读取聊天与游戏状态，调用内置命令或编写沙箱化的 JavaScript，并记录自身进展；在 MineCollab 中，当智能体必须交流详细计划时，表现最多下降 15%，作者认为沟通是主要瓶颈。
- 能力维度: 共创与能动性, 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2504.17950 (arXiv)
- 视频: https://www.youtube.com/watch?v=NTHWMk5pcYs
- 图片: https://mindcraft-minecollab.github.io/steve.png
- 项目主页: https://kolbynottingham.com/mindcraft/
- 代码: https://github.com/mindcraft-bots/mindcraft

#### Voyager — Guanzhi Wang, 英伟达 (2023-05-25)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 智能体行为与动作
- 核心想法: 把学到的东西存成代码的智能体，能在开放世界里持续成长；后来的 NPC 与世界智能体系统也沿用了这一模式。
- 内容: 一个无需人工干预、自己玩 Minecraft 的 GPT-4 智能体：它自行提出下一个目标，编写 JavaScript 代码去完成，并把有效代码存为可复用技能，从徒手砍树一路做到挖出钻石。
- 实现方式: 由自动课程、结合环境反馈与执行报错和自我验证的迭代提示循环，以及向量索引的技能库，通过 Mineflayer API 驱动 GPT-4；作者报告获取的独特物品数为此前方法的 3.3 倍，科技树进度最快提升 15.3 倍。
- 能力维度: 适应性, 持久性
- 论文: https://arxiv.org/abs/2305.16291 (arXiv)
- 视频: https://voyager.minedojo.org/assets/videos/gallery/diamond.mp4
- 图片: https://voyager.minedojo.org/assets/images/components.png
- 项目主页: https://voyager.minedojo.org/
- 代码: https://github.com/MineDojo/Voyager

#### 视频预训练（VPT）（Video PreTraining (VPT)） — OpenAI (2022-06-23)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 视频 → 输出: 智能体行为与动作
- 核心想法: 只要用少量标注数据训练模型去推断视频中缺失的操作，互联网视频就能教会智能体行动；NitroGen 等后来的游戏智能体正是放大了这一方法。
- 内容: 一个 Minecraft 智能体：通过观看约 7 万小时无标注的 YouTube 游戏视频，学会以每秒 20 帧、用普通键盘鼠标玩游戏；微调后能制作钻石工具，这一任务熟练玩家约需 20 分钟、约 2.4 万次操作。
- 实现方式: 先用约 2,000 小时外包玩家的游戏记录训练逆动力学模型，为网络视频标注操作；再在这些伪标注视频上预训练大型行为克隆策略，并通过模仿学习与强化学习微调。
- 参数: ~70,000 h of video · 20 Hz keyboard and mouse · diamond pickaxe after RL fine-tuning
- 能力维度: 情境多样性, 反应性
- 论文: https://arxiv.org/abs/2206.11795 (NeurIPS 2022)
- 视频: https://www.youtube.com/watch?v=fJn9B64Znrk
- 项目主页: https://openai.com/index/vpt/
- 代码: https://github.com/openai/Video-Pre-Training

#### MineDojo — Linxi (Jim) Fan, 英伟达 (2022-06-17)
- 类型: 数据集 / 基准 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 视频 → 输出: 智能体行为与动作
- 核心想法: 把一款游戏以及人们发布的相关内容，变成开放式智能体共享的基准；此后的大多数 Minecraft 智能体都在它上面接受评测。
- 内容: 一个 Minecraft 研究框架：在程序化生成的世界中提供数千个以语言描述的开放式任务，并配套由 YouTube 视频、维基页面与 Reddit 帖子组成的互联网规模知识库，以及用作智能体奖励的视频-语言模型 MineCLIP。
- 实现方式: 在 MineRL 之上构建的模拟器套件，包含程序化任务与创造性任务；MineCLIP 在时间对齐的 YouTube 视频与字幕对上做对比学习，评估智能体最近画面与文字目标的匹配程度，作为强化学习的奖励。
- 参数: 3,000+ tasks · 730,000+ YouTube videos · 7,000+ wiki pages · 340,000+ Reddit posts
- 能力维度: 情境多样性, 情境可达性
- 获奖与认可: NeurIPS 2022 Outstanding Paper Award
- 论文: https://arxiv.org/abs/2206.08853 (NeurIPS 2022 Datasets and Benchmarks)
- 视频: https://minedojo.org/videos/pull_video.mp4
- 图片: https://minedojo.org/images/card/youtube.png
- 项目主页: https://minedojo.org/
- 代码: https://github.com/MineDojo/MineDojo

#### XLand：开放式学习智能体（XLand: Open-Ended Learning Agents） — 谷歌 DeepMind (2021)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入:  → 输出: 智能体行为与动作
- 核心想法: SIMA 与“生成世界中的智能体”的先声：通用性来自在生成的情境空间中训练，而不是单一的人工任务。
- 内容: 在 XLand（一个由程序生成的三维世界与多人游戏构成的宇宙）中训练的智能体，学会了尝试、合作、利用物体等通用行为，随后无需再训练就能玩捉迷藏、夺旗等未见过的游戏。
- 实现方式: 采用基于种群的深度强化学习，并以动态课程按每个智能体当前能力生成世界、目标与同伴，在留出的任务上进行零样本评估。
- 能力维度: 情境多样性, 适应性
- 论文: https://arxiv.org/abs/2107.12808 (arXiv)
- 视频: https://www.youtube.com/watch?v=lTmL7jwFfdw
- 项目主页: https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play/

#### 多智能体捉迷藏（Multi-Agent Hide and Seek） — OpenAI (2019)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入:  → 输出: 智能体行为与动作
- 核心想法: “世界中的智能体”的先声：仅靠对抗，就产生了一连串没人设计过的策略。
- 内容: 在三维物理世界中通过强化学习训练的躲藏者与寻找者队伍，在数亿局游戏中自己学会用箱子搭堡垒、用坡道翻墙，甚至利用物理引擎漏洞。
- 实现方式: 在 MuJoCo 环境中，用 PPO 与以实体为中心的注意力策略进行多智能体自我博弈；识别出六个阶段的涌现策略，并与内在动机基线对比。
- 能力维度: 行为似真性, 反应性
- 论文: https://arxiv.org/abs/1909.07528 (ICLR 2020)
- 视频: https://www.youtube.com/watch?v=kopoLzvh5jY
- 项目主页: https://openai.com/index/emergent-tool-use/
- 代码: https://github.com/openai/multi-agent-emergence-environments

### NPC 与角色平台

游戏与 XR 中对话角色的引擎：Inworld、Convai、ACE，以及已上线游戏中的 AI NPC。

#### WorldMind — Zhiyang Deng, 腾讯 (2026-08-18)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 交互式帧流, 智能体行为与动作
- 核心想法: 把生成角色“决定做什么”与“如何被画出来”分开，就得到一个可检查的决策层；实验要控制并记录 NPC 行为，正需要这样的接口。
- 内容: 一个游戏世界模型：首领角色的下一步动作，由从生成画面中重建出的显式游戏状态来决定，而不是隐含在视频生成器里，或由外部直接给定。项目页展示了连续一小时的闭环首领战。
- 实现方式: 四层闭环：理解层从生成画面中构建紧凑状态，决策层规划 NPC 动作，控制层将其转为时间对齐的条件，经蒸馏的视频生成器渲染结果；训练数据为 BOSS-140K，即由智能体自动采集、与游戏内部状态配对的游戏视频。
- 参数: BOSS-140K dataset · 1-hour continuous rollout · two-step distilled generator · preferred over baselines in ~70% of pairwise comparisons
- 能力维度: 行为似真性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2608.21439 (arXiv)
- 视频: https://teawhite.cn/WorldMind/assets/rollout-1h-6x.mp4
- 图片: https://teawhite.cn/WorldMind/assets/teaser.webp
- 项目主页: https://teawhite.cn/WorldMind/

#### NVIDIA ACE 游戏智能体 SDK（NVIDIA ACE Game Agent SDK） — 英伟达 (2026-06-16)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 文字提示, 场景规格、代码与规则 → 输出: 对话 / 文本, 智能体行为与动作, 语音 / 声音
- 核心想法: PUBG Ally 与《全面战争》顾问所用的 NPC 技术栈，如今成了免费的本地工具包；实验室无需云端费用、也不必担心供应商更换底层模型，就能运行会说话、会行动的角色。
- 内容: 一个开源的 C/C++ 框架，于 Unreal Fest 2026 以测试版发布，用于构建完全在玩家 RTX GPU 上运行的游戏角色：包括保存对话历史并驱动多步工具调用的智能体 API、无状态的对话 API，以及面向游戏自身数据的检索 API。同时推出的 Unreal Engine 5 插件提供本地语音识别、小语言模型与语音合成。
- 实现方式: 针对 RTX 硬件上小模型优化的轻量智能体循环，支持工具调用与语义-词法混合检索；UE5 插件内置 nemo-conformer-ctc-120m 语音识别、GGUF 格式的 Qwen 3.5 4B 模型与 Chatterbox Turbo 350M 语音合成，可通过蓝图或 C++ 调用。
- 参数: C/C++ · on-device (GeForce RTX) · Qwen 3.5 4B SLM · ASR 120M · TTS 350M · beta
- 能力维度: 创作可及性, 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=4syKq_OrbGA
- 图片: https://developer-blogs.nvidia.com/wp-content/uploads/2026/06/ai-game-character.gif
- 项目主页: https://developer.nvidia.com/blog/build-on-device-ai-companions-with-the-nvidia-ace-game-agent-sdk-and-unreal-engine-5-plugins/
- API 文档: https://developer.nvidia.com/ace-for-games
- 代码: https://github.com/NVIDIA/game-agent-sdk

#### Look2React：让 VR NPC 通过视觉引导作出动态反应（Look2React） — Ritik Vatsal (2026-03-31)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 图像 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 像潜行游戏那样用注视和距离来触发，给角色一双“眼睛”，它们就能回应肢体语言，而且成本低到只在需要时运行。
- 内容: 能对所见作出反应的 VR NPC：当玩家注视并走近 NPC 时，NPC 视角的画面会被送进一个基于视觉的推理模型，由它根据玩家的姿势和当时的情境选择身体姿态和一句台词。
- 实现方式: 以注视和距离触发，截取 NPC 的视角画面送入视觉语言推理模型，由其选择姿态与文本回应；在一款 RPG 中与仿照当代游戏的 NPC 对比（N = 20），玩家与 NPC 的互动更频繁、更多次，报告的社会临场感显著更高。
- 参数: N = 20
- 能力维度: 反应性, 行为似真性
- 论文: https://doi.org/10.1109/TVCG.2026.3679121 (IEEE TVCG 2026 (IEEE VR 2026))
- 视频: https://www.youtube.com/watch?v=GFnAT7k43ME
- 项目主页: https://doi.org/10.1109/TVCG.2026.3679121

#### 与生成式 AI NPC 对话：VR 游戏中玩家与语音智能体的互动（Dialogs with GenAI NPCs） — Nima Zargham (2026-02-02)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 对话 / 文本, 语音 / 声音
- 核心想法: 与 NPC 自由对话让玩家感到沉浸，直到对话出错：77% 的人遇到过语音识别错误，而错误或离题的回答比延迟更常打断游戏。
- 内容: Office Whispers 是一款运行在 Quest 2 上的语音 VR 解谜冒险游戏，玩家通过与四个由 Inworld 驱动的 NPC（经理、维修工、设计师和实习生）自由交谈来解开谜团；研究者对加拿大和荷兰的 48 名玩家进行了问卷与访谈。
- 实现方式: 由 Inworld 提供语音识别、对话记忆和大语言模型回复，并以语音输出；探索性研究，N = 48，使用玩家体验量表（PXI）、自编问卷和半结构化访谈，角色设置有两个互换性别的版本。
- 参数: Quest 2 · 4 NPCs · N = 48
- 能力维度: 行为似真性, 时间响应性
- 论文: https://doi.org/10.1080/10447318.2026.2620647 (International Journal of Human–Computer Interaction, 2026)
- 项目主页: https://doi.org/10.1080/10447318.2026.2620647

#### Teammates（育碧 AI 队友实验）（Teammates） — 育碧 (2025-11-21)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频 → 输出: 对话 / 文本, 语音 / 声音, 智能体行为与动作
- 核心想法: 把生成式 NPC 从“聊天”推进到“协同行动”：在实时战斗情境中，自然语音成为指挥队友的操作方式。
- 内容: 一个可游玩的第一人称射击关卡：玩家用语音向两名 AI 队友 Pablo 与 Sofia，以及游戏内助手 Jaspar 下达指令；Jaspar 能标记敌人、讲解背景故事、调整设置或暂停游戏。该实验曾向数百名玩家开放测试。
- 实现方式: 基于育碧 Snowdrop 引擎；语音被转写后，与游戏状态上下文一起交给大语言模型层（据报道为 Google Gemini 与内部中间件）理解，由其选择小队行为并生成配音回复。
- 能力维度: 反应性, 时间响应性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=y6uBzRpqT3w
- 图片: https://staticctf.ubisoft.com/J3yJr34U2pZ2Ieem48Dwy9uqj5PNUQTn/5YY8eeQIZh8QolUZwzJOhF/8a826f0cfcca1a41dda148c808096435/Ubisoft_Teammates_XP_Sofia_and_Pablo.jpg
- 项目主页: https://news.ubisoft.com/en-us/article/3mWlITIuWuu0MoVuR6o8ps/ubisoft-reveals-teammates--an-ai-experiment-to-change-the-game

#### Whispers from the Star — Anuttacon (2025-08-14)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 一整款商业游戏建立在单个 LLM 角色与开放语音对话之上，检验一段关系能否撑起完整体验。
- 内容: 一款互动科幻故事：玩家通过通讯器与困在外星球的宇航员 Stella 交谈，帮助她活下去；没有对话选项，她接下来做什么取决于玩家说了什么。Anuttacon 已宣布，游戏将于 2026 年 12 月 24 日永久停止运营，距发售 16 个月，理由是公司政策调整；玩家可在 2027 年 2 月 23 日前申请退款。
- 实现方式: 很可能是专有的大语言模型管线：语音识别、Stella 的人设与剧情状态模型、合成语音以及渲染的角色动画；Anuttacon 未公开技术细节。
- 能力维度: 时间响应性, 共创与能动性, 行为似真性
- 视频: https://www.youtube.com/watch?v=3hnIPdVZK1A
- 图片: https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3730100/f4c10b5b4ad08b6e879bb53ffa12f5123cca760e/header.jpg?t=1764897761
- 项目主页: https://store.steampowered.com/app/3730100/

#### 《堡垒之夜》AI 达斯·维达（AI Darth Vader in Fortnite） — Epic Games (2025-05-16)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本, 智能体行为与动作
- 核心想法: 迄今规模最大的授权 LLM 角色公开测试，也清楚表明：角色的声音与人设在上线前必须有护栏。
- 内容: Fortnite 玩家可以招募达斯·维达加入小队，并用麦克风与他交谈；他以合成的 James Earl Jones 声音回答。上线数小时内就有玩家诱导他说脏话，Epic 随即修补。这项技术随后以 Persona 装置开放给创作者，后更名为 Conversations，并于 2026-04-16 作为 UEFN 实验功能推出（尚不能发布作品）。
- 实现方式: 按键说话的语音交给带有维达人设提示的 Google Gemini 2.0 Flash，文字回复再由 ElevenLabs Flash v2.5 以模仿 Jones 的声音合成（Jones 生前于 2022 年把声音权利授予迪士尼）；据报道 Conversations 使用 Gemini 3.1 Flash-Lite 与 ElevenLabs。
- 能力维度: 时间响应性, 反应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=M7spbUI40NQ
- 项目主页: https://www.fortnite.com/news/bring-npcs-to-life-with-ai-powered-conversations

#### GARP：实时生成式智能体村庄（GARP (Generative Agents Realtime Playground)） — Studio Atelico (2025-01-08)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 生成式智能体小镇不再需要云端预算：在本地运行时，一整个群体可以在游戏或 VR 场景中实时生活。
- 内容: 一个技术演示：村庄里有 20 多个生成式智能体，各有性格、记忆与日程，会建立关系、相互回应；它仿照斯坦福的 Smallville 重新实现，在一块 NVIDIA RTX 3090 上实时运行，而不是依赖缓慢且收费的云端回合。
- 实现方式: Atelico 的本地端引擎运行自研小语言模型，配合认知记忆架构与可热切换的适配器；Atelico 称原版 Smallville 以回合方式运行，每模拟一个游戏日约需 500 美元，而 GARP 在本地运行，没有按次费用。
- 参数: 20+ agents · real-time · one RTX 3090
- 能力维度: 行为似真性, 持久性, 时间响应性
- 视频: https://www.youtube.com/watch?v=xT_vi2maxuM
- 图片: https://atelico.studio/images/og/home.png
- 项目主页: https://atelico.studio

#### 《永劫无间》AI 队友（NARAKA: BLADEPOINT AI Teammate） — 网易游戏, 英伟达 (2025-01-06)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入:  → 输出: 智能体行为与动作
- 核心想法: 最早在大型中国动作游戏中上线的 LLM 队友之一，运行在玩家的 GPU 上而不是服务器上。
- 内容: 自 2025 年 3 月 27 日起，网易《永劫无间》手游 PC 版（国服）玩家可以在自由训练中邀请一名本地运行的 AI 队友：它与玩家并肩作战、寻找玩家需要的物品、交换装备，并建议解锁哪些技能。
- 实现方式: 很可能由本地 GeForce RTX GPU 上运行的英伟达 ACE 小语言模型选择高层行动与建议，再由游戏自身的战斗 AI 执行具体操作；网易未公开模型细节。
- 能力维度: 反应性, 适应性
- 视频: https://www.youtube.com/watch?v=I65tiaHQuFk
- 图片: https://www.nvidia.com/content/dam/en-zz/Solutions/geforce/news/nvidia-ace-naraka-bladepoint-inzoi-launch-this-month/nvidia-ace-inzoi-naraka-bladepoint-mobile-pc-version-launch-this-month-ogimage.jpg
- 项目主页: https://www.nvidia.com/en-us/geforce/news/nvidia-ace-naraka-bladepoint-inzoi-launch-this-month/

#### PUBG Ally（AI 队友）（PUBG Ally） — 魁匠团, 英伟达 (2025-01-06)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频 → 输出: 智能体行为与动作, 对话 / 文本, 语音 / 声音
- 核心想法: 一个在快节奏竞技游戏中既能说话又能行动的队友，运行在玩家自己的 GPU 上，而不是云端。
- 内容: 《绝地求生》中可语音交流的 AI 队友：用游戏术语报点、分享物资、驾驶载具并与玩家并肩作战。魁匠团称之为“可共玩角色”（CPC）；在 CES 2025 与 GDC 2026 展示后，于 2026 年 6 月 17 日至 30 日在 Steam 版 PUBG 街机模式中以“Ally 双排模式”进行了为期两周的公开测试。
- 实现方式: 最初通过英伟达 ACE 使用 Mistral-NeMo-Minitron-8B 小语言模型展示；随后魁匠团从“行为树 + 小模型”的工作流，转向在蒸馏后的本地 Nemotron 模型上运行的自主工具调用智能体循环，并加入长期记忆（CES 2026 宣布）。
- 能力维度: 反应性, 时间响应性, 适应性
- 视频: https://www.youtube.com/watch?v=ukV-ZUJ1mTo
- 图片: https://www.nvidia.com/content/dam/en-zz/Solutions/geforce/news/nvidia-ace-autonomous-ai-companions-pubg-naraka-bladepoint/nvidia-ace-autonomous-ai-companions-ogimage.jpg
- 项目主页: https://www.krafton.ai/blog/pubg_ally_nemotron/

#### inZOI Smart Zoi — 魁匠团, 英伟达 (2025-01-06)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 大众市场游戏中整座由 LLM 驱动居民构成的模拟小镇，并在本地运行，接近一个可玩的 Smallville。
- 内容: 在魁匠团的人生模拟游戏 inZOI 中，Smart Zoi 让城市里的每个居民依照自己的人生目标行动、对周围事件作出反应，并根据当天经历调整第二天的日程，而不是等待玩家指令；玩家可以实时查看 Smart Zoi 的内心想法并加以引导。这一实验性设置随游戏于 2025 年 3 月在 Steam 抢先体验上线，需要 GeForce RTX GPU。
- 实现方式: 通过英伟达 ACE 在本地运行的 5 亿参数 Mistral-NeMo-Minitron 小语言模型，依据目标、记忆与反思，从游戏动作集中为每个 Zoi 选择下一步行动，再由游戏模拟系统执行并呈现动画。
- 参数: 0.5B-parameter SLM · on-device · GeForce RTX
- 能力维度: 行为似真性, 情境多样性, 反应性
- 视频: https://www.youtube.com/watch?v=Pk9z1upOj3U
- 图片: https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2456740/89acee5c3d965af802002617d6c130e5e03bd240/header.jpg?t=1792094410
- 项目主页: https://www.nvidia.com/en-us/geforce/news/nvidia-ace-naraka-bladepoint-inzoi-launch-this-month/

#### AI People（AI NPC 沙盒游戏）（AI People） — GoodAI (2024-09-19)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 智能体行为与动作, 对话 / 文本
- 核心想法: 让玩家自己设定情境与角色，再观察大语言模型角色如何演绎；但云端成本与不明朗的商业模式也可能让这样的世界终止。
- 内容: 一款沙盒游戏：每个角色都是有自己情绪与动机的大语言模型智能体；玩家与他们交谈，创建并分享自定义情境，在约十分钟的游玩中观察故事自然展开。测试版于 2024 年 9 月 19 日开放，月费 10 美元；到 2026 年 10 月，游戏网站已跳转到 GoodAI 首页，现状不明。
- 实现方式: 云端大语言模型根据情境描述与每个角色的记忆，驱动 NPC 的对话、情绪与行动选择，这也是 GoodAI 采用订阅收费的原因；GoodAI 也是 CES 2025 上列出的 NVIDIA ACE 合作方。
- 参数: ~10-minute sessions · US$10/month (alpha)
- 能力维度: 行为似真性, 共创与能动性, 创作可及性
- 视频: https://www.youtube.com/watch?v=3XtqQBt-W0Y
- 图片: https://www.goodai.com/wp-content/uploads/2024/08/AIPeople_Banner_02_ALPHA-1024x576.jpg
- 项目主页: https://www.goodai.com/ai-people-alpha-release-date-announced/

#### Convai — Convai (2023)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 对话 / 文本, 语音 / 声音, 智能体行为与动作
- 核心想法: 从一份书面角色设定直达三维或 XR 场景中具身 NPC 的现成路径，无需自建语音与动作管线。
- 内容: 一个用于构建角色的平台：角色能进行语音对话、感知周围环境，并执行取物、引导玩家等动作；提供 Unreal Engine、Unity 与网页三维插件，也用于 VR 训练场景。
- 实现方式: 在网页后台配置角色（背景、知识库、声音、动作）；引擎把语音识别、带动作选择的大语言模型回复、语音合成与口型同步流式传给游戏客户端，并支持 NPC 之间的对话与实时游戏状态上下文。
- 能力维度: 创作可及性, 反应性, 时间响应性
- 视频: https://www.youtube.com/watch?v=q3Th60XdhSs
- 图片: https://cdn.prod.website-files.com/66f6655083b0f778e338eebf/66fba91c8dc2a2d8413cf159_openGraph.jpg
- 项目主页: https://convai.com/
- API 文档: https://docs.convai.com/

#### Suck Up! — Proxima (2023-12)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 对话 / 文本, 语音 / 声音, 智能体行为与动作
- 核心想法: 把说服 LLM 角色作为全部玩法，也展示了玩家如何试探并突破角色提示词。
- 内容: 一款喜剧游戏：玩家扮演吸血鬼，借助伪装和即兴谎言说服由 AI 驱动的镇民开门；每位居民都有自己的性格，并对玩家说的话作出反应。2025 年 10 月登陆 Steam。
- 实现方式: 很可能为每个角色调用云端大语言模型，结合人设提示与游戏状态上下文（伪装、时间、此前的拜访），配合语音输入识别与合成回复；开发者未公开细节。
- 能力维度: 反应性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=JkObwtlXtC4
- 图片: https://cdn.prod.website-files.com/6642c397a9d95685228ac4f3/6644f0c6bc2113e41247eb9e_Suck%20Up!.png
- 项目主页: https://www.playsuckup.com/

#### Mantella（《上古卷轴 V》AI NPC 模组）（Mantella） — Art from the Machine (2023-08-19)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 一个大型手工构建的世界，加上语音识别、大语言模型与声音克隆，就能与其中全部角色进行开放式对话；这为在现成三维世界中搭建对话场景提供了低成本的模板。
- 内容: 一个免费模组：玩家可以直接开口与《上古卷轴 V：天际》（后来也包括《辐射 4》）中的 1,000 多个 NPC 交谈，并听到他们以各自的合成声音回答；角色会记住之前的对话，也能感知游戏中发生的事件。
- 实现方式: 用 Whisper 或 Moonshine 转写语音，由云端或本地大语言模型根据每个 NPC 的人物小传、对话记忆与当前游戏事件生成回复，再用 xVASynth、Piper 或 XTTS 以角色原有的游戏嗓音说出并口型同步。
- 参数: 1,000+ NPCs · Skyrim, Fallout 4
- 能力维度: 反应性, 持久性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=FLmbd48r2Wo
- 图片: https://raw.githubusercontent.com/art-from-the-machine/Mantella/main/img/mantella_trailer.gif
- 项目主页: https://art-from-the-machine.github.io/Mantella/index.html
- 代码: https://github.com/art-from-the-machine/Mantella

#### NVIDIA ACE 游戏演示：Kairos（NVIDIA ACE for Games: Kairos demo） — 英伟达, Convai (2023-05-28)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 对话 / 文本, 语音 / 声音, 虚拟人（脸 / 身体）
- 核心想法: 确立了“语音输入、语音加面部输出”游戏角色模板的演示：语音识别、带人设的大语言模型、语音合成与音频驱动面部动画串成一个循环。
- 内容: 在光线追踪的 Unreal Engine 5 拉面店里，玩家开口与店主 Jin 交谈，他用语音回答并带有口型同步的面部动画，且始终符合自己的背景设定。在 Computex 2023 主题演讲中展示。
- 实现方式: Convai 的角色平台基于英伟达 ACE 模块运行：Riva 语音识别与合成、注入 Jin 背景故事并带护栏的 NeMo 语言模型，以及根据合成语音生成面部动画的 Audio2Face。
- 能力维度: 时间响应性, 感知真实感, 行为似真性
- 视频: https://www.youtube.com/watch?v=5R8xZb6J3r0
- 图片: https://iprsoftwaremedia.com/219/files/20234/646ec444b3aed34ea82f0ed7_nvidia-ace-for-games/nvidia-ace-for-games_b71f46a0-fffd-445d-984b-b531c995ecfb-prv.jpg?v=b71f46a0-fffd-445d-984b-b531c995ecfb
- 项目主页: https://nvidianews.nvidia.com/news/nvidia-ace-for-games-sparks-life-into-virtual-characters-with-generative-ai

## 生成式扩展现实体验

发生在头显与眼镜里的生成：混合现实中的现场共创、实时重绘的现实、生成式电影与演绎，以及 XR 平台已经上线的生成功能。

### MR / VR 中的现场共创

通过说话、草图或手势，把内容放进身边的空间：Editing Reality、LLMR、Social Conjuring……

#### XARA：生成扩展现实实验的多模态智能体系统（XARA） — Tareq Alsaleh (2026-10-15)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势 → 输出: 三维场景 / 世界, 智能体行为与动作
- 核心想法: 面向行为研究者本人的语音式实验场景生成，场景可以保存并作为实验条件反复使用。
- 内容: 交通研究者置身沉浸式 Unity 场景中，用语音下达指令，例如添加车辆、行人或街道设施并设定它们的运动；大语言模型流程据此搭建并保存驾驶、过街或街道设计情境，供行为实验使用。
- 实现方式: 双大语言模型架构先转写语音，再把它转成结构化指令并实时作用于 Unity XR 场景（创建物体、空间操作、动画控制与场景保存），并用手势辅助摆放；论文为系统描述，尚无用户研究。
- 能力维度: 创作可及性, 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2610.21067 (arXiv 2026)
- 视频: https://www.youtube.com/watch?v=A6PlUJB6QJU
- 图片: https://arxiv.org/html/2610.21067v1/transform5.png
- 项目主页: https://arxiv.org/abs/2610.21067

#### 生成式教程：为现实任务实时生成贴合情境的可视化指导（Generative Tutorial） — Muzhe Wu (2026-09-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 透视画面与实时环境 → 输出: 图像 / 全景图, 平面视频
- 核心想法: 指导根据现场画面生成，而不是事先录好的视频；参与者完成得更好，但生成错误会影响他们对指导的信任程度。
- 内容: 一个 AR 原型在用户做手工任务时观察其工作台，并为每一步生成目标图和简短示范视频，画面里是用户自己的工具和材料以及它们当前的状态。
- 实现方式: 先用 15 个现实任务对现有图像与视频生成模型做形成性测试，据此搭建流程：预测前序动作的视觉结果，并根据观察到的工作台生成每一步的图像与视频；24 人的实验室研究将其与预先制作的指导作比较。
- 能力维度: 适应性, 反应性
- 论文: https://arxiv.org/abs/2609.24955 (arXiv 2026)
- 图片: https://arxiv.org/html/2609.24955v1/figures/teaser.png
- 项目主页: https://arxiv.org/abs/2609.24955

#### 混合现实中的视觉生成式 AI 综述（Visual Generative AI in Mixed Reality: A Survey） — Duotun Wang (2026-08-18)
- 类型: 论文 / 综述
- 输入: 文字提示, 透视画面与实时环境 → 输出: 图像 / 全景图, 三维场景 / 世界
- 核心想法: 生成模型与 MR 交互设计在三个方面共同演进：沉浸式可视化、可控生成与合成数据。
- 内容: 一篇综述，考察视觉生成式 AI（二维与三维内容生成以及视觉语言模型）如何被用于 VR 与 AR；基于对 2018–2025 年 102 篇论文的深入审阅，按技术、交互设计与评估方法组织。
- 实现方式: 筛选 2018–2025 年国际会议与期刊发表的论文，再对 102 篇进行深入审阅，按二维与三维视觉内容生成、视觉语言模型集成、交互设计与评估进行编码。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://doi.org/10.1080/10447318.2026.2713822 (International Journal of Human–Computer Interaction, 2026)
- 项目主页: https://doi.org/10.1080/10447318.2026.2713822

#### Generative Proxy：为 AR 眼镜合成用于现实世界交互的代理式界面（Generative Proxy） — Xianhao Carton Liu, Mar Gonzalez-Franco (2026-08-10)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 场景规格、代码与规则, 透视画面与实时环境, 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 佩戴者操作的是房间的生成式抽象，而不是房间本身；现实中哪些部分可被操控、以何种方式操控，由生成器按设备和意图来决定。
- 内容: 在没有大视场显示、也没有手部和眼动追踪的轻量 AR 眼镜上，系统会生成代理界面：为远处、杂乱或被遮挡的真实物体生成虚拟替身，佩戴者用设备有限的输入方式就能操作它们，界面会按场景、任务和设备量身生成。
- 实现方式: 生成过程被表述为基于三类规格（场景、意图、设备能力）的约束合成，先枚举出有效的代理界面；再依据直接操纵理论中的语义距离与动作距离对候选排序，排序结合了基于规则的代价、大语言模型给出的人机工效评分，以及对入围候选的大语言模型一致性检查。原型运行于 Apple Vision Pro、Meta Quest 3、Meta Ray-Ban Display 和 Project Aria，并支持手表、手机与 Neural Band 输入；12 位 XR 开发者与研究者对生成界面给出了正面评价。
- 能力维度: 创作可及性, 适应性
- 论文: https://arxiv.org/abs/2608.08971 (UIST 2026)
- 视频: https://www.youtube.com/watch?v=N1YcwAxcPaQ
- 图片: https://arxiv.org/html/2608.08971v1/figs/Teaser.png
- 项目主页: https://arxiv.org/abs/2608.08971

#### PartInteractor：面向 XR 持续共创的意图驱动、部件感知三维创作（PartInteractor） — Jianan Jiang (2026-08-02)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势, 图像 → 输出: 网格 / 三维资产
- 核心想法: 把生成的物体当作部件层级来处理，一次性的“提示到物体”就变成了可持续的编辑，场景修改无需从头再来。
- 内容: 用户在 XR 头显中用语音描述、画草图或拍照来表达想要的物体；系统把它生成为由若干命名部件组成的三维资产，用户随后可以逐个部件地抓取、替换、换风格或重新生成。
- 实现方式: 由 LLM/VLM 解析器把语音、现场草图或头显拍摄的图像转成候选二维概念图（检索加生成），再用部件感知的图生三维模型生成按语义拆分的资产，在头显中按部件操作；并与整体重新生成的方式作对比评估。
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://arxiv.org/abs/2608.01335 (UIST 2026)
- 视频: https://horizonjohn.github.io/PartInteractor/static/videos/PartInteractor.mp4
- 图片: https://horizonjohn.github.io/PartInteractor/static/images/application.png
- 项目主页: https://horizonjohn.github.io/PartInteractor/
- 代码: https://github.com/SNeC-Lab-PSU/PartInteractor

#### “一语一世界”：生成式 AI 驱动的实时 VR 共创（One Word, One World） — Chen Yang (2026-07-31)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 网格 / 三维资产
- 核心想法: 语音驱动的生成改变的不只是速度，还有谁能参与：对三维经验很少的人，社会临场感与心理安全感提升最明显。
- 内容: 在共享的 VR 空间里，协作者只要说出一个物体，所有人眼前就会同时出现一个占位体，随后被生成的三维资产替换，任何参与者都可以移动和编辑它。一项被试内实验（N = 48）把它与从资产库搭建的方式作了比较。
- 实现方式: 多人 VR 环境中结合语音识别与生成式三维资产创建，提供共享占位体、软锁定、状态同步和作者可视化。被试内设计，N = 48，以资产库为基线：创作产出更高（p < .001），专家评定的设计质量更高（p = .007），社会临场感与心理安全感也更高。
- 参数: N = 48 within-subjects
- 能力维度: 共创与能动性, 创作可及性
- 论文: https://doi.org/10.1007/s10055-026-01434-y (Virtual Reality (Springer), 2026)
- 项目主页: https://link.springer.com/article/10.1007/s10055-026-01434-y

#### 超越对话：在 VR 中用空间锚定预览为大语言模型辅助的几何编辑消除意图歧义（Beyond Conversations: Spatially-Anchored Previews for Intent Disambiguation in LLM-Assisted Geometry Editing in Virtual Reality） — Junlong Chen (2026-07-25)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势 → 输出: 网格 / 三维资产, 对话 / 文本
- 核心想法: 当口头提出的场景修改请求有歧义时，把候选结果直接显示在原位，比靠对话澄清用的轮数更少。
- 内容: DisambVR 让人在 VR 中通过对 GPT-4o 助手说话来改变参数化三维几何体的形状；指令有歧义时，助手要么提出澄清问题，要么在提问的同时把候选修改以图片选项和物体上的紫色三维预览展示出来。在 24 人参加的被试内研究中，“提问加预览”比没有消歧时任务进展更平稳，对话轮数也少于另外两种条件；最佳表现与工作负荷没有差异。该文 2026 年 7 月以预印本发布，2026-11-20 正式发表于 Proceedings of the ACM on Human-Computer Interaction。
- 实现方式: 语音识别后的文本连同系统提示、消息历史、参数编辑历史和当前参数一起发送给 GPT-4o；模型要么直接修改，要么返回澄清问题和预览选项（Unity，Oculus Quest 2）。递进式被试内设计，N = 24：无消歧、澄清问题、问题加二维与空间锚定的三维预览；测量任务进展、对话轮数、NASA-TLX 与 UEQ-S。
- 参数: N = 24 · 3 conditions within-subjects · GPT-4o · Oculus Quest 2
- 能力维度: 创作可及性, 实验控制
- 论文: https://doi.org/10.1145/3859327 (Proceedings of the ACM on Human-Computer Interaction 10(8), 2026)
- 图片: https://arxiv.org/html/2607.23201v1/teaser-supertoroid-cqgp.png https://arxiv.org/html/2607.23201v1/workflow.png
- 项目主页: https://arxiv.org/abs/2607.23201

#### CoGen3D：为虚拟现实生成三维资产的人机协同设计智能体流程（CoGen3D） — Weiwei Jiang (2026-07-04)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 网格 / 三维资产, 图像 / 全景图
- 核心想法: 共同设计的资产与更高的投入度和情绪反应的变化相关，但人们仍更喜欢概念图而不是最终的三维模型，这反映出图像到三维之间的质量落差。
- 内容: 智能体先就用户想为 VR 场景添加的物体进行提问，给出概念图供确认，再生成三维资产并放入沉浸式场景；一项 120 人的研究比较了共同设计资产的人和只体验场景的人。
- 实现方式: 分阶段流程：由大语言模型智能体对话式地引出意图，确认概念图，再进行图生三维并直接部署到 Meta Quest 3 上六个情绪基调不同的 VR 场景；60 名设计者与 60 名验证者参与。
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://arxiv.org/abs/2607.03731 (arXiv 2026)
- 图片: https://arxiv.org/html/2607.03731v1/system_design.png
- 项目主页: https://arxiv.org/abs/2607.03731

#### 编辑现实：混合现实中与生成式 AI 的现场共创（Editing Reality） — Suibi Che-Chuan Weng, Ryo Suzuki (2026-06-12)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势, 透视画面与实时环境 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把生成当作可以在现场一轮轮塑造的材料，而不是在屏幕上敲下的一次性指令。
- 内容: 一个在真实房间里与生成式 AI 共同创作的混合现实系统：通过说话、画草图和直接抓取，人可以就地生成、修改、擦除和重新贴图锚定在身边的虚拟物体与重建物体。
- 实现方式: 设计研究（Research through Design）：结合语音、草图、直接操作与生成式三维和纹理模型迭代开发系统，并通过形成性工作坊与专家评审，提炼现场共创的设计框架。
- 能力维度: 共创与能动性, 创作可及性
- 论文: https://doi.org/10.1145/3800645.3813087 (DIS 2026)
- 视频: https://www.youtube.com/watch?v=PzxpJLmMLwk
- 项目主页: https://ryosuzuki.org/editing-reality

#### Prop-Chromeleon — Haoyu Wang (2026-05-01)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 透视画面与实时环境 → 输出: 网格 / 三维资产
- 核心想法: 把生成约束在真实物体的形状之内，任何家居物品都能成为生成内容的被动触觉道具。
- 内容: 手握一个水瓶，输入“魔法灯笼”，系统就生成一个贴合水瓶形状的虚拟灯笼并锚定在它上面，让你看到的与摸到的一致。
- 实现方式: 生成流程在扫描道具的几何约束下，根据文字提示生成三维资产并锚定在道具上；生成实验评估形状相似度与提示忠实度，用户研究则与静态道具比较真实感和乐趣。
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2605.00804 (DIS 2026)
- 视频: https://www.youtube.com/watch?v=IKRM-_YxGpM
- 图片: https://arxiv.org/html/2605.00804v2/figures/teaser.png
- 项目主页: https://arxiv.org/abs/2605.00804

#### 生成式 AI 赋能的 XR：在超能力与风险之间权衡（Empowered XR through Generative AI） — Yiliu Tang (2026-04-13)
- 类型: 论文 / 综述
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 三维场景 / 世界, 对话 / 文本
- 核心想法: 头显里的每一种生成式“超能力”都伴随着对自主性、隐私或透明度的风险，因此生成情境的防护措施必须与能力同步设计。
- 内容: CHI 2026 的一篇综合研究，梳理 135 项近期系统与研究，把大语言模型赋能的 XR 带给人的能力归为“超能力”：内在的（认知与感官增强）和外在的（改变环境与社交情境），并逐一对应其风险。
- 实现方式: 对 135 项 XR 中生成式 AI 的近期工作进行多阶段分析，得出内在与外在超能力及其风险（用户自主、数据安全、伦理透明）的分类，并提出设计准则与研究议程。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1145/3772318.3791307 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=azB-6roN0no
- 项目主页: https://doi.org/10.1145/3772318.3791307

#### GenerativeSurface：生成式 AI 辅助的混合现实三维概念设计语义支架（GenerativeSurface） — Yichen Chai (2026-03-31)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 草图与手势 → 输出: 网格 / 三维资产
- 核心想法: 生成的曲面是用来在上面画的，而不是成品，这样既保留了人的亲手设计，又解决了面对空白画布无从下手的问题。
- 内容: 在混合现实中，设计师用语言描述一个概念，GenerativeSurface 把它变成可交互的三维曲面，作为在空中画草图的支架，形成“描述、生成、草绘、迭代”的循环。
- 实现方式: 生成式 AI 把自然语言描述转成可编辑的三维曲面，放进 MR 工作空间供空中草绘；在工程概念设计任务中与基本几何体支架和徒手空中草绘作了对比评估。
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://doi.org/10.1109/TVCG.2026.3679098 (IEEE TVCG 2026 (IEEE VR 2026))
- 视频: https://www.youtube.com/watch?v=Emc7e7AvhSA
- 项目主页: https://doi.org/10.1109/TVCG.2026.3679098

#### Vibe Coding XR — Ruofei Du, 谷歌 (2026-03-25)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 开源权重 / 代码, 仅限研究
- 输入: 文字提示 → 输出: 智能体行为与动作, 三维场景 / 世界
- 核心想法: 为语言模型提供描述用户、房间与智能体的精简词汇，让一句话就能产出可运行的 XR 原型。
- 内容: 像“做一朵会对我的手作出反应的蒲公英”这样的提示词，会直接变成一个具备物理效果的混合现实应用，先在桌面的模拟房间里测试，再部署到头显。
- 实现方式: Gemini 基于 XR Blocks 的语义化“现实模型” WebXR API 生成代码；先在桌面模拟现实中循环测试，再部署到头显，并用 60 条提示组成的 VCXR60 与自动评估流程测量一次成功率。
- 参数: VCXR60: 60 prompts
- 能力维度: 创作可及性
- 论文: https://arxiv.org/abs/2603.24591 (ACM VRST 2026)
- 视频: https://www.youtube.com/watch?v=nknCzIxHHzw
- 图片: https://arxiv.org/html/2603.24591v2/vcxr_samples.png
- 项目主页: https://xrblocks.github.io/
- 代码: https://github.com/google/xrblocks

#### DreamCraft：VR 沉浸式原型的场景级与物体级生成流程（DreamCraft） — Cheng-Chih Tsai (2026-03-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 整场景生成与逐物体生成是两种不同的情境创作方式，这项研究把两者之间的取舍变成设计准则，而不是默认选项。
- 内容: DreamCraft 是一个 VR 原型工具，提供两种生成流程：一次生成整个可漫游的环境，或者用 AI 生成的资产逐个物体地搭建场景；12 位 VR 设计师试用了两种流程。
- 实现方式: VR 系统结合场景级生成（整个环境）与物体级生成（逐步添加资产），很可能由文字或语音提示驱动；12 位 VR 设计师参与的用户研究，从任务完成时间、创意探索和感知认知负荷几方面比较两种流程。
- 参数: N = 12 VR designers
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://doi.org/10.1109/VR67842.2026.00088 (IEEE VR 2026)
- 视频: https://www.youtube.com/watch?v=wmliWuwohqg
- 项目主页: https://doi.org/10.1109/VR67842.2026.00088

#### GenAssist：交互式提示驱动的 XR 程序生成（GenAssist） — Sruti Srinidhi (2026-03-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 生成的是程序而不是像素，得到的场景行为可以阅读、记录和重跑，这正是实验者对生成情境的要求。
- 内容: 用自然语言描述想要的 XR 程序，GenAssist 就会编写、运行并把它热插入正在运行的场景：放置基本几何体和三维模型、让它们动起来并接上交互，再通过场景里的虚拟相机检查结果、修改代码。
- 实现方式: 检索增强生成把平台文档与示例代码放入大语言模型提示；生成的脚本以热插拔方式运行，并通过闭环从虚拟相机渲染场景、把画面反馈回去修正程序。在 50 条提示的基准上评估（每次运行不到 10 秒，调用次数少于以往系统），并做了 18 人的用户研究（NASA-TLX 36.6）。
- 参数: <10 s per run · 50-prompt benchmark · N = 18
- 能力维度: 创作可及性, 实验控制
- 论文: https://doi.org/10.1109/VR67842.2026.00081 (IEEE VR 2026)
- 视频: https://www.youtube.com/watch?v=nA28_u0hOjU
- 项目主页: https://doi.org/10.1109/VR67842.2026.00081

#### HOICraft：基于视觉语言模型的 VR 部件级手物交互现场创作工具（HOICraft） — Dohui Lee (2026-02-09)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 生成的对象可以是世界如何回应双手，而不只是它的外观；大多数生成物体恰恰停留在不可交互的道具阶段。
- 内容: VR 设计师选中一个三维物体并说明意图，HOICraft 用 GPT-4o 判断哪些部件应当可交互，并推荐手部动作如何驱动它们（物理抓取、手势或触碰，操纵或动画），设计师随后在头显里测试和调整。
- 实现方式: GPT-4o 分析物体与设计意图，推荐可交互部件、手物交互属性，以及在五类交互设计（基于物理、手势或接触的操纵或动画）中排好序的手部到行为映射，并以 20 名参与者的偏好数据作为上下文示例。在 Meta Quest 3 上，12 位 VR 交互设计师的试错次数显著少于手动映射（p < .001），SUS 为 81。
- 参数: Meta Quest 3 · N = 12 designers · SUS 81
- 能力维度: 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2602.08219 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=-QvYgTRsOgI
- 项目主页: https://doi.org/10.1145/3772318.3790823

#### NeXus Print 共创沙盒（NeXus Print） — Ars Electronica Futurelab (2025-09)
- 类型: 体验 / 艺术作品 · 时序: 回合制
- 输入: 文字提示, 草图与手势 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 多人现场生成的公众版、节展规模的实践，被定位为集体头脑风暴与重新构想公共空间的工具。
- 内容: 多人戴上 Meta Quest 3 进入同一个 XR 空间，用简单的文字提示和手势生成三维物体与环境，一起搭建或重新想象一个世界。
- 实现方式: 在共享的 Quest 3 会话中，把手势交互与文字生成三维物体和环境结合起来（与大日本印刷合作开发）。
- 参数: Meta Quest 3 · multi-user
- 能力维度: 共创与能动性, 创作可及性
- 获奖与认可: Open Futurelab, Ars Electronica Festival 2025
- 视频: https://www.youtube.com/watch?v=HH4xfM-XL2Q
- 图片: https://ars.electronica.art/futurelab/files/2025/10/ars-electronica-2025-20cbettinagangl_4932x3288-1-2000x1000.jpg
- 项目主页: https://ars.electronica.art/futurelab/en/nexus-print/

#### 把孩子的画变成可玩的 XR 世界（Drawings into playable XR worlds） — Stijn Spanhove (2025-08-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 图像, 键盘与手柄动作 → 输出: 交互式帧流
- 核心想法: 动作条件世界模型流式进入 AR 眼镜的早期信号，唯一的创作步骤只是一幅画。
- 内容: 孩子画的一幅画被输入 Mirage 2 世界模型，在 Snap Spectacles 上于观者眼前展开为一个可以玩的世界。
- 实现方式: 概念验证：把画作为起始图像发送给 Dynamics Lab 的 Mirage 2 交互式世界模型，在 Spectacles 上显示生成的帧流，并把输入回传给模型。
- 能力维度: 共创与能动性, 反应性
- 视频: https://x.com/stspanho/status/1961138591934947462
- 项目主页: https://x.com/stspanho/status/1961138591934947462

#### Capybara — Lei Zhang (2025-08-11)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 网格 / 三维资产, 动作 / 动画, 智能体行为与动作
- 核心想法: 让孩子成为 AI 驱动 AR 的作者，而不只是观众。
- 内容: 孩子们用文生三维 AI 创造三维角色和配饰，通过自动绑骨和自己的身体动作让它们动起来，再编程设定角色如何回应摄像头识别到的真实物体。
- 实现方式: AR 可视化编程环境结合文生三维、自动绑骨、身体追踪和基于视觉的物体识别（作为可编程触发器）；在美国和阿根廷对 20 名儿童开展用户研究。
- 参数: user studies with 20 children (US, Argentina)
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://arxiv.org/abs/2508.08467 (UIST 2025)
- 视频: https://www.youtube.com/watch?v=paJP8B8btVk
- 图片: https://arxiv.org/html/2508.08467v2/Figures/Teaser_Figure_V20.png
- 项目主页: https://arxiv.org/abs/2508.08467

#### EchoLadder — Zhuangze Hou (2025-08-04)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 三维场景 / 世界
- 核心想法: 把生成拆成可逆、渐进的建议，让人持续掌舵场景，而不是被动接受 AI 的一次性结果。
- 内容: VR 设计者可以用任意抽象程度的口头指令（“更温馨一点”“在沙发旁放盏灯”）提出要求，系统给出具体的场景修改，并可一键应用、重做或撤回。
- 实现方式: 大型视觉语言模型读取当前 VR 场景与口头指令，通过渐进式设计流程给出具体编辑建议；做了消融实验，以及与无建议基线对比的用户研究。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2508.02173 (UIST 2025)
- 视频: https://www.youtube.com/watch?v=mSZTSsDLjRE
- 图片: https://arxiv.org/html/2508.02173v1/Pic_table/Teaser.png
- 项目主页: https://arxiv.org/abs/2508.02173

#### ImaginateAR — Jaewook Lee, Niantic Spatial (2025-04-30)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 把对真实地点预先计算的场景理解与快速三维生成结合，让任何人都能在任何地方用说话来创作 AR。
- 内容: 在户外，人说一句“一条在篝火旁享受的龙”，手机 AR 应用就生成三维资产并把它们布置在真实的公园或街道里，之后还可以手动调整。
- 实现方式: 移动 AR 工具结合离线构建的户外场景图、快速文生三维资产流程与基于大语言模型的布局推理；做了技术评估与三阶段用户研究（N=20）。
- 参数: mobile AR · user study N=20
- 能力维度: 创作可及性, 情境可达性
- 论文: https://arxiv.org/abs/2504.21360 (UIST 2025)
- 视频: https://www.youtube.com/watch?v=G9mH1HKSPkg
- 图片: https://nianticspatial.github.io/imaginatear/resources/social_card.png
- 项目主页: https://nianticspatial.github.io/imaginatear/

#### 会说话的日常物件：AI 驱动的 AR 角色（AI-Powered Talking Characters on Everyday Objects） — Nozomu Iwai, Preferred Networks (2025-04-25)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 对话 / 文本, 语音 / 声音, 虚拟人（脸 / 身体）
- 核心想法: 把生成角色扎根于真实物体及其周边环境，让对话指向真实存在的东西。
- 内容: 透过 AR 头显或手机，水壶、植物或椅子会长出动画面孔，拥有与自身用途相符的性格，和你聊起这个房间，并在周围发生变化时作出反应。
- 实现方式: 语言、视觉与语音模型为每个识别出的物体赋予性格，并根据其功能与场景变化生成对话；在 HoloLens 2 和安卓手机上做了初步评估。
- 能力维度: 行为似真性, 反应性
- 论文: https://doi.org/10.1145/3706599.3719978 (CHI 2025 Extended Abstracts)
- 视频: https://www.youtube.com/watch?v=RkRc7TRDPDQ
- 项目主页: https://doi.org/10.1145/3706599.3719978

#### Sketch2Terrain — Tianyi Xiao (2025-04-25)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 草图与手势 → 输出: 网格 / 三维资产, 三维场景 / 世界
- 核心想法: 从草图实时生成地形，让非专业者能把记忆中的地貌表达出来，也为研究者提供统一的数据采集环境。
- 内容: 人在 AR 中徒手画几笔三维线条，生成模型就实时把它们变成带有山丘与山谷的完整地形。
- 实现方式: 以徒手 AR 笔画为条件，生成式地形模型实时输出高程网格；被试间研究（N=36）将其与传统草图地图比较。
- 参数: between-subjects study N=36
- 能力维度: 创作可及性, 时间响应性, 实验控制
- 论文: https://doi.org/10.1145/3706598.3713467 (CHI 2025)
- 视频: https://www.youtube.com/watch?v=DPvd_EmxzVg
- 项目主页: https://doi.org/10.1145/3706598.3713467

#### Figmin XR 的 AI 创作工具（Figmin XR AI creation tools） — Figmin XR (2024)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 网格 / 三维资产, 智能体行为与动作
- 核心想法: 一款消费级头显应用：生成的资产与生成的行为都直接落在你所站立的空间里。
- 内容: 在混合现实创作应用 Figmin XR 中，用户可以通过内置浏览器里的 Luma Genie 用文字生成三维模型并放进房间，后来还能让语言模型编写脚本，让物体变得可交互。
- 实现方式: 把 Luma Genie 的文生三维结果导入为场景物体，并由大语言模型（2025 年包括 GPT-5）基于 Figmin XR 的脚本 API 编写代码。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=PFY1mk4gzjs
- 项目主页: https://figmin.com

#### LIVE-GS：大语言模型驱动的物理感知高斯泼溅交互式 VR（LIVE-GS） — Haotian Mao (2024-12-12)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 多视角拍摄 / 扫描, 键盘与手柄动作 → 输出: 高斯泼溅 / 辐射场, 动态三维 / 4D
- 核心想法: 让语言模型为采集到的场景编写物理属性，无需模拟专家调参，就能让一个真实地点在 VR 中可触碰、可破坏。
- 内容: LIVE-GS（上海交通大学与上海人工智能实验室；arXiv 2024-12-12，发表于 IEEE VR 2026 / TVCG）把静态的高斯泼溅场景变成可物理交互的 VR：GPT-4o 根据渲染视图在约 10 秒内估计每个物体的物理属性，之后 Quest 3 用户就能推、扔、弯折或打碎物体；在示例中，玩偶会摆动，杯子会碎裂，球打到锤子上会弹开。
- 实现方式: 先从三维高斯场景中分割出物体，由 GPT-4o 根据渲染图像推断质量、弹性等参数；弹性体用 XPBD 模拟，刚体借助不可见的代理网格模拟，物体移动后露出的表面用高斯修补填充；系统与有物理模拟经验、手动调参的参与者进行了对比，并通过可用性研究评估（SUS 88.6）。
- 参数: ~10 s parameter estimation · 30 fps in the parameter study · Quest 3 + RTX 4080 SUPER
- 能力维度: 行为似真性, 创作可及性, 反应性
- 论文: https://doi.org/10.1109/tvcg.2026.3680710 (IEEE TVCG (IEEE VR 2026))
- 视频: https://www.youtube.com/watch?v=AfyDa0Mot4E
- 图片: https://arxiv.org/html/2412.09176v2/x1.png
- 项目主页: https://arxiv.org/abs/2412.09176

#### Dreamcrafter — Cyrus Vachha (2024-10-13)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 高斯泼溅 / 辐射场, 网格 / 三维资产
- 核心想法: 在高延迟生成期间用代理表示顶替，即使模型很慢，沉浸式编辑也能保持流畅。
- 内容: 一个用于捕捉场景（NeRF 与高斯泼溅）的 VR 编辑器：可以用语音或直接操作添加、重绘物体，并在较慢的生成完成前借助快速预览继续工作。
- 实现方式: 模块化 VR 架构接入二维、三维与辐射场编辑等生成模型，混合自然语言与直接操作两种控制方式，并在慢速操作时显示代理表示。
- 能力维度: 创作可及性, 感知真实感
- 论文: https://arxiv.org/abs/2512.20129 (CHI 2025)
- 视频: https://www.youtube.com/watch?v=47r0uMhrokE
- 项目主页: https://dream-crafter.github.io/

#### Thing2Reality — Erzhen Hu, 谷歌 (2024-10-09)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 图像, 视频 → 输出: 高斯泼溅 / 辐射场, 图像 / 全景图
- 核心想法: 把共享的二维内容当场变成三维，让远程讨论具有空间性：人们可以指向物体的某个部位，而不只是一张图。
- 内容: 在 XR 通话中，参与者从视频画面里“抓取”一张二维图片或一个实物，它就在大家之间变成三维物体，可以移动、旋转并指着讨论。
- 实现方式: 把分割出的二维内容先生成条件多视图渲染，再用图像到三维生成得到三维高斯，并在多人 XR 会话中共享；用户研究测量了讨论效率。
- 能力维度: 共创与能动性, 时间响应性
- 论文: https://arxiv.org/abs/2410.07119 (UIST 2025)
- 视频: https://www.youtube.com/watch?v=sKrq77cOtC4
- 图片: https://arxiv.org/html/2410.07119v1/teaserfigure.png
- 项目主页: https://arxiv.org/abs/2410.07119

#### 社交召唤：多人与 AI 实时协作搭建虚拟三维世界（Social Conjuring） — Amina Kobenova, 微软 (2024-09-30)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 表明“用提示词召唤世界”会变成一种社交行为：生成什么，取决于房间里还有谁。
- 内容: 多人同处一个虚拟世界，在运行中通过向 AI 发出提示共同搭建和修改它；AI 一边放置、调整物体，大家一边交谈并回应彼此的请求。
- 实现方式: Social Conjurer 框架把大语言模型驱动的三维场景生成，与社交互动、工具操作和空间推理结合起来，支持多人实时共创，并通过初步用户研究（N=12）评估。
- 参数: multi-user · preliminary study N=12
- 能力维度: 共创与能动性, 创作可及性
- 论文: https://arxiv.org/abs/2410.00274 (arXiv 2024)
- 图片: https://arxiv.org/html/2410.00274v2/images/teaser.png https://arxiv.org/html/2410.00274v2/images/scene_examples/zoo-cropped.png
- 项目主页: https://arxiv.org/abs/2410.00274

#### SpaceBlender — Nels Numan, 微软 (2024-09-20)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像, 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 用每个人的真实环境生成会面空间能带来熟悉感，但生成出的杂乱细节也可能分散对任务的注意。
- 内容: 每位参与者提供自己房间的照片，SpaceBlender 把它们拼接成一个生成的 VR 空间，异地协作者在彼此熟悉的环境中会面。
- 实现方式: 通过深度估计把二维照片抬升为网格，再在几何先验和自适应提示引导下，用扩散模型补全空间、对齐拼接；被试内研究（N=20，两两一组）将其与普通 VR 房间及一个场景生成基线比较。
- 参数: within-subjects study N=20
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2409.13926 (UIST 2024)
- 视频: https://www.youtube.com/watch?v=2rTTyjNl-a0
- 图片: https://arxiv.org/html/2409.13926v1/fig1-July24.png
- 项目主页: https://arxiv.org/abs/2409.13926

#### VRCopilot — Lei Zhang (2024-08-18)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 草图与手势 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 发现“搭好脚手架再生成”（人画线框、AI 填充）比完全自动生成更能保住人的能动感。
- 内容: 在 VR 中，人与生成模型一起布置房间：可以边说边指来要家具，也可以先画线框让 AI 填充，或者让它直接排好整个场景。
- 实现方式: 混合主导系统把预训练的三维布局与物体生成模型，与语音加指点的多模态输入和线框中间表示结合；用户研究比较了手动、脚手架式和自动三种创作方式。
- 能力维度: 创作可及性, 共创与能动性
- 论文: https://arxiv.org/abs/2408.09382 (UIST 2024)
- 视频: https://www.youtube.com/watch?v=95xd8oF3Rik
- 图片: https://arxiv.org/html/2408.09382v1/Figures/teaser.png
- 项目主页: https://arxiv.org/abs/2408.09382

#### MagicItem — Ryutaro Kurai (2024-06-19)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 智能体行为与动作
- 核心想法: 最早在真实运营的元宇宙中、而非实验室里，由普通用户实际测试的大语言模型行为创作工具之一。
- 内容: 在商业社交 VR 平台 Cluster 中，没有编程基础的用户只需描述物体该做什么，大语言模型就会写出让它照此行动的 Cluster Script。
- 实现方式: 用 Cluster Script API 提示大语言模型，从自然语言生成物体行为，集成进平台后在线上与 63 名普通用户一起评估。
- 参数: online study with 63 platform users
- 能力维度: 创作可及性, 反应性
- 论文: https://arxiv.org/abs/2406.13242 (IEEE Access 2025)
- 视频: https://www.youtube.com/watch?v=ZKf5RkQkV_g
- 图片: https://arxiv.org/html/2406.13242v1/teaser.png
- 项目主页: https://arxiv.org/abs/2406.13242

#### LLMR — Fernanda De La Torre, 微软 (2023-09-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 语音与音频 → 输出: 三维场景 / 世界, 智能体行为与动作
- 核心想法: 让沉浸世界的行为（而不只是外观）变成可以用日常语言提出的要求。
- 内容: 输入或说出“用旋转的立方体做一个计时器”或“为色盲用户重新配色”，LLMR 就会编写、检查并运行 Unity 代码，直接改变正在运行的混合现实世界。
- 实现方式: 在 Unity 中编排多个 GPT-4 模块，分别负责场景理解、任务规划、代码生成、自我调试与记忆；作者报告其平均错误率比直接使用 GPT-4 低 4 倍，并做了可用性研究（N=11）。
- 参数: Unity · 4x lower error rate vs GPT-4 (reported) · N=11
- 能力维度: 创作可及性, 反应性
- 论文: https://arxiv.org/abs/2309.12276 (CHI 2024)
- 视频: https://www.youtube.com/watch?v=j44JJtp272k
- 图片: https://arxiv.org/html/2309.12276v3/Figures/Final/teaser.png
- 项目主页: https://arxiv.org/abs/2309.12276

### 实时重绘现实

扩散模型与视频到视频模型，在你观看时重绘透视画面或摄像头画面。

#### ShadAR：在增强现实中用提示实时改写视觉（ShadAR） — Yanni Mei (2026-10-14)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 透视画面与实时环境 → 输出: 交互式帧流
- 核心想法: 通过提示实时改写人所看到的画面，甚至可以用关于情绪或行为的“目标式”提示，让感知本身成为可生成、可操控的条件。
- 内容: 佩戴者写下希望透视画面发生的变化，比如“把所有人都模糊掉”或“让我笑一笑”，大语言模型随即编写像素着色器，实时作用在摄像头画面中对应的区域上。
- 实现方式: 由大语言模型（论文中为 GPT-5.2）理解提示，目标检测器（YOLO）在透视画面中定位目标，再把生成的着色器注入透视渲染管线；一项由 21 位 HCI 研究者参与的探索性研究梳理了应用领域与提示方式。
- 能力维度: 反应性, 创作可及性
- 论文: https://arxiv.org/abs/2610.19998 (UIST 2026)
- 图片: https://arxiv.org/html/2610.19998v1/teaser.jpeg
- 项目主页: https://arxiv.org/abs/2610.19998

#### Spectacles 上的实时 AI 风格迁移（Real-time AI style transfer on Spectacles） — Alessio Grancini (2026-07-28)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 透视画面与实时环境 → 输出: 交互式帧流
- 核心想法: 在透视式眼镜上，重绘需要决定增强什么、在哪里增强，而不只是给整个画面加滤镜。
- 内容: 一项实验把 Snap Spectacles 接入 Decart 的实时视频模型，再把改造后的摄像头画面按真实尺度投回佩戴者视野，让街景实时呈现另一种风格。
- 实现方式: Spectacles 摄像头画面经 WebRTC 发送到 Decart 的实时视频到视频 API，返回的画面在镜头中按真实尺度渲染；这个原型借助智能体编程循环在一天内完成。
- 能力维度: 时间响应性
- 视频: https://x.com/alessiograncini/status/2082150582467387856
- 项目主页: https://x.com/alessiograncini/status/2082150582467387856

#### 身体甲骨文翻译器（Body Oracle Translator） — Danlin Huang, Botao 'Amber' Hu, Reality Design Lab (2026-03)
- 类型: 体验 / 艺术作品 · 时序: 实时流式
- 输入: 身体、面部与视线追踪 → 输出: 图像 / 全景图
- 核心想法: 重绘的对象是人而不是房间：镜头把身体改写成另一种文字，营造一个可以共享的“另类当下”。
- 内容: 透过手持混合现实镜头，人们看到彼此的姿态和动作被实时“翻译”成受甲骨文启发的、由 AI 生成的思辨文字。
- 实现方式: 姿态追踪数据输入一个把身体骨架映射为甲骨文风格字形的图像生成模型（基于 Body Oracle），字形叠加在手持 MR 画面中的人物身上。
- 能力维度: 反应性, 共创与能动性
- 获奖与认可: IEEE VR 2026 XR Gallery
- 视频: https://www.youtube.com/watch?v=GXeLSfZnXAQ
- 项目主页: https://reality.design/project/body-oracle

#### Roomify — Xueyang Wang (2026-03-05)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 透视画面与实时环境 → 输出: 三维场景 / 世界
- 核心想法: 保留房间的功能布局、只改换风格，可以在不丢失空间感知的前提下获得临场感。
- 内容: 把你的真实房间变成主题化的虚拟环境，例如林中小屋或宇宙飞船，其中每张沙发、桌子和每面墙都留在真实的位置，设计者可以在 MR 中编辑、在 VR 中预览。
- 实现方式: 通过现场三维场景理解、AI 空间推理与风格感知生成，把每件陈设替换为几何与功能相匹配的主题对应物；分别对 18 名 VR 用户和 8 名设计专业人员开展研究。
- 参数: presence +63% vs passthrough, +26% vs fully virtual (reported, N=18)
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2603.04917 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=zPEOMXafHVA
- 图片: https://arxiv.org/html/2603.04917v1/teaser.png
- 项目主页: https://arxiv.org/abs/2603.04917

#### 用实时 AI 视频重绘 XR 房间（Real-time AI video restyling an XR room） — Stijn Spanhove (2025-10-21)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 文字提示, 透视画面与实时环境 → 输出: 交互式帧流
- 核心想法: 揭示实时重绘的一条舒适性约束：生成画面的变化必须足够缓慢，才不会与佩戴者的运动冲突。
- 内容: 在 XR 中看到的房间被实时视频模型重绘，先是“现代宜家风格”，再变成“工业风阁楼”；为避免眩晕，画面更新被刻意放慢同步。
- 实现方式: 把渲染出的 XR 画面送入实时视频到视频模型，再以较低的更新频率把重绘结果混合回场景。
- 能力维度: 时间响应性, 情境多样性
- 视频: https://x.com/stspanho/status/1980751025930661934
- 项目主页: https://x.com/stspanho/status/1980751025930661934

#### Decart XR — Decart, Roberto Coviello (2025-10-04)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码, 产品 / 应用
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 交互式帧流
- 核心想法: 实时视频到视频模型能把任何房间变成按提示选择的世界，但你看到的东西不再与你摸到的一致。
- 内容: 在 Meta Quest 上，佩戴者说出一个提示，就能看到自己房间的透视画面被实时视频模型当场改造；该应用在 SideQuest 上免费提供，并且开源。
- 实现方式: 通过 QuestCameraKit 获取透视摄像头画面，经 WebRTC 流式发送到 Decart 的实时视频到视频模型，再把重绘后的画面渲染回头显；自 2026 年 7 月起，应用中的模型名为 Lucy-Restyle-2（由 Mirage 更名，61 种世界风格）和 Lucy（15 种人物变换）。
- 参数: 720p · 30 fps · <200 ms latency (developer-reported)
- 能力维度: 时间响应性, 情境多样性
- 视频: https://x.com/DecartAI/status/1974534910623859128
- 项目主页: https://github.com/DecartAI/Decart-XR
- API 文档: https://decart.ai
- 代码: https://github.com/DecartAI/Decart-XR

#### 混合现实 + 扩散模型透视原型（MR + Diffusion passthrough prototype） — Hugues Bruyère (2025-03-16)
- 类型: 研究演示 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 透视画面与实时环境, 文字提示 → 输出: 图像 / 全景图
- 核心想法: Meta 在 2025 年开放透视摄像头 API 之后最早的扩散模型叠加透视演示之一。
- 内容: 一个 Quest 混合现实原型读取透视摄像头画面，用扩散模型生成的图像替换房间的部分区域，佩戴者环顾四周时这些图像保持在原位。
- 实现方式: 把 Meta 透视摄像头 API 获取的画面送入图像扩散模型，再把生成结果重新投射到房间中对应的表面上。
- 能力维度: 时间响应性, 感知真实感
- 视频: https://x.com/smallfly/status/1901403937321750862
- 项目主页: https://x.com/smallfly/status/1901403937321750862

#### Snap 端侧实时生成式 AR 模型（Real-time on-device generative AR model） — Snap Inc. (2024-06-18)
- 类型: 模型 · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 文字提示, 透视画面与实时环境 → 输出: 交互式帧流
- 核心想法: 把对实时摄像头画面的重绘，从云端搬到人手中的设备上。
- 内容: Snap 预览了一个图像扩散模型：小到能在手机上运行、快到能按文字提示实时重绘摄像头画面，用于 AR 镜头，同时发布了 Lens Studio 5.0 的生成工具。
- 实现方式: 一个为端侧推理优化的紧凑型文本条件图像扩散模型实时重绘摄像头画面；Snap 表示使用该模型的镜头会先面向用户上线，之后再开放给创作者。
- 能力维度: 时间响应性, 创作可及性
- 获奖与认可: AWE USA 2024
- 视频: https://www.youtube.com/watch?v=zqHNq2ML_5Q
- 项目主页: https://techcrunch.com/2024/06/18/snap-previews-its-real-time-image-model-that-can-generate-ar-experiences/

#### DreamSpace — Bangbang Yang (2023-10-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 多视角拍摄 / 扫描 → 输出: 三维场景 / 世界, 图像 / 全景图
- 核心想法: 重绘的是真实房间的外观而不是替换其几何，生成的世界保留了身体早已熟悉的布局。
- 内容: 输入“梵高”或“赛博朋克”等风格，扫描好的房间就会被整体重新贴图，墙面、地板与家具的纹理彼此连贯，戴上 VR 头显即可走进其中。
- 实现方式: 先从房间中心用由粗到细的扩散模型和双重纹理对齐生成风格化 360° 全景纹理，再通过图像修补和隐式模仿网络，把纹理传播到网格其余部分及被遮挡区域。
- 能力维度: 感知真实感, 情境多样性
- 论文: https://arxiv.org/abs/2310.13119 (IEEE VR 2024)
- 视频: https://www.youtube.com/watch?v=Ni5kXdj7cfw
- 项目主页: https://ybbbbt.com/publication/dreamspace/

### 生成式电影、戏剧与演绎

围绕观众生成或延展的故事、电影与情境。

#### 生成式演绎（Generative Enactments） — Botao 'Amber' Hu, Reality Design Lab (2026)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 借助快速、廉价的视频生成，让人预演那些不安全、不合伦理或尚无法布置的情境，并提供研究者可以设定和比较的配置。
- 内容: 参与者在一个情境中行动，并收到由 AI 生成的第一人称后果视频（短暂等待后返回，或实时流式反应），从而看到情境随自己的行为展开。
- 实现方式: 用一张配置表规定研究者、参与者与 AI 系统如何提出、生成、质疑和修改不同路径；以家用机器人的注意分配（对抗式、回合制）、旁观者干预（选择式）和实习教师后果预演（实时流式）三个案例说明，并报告实现与试用证据。
- 能力维度: 情境可达性, 反应性, 实验控制
- 图片: https://images.spr.so/cdn-cgi/imagedelivery/j42No7y-dcokJuNgXeA0ig/e24f1e2a-3433-4a17-a6d6-3cdd234543f0/robot-archetype-06-care-or-control/public
- 项目主页: https://amber.botao.hu/project/generative-enactments

#### 加拉帕戈斯：最后的伊甸园（Galápagos: The Last Eden） — Atlantic Studios, 谷歌 (2026-09-11)
- 类型: 体验 / 艺术作品 · 时序: 回合制
- 输入: 语音与音频 → 输出: 对话 / 文本, 语音 / 声音
- 核心想法: 把一位能对话的历史人物放进实拍的纪录片世界，让向导回答观众自己的问题，而不是只念固定台词。
- 内容: 一部为 XR 眼镜制作、由 Margot Robbie 旁白的自然历史体验，在 2026 年威尼斯沉浸单元展出：观众走进 16K 三维拍摄的加拉帕戈斯群岛，还可以向一位由 Gemini 驱动的数字达尔文提问。
- 实现方式: 以 16K 立体三维拍摄素材在 Android XR 眼镜上进行空间呈现，其中的达尔文角色对话由 Gemini 生成（据联合制作方 Google 100 Zeros 团队介绍）。
- 参数: 16K 3D capture · XR glasses
- 能力维度: 行为似真性, 情境可达性
- 获奖与认可: Venice Immersive 2026 (83rd Venice International Film Festival)
- 图片: https://static.labiennale.org/files/styles/seo_thumbnail/public/cinema/2026/Schede_film/970x647/Ve_Immersive/galapagos_the_last_eden.jpg?itok=2TXE0uhw
- 项目主页: https://www.labiennale.org/en/cinema/2026/venice-immersive/galapagos-last-eden

#### Nevatars — Andy Serkis, 谷歌 (2026-09-11)
- 类型: 体验 / 艺术作品 · 时序: 回合制
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 一部由明星主导的电影节作品，让按剧本塑造的角色以开放对话回应观众，考验一个精心编排的故事能容纳多少即兴。
- 内容: 一部 31 分钟、为 XR 眼镜打造的混合现实动画电影，在 2026 年威尼斯沉浸单元首映：被遗弃的数字角色出现在观众的房间里并与之交谈；Google 称片中充满由 Gemini 驱动的对话与互动时刻。
- 实现方式: 在 Android XR 的透视混合现实中呈现人工制作的动画与表演捕捉，对话段落由 Gemini 和 Vertex AI 驱动（据 Google 介绍）；由 Imaginarium、Boona、Google 100 Zeros 与 3Dar 联合制作。
- 参数: 31 min · XR glasses
- 能力维度: 共创与能动性, 行为似真性
- 获奖与认可: Venice Immersive 2026 (83rd Venice International Film Festival)
- 视频: https://www.youtube.com/watch?v=Es6SDpbiyM8
- 图片: https://static.labiennale.org/files/styles/seo_thumbnail/public/cinema/2026/Schede_film/970x647/Ve_Immersive/nevatars2.jpg?itok=j3wvW8K0
- 项目主页: https://www.labiennale.org/en/cinema/2026/venice-immersive/nevatars

#### MemoryDiorama：把日常照片变成动态三维模型，帮助唤起记忆（MemoryDiorama） — Keiichi Ihara, Ryo Suzuki (2026-04-08)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 三维场景 / 世界, 动作 / 动画
- 核心想法: 围绕个人照片生成的情境可以充当记忆线索：参与者回忆起更多细节，这也提示生成式重现可能影响自传体记忆。
- 内容: 在 Meta Quest 3 的混合现实中，把一张日常照片变成会动的三维立体模型，加入从照片推断出的生成物体、人物动作、天气与粒子效果，帮助人回忆照片中的那一刻。
- 实现方式: 基于大语言模型的场景分析从照片中提取地点、物体、光照与氛围，再经三维物体生成、动画与空间排布搭建立体模型；被试内研究（N=18）比较了仅照片、静态模型与 MemoryDiorama 三种条件。
- 能力维度: 感知真实感, 情境可达性
- 论文: https://arxiv.org/abs/2604.06773 (arXiv 2026)
- 图片: https://arxiv.org/html/2604.06773v1/figures/teaser_v1.2.jpg
- 项目主页: https://arxiv.org/abs/2604.06773

#### VR 中的自适应生成音乐：调节沉浸感与表现（Adaptive Generative Music in VR） — Jiayuan Wen (2026-04-01)
- 类型: 行为研究 · 时序: 实时流式 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作 → 输出: 音效、音乐与空间音频
- 核心想法: 生成音乐不只是氛围，而是一种行为操纵：适度的紧张让瞄准更准，过度的紧张则使其变差，因此自适应配乐可以像其他实验因素一样被调节。
- 内容: 在 Meta Quest 3 上的一款 VR 射箭游戏里，配乐由 Google 的 MusicFX DJ 实时生成，并随着玩家 20 支箭逐渐用完分四个阶段变得越来越紧张；一项被试内实验（N = 22）把它与风格相同的固定配乐作了比较。
- 实现方式: Unity 把游戏事件经由 Ubiq-Genie 发送给控制器，控制器用四条预载提示驱动 MusicFX DJ，并在剩余箭数达到阈值时切换（预载避免了按需生成带来的数秒延迟）。被试内设计，N = 22，每种条件射 20 箭；自适应音乐提高了临场感（7 分制 5.32 对 4.27），并呈倒 U 型：第 2 阶段比固定配乐瞄得更准更快，第 4 阶段则更差更慢。
- 参数: Meta Quest 3 · 4 tension phases · N = 22 within-subjects
- 能力维度: 适应性, 时间响应性
- 论文: https://doi.org/10.1109/TVCG.2026.3679907 (IEEE TVCG 2026)
- 视频: https://www.youtube.com/watch?v=GouIKwIllP4
- 项目主页: https://doi.org/10.1109/TVCG.2026.3679907

#### Fabula Rasa — ARVORE Immersive Experiences (2026-03)
- 类型: 体验 / 艺术作品 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 对话 / 文本, 语音 / 声音, 人工制作的 VR 情境
- 核心想法: 一个包含九个性格各异角色的社交说服情境，角色会围绕参与者说的任何内容即兴回应，几乎是研究 VR 中影响与求情行为的现成测试平台。
- 内容: 一部喜剧风格的中世纪 VR 体验：玩家被关在怪物坑上方的笼子里，必须说服九位镇民去向国王求情；这些角色通过大语言模型倾听并开口回应，玩家自己编造的罪名和说辞会让每一局的故事都不相同。它获得 SXSW 2026 XR 体验观众奖和 Filmgate Interactive 2026 最佳技术奖；ARVORE 将 Meta Quest 版发布日期定为 2026-12-03。
- 实现方式: 人工制作的 VR 角色和小镇在运行时由大语言模型对话驱动（配合语音识别与合成），取代分支脚本；ARVORE 请即兴喜剧演员参与塑造角色提示词，玩家的服装也会改变 NPC 的反应。
- 能力维度: 共创与能动性, 反应性, 情境多样性
- 获奖与认可: SXSW 2026 XR Experience Audience Award; Filmgate Interactive 2026 Best of Tech
- 视频: https://www.youtube.com/watch?v=0gRww2VjHWU
- 图片: https://storage.ghost.io/c/2a/2f/2a2f38f0-4b71-407a-9c7e-18a9e2541980/content/images/size/w1200/2026/10/fabula-rasa-header.png
- 项目主页: https://arvore.io/games/fabula-rasa

#### CinemaWorld：用生成式 AR 延展电影（CinemaWorld） — Keiichi Ihara, Ryo Suzuki (2026-03-09)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 视频, 透视画面与实时环境 → 输出: 三维场景 / 世界
- 核心想法: 无需为每个镜头手工制作 AR，就能把一部固定的电影自动延伸到观者的物理空间。
- 内容: 在播放二维电影的同时，观者在 Meta Quest 3 中看到自己的房间里出现与镜头同步的生成三维内容：粒子特效、环绕物体、纹理覆盖、角色驱动的效果与灯光。
- 实现方式: 先用多模态大语言模型预处理电影、提取关键特征，再用生成式 AI 制作动态三维增强并嵌入房间空间；通过 100 段片段的技术评估、用户研究（N=12）与电影创作者访谈（N=8）评估。
- 参数: Meta Quest 3 · 100 clips · N=12 · 8 experts
- 能力维度: 感知真实感, 创作可及性
- 论文: https://arxiv.org/abs/2603.08060 (UIST 2026)
- 视频: https://ryosuzuki.org/static/video/cinemaworld.mp4
- 图片: https://arxiv.org/html/2603.08060v1/figures/teaser_ver1.1.jpg
- 项目主页: https://ryosuzuki.org/cinemaworld

#### PlayWrite：在 XR 中通过“玩”与 AI 共写故事（PlayWrite） — Esen K. Tütüncü, Autodesk Research (2026-03-02)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 草图与手势, 语音与音频 → 输出: 对话 / 文本
- 核心想法: 让在空间中摆弄角色、而不是输入提示，成为故事生成的输入；这种模式可以迁移到“通过演出来编写情境”。
- 内容: 写作者戴上混合现实头显，在桌面上移动小型虚拟角色和道具，并边玩边说出情节；AI 智能体把这些动作解读为故事节拍，以可重新排列的“故事弹珠”呈现，再由大语言模型把排好的序列写成完整叙事。
- 实现方式: 多智能体流程（环境、社交、叙述者与意图帧智能体）把操作、空间关系与语音压缩为“意图帧”，再由大语言模型写成文本；对 13 位写作者进行了用户研究。
- 能力维度: 共创与能动性, 创作可及性
- 论文: https://arxiv.org/abs/2603.02366 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=RHvioD_b2Hc
- 图片: https://arxiv.org/html/2603.02366v1/images/teaser-place-holder.png
- 项目主页: https://arxiv.org/abs/2603.02366

#### 人生故事 × World Labs（Life Stories × World Labs） — Liquid City (2025-11)
- 类型: 体验 / 艺术作品 · 时序: 预先生成
- 输入: 语音与音频 → 输出: 高斯泼溅 / 辐射场, 图像 / 全景图
- 核心想法: 一段口述回忆变成可以走进去的地方，这是从口述史通往沉浸情境的一条路径。
- 内容: Liquid City 的 AI 采访者收集一段真实回忆，先把它变成文字描述，再变成图像，最后用 World Labs 的 Marble 生成可漫游的三维高斯泼溅世界，例如《Night Lake》。
- 实现方式: 流程：AI 采访，大语言模型撰写场景描述，图像生成，再用 World Labs Marble 从图像生成高斯泼溅世界。
- 能力维度: 情境可达性, 创作可及性
- 视频: https://www.youtube.com/watch?v=w5fp-otQhQU
- 图片: https://lifestory.liquid.city/img/life-stories-banner.png https://lifestory.liquid.city/img/lifestories-demo.png
- 项目主页: https://lifestory.liquid.city/

#### Storycaster — Naisha Agarwal, 微软 (2025-10-26)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 图像 / 全景图, 音效、音乐与空间音频, 对话 / 文本
- 核心想法: 生成式 CAVE 让人在周围故事不断变化时，仍能感知真实房间与彼此。
- 内容: 投影房间变成故事空间：叙述者智能体引导参与者，参与者用语音共同创作场景，墙面投出生成的图像，并配有生成的环境音与对白；房间里的真实物品也能变成故事中的对应物。
- 实现方式: 通过实时摄像头画面与柱面投影增强墙面；图像、音频、对白生成器，对真实物品的物体级编辑，以及大语言模型叙述者共同回应语音指令；对 13 名参与者开展研究。
- 参数: room-scale projection · study n=13
- 能力维度: 共创与能动性, 感知真实感
- 论文: https://arxiv.org/abs/2510.22857 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=ckCtta27LJQ
- 图片: https://arxiv.org/html/2510.22857v2/Figure1.png
- 项目主页: https://arxiv.org/abs/2510.22857

#### 叠加在真实房间里的生成式 AI 地震演练（Generative-AI earthquake rehearsal overlaid on a real room） — Tomoki Itamiya (2025-04-23)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 图像 → 输出: 360° / 立体视频
- 核心想法: 把危险事件“搬进”人们真正需要应对的那个房间，并可调节严重程度、反复回放。
- 内容: 仅凭一张真实房间的照片，生成视频模型就制作出天花板面板掉落的地震情境；视频被转为空间视频，在 Apple Vision Pro 中叠加到同一个房间，并可倒放和慢放。
- 实现方式: 以房间照片做图生视频，调整天花板面板掉落的程度，再转为与实体房间对齐的立体空间视频。
- 能力维度: 情境可达性, 实验控制
- 视频: https://x.com/t_itamiya/status/1914896389152133364
- 项目主页: https://x.com/t_itamiya/status/1914896389152133364

#### Tulpamancer — Light in the Head (2023-08)
- 类型: 体验 / 艺术作品 · 时序: 预先生成
- 输入: 文字提示 → 输出: 三维场景 / 世界, 对话 / 文本
- 核心想法: 根据一个人的回答生成的私人 VR 旅程，只做一次，看完即弃。
- 内容: 观众先在一台旧电脑终端前回答关于自己人生的问题，再戴上 VR 头显，由自己的“图帕”带领穿过专门生成的场景，回望过去、设想未来；每件作品在观看后即被删除。
- 实现方式: 机器学习流程（很可能结合语言与图像生成）在佩戴头显之前，把每位参与者的回答变成一系列虚拟场景与旁白。
- 能力维度: 适应性, 情境多样性
- 获奖与认可: Venice Immersive 2023
- 视频: https://www.youtube.com/watch?v=nBYuZiTI8gA
- 图片: https://static.labiennale.org/files/styles/seo_thumbnail/public/cinema/2023/Schede_film/970x647/Ve_Immersive/dacosta-niederhauser.jpg?itok=FJNGWYE9
- 项目主页: https://www.labiennale.org/en/cinema/2023/venice-immersive/tulpamancer

#### Agence 动态电影（Agence） — Transitional Forms (2020)
- 类型: 体验 / 艺术作品 · 时序: 实时流式
- 输入: 键盘与手柄动作 → 输出: 智能体行为与动作
- 核心想法: 早期先例：故事里的角色是训练出来的智能体而不是动画，所以观众的干预会带来后果。
- 内容: 一部短篇“动态电影”：小星球上的小生物由 AI 智能体驱动；观众可以旁观，也可以伸手改变它们的世界，每次故事走向都不同。
- 实现方式: 角色在游戏引擎构建的电影中实时运行强化学习策略，观众的交互会改变它们的环境（与加拿大国家电影局联合制作）。
- 能力维度: 行为似真性, 共创与能动性
- 获奖与认可: BFI London Film Festival 2020
- 视频: https://vimeo.com/426287032
- 项目主页: https://www.transforms.ai/agence

### XR 平台中的生成功能

头显与眼镜已经推出的功能：空间场景、空间捕捉、生成式镜头、AI 世界编辑器。

#### Easy Lens CLI — Snap Inc. (2026-11-18)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 三维场景 / 世界, 图像 / 全景图
- 核心想法: AR 创作变成一项可以交给通用编程智能体的任务：平台提供的不再是编辑器，而是构件、生成器和测试回路。
- 内容: 一款命令行工具，让 Claude Code、Codex、Cursor 等 AI 编程助手根据自然语言描述制作 Snapchat Lens：助手可调用 100 多个 AR 构件和 50 多个 AI 资产生成器，渲染预览视频，把 Lens 发送到手机上测试并发布。Snap 于 2026-11-18 发布该工具，凭 Snapchat 账号免费使用，支持 Mac、Windows 与 Linux。
- 实现方式: 通过命令行把 Snap 的 Easy Lens“提示生成 Lens”流程开放给第三方编程智能体，由它们组装 AR 构件、调用资产生成器、修复构建错误，并经过与其他 Easy Lens 作品相同的内容检查和 Lens 审核后发布。
- 参数: 100+ AR building blocks · 50+ AI asset generators · Mac / Windows / Linux
- 能力维度: 创作可及性
- 视频: https://videos.ctfassets.net/o1znirz7lzo4/7AVLxfbROdtlHHI09r4HBL/31efdc2d59360f6d923d8aa5285b054a/Easy_Lens_CLI_Announcement.mp4
- 图片: https://images.ctfassets.net/o1znirz7lzo4/fphr3p0s1POyuUGDk6PWK/d5246d980be77d99793155193b4d08d7/Easy_Lens_CLI_16x9.jpg
- 项目主页: https://newsroom.snap.com/introducing-easy-lens-cli
- API 文档: https://easylens.snapchat.com/cli

#### Android XR 自动空间化（Android XR auto-spatialization） — 谷歌, 三星 (2026-04-07)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 视频, 图像 → 输出: 360° / 立体视频, 图像 / 全景图
- 核心想法: 系统级的二维转三维意味着，任何平面内容在头显里都能成为立体内容，靠的是生成而不是拍摄。
- 内容: Android XR 在三星 Galaxy XR 头显上推出的实验功能：一键把几乎任何应用、游戏、网站、图像或视频（包括 YouTube 视频和二维游戏）变成三维体验。
- 实现方式: 很可能是在系统合成器层面对每帧做单目深度估计并合成立体视图；在“设置”的 Labs 页面中开启。
- 能力维度: 感知真实感
- 视频: https://storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/Auto_Spatialization.mp4
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Final_Hero_Image.width-1300.png
- 项目主页: https://blog.google/products-and-platforms/platforms/android/android-xr-immersive-features-update-april-2026/

#### XR Blocks — 谷歌 (2025-09-29)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频, 透视画面与实时环境 → 输出: 智能体行为与动作
- 核心想法: 降低把感知、渲染与生成模型连在一起的成本，而这正是大多数 AI + XR 原型卡住的环节。
- 内容: 谷歌开源的 WebXR 框架，提供用户、世界、同伴、界面、上下文与智能体等即插即用模块，让 AI + XR 原型（Gemini 助手、场景理解）可以在 Chrome 和 Android XR 头显上运行。
- 实现方式: 基于 WebXR、three.js、TensorFlow 与 Gemini 的模块化架构，附带模板、示例与演示，也是 Vibe Coding XR 的基础。截至 2026 年 10 月仍在活跃开发（2026-10-15 发布 v0.23.0），v0.19.0 起加入三维场景编辑器与虚拟形象。
- 能力维度: 创作可及性, 实验控制
- 论文: https://arxiv.org/abs/2509.25504 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=75QJHTsAoB8
- 图片: https://arxiv.org/html/2509.25504v1/teaser.png
- 项目主页: https://xrblocks.github.io/
- API 文档: https://xrblocks.github.io/docs/
- 代码: https://github.com/google/xrblocks

#### Meta Horizon Studio 生成式 AI 工具（Meta Horizon Studio generative AI tools） — Meta (2025-09-17)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示 → 输出: 网格 / 三维资产, 图像 / 全景图, 音效、音乐与空间音频
- 核心想法: 把“提示生成资产”和“提示生成代码”放进一个大型社交 VR 平台的主要创作工具中。
- 内容: Meta 面向 Horizon 的世界搭建编辑器，让创作者在全新的 Horizon Engine 之上，用文字提示生成网格、纹理、TypeScript、音频和天空盒，并宣布将推出串联这些工具的智能体助手。
- 实现方式: 把文生三维、纹理、代码、音频与天空盒生成器集成进编辑器，由 Horizon Engine 渲染结果；2026 年 9 月，Meta 把 Horizon Studio 调整为在浏览器中以智能体方式创作手机游戏的工具，处于抢先体验阶段。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=viXoK-MJRls
- 项目主页: https://www.meta.com/blog/connect-2025-day-one-keynote-ai-glasses-ray-ban-display-neural-band-metaverse-news/
- API 文档: https://developers.meta.com/horizon-worlds/

#### Meta Horizon Worlds 具身大语言模型 NPC（Meta Horizon Worlds embodied LLM NPCs） — Meta (2025-08-27)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 场景规格、代码与规则 → 输出: 对话 / 文本, 语音 / 声音
- 核心想法: 把大语言模型角色放进一个大型社交 VR 平台的标准工具箱，预设台词与约束规则成为创作者手中的控制杆。
- 内容: 创作者在 Worlds Desktop Editor 中设定角色的名字、背景故事、性格、约束规则与声音，玩家随后就能在 VR 或手机世界里用语音与这个有形体的 NPC 交谈，回应由预设台词和大语言模型生成的话语混合而成。
- 实现方式: Character Builder 的设定与 TypeScript 提供的世界状态上下文共同约束一个大语言模型（据 UploadVR 报道为 Llama 4），回复由合成语音读出；与文本生成地形的 Environment Generation 同时发布，据报道 2025 年 9 月向所有创作者开放，但只有美国成年用户可以与之对话。
- 能力维度: 创作可及性, 行为似真性
- 视频: https://www.youtube.com/watch?v=FNeR-ESSRnY
- 项目主页: https://developers.meta.com/horizon/blog/environment-generation-embodied-conversational-llm-npcs-genai-tools/
- API 文档: https://developers.meta.com/horizon-worlds/

#### Spectacles AI 更新与 Snap3D（Spectacles AI release with Snap3D） — Snap Inc. (2025-06-10)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 公开 API, 产品 / 应用
- 输入: 文字提示, 语音与音频 → 输出: 网格 / 三维资产
- 核心想法: 让文生三维成为 AR 眼镜应用的标准构件，镜头可以生成开发者从未建模过的物体。
- 内容: Spectacles 系统更新加入 Snap3D API，可在镜头内按需生成三维物体，同时接入 OpenAI 与 Gemini，并改进语音识别，用于多模态 AI 镜头。
- 实现方式: 把云端文生三维作为 Lens Studio API 提供，在 Spectacles 镜头运行时调用，并配合托管的大语言模型与语音识别服务。
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=qpi1JTnPwgs
- 项目主页: https://investor.snap.com/news/news-details/2025/Snap-to-Launch-New-Lightweight-Immersive-Specs-in-2026/default.aspx
- API 文档: https://developers.snap.com/spectacles

#### visionOS 2：二维照片转空间照片（visionOS 2 spatial photos from 2D images） — 苹果 (2024-06-10)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 图像 → 输出: 图像 / 全景图
- 核心想法: 让生成的深度成为在头显中重温个人回忆的默认方式；visionOS 26 随后把它扩展为“空间场景”。
- 内容: 在 visionOS 2 中，Apple Vision Pro 用户可以把图库里的任意二维照片转成带深度的空间照片，在头显中鲜活呈现。
- 实现方式: Apple 表示 visionOS 用先进的机器学习把二维图像转化为立体空间照片，做法很可能是单目深度估计加带修补的视图合成。
- 能力维度: 感知真实感
- 视频: https://www.apple.com/newsroom/videos/videos-2024/autoplay/2024/visionos-2-spatial-photos/large_2x.mp4
- 图片: https://www.apple.com/newsroom/images/2024/06/visionos-2-brings-new-spatial-computing-experiences-to-apple-vision-pro/tile/Apple-WWDC24-visionOS-2-spatial-photos-240610-lp.jpg.og.jpg?202608191902
- 项目主页: https://www.apple.com/newsroom/2024/06/visionos-2-brings-new-spatial-computing-experiences-to-apple-vision-pro/

## 沉浸式行为研究与训练

这些情境被用在哪里：社会心理学与犯罪学中的 VR 实验、有虚拟人和虚拟病人参与的模拟训练、临床 VR、临场感理论，以及首批把生成式 AI 带入沉浸式研究的工作。

### 临场感、似真性与方法论

人为何会对虚拟情境作出反应，以及如何设计与验证这些情境：Slater、Steuer、Blascovich、Brunswik……

#### 一件交互装置中跨越电影、虚拟空间与社交聊天机器人的临场感动态（Presence dynamics across film, virtual space, and social chatbot in an interactive installation） — Chang Hoon Lee (2026-11-17)
- 类型: 论文 / 综述
- 输入: 文字提示, 键盘与手柄动作 → 输出: 对话 / 文本, 人工制作的 VR 情境
- 核心想法: 在观看、行走与交谈之间切换的生成式体验，应当按临场感在各阶段之间如何变化来评判，而不是看一个峰值或平均分。
- 内容: 一篇“假说与理论”文章，以一件用三个阶段讲述同一个故事的装置为基础：约 6.5 分钟的投影电影、观众以化身行走其中的三维空间，以及与由大语言模型扮演的主角进行的即时通讯式聊天。作者提出“临场感动态”：临场感在这种多阶段体验中走过的轨迹，并给出三个可检验的命题，分别关于阶段顺序、物理、社会与自我临场感权重的变化，以及能缓冲过渡处中断的重复元素（如音乐动机）。
- 实现方式: 以实践为先导的个案分析：2025 年的一件作品（Unreal Engine 空间、基于大语言模型的聊天机器人，以及根据每位观众的聊天所做的依恋类型解读），用临场感理论与媒体等同理论加以解读；仅有的数据是 KOCCA 展示会上 90 名评审的评分，作者说明这不是受控研究。
- 参数: 3 stages · about 10 min per visit · showcase ratings n = 90
- 能力维度: 行为似真性, 共创与能动性
- 论文: https://doi.org/10.3389/frvir.2026.1925936 (Frontiers in Virtual Reality 7, 2026)
- 图片: https://www.frontiersin.org/files/Articles/1925936/xml-images/frvir-07-1925936-g005.webp https://www.frontiersin.org/files/Articles/1925936/xml-images/frvir-07-1925936-g007.webp
- 项目主页: https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1925936/full

#### 虚拟安慰剂：心理类沉浸式虚拟现实干预随机对照试验中对照条件的范围综述（Virtual Placebo: a scoping review of control conditions in randomized controlled trials of psychological immersive virtual reality interventions） — Madis Vasser (2026-10-23)
- 类型: 论文 / 综述 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 在把效果归功于某个生成情境之前，应先与“有头显、无内容”的沉浸式对照条件相比较。
- 内容: 一篇针对近期心理类 VR 干预随机对照试验的范围综述发现，多数研究把主动的沉浸式 VR 与不含任何多媒体成分的常规护理相比较。作者认为这会夸大 VR 的特异性效果，并提出构建合适“虚拟安慰剂”对照条件的方法。
- 实现方式: 范围综述：对近期心理类沉浸式 VR 干预随机对照试验中的对照条件进行分类，并与报告的结果相对照。
- 能力维度: 实验控制
- 论文: https://arxiv.org/abs/2610.32232 (arXiv preprint (2026))
- 项目主页: https://arxiv.org/abs/2610.32232

#### 告别一定要“身临其境”吗？比较不同数字告别形式中的参与式能动性与空间临场感（Do We Need to "Be There" to Say Goodbye? Comparing Participatory Agency and Spatial Presence Across Digital Farewell Formats） — Chan In Sio (2026-10-08)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 参与仪式和身临其境起的作用不同：参与带来了结感，临场放大情绪；把两者捆绑在一起的研究分不清是哪一个起了作用。
- 内容: 45 名参与者在照顾一只“云宠物”之后，分别通过发消息、可反复访问的网页纪念馆或沉浸式 VR 仪式与它告别。网页与 VR 带来的象征性了结感都高于发消息，VR 并未表现出优于网页的可检测优势，但 VR 引发了更强烈的哀伤反应。
- 实现方式: 在受控的数字宠物依恋阶段之后，以混合方法组间比较三种告别方式（消息、网页纪念、VR 仪式），测量感知了结感、空间临场感、宠物丧失问卷与 PANAS。
- 参数: N=45 · 3 formats
- 能力维度: 共创与能动性, 情境可达性
- 论文: https://arxiv.org/abs/2610.30734 (IEEE TVCG (ISMAR 2026))
- 视频: https://www.youtube.com/watch?v=so8W0zQYMoo&t=10s
- 图片: https://arxiv.org/html/2610.30734v1/figures/figure01.png
- 项目主页: https://arxiv.org/abs/2610.30734

#### VRrec — Paweł Kobyliński (2026-09-30)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 身体、面部与视线追踪 → 输出: 动作 / 动画
- 核心想法: 行为记录可以与内容分离：只要从应用外部记录动作，任何 VR 应用（包括生成的应用）都能成为研究环境。
- 内容: 一款面向 PC VR 的开源工具，在任意第三方 VR 应用的后台运行，把头部、手部和可选的身体追踪器的位置与旋转记录为纯文本，并支持手动事件标记。它无需编程，研究者可以直接用现成的 VR 内容开展研究；它读取不到应用内的事件或物体状态，作者也指出它不适合需要毫秒级计时精度的设计。
- 实现方式: 用 C# 编写的应用，在另一个 VR 应用运行时通过 OpenVR API 读取头显、手柄与追踪器的位姿，并写出带时间戳的位置与旋转数据；评估了记录稳定性与系统负载。
- 能力维度: 实验控制
- 论文: https://doi.org/10.3758/s13428-026-03169-9 (Behavior Research Methods, 2026)
- 项目主页: https://doi.org/10.3758/s13428-026-03169-9
- 代码: https://github.com/OPI-PIB/VRrec

#### 从直面恐惧到实验前沿：沉浸式电影级 VR 环境如何推动行为神经科学创新（From facing fears to experimental frontiers: immersive cinematic virtual reality environments as a catalyst for innovation in behavioral neuroscience） — Shaira Berg (2026-09-07)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 一份适用于任何生成式实验情境的检查清单：你能否控制它，它是否缩小了与真实生活的差距，它是否对应你所关心的临床状况。
- 内容: 来自剑桥大学与得克萨斯大学奥斯汀分校的框架论文，主张情感丰富的游戏引擎 VR 情境可以在转化行为神经科学中取代抽象的实验室任务。文章提出“沉浸式行为转化框架”（IBTF），包含三个维度：环境的可控程度、哪些特征能弥合生态效度差距，以及实验与临床状况的相关程度，并以作者关于联结学习与威胁敏感性的研究为例。
- 实现方式: 概念性综述，提出三个维度（可控性、弥合生态效度、临床相关性），并结合作者的高保真游戏引擎 VR 情境，以及借助家用 VR 设备获得大样本的路径。
- 能力维度: 实验控制, 感知真实感, 情境可达性
- 论文: https://doi.org/10.3389/fpsyt.2026.1893646 (Frontiers in Psychiatry, 2026)
- 项目主页: https://doi.org/10.3389/fpsyt.2026.1893646

#### 走出实验室：基于 VERA 平台的大规模远程 VR 晕动症研究（Beyond the Lab: Large-Scale Remote Cybersickness Research in Virtual Reality Using the VERA Platform） — Matt Gottsacker, Jeremy Bailenson, Tabitha Peck (2026-09-04)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 无人监督的远程 VR 研究能以九倍样本复现实验室结果，但样本是有经验的头显用户，而非普通公众。
- 内容: 由美国国家科学基金会资助的“虚拟体验研究加速器”（VERA）通过 Prolific 招募 263 名参与者，让他们在自己的 Meta Quest 头显上运行标准的晕动症测试平台。结果在方向与时间进程上与已发表的实验室研究（N=30）一致，更大的样本还证实了性别、易感性与预期的影响。
- 实现方式: 通过 VERA 部署 Cybersicker 测试平台的远程版本，在 SSQ、FMS 与症状出现轨迹上，与实验室数据及人口学匹配的远程子样本比较；并对人口学与个体差异因素做回归分析。
- 参数: remote N=263 vs in-lab N=30 · consumer Meta Quest headsets
- 能力维度: 实验控制, 情境多样性
- 论文: https://arxiv.org/abs/2609.26203 (arXiv preprint (2026; under review at IEEE TVCG))
- 视频: https://www.youtube.com/watch?v=KMgAFx1MHmg
- 图片: https://arxiv.org/html/2609.26203v1/figs/CybersickerInCart4.png
- 项目主页: https://arxiv.org/abs/2609.26203

#### 用于心理学、行为与认知研究的沉浸式虚拟现实实验工具箱：范围综述（Toolboxes for creating immersive virtual reality experiments in psychological, behavioral, and cognitive research: A scoping review） — Mehrnaz Hosseinzadeh (2026-07-03)
- 类型: 论文 / 综述
- 输入: 场景规格、代码与规则 → 输出: 人工制作的 VR 情境
- 核心想法: 在“生成”之前，瓶颈是“创作”：这份梳理展示了不会编程的研究者目前已能搭建并控制 VR 实验的多大部分。
- 内容: 一篇范围综述：梳理心理学、行为科学与认知神经科学研究者用来搭建头显实验的软件工具箱，并据此为不会编程的研究者提供选型决策框架。
- 实现方式: 对已发表的 VR 实验工具箱做范围综述，按可用性与应用特征整理成证据地图与决策支持框架。
- 能力维度: 创作可及性, 实验控制
- 论文: https://doi.org/10.1016/j.chbr.2026.101194 (Computers in Human Behavior Reports (2026))

#### 合成具身：虚拟现实与沉浸式环境中 AI 生成身份线索的框架（Synthetic embodiment: a framework for AI-generated identity cues in virtual reality and immersive environments） — Tsehaye Haidemariam (2026-06-29)
- 类型: 论文 / 综述
- 输入: 文字提示 → 输出: 虚拟人（脸 / 身体）, 图像 / 全景图
- 核心想法: 生成式化身可以把身份变成能精细调节的自变量，前提是每个生成刺激都经过感知验证和偏差审查。
- 内容: 一篇假说与理论文章：把化身身份视为一个可控的设计空间（表型、性别呈现、年龄、文化标记、模糊性、交叉性线索），并提出“具身分类偏差”（ECB）模型——身份线索先影响具身强度，再影响社会分类，最终影响偏见、共情与合作等群际结果。可行性演示把设定好的身份变量转化为提示词，交给 ChatGPT、Gemini（Nano Banana Pro）和 Tripo，得到九个初步化身刺激；作者明确说明这些刺激尚未经过验证。
- 实现方式: 概念框架，加上五阶段方法流程（生成、标准化、沉浸式集成、感知验证、公平性审查），以及在三个生成系统上从提示词到化身的示例演示。
- 能力维度: 实验控制, 情境多样性
- 论文: https://doi.org/10.3389/frvir.2026.1860842 (Frontiers in Virtual Reality (2026))
- 图片: https://www.frontiersin.org/files/Articles/1860842/xml-images/frvir-07-1860842-g001.webp
- 项目主页: https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1860842/full

#### 当虚拟空间与真实空间一致时，“房间里的大象”会放大不适感（An elephant in the room amplifies discomfort when the virtual reality space matches physical reality） — Michael Wiesing, Mel Slater (2026-05)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 透视画面与实时环境, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 把威胁放进参与者自己的房间会让人更难受——对于把内容写进真实环境的生成式 MR，这既是设计问题也是伦理问题。
- 内容: 29 名参与者在三种房间里遇到狼、狗、兔子或松鼠：通过混合现实透视看到的真实实验室、该实验室的 VR 复制品，或一个无关的虚拟客厅；牛顿摆可开可关。一个概率智能体请他们每次只改变一个因素；最令人不适的配置是混合现实中出现狼且牛顿摆在摆动。
- 实现方式: 被试内范式（动物 × 房间 × 牛顿摆）：参与者在概率智能体的提示下在各配置间切换；用马尔可夫转移矩阵对配置的不适程度排序。
- 参数: N=29 · 4 animals × 3 rooms × cradle on/off
- 能力维度: 感知真实感, 实验控制
- 论文: https://doi.org/10.1016/j.isci.2026.115951 (iScience (2026))
- 视频: https://www.youtube.com/watch?v=PdUq-_6ba5s

#### 用生成式 AI 制作高保真 360° 空间图像：作为实验刺激的方法学验证（Leveraging Generative AI for High-Fidelity 360° Spatial Images: Methodological Validation for Use as Experimental Stimuli） — Yoojin Han (2026-04-24)
- 类型: 行为研究 · 时序: 预先生成
- 输入: 文字提示 → 输出: 图像 / 全景图
- 核心想法: 生成的全景可以只改变一个被操纵的因素、其余保持不变，这正是实验所需要的；不过目前的验证依据是专家评分，而不是被试的行为。
- 内容: 一套为环境心理学实验制作受控 360° 刺激材料的流程：先用 Skybox AI（Model 4）生成固定的中庭全景，再用 Gemini 3 Flash Image（Nano Banana 2）以局部重绘方式加入绿植，形成八种布置与密度变体。图像质量指标显示拼接处畸变很少；七位资深专家在 Meta Quest 3 中观看后，对生成刺激的临场感评分高于传统三维建模的对照场景（7 分制 6.14 对 4.40）。
- 实现方式: 三阶段流程（以提示词生成结构、材质与光照固定的基础全景；用 AI 局部重绘在墙面、柱子与栏杆上加入绿植；验证），以 SSIM、LPIPS、BRISQUE、NIQE、MUSIQ、美学评分与 CLIP-IQA 评估，并由七位专家在头显中与传统建模的对照场景比较评分（Wilcoxon 符号秩检验）。
- 参数: 8K equirectangular base · 4K final · 8 variants · 7 expert raters · Meta Quest 3
- 能力维度: 实验控制, 创作可及性, 情境多样性
- 论文: https://doi.org/10.3390/buildings16091679 (Buildings 16(9):1679 (2026))
- 图片: https://pub.mdpi-res.com/buildings/buildings-16-01679/article_deploy/html/images/buildings-16-01679-i010.png https://pub.mdpi-res.com/buildings/buildings-16-01679/article_deploy/html/images/buildings-16-01679-g001.png

#### 把虚拟现实误当作现实：一项实验研究（Confusing virtual reality with reality – An experimental study） — Michael Wiesing, Mel Slater (2025-05-13)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 当虚拟情境与物理现实高度吻合时，人们会把虚拟中的“事实”带回现实世界；随着生成世界越来越照片级逼真，这一安全与伦理问题会愈发突出。
- 内容: 49 名参与者在一间真实房间的虚拟副本中与一位虚拟实验员互动。20% 的人没有确认现实中是否有椅子就坐了下去；一周后在真实房间里，45% 的人以为虚拟实验员放进抽屉的平板电脑就在那里。
- 实现方式: 以虚拟实验员开展实验，结合行为指标（是否坐下、一周后对物品位置的预期）与内隐态度测验，并用贝叶斯统计分析。
- 参数: N=49 · follow-up after 1 week
- 能力维度: 感知真实感, 行为似真性
- 论文: https://doi.org/10.1016/j.isci.2025.112655 (iScience (2025))
- 视频: https://www.youtube.com/watch?v=pM279hO8n5s

#### 沉浸式学习的认知情感模型（CAMIL）（The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Research-Based Model of Learning in Immersive Virtual Reality） — Guido Makransky (2021)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 临场感更强并不自动意味着学得更好：生成的训练情境只有当其真实感与交互性服务于学习目标、而非让学习者超载时才有帮助。
- 内容: 解释沉浸式 VR 学习的理论模型：临场感与能动性两种特性，通过兴趣、自我效能、具身化、认知负荷等六个情感与认知因素影响学习。
- 实现方式: Makransky 与 Petersen 把沉浸式学习的实证研究整合为一个可检验的因果模型。
- 能力维度: 感知真实感, 共创与能动性
- 论文: https://doi.org/10.1007/s10648-020-09586-2 (Educational Psychology Review 33 (2021))

#### 为何以及如何用虚拟现实研究人类社会互动：探索新研究版图的挑战（Why and how to use virtual reality to study human social interaction: The challenges of exploring a new research landscape） — Sylvia Xueni Pan (2018)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 虚拟互动对象以牺牲双向真实感为代价，换来精确、可重复的社会刺激；这正是由大语言模型驱动的角色如今试图弥合的缺口。
- 内容: 发表于 British Journal of Psychology 的综述，讨论如何用 VR 研究面对面的社会互动：虚拟角色让研究者能控制什么，以及当互动对象不是真人时会失去什么。
- 实现方式: 与 Antonia Hamilton 合作的叙述性综述，涵盖 VR 社会互动范式中的角色真实感、互动回路与效度问题。
- 能力维度: 实验控制, 行为似真性
- 论文: https://doi.org/10.1111/bjop.12290 (British Journal of Psychology (2018))
- 视频: https://www.youtube.com/watch?v=rh6e-mW_y5E

#### 用沉浸式虚拟现实改善我们的生活（Enhancing Our Lives with Immersive Virtual Reality） — Mel Slater (2016)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: VR 的价值在于现实中不可能、危险或不合伦理的情境——包括进入另一具身体——而生成技术可能大幅降低构建这些情境的成本。
- 内容: 发表于 Frontiers in Robotics and AI 的长篇综述，回顾沉浸式 VR 在神经科学、心理学、临床治疗、训练、教育与娱乐中的应用，概括其独特能力，并提出伦理上的提醒。
- 实现方式: 与 Maria V. Sanchez-Vives 合作的叙述性综述，围绕临场感、身体拥有感与应用领域展开。
- 能力维度: 情境可达性, 感知真实感
- 论文: https://doi.org/10.3389/frobt.2016.00074 (Frontiers in Robotics and AI 3 (2016))

#### 真实与虚拟环境中疏散行为的社会影响（Social Influence on Evacuation Behavior in Real and Virtual Environments） — Max Kinateder (2016-07-25)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 真实与虚拟的匹配对照显示了哪些效应能延续（正向社会影响）、哪些会减弱（紧迫感、负向影响）——任何生成的紧急情境都需要这类验证。
- 内容: 火警响起时，150 名参与者要决定是否撤离：独自一人，或身边有一位要么离开、要么留下的旁观者；一半人在真实实验室，另一半在配有虚拟旁观者的、与之匹配的 VR 复制场景中。两种环境中都出现了同样的社会影响，但人们对虚拟火警的反应较弱，留下不走的旁观者在 VR 中的“拖住”作用也较弱。
- 实现方式: 单次试验的被试间实验，设三种旁观者条件，分别在真实实验室与在头戴显示器中呈现的匹配虚拟环境中进行。
- 参数: N=150 · 3 conditions × real / VR
- 能力维度: 实验控制, 情境可达性
- 论文: https://doi.org/10.3389/frobt.2016.00043 (Frontiers in Robotics and AI 3 (2016))
- 图片: https://www.frontiersin.org/files/Articles/204625/xml-images/frobt-03-00043-g001.webp

#### 地点错觉与似真错觉可在沉浸式虚拟环境中引发真实行为（Place illusion and plausibility can lead to realistic behaviour in immersive virtual environments） — Mel Slater (2009)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 渲染质量换来地点错觉；似真错觉则来自会回应你且可信的事件——这正是生成式智能体与世界模型必须提供的。
- 内容: 理论论文，把临场感拆分为“地点错觉”（身处其中之感，由感觉运动的一致性决定）与“似真错觉”（觉得正在发生的事是真的），并论证二者结合才会引发真实的行为反应。
- 实现方式: 基于以往临场感实验的概念分析，把“沉浸”定义为系统所支持的有效感觉运动动作的集合。
- 能力维度: 感知真实感, 行为似真性
- 论文: https://doi.org/10.1098/rstb.2009.0138 (Philosophical Transactions of the Royal Society B (2009))
- 视频: https://www.youtube.com/watch?v=WSLyfBscA9E

#### 沉浸式虚拟环境技术：社会心理学的方法论工具（Immersive Virtual Environment Technology as a Methodological Tool for Social Psychology） — Jim Blascovich (2002)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 这一领域的奠基主张：VR 缓解了实验控制与真实感之间的取舍；生成式情境只有保住这种可控性，才算保住了这一方法。
- 内容: 发表于 Psychological Inquiry 的靶文章，提出把沉浸式虚拟环境作为社会心理学研究方法：实验者可以让每位参与者面对同样逼真的情境，精确复现实验，并用虚拟人代替实验助手。
- 实现方式: 概念性靶文章，回顾早期沉浸式 VR 研究，阐述这一方法的优势与局限，同期附有同行评论。
- 能力维度: 实验控制, 情境可达性
- 论文: https://doi.org/10.1207/S15327965PLI1302_01 (Psychological Inquiry 13(2))

#### 定义虚拟现实：决定远程临场感的维度（Defining Virtual Reality: Dimensions Determining Telepresence） — Jonathan Steuer (1992)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 生动性与交互性仍是评判生成系统的两条轴线：生成的世界有多丰富，回应得有多快、多广。
- 内容: 发表于 Journal of Communication 的论文，以“远程临场”这种体验而非硬件来定义虚拟现实，并提出决定它的两个技术维度：生动性（感官信息的广度与深度）与交互性（用户控制的速度、范围与映射）。
- 实现方式: 概念性论文，按生动性与交互性两个维度对媒介技术进行分类。
- 能力维度: 感知真实感, 反应性
- 论文: https://doi.org/10.1111/j.1460-2466.1992.tb00812.x (Journal of Communication 42(4))

#### 功能心理学中的代表性设计与概率理论（Representative design and probabilistic theory in a functional psychology） — Egon Brunswik (1955)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 代表性设计为生成式情境提供了方法论依据：与其手工搭建一个场景，不如生成大量按生态学原则抽样的变体。
- 内容: 发表于 Psychological Review 的经典论文，主张心理学应像抽样被试那样，认真地从人们真实生活的环境中抽样刺激情境，而不是在人为布置中孤立单一变量。
- 实现方式: 在 Brunswik 的概率功能主义（透镜模型）框架内的理论论证，对比系统设计与代表性设计两种实验思路。
- 能力维度: 情境多样性, 实验控制
- 论文: https://doi.org/10.1037/h0047470 (Psychological Review 62(3))

### 社会心理学 VR 实验

在沉浸式情境中研究服从、旁观者、具身与社会互动。

#### 沉浸式视频的效果在观看后依然持续：与 2D 视频的两周比较，从心理亲近感到自发行为（Immersive Video Effects Persist Beyond Exposure: From Psychological Closeness to Self-Initiated Behaviour in a Two-Week Comparison with 2D Video） — Koichi Toida (2026-11-22)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入:  → 输出: 360° / 立体视频
- 核心想法: 一次沉浸式相遇的效果可以在摘下头显后持续数天，并体现在人们随后选择去做的事情上；因此对生成情境的研究应当安排随访。
- 内容: 84 名参与者观看实拍的立体 180° 视频或 2D 视频，并被跟踪两周。沉浸组对视频中人物的心理亲近感在长达 7 天内都高于 2D 组，到第 14 天仍高于基线；在完成两次随访的参与者中，沉浸组有 45.9% 达到作者设定的“早期自发参与”标准，2D 组为 13.2%。
- 实现方式: 组间比较（沉浸式视频与 2D 视频，N = 84），在观看前、观看后即刻以及约 3、7、14 天时测量心理指标，并在随访期间收集自我报告的自发行为。预印本，尚未经同行评议。
- 参数: N = 84 · follow-ups at about 3, 7 and 14 days · 45.9% vs 13.2%
- 能力维度: 感知真实感, 行为似真性
- 论文: https://arxiv.org/abs/2611.29647 (arXiv preprint, 2026)
- 项目主页: https://arxiv.org/abs/2611.29647

#### 虚拟现实中智能体与化身控制权切换时的感知能动性（Perceived Agency During Agent-Avatar Control Transitions in Virtual Reality） — Jingyi Zhang (2026-11-09)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 在大语言模型与人类操作员共用一个虚拟人的混合系统中，开场时告诉参与者的信息比实际控制者更重要；这既是混淆变量，也可以是实验操纵。
- 内容: 参与者在 VR 中采访虚拟人，事先被如实告知它由人还是由计算机控制，但不知道控制权可能在对话中途切换。在四种条件下（N=24），感知能动性始终锚定在开始时被告知的控制者上，切换后并未更新；而当人类控制出现得更晚、持续更久时，好感度与共在感更高。
- 实现方式: 被试内 VR 采访任务，设置四种控制安排（始终计算机、计算机转人、人转计算机、始终人），开场如实告知、中途隐蔽切换；测量感知能动性、好感度与共在感。
- 参数: N=24 · 4 control conditions
- 能力维度: 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2611.12529 (arXiv preprint (2026))
- 图片: https://arxiv.org/html/2611.12529v1/figures/Screenshot_2026-08-23_012406.png https://arxiv.org/html/2611.12529v1/figures/Group_30.png
- 项目主页: https://arxiv.org/abs/2611.12529

#### 感觉真实时，骚扰就不是虚拟的：理解 VR 中性别化具身的情绪影响（Harassment Isn't Virtual When it Feels Real: Understanding Emotional Impact of Gendered Embodiment in VR） — Jin Zhou (2026-10-07)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 智能体行为与动作
- 核心想法: 可以用虚拟骚扰者可重复地呈现骚扰情境，同时变换你所“穿”的身体和骚扰者的性别，这是任何现场研究都做不到的。
- 内容: 在一个用 Unity 定制的社交 VR 环境中，46 名参与者遇到呈现为女性、男性或中性的非玩家角色，这些角色实施七种预先设定的骚扰行为（来自此前一项 61 人的问卷调查）。参与者在每次互动后评定不适程度，事后接受访谈；作者报告，化身性别、骚扰者性别与参与者性别都会影响人们对骚扰的感受。
- 实现方式: 混合方法用户研究，N = 46：Unity 社交 VR 场景中的脚本化 NPC 骚扰者，每位参与者经历七种行为，每次互动后进行 5 点不适评分，研究结束后访谈；以化身性别、骚扰者性别与参与者性别为因素。
- 参数: N = 46 · 7 harassment behaviors · prior survey n = 61
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1109/ismar70079.2026.00086 (IEEE ISMAR 2026)
- 项目主页: https://doi.org/10.1109/ismar70079.2026.00086

#### 沉浸式与非沉浸式虚拟环境中暴力与非暴力人群行为模拟的心理生理效应（Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments） — Massimiliano Pascoli (2026-10-07)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 智能体行为与动作
- 核心想法: 屏幕与头显中的自我报告可能看起来一样，沉浸感的差别体现在身体上；因此任何对生成威胁情境的检验都应纳入生理指标。
- 内容: 参与者以旁观者身份坐在乌迪内火车站的虚拟复制场景中，周围人群要么照常活动，要么爆发斗殴，最后还有一个智能体短暂攻击参与者。74 名参与者分为 Quest Pro 头显组与桌面屏幕组：两组中暴力都降低了情绪效价、临场感与人群似真性，但只有头显组出现了心率变异性变化和更高的投入感。
- 实现方式: 基于 Unity 的人群模拟（Violent Crowd Behavior Application），含脚本化的斗殴双人组与空间音频；2 × 2 混合设计（沉浸程度为被试间、暴力为被试内并平衡顺序），测量 IPQ 临场感、社会临场感、人群似真性、心率变异性与皮电。
- 参数: N=74 (37 + 37) · Meta Quest Pro vs desktop · HRV + EDA
- 能力维度: 情境可达性, 感知真实感
- 论文: https://doi.org/10.1109/TVCG.2026.3747472 (IEEE TVCG (ISMAR 2026))
- 视频: https://www.youtube.com/watch?v=RaACHonOeow&t=2108s
- 项目主页: https://doi.org/10.1109/TVCG.2026.3747472

#### 借助虚拟现实与手机应用中的“未来自我”激发面向未来的思考与目标达成：随机对照试验（Stimulating Future-Oriented Thinking and Goal-Achievement Through the Future Self Using Virtual Reality and a Smartphone App: Randomized Controlled Trial） — Jean-Louis van Gelder (2026-03-10)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 同一套“未来自我”干预分别用手机和头显实施：VR 显著提高了每周目标达成（d=0.88），但两种形式对未来自我认同的提升大多在六个月后消退。
- 内容: FutureU：大一学生与“十年后的自己”——一个按年龄老化处理的自我化身——见面，方式是手机应用，或三次各约 30 分钟的 VR 会话；在 VR 中，他们轮流化身为现在的自己和未来的自己，并回答自己事先录下的问题。一项三臂随机对照试验（N=321，每组 107 人）在六个月内比较了应用、VR 与目标设定对照组。
- 实现方式: 平行三臂随机对照试验，区组随机化；VR 会话使用由照片生成的全身“未来自我”化身、在现在与未来自我之间切换身体，并由研究者操控的机器人向导引导；用潜变量增长曲线模型分析六个时间点的结局。
- 参数: N=321 · 3 arms × 107 · 3 × 30 min VR · 6-month follow-up
- 能力维度: 适应性, 实验控制
- 论文: https://doi.org/10.2196/84420 (Journal of Medical Internet Research (2026))
- 视频: https://www.youtube.com/watch?v=4s5NDsyt6V4
- 项目主页: https://doi.org/10.2196/84420

#### 在虚拟现实中以性骚扰受害者视角具身体验，可降低随后米尔格拉姆服从情境中的行动从众（An Embodied Perspective as a Victim of Sexual Harassment in Virtual Reality Reduces Action Conformity in a Later Milgram Obedience Scenario） — Solène Neyret, Mel Slater (2020)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 情境可以串联：一次具身体验会改变下一个情境中的行为，因此一组生成的场景序列本身就是一种实验操纵。
- 内容: 60 名男性在虚拟酒吧中目睹一群男性对一名女性的性骚扰，有人只以群体成员之一的身份在场，有人还以受害女性的身体体验了这一幕；后者在随后的米尔格拉姆式情境中更少随群体行动。
- 实现方式: 三组各 20 人（仅作为群体成员、还以女性身体体验、只经历空酒吧的对照组），随后在群体压力下完成虚拟米尔格拉姆任务。
- 参数: N=60 (3 × 20)
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1038/s41598-020-62932-w (Scientific Reports 10 (2020))
- 视频: https://www.youtube.com/watch?v=D6QcTSB6_t0

#### 建立长期共情：传统换位思考与虚拟现实换位思考的大规模比较（Building long-term empathy: A large-scale comparison of traditional and virtual reality perspective-taking） — Fernanda Herrera, Jeremy Bailenson (2018)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 具身的换位思考可以延续到体验结束之后；检验生成的共情情境，应看长期追踪，而不是体验后的即时评分。
- 内容: 两项实验把 VR 体验《Becoming Homeless》（经历失业、失去住所）与传统换位思考任务相比较；在八周内，VR 组对无家可归者的态度更积极、更持久，也更愿意签署支持可负担住房的请愿书。
- 实现方式: 大样本实验，比较 VR、叙事式换位思考与对照条件（研究二另比较桌面与头显），在八周内测量态度量表与签署请愿这一行为指标。
- 参数: follow-up over 8 weeks
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1371/journal.pone.0204494 (PLOS ONE 13(10))
- 视频: https://www.youtube.com/watch?v=OK2yJIcAhDE

#### 米尔格拉姆服从实验 VR 复现中参与者对“学习者”的关切（Participant concerns for the Learner in a Virtual Reality replication of the Milgram obedience study） — Mar Gonzalez-Franco, Mel Slater (2018)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 在虚拟复现中记录细粒度行为，可以检验原范式只能争论的理论（此处为“代理状态”）。
- 内容: 40 名参与者经历了 VR 版米尔格拉姆范式；与 20 名对照者相比，他们在朗读测试题时会刻意加重正确选项来帮助虚拟学习者——这说明他们关心受害者，而非单纯服从。
- 实现方式: VR 复现实验，对参与者朗读词对的语音进行声学分析，并与未经历模拟的对照组比较。
- 参数: N=40 VR + 20 controls
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1371/journal.pone.0209704 (PLOS ONE 13(12))
- 视频: https://www.youtube.com/watch?v=83zBvG1e7uA

#### 沉浸式虚拟环境中旁观者对暴力事件的反应（Bystander Responses to a Violent Incident in an Immersive Virtual Environment） — Mel Slater (2013)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 无法真实布置的暴力场景被变成可控的 2×2 实验——为生成大量危险社会场景的变体提供了样板。
- 内容: 40 名男性阿森纳球迷在虚拟酒吧中目睹一场争执升级为暴力；当受害者也是阿森纳球迷时，他们更常出手干预，支持了用社会认同解释旁观者行为的观点。
- 实现方式: 双因素组间设计（受害者为同群体 vs. 外群体 × 受害者是否望向参与者），使用真人大小的虚拟角色，并根据录像编码干预行为。
- 参数: N=40 · 2×2 between-groups
- 能力维度: 情境可达性, 行为似真性
- 论文: https://doi.org/10.1371/journal.pone.0052766 (PLoS ONE 8(1): e52766)
- 视频: https://www.youtube.com/watch?v=m6kBQk0DCFM

#### 进入黑人化身的皮肤可降低内隐种族偏见（Putting yourself in the skin of a black avatar reduces implicit racial bias） — Tabitha Peck, Mel Slater (2013)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 人工制作的 VR 情境
- 核心想法: 对另一种身份的全身拥有感能可测地改变态度——对任何使用生成化身的研究而言，这都是一种强效且有伦理分量的操纵。
- 内容: 肤色较浅的参与者被赋予一具随自己动作而动的深肤色虚拟身体后，其内隐种族偏见低于其他身体条件下的参与者。
- 实现方式: 组间具身实验，使用全身动作捕捉与虚拟镜子，在体验前后施测内隐联想测验。
- 能力维度: 实验控制, 情境可达性
- 论文: https://doi.org/10.1016/j.concog.2013.04.016 (Consciousness and Cognition 22(3))
- 视频: https://www.youtube.com/watch?v=HliN3iOX090

#### 对虚拟儿童身体的错觉拥有感导致高估物体尺寸并改变内隐态度（Illusory ownership of a virtual child body causes overestimation of object sizes and implicit attitude changes） — Domna Banakou, Mel Slater (2013-07-15)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 被赋予的身体会改变知觉与内隐态度，而不只是感受——化身的选择本身就是实验变量。
- 内容: 30 名成年人在 VR 中被赋予一个 4 岁儿童的身体，或一个缩小到儿童身高的成人身体，且身体动作同步。两种条件都产生了强烈的身体拥有感，但只有儿童身体让人更高估物体尺寸，并更快地把自己与儿童特质联系起来；第二项实验（n=16）中，动作不同步消除了拥有感错觉及儿童身体特有的效应。
- 实现方式: 组间具身实验：头显第一人称视角配合全身动作捕捉，测量物体尺寸估计与内隐联想测验；第二项实验以视觉-运动不同步作为对照。
- 参数: Exp. 1 N=30 · Exp. 2 n=16
- 能力维度: 感知真实感, 实验控制
- 论文: https://doi.org/10.1073/pnas.1306779110 (PNAS 110(31) (2013))
- 视频: https://www.youtube.com/watch?v=8Oy83OVgbSM

#### 虚拟超级英雄：用虚拟现实中的超能力促进亲社会行为（Virtual Superheroes: Using Superpowers in Virtual Reality to Encourage Prosocial Behavior） — Robin S. Rosenberg, Jeremy Bailenson (2013-01-30)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 在 VR 中被赋予的“能力”——而不只是角色或故事——也能延续到头显之外的助人行为。
- 内容: 参与者要么像超人一样挥动手臂在虚拟城市上空飞行，要么作为乘客坐直升机；任务是寻找一个急需胰岛素的糖尿病儿童，或只是游览城市。之后，无论任务是什么，飞行组都比直升机组更多地帮实验者捡起洒落的笔。
- 实现方式: 2（超人飞行 / 直升机乘客）× 2（救援 / 游览任务）被试间实验，采用全身追踪；之后以安排好的“笔掉在地上”情境测量助人行为。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1371/journal.pone.0055003 (PLoS ONE 8(1) (2013))
- 图片: https://journals.plos.org/plosone/article/figure/image?size=inline&id=10.1371/journal.pone.0055003.g001

#### 以年龄增长后的“未来自我”形象提升储蓄行为（Increasing Saving Behavior Through Age-Progressed Renderings of the Future Self） — Hal Hershfield, Jeremy Bailenson (2011)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 人工制作的 VR 情境
- 核心想法: 一个来自另一时间点的“生成的自己”就能改变真实的经济决策——这是把合成面孔用作行为干预的早期案例。
- 内容: 在虚拟镜子中（后续研究中也在屏幕上）见到自己“变老”化身的参与者，比看到当前年龄化身的人，向假想的退休账户投入了更多钱。
- 实现方式: 与斯坦福 VHIL 合作的系列实验，使用经年龄变形的三维化身，测量假想储蓄的分配。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1509/jmkr.48.spl.s23 (Journal of Marketing Research 48 (SPL))
- 视频: https://www.youtube.com/watch?v=ixwValjzqRg

#### 普罗透斯效应：变换后的自我呈现对行为的影响（The Proteus Effect: The Effect of Transformed Self-Representation on Behavior） — Nick Yee, Jeremy Bailenson (2007)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 人工制作的 VR 情境
- 核心想法: 你被赋予的身体本身就是实验变量：生成的化身改变的不只是外观，还有行为。
- 内容: 两项 VR 实验：被分配到更有吸引力化身的参与者与实验助手站得更近、自我披露更多；被分配到更高化身的参与者在谈判中表现得更自信——与他人如何看待他们无关。
- 实现方式: 使用头显的被试间实验，分别操纵化身吸引力（研究一）与身高（研究二），测量人际距离、自我披露与谈判结果。
- 能力维度: 实验控制, 感知真实感
- 论文: https://doi.org/10.1111/j.1468-2958.2007.00299.x (Human Communication Research 33(3))
- 视频: https://www.youtube.com/watch?v=nuOphOwjIDM

#### 米尔格拉姆服从实验的虚拟重现（A Virtual Reprise of the Stanley Milgram Obedience Experiments） — Mel Slater (2006)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 证明人们会把极端的虚拟社会情境当真来反应：原本因伦理而无法开展的范式由此可以研究，也意味着生成的情境同样需要伦理审查。
- 内容: 参与者对一位女性虚拟“学习者”进行词语联想测试，并在她答错时施以“电击”，她会出声抗议。能看见、听见她的参与者出现了应激反应，有些人中途退出——尽管所有人都知道她不是真人。
- 实现方式: 组间实验（能看见并听见学习者 vs. 仅文字交互），在类 CAVE 投影系统中按米尔格拉姆的程序进行，测量皮肤电、心率与行为指标。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1371/journal.pone.0000039 (PLoS ONE 1(1): e39)
- 视频: https://www.youtube.com/watch?v=RjUNg3pkEag

#### 沉浸式虚拟环境中的人际距离（Interpersonal Distance in Immersive Virtual Environments） — Jeremy Bailenson, Jim Blascovich (2003)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 人们会尊重虚拟人的个人空间，这让人际距离成为一种低成本、内隐的指标，用来判断生成的角色是否被当作社会性存在。
- 内容: 参与者在虚拟房间里从虚拟人身边走过，或被虚拟人走近；研究者操纵了性别、注视方式，以及该人物据称由人还是由计算机控制。人们与虚拟人正面保持的距离大于背面，会给保持对视的智能体留出更多空间，而当智能体闯入个人空间时退得最远。
- 实现方式: 两项沉浸式虚拟环境实验，参与者在头部追踪下行走；操纵参与者与虚拟人的性别、注视行为以及“智能体/化身”的说法，通过追踪记录最小距离与路径。
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1177/0146167203029007002 (Personality and Social Psychology Bulletin 29(7) (2003))

#### 面对三种虚拟听众时的公开演讲焦虑实验（An Experiment on Public Speaking Anxiety in Response to Three Different Types of Virtual Audience） — David-Paul Pertaub, Mel Slater (2002)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 只要表现出评判意味，即便是低保真的虚拟角色也会引发社会威胁感——此后所有虚拟听众训练系统都以此为基础。
- 内容: 参与者向八名虚拟男性听众做五分钟演讲，听众或保持中性，或表现友善，或显出厌倦与敌意；尽管演讲者知道听众是虚拟的，负面听众仍引发了焦虑。
- 实现方式: 在伦敦大学学院进行的组间实验（中性、积极、消极听众），测量自评焦虑与演讲自信。
- 参数: 5-min talk · 8 virtual audience members · 3 conditions
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1162/105474602317343668 (Presence: Teleoperators and Virtual Environments 11(1))
- 视频: https://www.youtube.com/watch?v=rqvdb4gttyU

### 犯罪学与极端情境

入室盗窃、攻击、威胁与紧急情况：无法真实布置的情境。

#### 在情境中理解情境性犯罪恐惧：用虚拟现实访谈法研究夜间城市空间中的被害回避策略（Understanding situational fear of crime in context: a virtual reality interview approach to studying victimization avoidance strategies in nocturnal urban spaces） — Edoardo Cocco (2026-10-15)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境, 三维场景 / 世界
- 核心想法: 回放一个人穿过令人不安之地的行走过程，能找回他们自己都没意识到的行为，从而把 VR 情境变成一种访谈工具。
- 内容: 61 名参与者在夜间穿行一个基于激光雷达、面积约 8 平方公里的洛桑市中心 VR 复制城区，途经人群、失序迹象和一名强行乞讨者，这些情境由警察参与设计；随后他们一边观看自己行走的录像，一边出声描述想法。回放揭示了预先扫视、路线管理和保持距离等策略，其中许多出于习惯或发生在意识之下，问卷无法捕捉。
- 实现方式: 以激光雷达扫描数据在 Unity 中重建洛桑（黑白呈现），设置由警察参与设计的夜间情境与三种警力可见度条件；采用 VR 回顾性出声思维访谈，并结合日常活动理论进行质性分析。
- 参数: N=61 · ~8 km² city replica · 15–30 min interviews
- 能力维度: 情境可达性, 感知真实感
- 论文: https://doi.org/10.1057/s41284-026-00574-9 (Security Journal (2026))
- 图片: https://media.springernature.com/lw685/springer-static/image/art%3A10.1057%2Fs41284-026-00574-9/MediaObjects/41284_2026_574_Fig1_HTML.png
- 项目主页: https://link.springer.com/article/10.1057/s41284-026-00574-9

#### 行动胜于言语：用虚拟现实工具理解入室盗窃共犯决策的试点研究（Actions Speak Louder than Words: Pilot Testing a Virtual Reality Tool to Understand Burglar Co-Offender Decision-Making） — Iris van Sintemaartensdijk (2026-09-14)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 语音与音频, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 虚拟入室盗窃范式现在可以同时容纳两名犯罪者，共同犯罪得以作为对话与联合行动被观察，而不是事后重构。
- 内容: 学生二人组戴上 Quest 2 头显进入同一个虚拟死胡同街区，以化身形式看到彼此，一起入室盗窃，把物品搬到指定投放区；研究记录他们的对话、动作与心率。在特温特大学和朴次茅斯大学的 67 组中，临场感较高，并能预测二人感受到的合作程度；与入室盗窃相关的知识比友谊更重要，而合作程度并不能预测在屋内停留的时间或拿走的物品。
- 实现方式: 基于 Unity 的多人入室盗窃环境，运行于 Meta Quest 2，带化身且二人同处一室可直接交谈；编码被盗物品、用时与言语互动，记录各阶段心率，并以问卷测量临场感、晕动症与合作程度。
- 参数: 67 pairs (N=134) · Meta Quest 2 · 2 sites (NL, UK)
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1007/s11896-026-09861-y (Journal of Police and Criminal Psychology (2026))
- 图片: https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs11896-026-09861-y/MediaObjects/11896_2026_9861_Fig1_HTML.png https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs11896-026-09861-y/MediaObjects/11896_2026_9861_Fig2_HTML.png
- 项目主页: https://link.springer.com/article/10.1007/s11896-026-09861-y

#### 感知种族与性别对警察用语的影响：来自 VR 模拟的实验证据（The Effect of Perceived Race and Gender on Police Language Use: Experimental Evidence from VR Simulations） — Sandra C. Sandoval, Rashawn Ray (2026-08-05)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频 → 输出: 人工制作的 VR 情境, 对话 / 文本
- 核心想法: 随机分配虚拟人物的身份，让一个 VR 场景变成检验警察逐轮实际话语中偏见的因果实验。
- 内容: 对一组 VR 现场实验的再分析：70 名美国警察在三个场景（住宅、公交站、便利店）中与虚拟角色对话，角色的种族与性别随机分配。多数警察对被呈现为黑人男性的角色说话时更不客气，在已知该角色是嫌疑人时尤其明显。
- 实现方式: 基于 Doan 等人的 VR 实验数据，对 3,897 条警察话语的众包“恭敬程度”评分（0–10）做话语层面的因果分析；用大语言模型提取文本特征、做倾向得分加权，并用大语言模型生成的改写句验证效应估计；论文还贡献了一个标注数据集。
- 参数: 70 officers · 208 scenes · 3,897 utterances
- 能力维度: 实验控制, 情境可达性
- 论文: https://arxiv.org/abs/2608.05050 (arXiv preprint (2026))
- 视频: https://www.youtube.com/watch?v=ZH3XgnpBGHM
- 项目主页: https://arxiv.org/abs/2608.05050

#### 用虚拟现实考察警察在协同出警互动中的决策（Using Virtual Reality to Examine Officer Decision-Making in Police Co-Response Interactions） — Connor Powelson (2025-07-21)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境
- 核心想法: VR 加出声思维，把罕见的高风险遭遇转化为可检视的决策数据；在此基础上很容易生成当事人行为的不同变体。
- 内容: 警察在 VR 中与一名临床医生“协同出警”处理精神健康危机警情，并边做边出声思考，揭示了他们如何决定医生站在哪里、共享哪些信息、谁承担什么角色。
- 实现方式: 质性研究，结合 VR 模拟、出声思维与对警员及协同出警人员的半结构化访谈。
- 能力维度: 情境可达性
- 论文: https://doi.org/10.1007/s12103-025-09831-w (American Journal of Criminal Justice (2025))
- 图片: https://media.springernature.com/m685/springer-static/image/art%3A10.1007%2Fs12103-025-09831-w/MediaObjects/12103_2025_9831_Fig1_HTML.png

#### 虚拟入室盗窃项目——宾夕法尼亚（VBPP）：面向犯罪学研究的开放获取虚拟现实环境（Introducing The Virtual Burglary Project – Pennsylvania (VBPP): An Open Access Virtual Reality Environment for Criminology Research） — Patrick McClanahan (2025-03-27)
- 类型: 开源工具 · 时序: 脚本 / 规则驱动 · 获取方式: 开源权重 / 代码
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境, 三维场景 / 世界
- 核心想法: 共享、开放的虚拟刺激材料让不同实验室能运行同一情境——生成式情境同样需要这样的复现基础设施。
- 内容: 该论文公开了虚拟入室盗窃项目宾夕法尼亚分支的两个开放获取虚拟街区，用于研究与盗窃相关的行为、情绪与认知，其他犯罪学者也可直接复用。
- 实现方式: 介绍两个 VR 街区及其可调整的要素与数据记录方式，并给出研究问题示例；该项目曾在美国监狱中开展 VR 盗窃任务。
- 能力维度: 实验控制, 创作可及性
- 论文: https://doi.org/10.21428/cb6ab371.f1f780ee (CrimRxiv (2025))
- 视频: https://www.youtube.com/watch?v=2BST0F-Nq_8

#### MAXLab 攻击与旁观者干预情境集（MAXLab_ABISS）（The MAXLab Aggression and Bystander Intervention Scenario Set (MAXLab_ABISS)） — Jean-Louis van Gelder (2024-10-18)
- 类型: 数据集 / 基准 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入:  → 输出: 360° / 立体视频
- 核心想法: 共享且可模块化的刺激材料，让暴力情境可以跨实验室、跨语言比较——这正是生成式变体需要达到的人工制作基线。
- 内容: 一套以酒吧为场景、可模块化组合的 360° 视频，提供英语、德语和荷兰语版本，让参与者置身于被陌生人羞辱、目睹年轻女性被骚扰或酒吧斗殴等情境，研究者可借此测量与暴力和干预相关的情绪与决策。两个样本（n=101、n=55）显示这些场景能引发预期的情绪。
- 实现方式: 在头显中观看的模块化 360° 视频场景，论文公开了制作过程、技术规格与研究者获取方式；在两个样本中以决策时刻的自评情绪进行验证。
- 参数: 360° video · EN / DE / NL · validation n=101 and n=55
- 能力维度: 实验控制, 情境可达性
- 论文: https://doi.org/10.1007/s11292-024-09645-6 (Journal of Experimental Criminology (2024))
- 视频: https://www.youtube.com/watch?v=T2p8UqTWN84

#### 写给犯罪学家的虚拟现实：一份路线图（Virtual Reality for Criminologists: A Road Map） — Jean-Louis van Gelder (2023-08-08)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 犯罪学之所以需要 VR，是因为它能在违法或不安全、无法真实创设的情境中观察行为——而生成工具恰好能让这类情境的变化成本更低。
- 内容: 发表于 Crime and Justice 的长文，回顾犯罪相关情境中的 VR 研究及相关领域成果，阐述这项技术的特点、局限与伦理挑战，并认为 VR 可能成为“犯罪学的培养皿”。
- 实现方式: 综述与研究议程，涵盖 VR 犯罪学的生态效度、理论检验、伦理与实际设计选择。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1086/726691 (Crime and Justice 52 (2023))

#### 在“工作”中学习：用虚拟环境研究入室盗窃者的专长（Learning on the job: Studying expertise in residential burglars using virtual environments） — Claire Nee, Jean-Louis van Gelder (2019)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 以专家行为来检验虚拟场景（盗窃犯的行为像盗窃犯）——任何生成的犯罪情境都应达到这一标准。
- 内容: 56 名在押入室盗窃犯、50 名其他罪犯和 55 名非罪犯各自在虚拟街区中完成一次模拟盗窃；入室盗窃犯侦察街区、搜索房屋的方式体现出专业技能。
- 实现方式: 准实验，比较三组人在虚拟盗窃中的路线、时间分配与目标选择，并以认知专长理论解释。
- 参数: N=161 (56 burglars · 50 other offenders · 55 non-offenders)
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1111/1745-9125.12210 (Criminology 57(3))
- 视频: https://www.youtube.com/watch?v=82XkiXi7uQE

#### 在虚拟现实中让施暴者成为受害者：家庭暴力中视角转换的影响（Offenders become the victim in virtual reality: impact of changing perspective in domestic violence） — Sofia Seinfeld, Mel Slater (2018)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 人工制作的 VR 情境
- 核心想法: 让罪犯换位进入受害者的身体，是只有 VR 才能布置的干预；生成技术可以按个案定制施暴者、场景与台词。
- 内容: 男性家暴罪犯和无暴力史的对照者被赋予一具女性虚拟身体，同时一名虚拟男性对“她”进行言语虐待；体验之后，罪犯识别女性面孔中恐惧情绪的能力有所提高。
- 实现方式: 通过头显与动作捕捉诱发全身拥有错觉，并在虚拟施暴场景前后施测情绪识别。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1038/s41598-018-19987-7 (Scientific Reports 8 (2018))
- 视频: https://www.youtube.com/watch?v=l4R9aJIKzRI

#### 虚拟入室盗窃：探索用虚拟现实研究“进行中”的盗窃（Virtual Burglary: Exploring the Potential of Virtual Reality to Study Burglary in Action） — Jean-Louis van Gelder (2017)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 犯罪从自我报告变成了可观察、可记录的行为——生成环境有望把这种情境可达性扩展到更多罪行与场景。
- 内容: 77 名男性本科生戴着头显在虚拟街区中行走，并被要求入室盗窃其中一户；系统记录了他们的路线、偷走的物品和心率，同时操纵是否响起警报以及他们对被抓概率的认知。
- 实现方式: 可自由走动的 VR 盗窃任务，实验操纵警报与感知风险，记录行为日志与心率，并测量自我控制、感觉寻求等个体特质。
- 参数: N=77
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1177/0022427816663997 (Journal of Research in Crime and Delinquency 54(1))
- 视频: https://www.youtube.com/watch?v=uAiuTmkKejY
- 项目主页: https://csl.mpg.de/en/projects/virtual-burglary-project

#### 沉浸式虚拟环境中高压疏散时的人群行为（Crowd behaviour during high-stress evacuations in an immersive virtual environment） — Mehdi Moussaïd (2016)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 键盘与手柄动作 → 输出: 人工制作的 VR 情境, 智能体行为与动作
- 核心想法: 多人虚拟环境让人群紧急情况可以被实验研究；生成的建筑布局与险情可以把这类测试扩展到远不止一栋建筑。
- 内容: 多组真实参与者在共享的三维虚拟建筑中各自操控一个化身；常规疏散时重现了已知的人群模式，高压疏散条件则展示了人群移动在压力下如何变化。
- 实现方式: 联网的多人实验，把虚拟人群模式与真实世界观察相比较，并加入高压疏散条件。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1098/rsif.2016.0414 (Journal of the Royal Society Interface 13(122))
- 视频: https://www.youtube.com/watch?v=pqH7pPmM28c

### 模拟训练与虚拟人

用于练习沟通与判断的虚拟病人、访谈者与队友。

#### 走出训练室：VR 缓和冲突训练对现场行为结果与公众投诉影响的随机对照试验（Beyond the Training Room: An RCT of Virtual Reality De-escalation Training on Field Behavioral Outcomes and Citizen Complaints） — Pengfei Zhang (2026-11-10)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境
- 核心想法: 有证据表明，在虚拟情境中的练习可以在一年内改变真实情境中的行为；而结果指标离被训练的行为越远，效应就越小、越不确定。
- 内容: 在中国中部某市公安局开展的随机对照试验：480 名警员被分配到 VR 缓和冲突训练，或内容、时长、目标与复盘都相同的传统情景训练。此后 12 个月里，盲评编码员对 5,259 段真实执法的执法记录仪录像评分：接受 VR 训练的警员表现出更多缓和行为（d = 0.38），有记录的武力使用率低 20%；公众投诉的差异（16.9% 对 21.2%）在统计上并不可靠。
- 实现方式: 随机对照试验，对照组为内容匹配的传统训练；修正意向治疗样本 n = 457，标准误按训练场次聚类；结果指标为执法记录仪录像中经盲评编码的缓和行为、有记录的武力使用（IRR = 0.80，95% CI 0.66–0.97，已校正工作量与既往武力使用）以及公众投诉（OR = 0.76，95% CI 0.47–1.22），并按四个三个月区间比较。
- 参数: 480 officers randomized · n = 457 analysed · 5,259 body-camera recordings · 12 months · d = 0.38
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1177/10986111261507260 (Police Quarterly, 2026)
- 项目主页: https://doi.org/10.1177/10986111261507260

#### 压力下的训练：多重压力源 VR 演讲训练环境的设计与评估（Training Under Pressure: Designing and Evaluating a Multi-Stressor VR Environment for Public Speaking Training） — Zhiyuan (Terry) Wei, Lei Zhang (2026-11-02)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 这个情境不是去安抚受训者，而是在几个独立维度上调高或调低压力，生成的提问只是其中一个旋钮。
- 内容: 一个 VR 演讲训练系统让演讲者面对三种可分级调节的压力源：观众的非语言行为、人群规模，以及打断演讲的 AI 生成的情境化提问。在一项探索性被试内研究（N=12）中，这种参数化设计引发了不同水平的焦虑；负面观众动画比人群规模或 AI 打断带来的压力更大，参与者认为高压的负面观众条件对练习最有价值。
- 实现方式: VR 礼堂，观众动画、人群规模与大语言模型生成的刁难提问均可参数化；探索性被试内研究，分析综合及单项压力水平与焦虑和演讲表现的关系，并辅以访谈。
- 参数: N=12 · 3 stressors with graded levels
- 能力维度: 适应性, 实验控制, 情境可达性
- 论文: https://doi.org/10.1145/3830398.3830711 (UIST 2026)
- 视频: https://www.youtube.com/watch?v=4Y9UrhSWMJk
- 项目主页: https://doi.org/10.1145/3830398.3830711

#### 医疗模拟的下一个前沿是人机协作团队（The next frontier in healthcare simulation is human-AI teaming） — Sonia Jawaid Shaikh (2026-10-09)
- 类型: 论文 / 综述 · 时序: 回合制 · 获取方式: 仅限研究
- 输入:  → 输出: 人工制作的 VR 情境, 智能体行为与动作
- 核心想法: 当 AI 智能体进入真实的临床团队，模拟情境中也必须有 AI 队友，并为其制定保真度标准与评估工具。
- 内容: 一篇观点文章，主张医疗模拟不应再把 AI 当作服务于情境的工具，而应把 AI 智能体作为团队成员放进情境之中。文章列出 AI 正在重塑的五个团队协作维度，以及模拟实践需要应对的五项要务，从 AI 智能体的保真度标准到学习迁移。
- 实现方式: 概念分析：五个团队协作维度（沟通、共享心智模型、信任校准、团队反思、团队绩效）与五项要务（保真度、评估、伦理与治理、师资发展、学习迁移）。
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1186/s41077-026-00479-y (Advances in Simulation (2026))
- 项目主页: https://advancesinsimulation.biomedcentral.com/articles/10.1186/s41077-026-00479-y

#### 把讲座视频转化为大语言模型增强的沉浸式学习体验（Transforming Lecture Videos into LLM-Enhanced Immersive Learning Experiences） — Angela L. Jimenez (2026-10-09)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 视频, 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 现有的录制材料可以变成一个会回应的情境，而真正提升学习效果（不只是好感）的是沉浸式版本。
- 内容: 一套工作流程在 VR 中重建输入视频里的讲座场景，并加入一个由提示工程化的大语言模型驱动、能回答学生提问的教学智能体。与观看原视频和桌面交互版本相比，两种交互版本都提高了投入度，但只有 VR 版本提升了内在兴趣，且学习收益显著高于视频组；代价是更高的心理努力与压力感。
- 实现方式: 从视频复制讲座场景并嵌入带问答功能的大语言模型教学智能体的流程；在视频、桌面交互与沉浸式三种条件之间进行组间比较，测量投入度、内在动机、努力程度与前后测学习成绩。
- 参数: 3 conditions: video · desktop · immersive VR
- 能力维度: 创作可及性, 反应性
- 论文: https://doi.org/10.1109/TVCG.2026.3747471 (IEEE TVCG (ISMAR 2026))
- 视频: https://www.youtube.com/watch?v=YqwZVrYBsRU&t=709s
- 项目主页: https://doi.org/10.1109/TVCG.2026.3747471

#### 沉浸式 VR 护理模拟中生成式 AI 辅助复盘与教师主导复盘对知识和非技术技能的影响：准实验研究（Comparing the effects of GenAI-assisted and facilitator-led debriefing on knowledge and non-technical skills in immersive virtual reality simulation in nursing education: A quasi-experimental study） — Patrick Pui Kin Kor (2026-07-18)
- 类型: 行为研究 · 时序: 回合制
- 输入:  → 输出: 对话 / 文本, 人工制作的 VR 情境
- 核心想法: 生成式 AI 可以接手复盘而不是情境本身；在随机分组之后“效果相当”是否仍然成立，还有待检验。
- 内容: 在一次沉浸式 VR 医院模拟之后，178 名护理本科生分别接受生成式 AI 工具主导的复盘加 10 分钟教师总结（n = 102），或仅由教师主持的复盘（n = 76）。两组知识得分均有提高（d = 0.79 与 0.72），校正基线后组间无差异，自评非技术技能也无差异。
- 实现方式: 准实验两组前后测设计，按选课分组；前后测采用选择题知识测验，后测加自评非技术技能，并以基线知识为协变量做协方差分析。
- 参数: N=178 (102 + 76) · quasi-experimental · knowledge d=0.79 vs. 0.72
- 能力维度: 实验控制, 适应性
- 论文: https://doi.org/10.1016/j.nedt.2026.107275 (Nurse Education Today (2026))

#### 用于 VR 警务训练的虚拟人：抵抗程度与手段可调的嫌疑人动态模型（Virtual Human for Police Training in Virtual Reality: A Dynamic Model of a Suspect With Modulated Resistance and Means） — Yvain Tisserand (2026-06-01)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 虚拟人（脸 / 身体）, 智能体行为与动作, 语音 / 声音
- 核心想法: 两个可解释的“旋钮”就能让受过训练的警察产生可区分的威胁评估——这是大语言模型驱动的嫌疑人日后必须与之比较的可控基线。
- 内容: 一个警务处置场景中的虚拟嫌疑人，其表情、姿态、视线、移动与声音由两个参数驱动：抵抗程度（从服从到攻击）与手段（徒手或扳手）。58 名日内瓦在职警察在 VR 中各自处理了六种“抵抗 × 手段”组合场景；抵抗程度主要改变感知到的危险与意图，手段则改变感知到的能力与机会。
- 实现方式: 基于“相称使用武力”原则的状态机行为模型，用 Unity 开发并在 HTC Vive Pro Eye 上运行；受限语音识别，由教官确认指令；被试内评估，场景顺序平衡，问卷在 VR 内完成。
- 参数: N=58 officers · 6 scenarios within-subjects
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1002/cav.70129 (Computer Animation and Virtual Worlds (CASA XR 2026))

#### 帮助自闭症人士与警察互动的虚拟现实干预：面向自闭症青少年与成人的随机对照临床试验（Virtual Reality Intervention to Empower Autistic People to Interact With Police: A Randomized Controlled Clinical Trial for Autistic Teens and Adults） — Joseph P. McCleery, Floreo (2026-05-06)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 结局在与真实警察的现场接触中测量——这是多数 VR 训练研究省略的迁移检验；三项结局中只有一项显示出可靠的组间差异。
- 内容: 47 名 12 至 60 岁的自闭症人士被随机分配，接受三次各 45 分钟的 Floreo VR 警察安全模块训练或视频示范训练，然后在与真实警察的现场互动中接受测试。现场互动中的小动作只在 VR 组减少；对“按预期回应”和整体表现，组别 × 时间交互作用不显著，但计划内检验显示 VR 训练后有所改善。
- 实现方式: 平行随机对照试验（Floreo VR 对比 BeSAFE 视频示范），三次训练间隔约九天，在训练前后的真实警察互动中对行为编码；由美国国立卫生研究院资助，与费城儿童医院自闭症研究中心合作。
- 参数: N=47 · ages 12–60 · 3 × 45 min
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.1007/s10803-026-07339-8 (Journal of Autism and Developmental Disorders (2026))
- 视频: https://www.youtube.com/watch?v=eFVottnTn-w
- 项目主页: https://floreovr.com/research

#### AI 该先开口吗？混合现实医学训练中主动与被动引导的比较（Should the AI Speak First? Evaluating Proactive vs. Reactive Facilitation in Mixed-Reality Medical Training） — Duo Wang (2026-04-13)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 生成角色何时主动开口本身就是一个设计变量，它取决于任务阶段和认知负荷，而不是一个固定设置。
- 内容: 医学生在混合现实模拟器中练习腰椎穿刺，AI 引导者或主动提供指导与鼓励，或只在被询问时回答（n = 22）。两种方式在学习结果、互动频率和体验评分上没有差异，但访谈和行为记录显示：主动帮助在某些任务阶段受欢迎，在另一些阶段则造成干扰。
- 实现方式: 在 XR 腰椎穿刺模拟器中，以 22 名医学生比较 AI 引导者（可能与该团队的 EmSim 一样基于大语言模型）的主动与被动两个版本；测量学习结果、互动日志、体验评分，并进行行为分析与访谈，最终归纳出 AI 主动性的边界框架。
- 参数: n=22 · proactive vs. reactive · lumbar puncture simulator
- 能力维度: 时间响应性, 适应性
- 论文: https://doi.org/10.1145/3772318.3791910 (CHI 2026)

#### 补充职前护士的病人接诊训练：迈向 AI×VR 方法（Supplementing Patient Encounter Training for Preservice Nurses: Towards an AI×VR Approach） — Yupei Duan (2026-01-26)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 信心和临场感提高了，考核表现却没有变化；这提醒我们要测量迁移效果，而不只是体验。
- 内容: 职前护士在参加标准化病人考核前，在沉浸式 VR 中与生成式 AI 驱动的虚拟标准化病人练习（使用系统 23 人，对照 34 人）。一次练习就把自我效能从 3.74 提高到 4.11，可用性评分 81.6/100；但考核表现与对照组没有差异，也与临场感和沉浸感无关。
- 实现方式: 混合方法研究，实验组 23 人、对照组 34 人；测量 SUS、前后测自我效能、标准化病人考核得分、投入度与临场感问卷，并进行访谈；作者据此提出限制回复长度、支持可靠插话打断等设计建议。
- 参数: N=57 (23 + 34) · single session · SUS 81.6
- 能力维度: 时间响应性, 实验控制
- 论文: https://doi.org/10.1109/aixvr67263.2026.00020 (IEEE AIxVR 2026)

#### AI 增强的 VR 模拟提升护生共情：自动评分与评分者一致性的随机对照研究（AI-enhanced virtual reality simulation for nursing students' empathy: Automated scoring and inter-rater reliability in a randomised controlled study） — Pao-Ju Chen (2026-01-05)
- 类型: 行为研究 · 时序: 回合制
- 输入:  → 输出: 人工制作的 VR 情境, 对话 / 文本
- 核心想法: 同一个 AI 既能运行情境、又能评分；只要其评分与专家判断一致，评估就不再是反复练习的瓶颈。
- 内容: 护理学生在第一人称 VR 模拟（VR-AI-ECS）中练习产科情境下的共情沟通，系统提供 AI 引导的对话与实时反馈；对照组使用含标准化病人互动的 360° 视频（各 40 人）。VR-AI 组在训练后即刻（d = 0.96）和随访时（d = 0.60）的共情沟通得分更高，AI 评分与教师评分高度一致（ICC = 0.81）。
- 实现方式: 随机对照混合方法试验（40 + 40），比较含 AI 引导对话与反馈的 VR 和含标准化病人的 360° 视频；在三个时间点用共情沟通表现评定量表评估，由 AI 与教师分别评分，采用广义估计方程与组内相关系数分析，并辅以焦点小组访谈。
- 参数: N=80 (40 + 40) · d=0.96 post, d=0.60 follow-up · AI–educator ICC=0.81
- 能力维度: 适应性, 实验控制
- 论文: https://doi.org/10.1016/j.nedt.2025.106968 (Nurse Education Today (2026))

#### Talespin CoPilot Designer — Talespin (2021)
- 类型: 产品 / 应用 · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 人工制作的 VR 情境
- 核心想法: 生成式 AI 最早以创作辅助的身份进入 VR 训练：先起草由人审阅的分支对话，之后才去实时驱动角色。
- 内容: 无代码工具，用于搭建含虚拟人、分支对话与反馈的 VR 软技能模拟；到 2023 年已加入用于起草内容的生成式 AI。Talespin 官网现已跳转至 Cornerstone 的沉浸式学习平台，后者宣传与 AI 驱动的虚拟人进行角色扮演。
- 实现方式: 基于流程编辑器编写分支对话并驱动动画虚拟人，后加入生成式内容工具，可在头显与桌面端交付。
- 能力维度: 创作可及性, 行为似真性
- 视频: https://www.youtube.com/watch?v=qOFuXWC67-c
- 项目主页: https://www.cornerstoneondemand.com/platform/immersive-learning/

#### Bodyswaps — Bodyswaps (2019)
- 类型: 产品 / 应用 · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 商业培训已从分支脚本转向开放式 AI 角色扮演与自动评分；这种评分是否有效，是尚待研究的问题。
- 内容: 在 VR 与浏览器中进行的软技能训练：学习者与 AI 化身进行角色扮演对话（例如护士与病人交谈），之后获得完整对话记录，以及 AI 教练就说话内容与方式给出的反馈。
- 实现方式: 以语音输入与 AI 化身对话（很可能基于大语言模型），支持 VR 头显、桌面与移动端，并自动分析说话内容以及眼神交流等非语言线索。
- 能力维度: 反应性, 适应性
- 视频: https://www.youtube.com/watch?v=XtsHXFwbbCU
- 项目主页: https://bodyswaps.co/

#### SHOTPROS：面向压力下警务决策的 VR 训练（SHOTPROS: VR training for police decision-making under stress） — SHOTPROS (2019)
- 类型: 研究演示 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 键盘与手柄动作, 语音与音频 → 输出: 人工制作的 VR 情境
- 核心想法: 压力成为可由教官调高调低的训练参数——这正是自适应生成可以接入的位置。
- 内容: 欧盟“地平线 2020”项目：警务机构、心理学家与 VR 开发者共同构建并实地测试 VR 情境，用于训练警员在压力下的决策与行动，配有生理监测与教官控制。
- 实现方式: 历时三年，收集警务教官需求、开展人因研究并在多国实地试验，成果由 Zechner 等人（2023）总结为工具与指南。
- 能力维度: 情境可达性, 实验控制
- 论文: https://doi.org/10.3390/mti7020014 (Multimodal Technologies and Interaction 7(2))
- 视频: https://www.youtube.com/watch?v=MXJHzBUbdgU
- 项目主页: https://shotpros.eu/

#### Axon VR Training — Axon (2018)
- 类型: 产品 / 应用 · 时序: 脚本 / 规则驱动 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境, 360° / 立体视频
- 核心想法: 降级处置训练如今已在警局规模上通过头显进行；Axon 称部分情境可实时调整，这一说法值得与脚本分支方案对照检验。
- 内容: TASER 与执法记录仪制造商 Axon 推出的警务 VR 训练：2018 年 10 月以一个关于精神分裂症的 360° 共情情境起步，2019 年又加入自闭症与自杀相关情境；如今警员从共情与危机应对模块开始，逐步进阶到降级处置、战术决策，以及使用仿真 TASER 和手枪的模拟训练。
- 实现方式: 在一体机头显上运行的实拍与 CG 编写情境，配有可追踪的仿真武器与教官控制；“自适应”为开发方的说法。
- 能力维度: 情境可达性, 适应性
- 视频: https://www.youtube.com/watch?v=PA8DoNYwCz4
- 项目主页: https://www.axon.com/products/vr

#### Strivr — Strivr (2015)
- 类型: 产品 / 应用 · 时序: 脚本 / 规则驱动 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪 → 输出: 360° / 立体视频, 人工制作的 VR 情境
- 核心想法: 实拍的 360° 情境把 VR 演练带给了庞大的零售员工群体；这家公司的下一步，是让 AI 透过眼镜观察真实工作。
- 内容: 源自斯坦福 VHIL 的企业 VR 培训：员工借助 360° 视频与交互模块演练购物高峰、难缠顾客等情境，沃尔玛在其培训学院中部署了它。截至 2026 年，其官网主推基于智能眼镜的 AI 质检，同时仍提供 VR 平台。
- 实现方式: 以实拍 360° 视频和人工编写的交互情境在一体机头显上交付，并对受训者的反应进行数据分析。
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.youtube.com/watch?v=0s4OBHV0WH4
- 项目主页: https://www.strivr.com/

#### Mursion — Mursion (2014)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 人在回路的虚拟人展示了大规模下“全面反应性”是什么样子；大语言模型智能体正是以这条“绿野仙踪”基线来衡量的。
- 内容: 一个让员工与教师和化身演练艰难对话的模拟平台：经过训练的模拟专员实时为化身配音并操控其行为；截至 2026 年，Mursion 把自己定位为 AI 驱动的技能提升平台。
- 实现方式: 由受过训练的真人操作员按情境指引实时操控化身（声音、表情、行为）并配合教练反馈；公司如今也宣传 AI 驱动的模拟。
- 能力维度: 反应性, 适应性
- 视频: https://www.youtube.com/watch?v=yRD4Hbn3EUM
- 项目主页: https://www.mursion.com/

#### 重新审视模拟训练中的保真度（Reconsidering Fidelity in Simulation-Based Training） — Stanley J. Hamstra (2014)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 生成的真实感本身不是目标：训练情境需要的是对任务有意义的线索——这比照片级真实更便宜，也更容易检验。
- 内容: 发表于 Academic Medicine 的评论文章，主张用“物理相似性”与“功能任务一致性”取代笼统的“保真度”，并指出推动学习的是投入度以及与任务的对应，而非表面真实感。
- 实现方式: Hamstra、Brydges、Hatala、Zendejas 与 Cook 对模拟训练文献的概念分析。
- 能力维度: 感知真实感, 行为似真性
- 论文: https://doi.org/10.1097/ACM.0000000000000130 (Academic Medicine 89(3))

#### 自闭症谱系障碍成人的虚拟现实求职面试训练（Virtual Reality Job Interview Training in Adults with Autism Spectrum Disorder） — Matthew J. Smith (2014)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 分级难度加上与虚拟面试官的无限次重复，在分支脚本时代就已奏效；生成技术解除的是编写上限，而不是对试验验证的需要。
- 内容: 虚拟现实求职面试训练（VR-JIT）的随机试验：自闭症成年人反复与虚拟招聘经理“Molly Porter”面试，难度可逐级提高并附带反馈；与对照组相比，受训者的模拟面试表现有所提升。
- 实现方式: 对 SIMmersion 分支对话模拟器的随机对照疗效试验，在训练前后以模拟面试评估。
- 能力维度: 适应性, 反应性
- 论文: https://doi.org/10.1007/s10803-014-2113-y (Journal of Autism and Developmental Disorders 44)
- 视频: https://www.youtube.com/watch?v=Uz-hfR1Hulo

#### 为训练环境构建交互式虚拟人（Building Interactive Virtual Humans for Training Environments） — Patrick Kenny, 南加州大学创意技术研究所 (2007)
- 类型: 论文 / 综述 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 智能体行为与动作
- 核心想法: 大语言模型之前的蓝图：训练用虚拟人的每个模块都需手工构建与编写——这正是生成模型如今省去的成本，也是它们可能削弱的可控性。
- 内容: USC ICT 在 I/ITSEC 发表的论文，介绍训练用交互式虚拟人的架构：语音识别、语言理解、对话管理、情绪建模、非语言行为生成与渲染，并以 ICT 的谈判训练与虚拟病人系统为例。
- 实现方式: 对 ICT 集成式虚拟人架构及其训练应用背后的内容编写工作的系统性介绍。
- 能力维度: 行为似真性, 创作可及性
- 论文: https://openalex.org/W2151904280 (I/ITSEC 2007)

#### 虚拟人体验用于人际技能教育的效度（The validity of a virtual human experience for interpersonal skills education） — Kyle Johnsen (2007)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 以真实考试作为效度标准——这正是多数大语言模型虚拟病人论文至今仍跳过的一步。
- 内容: 33 名二年级医学生在“虚拟客观结构化临床考试”（VOSCE）中问诊一位真人大小的虚拟病人并接受问诊技能评分，其成绩与面对真人标准化病人的考试成绩进行了比较。
- 实现方式: 作为医学院课程要求的一部分，比较学生面对投影的真人大小虚拟人（语音识别对话）与面对真人标准化病人时的问诊表现。
- 参数: N=33 medical students
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1145/1240624.1240784 (CHI 2007)

#### 虚拟标准化病人（Justin、Justina）（Virtual Standardized Patients (Justin, Justina)） — 南加州大学创意技术研究所, Albert "Skip" Rizzo (2007)
- 类型: 研究演示 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 永不疲倦、从不走样的标准化病人：大语言模型驱动的病人正是以牺牲这种一致性换取应答广度。
- 内容: USC ICT 开发的真人大小虚拟病人，例如患有品行障碍的青少年、遭受性侵后患 PTSD 的年轻女性；受训临床人员直接开口问诊，病人从预先编写的台词中作答，由语言理解模块挑选。
- 实现方式: 把受训者的提问统计分类到预先编写的应答集合中，以 ICT 的虚拟人技术驱动动画，并由精神科住院医师与社会工作专业学生参与评估。
- 能力维度: 行为似真性, 反应性
- 论文: https://doi.org/10.20385/1860-2037/8.2011.3 (Journal of Virtual Reality and Broadcasting 8 (2011))
- 视频: https://www.youtube.com/watch?v=PPbcl8Z-8Ec

#### 刻意练习在获得专家级表现中的作用（The role of deliberate practice in the acquisition of expert performance） — K. Anders Ericsson (1993)
- 类型: 论文 / 综述
- 输入:  → 输出: 人工制作的 VR 情境
- 核心想法: 训练的价值来自大量有针对性、带反馈、处在能力边缘的重复——这正是自适应生成情境可以规模化提供的。
- 内容: 发表于 Psychological Review 的论文，表明顶尖音乐家与水平较低的同侪的主要差别在于累计的刻意练习时长——即有明确目标、伴随即时反馈与重复、专门用于提升表现的费力练习。
- 实现方式: 理论框架，加上对柏林一所音乐学院小提琴与钢琴学生的回溯性日记与访谈研究。
- 能力维度: 适应性, 情境多样性
- 论文: https://doi.org/10.1037/0033-295X.100.3.363 (Psychological Review 100(3))

### 临床与治疗 VR

在虚拟情境中进行的暴露治疗、辅导与心理治疗。

#### 儿童与青少年精神病学中的 AI 与混合现实：过去、现在与未来（AI and mixed reality in child and adolescent psychiatry: where we were, where we are, and where we are headed） — Arash Javanbakht (2026-11-09)
- 类型: 论文 / 综述
- 输入: 语音与音频, 透视画面与实时环境 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 智能体行为与动作
- 核心想法: 生成的社交情境可以在患者所处的真实房间里、在临床医生的注视下按剂量呈现；但对儿童和青少年而言，证据基础仍是空白。
- 内容: 一篇观点文章，回顾增强现实暴露疗法的发展：从针对简单恐惧症的实验室系统，到商用头显上的随机试验，再到由生成式 AI 智能体驱动空间定位角色的平台。作者的 ExpandXR 平台让治疗师把 100 多个 AR 角色中的任何一个放进诊室，并给它装上 AI 角色扮演“大脑”：闲聊的陌生人、挑剔的同事、面试官。文章认为 AR 比 VR 更适合青少年患者，指出迄今所有 AR 暴露试验招募的都是成人，并列出未成年人特有的风险。
- 实现方式: 由兼任开发者的临床医生撰写的叙述性观点：AR 暴露疗法的历史、对 ExpandXR 的介绍（预设的分级情境、角色与道具库、AI 角色扮演智能体），以及对未成年人风险的分析，包括 AI 助长回避、以提高使用黏性为目标的模型认可扭曲的威胁评估、文化与发育偏差，以及知情同意与数据治理。ExpandXR 的专利与许可归韦恩州立大学所有。
- 能力维度: 情境可达性, 适应性
- 论文: https://doi.org/10.3389/frcha.2026.1960707 (Frontiers in Child and Adolescent Psychiatry 5, 2026)
- 项目主页: https://www.frontiersin.org/journals/child-and-adolescent-psychiatry/articles/10.3389/frcha.2026.1960707/full

#### VR 中 AI 生成的个性化安全之地与传统安全之地想象的比较：随机对照试验（AI-Generated Personalized Visualization of the Safe Place in Virtual Reality vs Traditional Safe Place Imagery: Randomized Controlled Trial） — Franziska Grießenauer (2026-07-24)
- 类型: 行为研究 · 时序: 预先生成
- 输入: 文字提示 → 输出: 图像 / 全景图
- 核心想法: 最早让每位参与者进入由其本人描述生成的世界的随机试验之一；结果是生成的场景并不比想象更有效。
- 内容: 60 名成人先想象一个属于自己的“安全之地”，完成压力任务后放松三分钟：一组在 Meta Quest 3 中进入根据本人描述生成的 360° 全景（n = 30），另一组闭眼想象（n = 30）。两组放松程度同样上升，即时与五天随访均无差异；临场感和对生成场景的满意度不能预测放松效果，而想象的生动程度可以。
- 实现方式: 随机对照试验（30 + 30），含压力诱导；实验组每人的安全之地由 PsyTechVR 平台中的 MindGap AI（与 Stable Diffusion 同类的潜在扩散模型，带 LDM3D 深度扩展）生成为无声的静态 360° 全景；测量放松状态问卷、视觉意象生动性问卷与 IPQ 临场感量表，并进行为期五天的每日在线随访。
- 参数: N=60 (30 + 30) · Meta Quest 3 · 3-min exposure · 5-day follow-up
- 能力维度: 适应性, 情境多样性
- 论文: https://doi.org/10.2196/82647 (JMIR AI 5:e82647 (2026))

#### Refugio — Pau Mora (2026-03-13)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 网格 / 三维资产, 对话 / 文本
- 核心想法: 按需生成平静之地中的物件，让当事人自己设计治疗情境；但每个物件约两分钟的等待，本身也成了体验的一部分。
- 内容: 一款 Meta Quest 3 应用：用户用语音布置一个用于心理治疗的“安全之地”。自托管的 Gemma 3 模型先过滤请求，Sana v1.0 生成候选图像，再由 Zero123++ 与 InstantMesh 把选中的图像变成三维物体，每个约需两分钟。在一项 30 名非临床参与者的单次可行性研究中，可用性很高（SUS 86.3）、工作负荷低；创作过程中效价上升，随后的冥想中唤醒度下降。
- 实现方式: 语音（Wit.ai）→ Gemma 3 过滤请求 → Sana 生成图像 → 用户挑选 → Zero123++ 生成多视角 → InstantMesh 重建网格，运行在本地三 GPU 服务器上；单组研究（N = 30），测量 SUS、NASA-TLX、改编版 RJPQ 与三个时间点的 SAM 评分。
- 参数: ~117 s per object · N=30 · Meta Quest 3 · SUS 86.3
- 能力维度: 共创与能动性, 适应性
- 论文: https://doi.org/10.3389/frvir.2026.1760765 (Frontiers in Virtual Reality (2026))
- 图片: https://www.frontiersin.org/files/Articles/1760765/xml-images/frvir-07-1760765-g003.webp https://www.frontiersin.org/files/Articles/1760765/xml-images/frvir-07-1760765-g001.webp
- 项目主页: https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1760765/full

#### 针对精神病痛苦幻听的数字化身疗法：II/III 期 AVATAR2 试验（Digital AVATAR therapy for distressing voices in psychosis: the phase 2/3 AVATAR2 trial） — Philippa Garety (2024-10-28)
- 类型: 行为研究 · 时序: 实时流式
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 内心声音的可控化身可以被直面和改变，但获益在第 28 周已消退——提醒沉浸式治疗试验需要长期随访。
- 内容: 听到痛苦幻听的人与一个数字面孔进行由治疗师引导的对话，这个面孔的声音由治疗师通过实时变声现场发出。在一项有 345 名参与者的多中心 II/III 期试验中，简短版（6 次）和扩展版（12 次）分别叠加常规治疗，都在第 16 周降低了与幻听相关的痛苦，但第 28 周时效果不再显著。
- 实现方式: 多中心、评估者盲法随机试验，比较 AVATAR 简短版和扩展版（均叠加常规治疗）与单纯常规治疗，采用意向性分析；治疗师通过实时变声为化身配音。
- 参数: N=345 · 3 arms · follow-up 16 and 28 weeks
- 能力维度: 反应性, 适应性
- 论文: https://doi.org/10.1038/s41591-024-03252-8 (Nature Medicine (2024))
- 视频: https://www.youtube.com/watch?v=8BwQu8oS8XY

#### 以不可察觉的变化消除焦虑：针对公开演讲恐惧的单次暴露疗法范式可行性研究（Desensitizing Anxiety Through Imperceptible Change: Feasibility Study on a Paradigm for Single-Session Exposure Therapy for Fear of Public Speaking） — Domna Banakou, Mel Slater (2024-07-22)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）
- 核心想法: 一个持续且在意识阈限以下变化的情境，可以把整套暴露阶梯压缩进一次治疗——这种控制只有生成式或程序化场景才能做到。
- 内容: 害怕公开演讲的人与一位虚拟治疗师交谈，在一次治疗过程中，这位治疗师以几乎察觉不到的变化逐渐变成了一整群听众；一周后在虚拟舞台上演讲时，这一次治疗降低焦虑的效果至少与五次常规暴露治疗相当。
- 实现方式: 三组可行性研究（单次“不可察觉变化”组 n=16、五次暴露组 n=14、日常对话对照组 n=15），一周后进行 VR 演讲测试，并以贝叶斯模型分析。
- 参数: N=45 · 3 arms · test after 1 week
- 能力维度: 适应性, 实验控制
- 论文: https://doi.org/10.2196/52212 (JMIR Formative Research 8 (2024))
- 视频: https://www.youtube.com/watch?v=QFvJMPmdsDE

#### gameChange：用自动化虚拟现实疗法治疗精神病患者的广场回避与痛苦（多中心随机对照试验）（Automated virtual reality therapy to treat agoraphobic avoidance and distress in patients with psychosis (gameChange): a multicentre, parallel-group, single-blind, randomised, controlled trial in England with mediation and moderation analyses） — Daniel Freeman (2022)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 当情境与教练都实现自动化后，治疗无需治疗师在场即可进行；这一试验标准正是生成式疗法需要达到的。
- 内容: 在英格兰九个 NHS 机构开展的多中心随机试验：自动化 VR 疗法 gameChange 由一位虚拟教练引导精神病患者，按难度分级进入他们回避的日常情境（如咖啡馆、公交车、商店）；疗法减少了回避与痛苦，对重度广场恐惧者效果最明显。
- 实现方式: 单盲随机对照试验（gameChange 加常规护理 vs. 仅常规护理），由预先录制的虚拟教练引导分级 VR 暴露，并进行中介与调节分析。
- 参数: 9 NHS trusts · single-blind RCT
- 能力维度: 情境可达性, 适应性
- 论文: https://doi.org/10.1016/S2215-0366(22)00060-8 (The Lancet Psychiatry 9(5))
- 视频: https://www.youtube.com/watch?v=AdMLfdPBb60
- 项目主页: https://gamechangevr.com/

#### RelieVRx — AppliedVR (2021)
- 类型: 产品 / 应用 · 时序: 脚本 / 规则驱动 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 音效、音乐与空间音频
- 核心想法: 脚本化 VR 已成为受监管的医疗器械；任何生成式或自适应的后继者都要跨过同样的证据门槛。
- 内容: 用于慢性下背痛的处方型居家 VR 项目，通过每日简短课程教授呼吸、放松、注意力转移等疼痛管理技巧；2021 年获美国 FDA De Novo 授权。此后又获两次 FDA 510(k) 许可（2024 年 12 月；2025 年 8 月，适用于 Pico G3 头显），产品网站截至 2026 年 10 月仍在运行。
- 实现方式: 基于认知行为疗法与正念的预制模块，在家中通过一体机头显交付，并在与假 VR 对照的随机试验中接受评估。
- 能力维度: 适应性, 情境可达性
- 视频: https://www.youtube.com/watch?v=iDM1vHLlH9Q
- 项目主页: https://www.relievrx.com/

#### AVATAR 疗法治疗精神病患者的言语性幻听：单盲随机对照试验（AVATAR therapy for auditory verbal hallucinations in people with psychosis: a single-blind, randomised controlled trial） — Tom Craig (2018)
- 类型: 行为研究 · 时序: 实时流式
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 为患者的“折磨者”定制、由真人配音的化身，是虚拟人的一种临床用途；大语言模型可以让它规模化，但绝不能让它失控偏离。
- 内容: 受迫害性幻听困扰的人为自己听到的主要“声音”创建一张数字面孔和一种声音，然后与它对话；治疗师通过变声器以化身的身份说话，并让它逐渐变得不那么敌意。与支持性咨询相比，幻听的严重程度有所下降。
- 实现方式: 单盲随机对照试验，比较 AVATAR 疗法（由 Julian Leff 于 2008 年提出）与支持性咨询；化身依患者描述制作，由治疗师实时配音。规模更大的 AVATAR2 试验于 2024 年发表。
- 能力维度: 反应性, 适应性
- 论文: https://doi.org/10.1016/S2215-0366(17)30427-3 (The Lancet Psychiatry 5(1))
- 视频: https://www.youtube.com/watch?v=4Gmp9IILUx4

#### 用沉浸式虚拟现实进行自动化心理治疗以治疗恐高：单盲平行组随机对照试验（Automated psychological therapy using immersive virtual reality for treatment of fear of heights: a single-blind, parallel-group, randomised controlled trial） — Daniel Freeman (2018)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 早期的严格证据：全自动的虚拟教练也能实施心理治疗，为 VR 中由大语言模型引导的治疗开了先例。
- 内容: 随机试验：恐高的成年人在两周内接受约六次、每次 30 分钟的 VR 治疗，全程由一位动画虚拟教练引导，无需治疗师在场；与常规护理相比，恐高程度明显下降。
- 实现方式: 单盲随机对照试验：在消费级头显上进行自动化认知 VR 治疗（虚拟教练由演员的动作与声音捕捉驱动），对照为常规护理，以恐高解释问卷为结局指标。
- 参数: ~6 × 30-min sessions over 2 weeks
- 能力维度: 适应性, 情境可达性
- 论文: https://doi.org/10.1016/S2215-0366(18)30226-8 (The Lancet Psychiatry 5(8))
- 视频: https://www.youtube.com/watch?v=yDJArJ40FGc

#### 以西格蒙德·弗洛伊德身份进行的自我对话：一种用于自我咨询的虚拟身体拥有范式（Conversations between self and self as Sigmund Freud—A virtual body ownership paradigm for self counselling） — Sofia Adelaide Osimo, Mel Slater (2015)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 人工制作的 VR 情境, 语音 / 声音
- 核心想法: 咨询者可以是换了身体的参与者本人——后续研究在此基础上加入了推动自我对话的 AI 智能体。
- 内容: 参与者先向一位虚拟咨询者讲述个人困扰，再换到咨询者的身体里回答自己，并听到经变声处理的自己的声音；与以“另一个自己”的身体提供建议相比，化身为西格蒙德·弗洛伊德时心情改善更明显。
- 实现方式: 具身实验，使用全身追踪，在参与者化身与咨询者化身之间切换第一人称视角并进行变声，比较弗洛伊德身体与“自我复制”身体两种条件。
- 能力维度: 共创与能动性, 情境可达性
- 论文: https://doi.org/10.1038/srep13899 (Scientific Reports 5 (2015))
- 视频: https://www.youtube.com/watch?v=sn-UNGcbi2Q

#### “它只是台计算机”：虚拟人提高人们的自我披露意愿（It's only a computer: Virtual humans increase willingness to disclose） — Gale Lucas, 南加州大学创意技术研究所 (2014)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 相信没有真人在看会让人更坦诚——因此告诉参与者对面的 AI 是什么，本身就是需要控制的变量。
- 内容: 接受 SimSensei 虚拟人访谈的人，若相信对方是全自动的，比相信有人在后台操控时，对自我暴露的顾虑更少、印象管理更少，也更坦然地流露悲伤。
- 实现方式: 2×2 设计，交叉操纵“告知”（计算机 vs. 真人操作）与“实际控制方式”（自动 vs. 绿野仙踪），测量自我暴露顾虑、印象管理与编码后的情绪表达。
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1016/j.chb.2014.04.043 (Computers in Human Behavior 37)

#### SimSensei Kiosk：用于医疗决策支持的虚拟人访谈者（SimSensei Kiosk: a virtual human interviewer for healthcare decision support） — David DeVault, 南加州大学创意技术研究所 (2014)
- 类型: 研究演示 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 语音与音频, 视频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 经过三轮开发：从面对面访谈数据，到“绿野仙踪”原型，再到全自动——生成式访谈者仍然需要走这条方法路线。
- 内容: 虚拟人访谈者“Ellie”询问受访者的生活与身心状况，同时 MultiSense 模块追踪面部、视线、姿态与语音；她会给出倾听反馈并追问，系统据此提取抑郁、焦虑与 PTSD 的指标。
- 实现方式: 先分析真人访谈，再做由两名操作员选择话语与手势的“绿野仙踪”原型，最后实现具备多模态感知、基于规则的对话策略与预编写话语的全自动系统。
- 能力维度: 时间响应性, 反应性
- 论文: https://doi.org/10.65109/mxiv3169 (AAMAS 2014)
- 视频: https://www.youtube.com/watch?v=ejczMs6b1Q4

#### SnowWorld：虚拟现实作为医疗操作中急性烧伤疼痛的非药物辅助镇痛（Virtual Reality as an Adjunctive Non-pharmacologic Analgesic for Acute Burn Pain During Medical Procedures） — Hunter Hoffman (2011)
- 类型: 论文 / 综述 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境
- 核心想法: 沉浸本身就像一种剂量：被虚拟世界吸引走的注意力，就是从疼痛那里拿走的注意力，因此沉浸越强，效果可能越强。
- 内容: 关于 SnowWorld 的综述：在这个华盛顿大学开发的 VR 世界里，烧伤患者在换药时向雪人和企鹅扔雪球；患者报告沉浸期间操作疼痛降低 35%–50%，功能磁共振成像也显示与疼痛相关的脑活动下降。
- 实现方式: 回顾 Hoffman 团队的临床与实验室研究，包括可用于水疗换药的防水头显与机械臂支架头显。
- 参数: 35-50% less procedural pain (patient reports)
- 能力维度: 感知真实感, 情境可达性
- 论文: https://doi.org/10.1007/s12160-010-9248-7 (Annals of Behavioral Medicine 41(2))
- 视频: https://www.youtube.com/watch?v=Nh4K_dZ7LvQ

#### Bravemind — Albert "Skip" Rizzo, 南加州大学创意技术研究所 (2005)
- 类型: 研究演示 · 时序: 脚本 / 规则驱动 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 人工制作的 VR 情境, 音效、音乐与空间音频
- 核心想法: 由临床医生实时调整刺激，是最早的自适应沉浸情境；生成技术能扩大每位医生可调用的场景库。
- 内容: 针对战争相关 PTSD 的 VR 暴露疗法，脱胎于“Virtual Iraq”：临床医生把患者带入可定制的伊拉克和阿富汗场景，随着患者讲述创伤，逐步加入声音、气味、爆炸与震动。
- 实现方式: 以头显实施延长暴露疗法，配有供临床医生控制刺激出现的面板和多感官装置，并经开放试验与随机试验评估。
- 能力维度: 情境可达性, 适应性
- 论文: https://doi.org/10.1080/20008198.2017.1414560 (European Journal of Psychotraumatology 8 (2017))
- 视频: https://www.youtube.com/watch?v=LRL0TzrNtVc
- 项目主页: https://ict.usc.edu/research/projects/bravemind-virtual-reality-exposure-therapy/

#### 计算机生成（虚拟现实）分级暴露治疗恐高症的疗效（Effectiveness of computer-generated (virtual reality) graded exposure in the treatment of acrophobia） — Barbara Olasov Rothbaum (1995)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境
- 核心想法: 分级暴露只需要一组可信的情境阶梯——这就是 1995 年的图形也能奏效的原因，而生成技术的贡献在于广度与个性化。
- 内容: VR 暴露疗法的早期对照研究：恐高的大学生戴上头显，在逐渐升高的位置乘坐虚拟玻璃电梯、走过桥梁、站上阳台，与候补组相比焦虑和回避都有所减轻。
- 实现方式: 埃默里大学与佐治亚理工学院的 Rothbaum、Hodges 等人进行的对照比较：分级 VR 暴露 vs. 候补对照，测量焦虑、回避与态度。
- 能力维度: 情境可达性, 适应性
- 论文: https://doi.org/10.1176/ajp.152.4.626 (American Journal of Psychiatry 152(4))

### 沉浸式研究中的生成式 AI

把语言模型智能体、生成情境或世界模型用于研究与训练的研究和综述。

#### 当生成式人工智能遇上扩展现实：一项系统综述（When Generative Artificial Intelligence Meets Extended Reality: A Systematic Review） — Xinyu Ning (2026)
- 类型: 论文 / 综述
- 输入: 文字提示, 语音与音频 → 输出: 三维场景 / 世界, 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 这一领域年轻且规模不大：三年的工作只有 26 篇论文——生成式沉浸研究的方法论仍是一片有待开拓的领域。
- 内容: 按 PRISMA 流程筛选出 26 篇 2023–2025 年将生成式 AI 与 XR 结合的文章，总结其应用领域与关键技术实现，并指出研究空白。
- 实现方式: 遵循 PRISMA 的系统综述，包括数据库检索、筛选与对纳入文章的主题分析。
- 能力维度: 创作可及性, 情境多样性
- 论文: https://doi.org/10.1080/10447318.2025.2565392 (International Journal of Human-Computer Interaction (2026; online 2025-09-30))

#### 不同社会技术配置下的人机共同构思：平面与沉浸式工作空间的互动分析（Human-AI Co-Ideation Across Socio-Technical Configurations: An Interactional Analysis of Planar and Immersive Workspaces） — Orit Shaer (2026-11-16)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示, 身体、面部与视线追踪 → 输出: 对话 / 文本
- 核心想法: 把生成式 AI 放进共享的沉浸式房间，对小组的改变不亚于对想法的改变：空间鼓励探索，也分散注意力；除非系统显示是谁提出了请求，否则 AI 的贡献是不可见的。
- 内容: 14 个全女性三人小组（共 42 人）在两个商用平台之一完成结构化构思任务：先独立构思，再借助生成式 AI 扩展，最后小组收敛。平台分别是带文字 AI 的 Miro 画布，和把简短 AI 输出放进共享空间的 Noda VR 工作空间。VR 带来更强的空间临场感，收敛阶段的角色分配更均衡，代价是更高的体力负荷，以及小组虽能自由探索却变得分散；VR 中 AI 生成的想法约 3 个词，画布上约 21 个词，而两个平台都无法让小组看到是谁调用了 AI。
- 实现方式: 对两个已上线平台（Miro 与 Noda）的比较研究，其中空间中介、交互模态与 AI 输出格式是一并变化的；分析视频中的协作模式、对 AI 生成想法的采纳、感知的想法质量、工作负荷、临场感以及想法的词汇特征。
- 参数: 14 triads · 42 participants · Miro vs Noda
- 能力维度: 共创与能动性, 创作可及性
- 论文: https://arxiv.org/abs/2611.21125 (arXiv preprint, 2026)
- 图片: https://arxiv.org/html/2611.21125v1/graphics/AI_Brain_Noda_Steps.jpg https://arxiv.org/html/2611.21125v1/graphics/fig7_noda_subtask2_arrangement.jpg
- 项目主页: https://arxiv.org/abs/2611.21125

#### 用眼动追踪评估 AI 生成视频的视觉真实感（Evaluating Visual Realism of AI-Generated Videos with Eye Tracking） — Danqing Shi (2026-10-28)
- 类型: 数据集 / 基准 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 身体、面部与视线追踪 → 输出: 平面视频
- 核心想法: 人们观看生成场景时的注视位置，能反映它是否被看作真实；这是一种不依赖询问的隐性真实感测量。
- 内容: 在两项视觉图灵测试实验中，90 名参与者在眼动追踪下把近期生成模型产出的视频各看两遍，然后判断其是否真实。注视模式与他们的明确判断相一致；基于 4,286 次眼动试次训练的模型 GazeEval 预测感知真实感的准确率为 71.3%，数据已公开。
- 实现方式: 两项带眼动追踪的视觉图灵测试实验，涉及 438 段生成与真实视频并收集明确评分，随后训练基于注视数据的分类器来预测感知真实感。
- 参数: N=90 · 438 videos · 4,286 trials · 71.3% accuracy
- 能力维度: 感知真实感
- 论文: https://arxiv.org/abs/2610.38825 (arXiv preprint (2026))
- 图片: https://arxiv.org/html/2610.38825v1/Images/teaser.png
- 项目主页: https://arxiv.org/abs/2610.38825

#### 鲸鱼能让你变“绿”吗？具身对话 AI 化身对可持续行为倾向与环保态度的即时与长期影响（Whale You Go Green? Immediate and Longitudinal Effects of Embodied Conversational AI Avatars on Sustainable Behavioral Tendencies and Pro-Environmental Attitudes） — Rachel Poonsiriwong (2026-10-23)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 图像 / 全景图
- 核心想法: 一个非人类的生成角色和名人形象一样有说服力，而且效果更持久；这提醒我们，生成角色的身份本身就是实验变量。
- 内容: 在一项线上随机实验（N=576）中，参与者与四种生成化身之一（白鲸、Greta Thunberg、Emma Watson 或普通人）、文字聊天机器人交谈可持续发展话题，或不参与任何对话。四种化身都比两个对照组更能提升即时的环保商品选择；只有白鲸还提升了环保态度，且在两个月后回访的 287 人中，白鲸组的环保选择仍高于对照组。
- 实现方式: 网页应用：用 Nano Banana 生成化身形象，ElevenLabs 提供实时语音会话，Claude Sonnet 4.6 生成文字回复；六臂随机设计，采用商品选择任务（TotalEco 0–4）与态度量表，并在中途加一次会话后进行两个月随访。
- 参数: N=576 · 6 arms · 287 at 2-month follow-up
- 能力维度: 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2610.33191 (arXiv preprint (2026))
- 图片: https://arxiv.org/html/2610.33191v1/figures/teaser_figure_beluga_1_comp.png https://arxiv.org/html/2610.33191v1/figures/climatechat_experimenT_setup_comp.png
- 项目主页: https://arxiv.org/abs/2610.33191

#### 请稍候：VR 中大语言模型智能体延迟反馈机制的组件级分析（Wait for It: A Component-Level Analysis of Latency Feedback Mechanisms for LLM Agents in VR） — Pratham Arora (2026-10-16)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 动作 / 动画
- 核心想法: 对当前的大语言模型来说延迟不可避免，但等待时如何呈现，决定了参与者是继续把智能体当作社交对象，还是开始把它看作机器。
- 内容: 在大语言模型驱动的 VR 智能体组织回复时，18 名参与者分别体验三种单独的等待提示：口头填充词（“嗯”“呃”）、加载转圈图标或思考动画。具身的思考动作比转圈图标让智能体显得更有生命感和社会临场感，而转圈图标降低了感知的人类相似度并破坏了沉浸感。
- 实现方式: 在 VR 中大语言模型智能体回复延迟期间，被试内比较口头填充、视觉指示与具身动作三种反馈，测量社会临场感、人类相似度与沉浸感，并进行访谈。
- 参数: N=18 · 3 feedback types
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2610.23336 (arXiv preprint (2026))
- 图片: https://arxiv.org/html/2610.23336v1/image2.png
- 项目主页: https://arxiv.org/abs/2610.23336

#### 走进 VRdrobe：AI 智能体的具身形式与数量如何影响虚拟选衣中的说服（Inside the VRdrobe: How AI Agent Embodiment and Plurality Shape Persuasion in Virtual Outfit Selection） — Giacomo Vallasciani (2026-10-07)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 对话 / 文本, 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: “感到有人在场”和“被说服”是两种不同的结果：身体增加临场感，数量增加压力，而人们的自我报告比他们的实际选择变化得更明显。
- 内容: 在 VR 试衣系统 VRdrobe 中，人先选好一套服装，随后 AI 智能体给出劝说性的推荐，试图让他换一套：形式分别是单个文字聊天、多个聊天、一个会说话的化身或多个化身。会说话的化身提高了感知到的社会临场感，多个智能体提高了感知到的说服力，两者都延长了决策时间；实际更换服装的行为模式较弱，更偏向于受智能体数量影响。
- 实现方式: 在 VR 试衣任务中交叉智能体形式（文字聊天/会说话的化身）与数量（单个/多个）的 2 × 2 设计；测量对所选服装的行为修改、感知说服力、社会临场感、决策时间与工作负荷。
- 参数: 4 conditions: single chat · multi chat · single avatar · multi avatar
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.1109/ismar70079.2026.00078 (IEEE ISMAR 2026)
- 项目主页: https://doi.org/10.1109/ismar70079.2026.00078

#### 点云渲染对人控与 AI 驱动化身具身感知的影响（The Impact of Point-Cloud Rendering on User Perceptions of Human- and AI-Controlled Avatar Embodiment） — Tianyu Song (2026-10-07)
- 类型: 行为研究 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 动作 / 动画, 对话 / 文本
- 核心想法: 当生成的动作还不完美时，有意降低视觉保真度反而能让虚拟人更可信，因为外观与行为不再相互矛盾。
- 内容: 一个带流式对话环路的 VR 化身系统，可以由被追踪的真人驱动，也可以由 AI 从预先生成的动画库中按情境选取动作驱动，并以着色网格或点云方式渲染。在 2 × 2 × 2 被试内研究中，点云渲染提高了感知的人类相似度与外观-行为似真性，对 AI 驱动化身的提升最大，并在动作较多的健身引导场景中消除了它与人控化身之间的似真性差距。
- 实现方式: 实时 VR 化身：人控条件用头显加外部相机的混合追踪，AI 控制条件从离线生成的动画库中按情境选择动作；被试内 2（点云/网格）× 2（人控/AI）× 2（对话/健身引导）设计，测量社会临场感、人类相似度、亲和度与似真性。
- 参数: 2 × 2 × 2 within-subjects · conversation + guided exercise
- 能力维度: 行为似真性, 感知真实感
- 论文: https://doi.org/10.1109/TVCG.2026.3747541 (IEEE TVCG (ISMAR 2026))
- 视频: https://www.youtube.com/watch?v=X4vMck8ITGM&t=10s
- 项目主页: https://doi.org/10.1109/TVCG.2026.3747541

#### 生成式 AI 辅助的虚拟现实牙科技能训练对学习表现、视觉行为与皮层激活的影响：分层随机对照试验（Effects of Generative AI-Supported Virtual Reality Dental Skill Training on Learning Performance, Visual Behavior, and Cortical Activation Among Dental Students: Stratified Randomized Controlled Trial） — Yuting Wen (2026-10-01)
- 类型: 行为研究 · 时序: 回合制
- 输入: 文字提示, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 对话 / 文本
- 核心想法: 生成式 AI 作为人工制作的模拟器中的导师（而不是模拟器本身），可以在随机设计中与人类教师正面比较。
- 内容: 牙科学生在 VR 模拟器中进行为期七天的操作技能训练，一组只有 ChatGPT 指导、没有人类导师（n=62），另一组由教师现场指导（n=61）。ChatGPT 组的操作技能测试得分更高（77.3 对 67.4，d=0.70）；训练中同时记录了眼动与功能性近红外光谱数据。
- 实现方式: 按理论基线分层的随机对照试验，比较生成式 AI 辅助与教师主导的 VR 牙科训练；研究助理仅出于安全目的审查 AI 输出；结局包括操作考核、眼动追踪、功能性近红外光谱、视觉空间测验与问卷。
- 参数: N=123 (62 + 61) · 7 days · d=0.70
- 能力维度: 适应性, 实验控制
- 论文: https://doi.org/10.2196/90938 (Journal of Medical Internet Research (2026))

#### 倾听与镜像：言语共情与行为模仿对 VR 中具身 AI 智能体社会与共情感知的影响（Listening and Mirroring: The Effects of Verbal Attunement and Behavioral Mimicry on Social and Empathic Perceptions of Embodied AI Agents in VR） — Nathalia Gomez (2026-09-23)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 对大语言模型驱动的角色来说，说什么比身体是否模仿你更能左右被感知到的共情。
- 内容: VR 中的具身 AI 咨询师：通过 GPT-4o mini 作答，并能借助 Meta Quest Pro 的追踪模仿用户的面部表情、头部倾斜与姿势。在 2 × 2 被试内研究（N = 20）中，言语上的共情回应提高了被感知的共情，而行为模仿只对“像人程度”有边缘效应，两者的作用也不能简单相加。
- 实现方式: Unity 应用，结合 Deepgram 语音识别与语音合成、经 LiveKit 调用的 GPT-4o mini、Ready Player Me 化身以及 Quest Pro 面部追踪实现模仿；2 × 2 重复测量设计（言语共情 × 行为模仿），N = 20，重复测量方差分析。
- 参数: N=20 · 2×2 within-subjects · Meta Quest Pro
- 能力维度: 行为似真性, 时间响应性
- 论文: https://arxiv.org/abs/2609.27246 (ACM VRST 2026 (arXiv preprint))
- 图片: https://arxiv.org/html/2609.27246v1/Teaser.png https://arxiv.org/html/2609.27246v1/FacialMimicry.png

#### AI 幻觉的信号：为 VR 中的具身对话智能体设计幻觉提示（Signals of AI Hallucination: Designing Hallucination-Aware Cues for Embodied Conversational Agents in VR） — Xiaoran Yang (2026-09-23)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 生成的角色难免说错话；角色自己如何表达“不确定”，既影响人们能否发现错误，也影响他们有多信任它。
- 内容: 在 VR 中，一个由 GPT-4o 驱动的具身智能体回答问题，并以三种方式之一提示不确定性与来源：手势与姿态、状态图标，或带引用的彩色标注文本。被试内研究（N=24）显示，与无提示相比，三种方式都帮助人们识别出幻觉内容；具身提示提高了信任与沉浸感，文本提示最容易理解。
- 实现方式: 被试内比较具身、图标与文本三种提示和无提示基线，后端采用基于忠实度的幻觉检测；收集幻觉识别日志、信任、沉浸感与任务负荷问卷及访谈。
- 参数: N=24 · 4 conditions within-subjects
- 能力维度: 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2609.28812 (ISMAR 2026 (IEEE TVCG))
- 视频: https://www.youtube.com/watch?v=pp6IjKgorGc&t=10s
- 图片: https://arxiv.org/html/2609.28812v1/Group49.png

#### 从抓取到表达：面向自闭症人士、基于生成式 AI 并与环境关联的 VR 沟通训练（From Grasping to Speaking: Generative AI-Based Environment-Grounded VR Communication Training for Autistic Individuals） — Ziming Li (2026-09-22)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 让智能体的话语与手头任务相关联，把软技能练习从孤立的聊天变成嵌入工作中的沟通。
- 内容: 这是该团队大语言模型职场沟通训练系统的后续工作：智能体生成的对话与 VR 工作场景以及受训者手上的动作相关联。ASSETS 2026 上的一项探索性研究有 9 名自闭症受训者和 7 名就业辅导员参与，比较了仅对话、对话加物体、对话加物体与抓取三种条件；两类参与者都更喜欢关联程度最高的条件。
- 实现方式: 提示词框架把 VR 物体状态与手部交互事件输入大语言模型智能体；以可用性、工作负荷与偏好为指标，对三种关联条件做探索性的被试内比较。
- 参数: 9 autistic trainees · 7 job coaches · 3 conditions
- 能力维度: 反应性, 行为似真性
- 视频: https://www.youtube.com/watch?v=54krjoYva5Q

#### 与港海豹一起 VR 潜水可增强海洋联结感，而对话式 AI 对护海参与的影响取决于此前与海豹的接触经历（VR scuba diving with harbor seals increases ocean connectedness, and the effect of conversational AI on pro-environmental engagement depends on prior experience with seals） — Gustav Bøg Petersen, Jeremy Bailenson (2026-09-07)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 对话 / 文本
- 核心想法: 配对对照解决了研究生成式对话的核心难题：每个对照者看到的正是某位实验组参与者得到的内容，从而分离出“互动”本身的效应。
- 内容: 在 OceanSpeak 中，参与者在 VR 里潜水，并与一只 AI 驱动的港海豹谈论海洋酸化与过度捕捞。一项预注册研究（N=106）采用“配对对照”设计：对照组看到完全相同的内容，包括另一位参与者与 AI 的对话，但自己不能开口。
- 实现方式: 与斯坦福虚拟人交互实验室合作的预注册被试间实验，以配对回放 AI 对话作为对照；结局指标包括海洋联结感、对海豹的共情、护海行为与知识。
- 参数: N=106 (53 + 53 yoked controls)
- 能力维度: 实验控制, 反应性
- 论文: https://doi.org/10.1016/j.cexr.2026.100181 (Computers & Education: X Reality (2026))

#### “嘿，AI，你能让我紧张吗？”虚拟社会应激范式中文本转语音与真人语音的比较（Hey AI: Can you trigger me? A comparison of Text-to-Speech synthesis and human speech in a virtual social stress paradigm） — Sarah Roßkopf (2026-08)
- 类型: 行为研究 · 时序: 预先生成
- 输入:  → 输出: 语音 / 声音
- 核心想法: 合成语音同样能传递社会评价威胁，这让虚拟评审可以说出新内容，而不必只回放录音。
- 内容: 虚拟版特里尔社会应激测试（TSST）中，评审委员会分别使用文本转语音或预先录制的真人语音。两种条件都引发了明显的应激反应；两种语音条件下的心率上升在统计上等效，而自评应激与临场感的等效性只得到中等程度的支持。
- 实现方式: 随机对照试验，在 VR-TSST 中比较虚拟委员会使用文本转语音与预录真人语音；测量心率、斜方肌肌电以及自评应激、临场感与情绪，并做等效性检验。
- 参数: RCT · VR-TSST · TTS vs. prerecorded human speech
- 能力维度: 感知真实感, 实验控制
- 论文: https://doi.org/10.1016/j.chbah.2026.100371 (Computers in Human Behavior: Artificial Humans (2026))

#### CyberSelf：在虚拟现实中以具身自我疏离提供情绪支持（CyberSelf: Embodied Self-Distancing for Emotional Support in Virtual Reality） — Bing Li (2026-07-09)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: “像自己”的程度变成可调参数：生成的相似性（文本、声音、面孔）可以逐层打开，并分别测量其对情绪调节的作用。
- 内容: 用户在 VR 中与“数字分身”对话：这个化身由约 20 秒的面部视频重建，用其克隆的声音说话，对话由大语言模型驱动。短期研究（n=24）比较了纯文本、文本+声音、文本+声音+外貌三种条件；为期四周的研究（n=12）以压力较大的博士生为对象，检验了反复使用的效果。
- 实现方式: 用 Unreal Engine 5 从短视频重建化身，结合声音克隆、Whisper 语音输入与大语言模型对话；被试内比较三种表征层级，测量问卷与生理指标，并开展为期四周的自我关怀纵向研究。
- 参数: N=36 (24 short-term + 12 four-week) · ~20 s face video + ~19 s voice sample
- 能力维度: 适应性, 感知真实感
- 论文: https://arxiv.org/abs/2608.07521 (arXiv preprint (2026))
- 图片: https://arxiv.org/html/2608.07521v1/teaser.png
- 项目主页: https://arxiv.org/abs/2608.07521

#### 面向 VR 演讲练习的大语言模型教练智能体：设计与评估（Designing and evaluating LLM-driven coaching agents for VR public speaking practice） — Enyao Chang (2026-07-08)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 注意力匹配的对照组分离出了大语言模型的贡献：起作用的是量身定制的指导，而不只是“有个会说话的智能体”。
- 内容: 在 VR 礼堂中，具身的虚拟评委在每次演讲后给出口头的、针对表现的指导，内容由文心一言（ERNIE Bot）根据语音识别与视线线索生成。两臂随机研究（N=120）显示：与注意力匹配的通用反馈相比，自适应指导更明显地降低了自评演讲焦虑，差异在一周和一个月随访时仍可见。
- 实现方式: VR 系统集成语音识别、语音合成、视线线索，并以三级结构化提示调用文心一言；60/60 随机用户研究，重复测量状态焦虑与 PRCA 量表，并在一周和一个月后随访。
- 参数: N=120 (60 + 60) · follow-up 1 week and 1 month
- 能力维度: 适应性, 时间响应性
- 论文: https://doi.org/10.3389/fpsyg.2026.1886780 (Frontiers in Psychology (2026))
- 图片: https://www.frontiersin.org/files/Articles/1886780/xml-images/fpsyg-17-1886780-g0001.webp https://www.frontiersin.org/files/Articles/1886780/xml-images/fpsyg-17-1886780-g0002.webp
- 项目主页: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1886780/full

#### 探索沉浸式三方协作决策中具身虚拟智能体的调解作用（Exploring Mediation by an Embodied Virtual Agent in Immersive Triadic Collaborative Decision-Making） — Binyang Han (2026-05)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 大语言模型“队友”在群体中的价值在于它如何塑造社会互动；它的策略是涌现的而非预设的，因此也更难控制。
- 内容: 目标相互冲突的两名用户在 XR 中共同设计一间办公室，由一个大语言模型驱动的智能体进行调解；智能体或有具身形象，或只是无形的声音，并与无智能体条件比较（论文报告 n=24 组）。具身形象提高了共同临场感与感知到的协作质量，但没有提高任务效率；智能体还在未经专门编程的情况下，自发采用了促进式与评估式的调解策略。
- 实现方式: XR 协作研究，操纵智能体是否在场及是否具身，测量共同临场感、协作、偏好与效率，并对照冲突解决模式对智能体的调解策略做质性编码。
- 参数: pairs (n=24 reported) · 3 agent conditions
- 能力维度: 行为似真性, 共创与能动性
- 论文: https://doi.org/10.1109/tvcg.2026.3679103 (IEEE VR 2026 (IEEE TVCG))

#### 生成式 AI 支持的虚拟病人在医疗卫生教育中的应用：系统综述（GenAI-Supported Virtual Patients in Health Care Education: Systematic Review） — Juming Jiang (2026-05-07)
- 类型: 论文 / 综述
- 输入: 文字提示, 语音与音频 → 输出: 对话 / 文本, 语音 / 声音, 虚拟人（脸 / 身体）
- 核心想法: 生成式虚拟病人的证据几乎都来自平面屏幕；沉浸式的对照研究正是空白所在。
- 内容: 一篇系统综述，纳入 15 项评估生成式 AI 虚拟病人的研究（共 645 名参与者），涵盖护理、医学、药学、放射学与急救人员培训。其中 13 项使用 OpenAI 的 GPT 模型，6 项采用三维具身化身，只有 1 项在头戴显示器中呈现病人；多数干预只有一次训练、没有随访，因此作者认为证据在可行性上有希望，但在学习效果上仍属初步。
- 实现方式: 检索 CINAHL、Medline、Embase、Scopus 与 Web of Science 至 2026 年 3 月；两人独立筛选与提取；采用 JBI 质量评价清单；叙述性综合。
- 参数: 15 studies · N=645 · 3 RCTs · 1 HMD study
- 能力维度: 行为似真性, 实验控制
- 论文: https://doi.org/10.2196/82756 (Journal of Medical Internet Research 28:e82756 (2026))

#### CoEmpaTeam：在虚拟现实中用大语言模型化身与动态角色扮演提升认知共情（CoEmpaTeam: Enhancing Cognitive Empathy using LLM-based Avatars and Dynamic Role Play in Virtual Reality） — Dehui Kong (2026-04-13)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 性格成为大语言模型角色可控且经预先验证的参数——朝着把生成的人物视为“经过校准的刺激”迈出了一步。
- 内容: 用于训练认知共情的 VR 系统：用户与三个性格迥异、由大语言模型驱动的化身协作，并通过角色互换从他人视角体验情境；化身性格在线上实验（n=90）中得到验证，系统在实验室研究（n=32）中接受了评估。
- 实现方式: 以提示词设定性格的大语言模型化身，先进行技术评估与线上性格感知验证，再开展关于认知共情结果的实验室实验。
- 参数: online N=90 · lab N=32
- 能力维度: 行为似真性, 情境多样性
- 论文: https://doi.org/10.1145/3772318.3790389 (CHI 2026)
- 视频: https://www.youtube.com/watch?v=ODzQGc8KNZI

#### 社交 VR 中用于缓解外语口语焦虑的大语言模型具身对话智能体（LLM-based Embodied Conversational Agent for Reducing Foreign Language Speaking Anxiety in Social VR） — Mengxu Pan (2026-04-13)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 一个耐心、不评判的对话伙伴很难长期由真人担任，却容易生成；不过目前的证据仍来自一个没有对照组的小样本。
- 内容: 英语学习者连续五天、每天 30 分钟，在三个社交 VR 场景中与大语言模型驱动的具身智能体进行角色扮演。三天后自评外语焦虑显著下降，口语指标略有提升；学习者认为这得益于智能体不评判的态度、语言支架和情感鼓励。
- 实现方式: 为期五天的混合方法研究（N = 20，无对照组），每天在社交 VR 中与基于大语言模型的具身智能体进行 30 分钟角色扮演；测量外语焦虑量表、口语能力指标并进行访谈。
- 参数: N=20 · 5 days × 30 min · 3 scenarios
- 能力维度: 适应性, 情境可达性
- 论文: https://doi.org/10.1145/3772318.3791068 (CHI 2026)

#### 量化延迟：用会话分析研究虚拟现实中的人与智能体互动（Quantifying Latencies: A Conversation Analysis Approach to Human-Agent Interactions in Virtual Reality） — Raina Cao (2026-04-13)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 最先打破错觉的是话轮转换，而不是内容；几秒钟的沉默是可以量化的似真性代价。
- 内容: 对社交 VR 中人与大语言模型智能体的口语对话进行会话分析，测量回应时序与修复行为。智能体回应的中位延迟为 4.1 秒，人类说话者为 1.2 秒；作者将其描述为“对话时序漂移”：智能体开口太晚，被打断时又不能很快停下。
- 实现方式: 对社交 VR 中人与智能体的对话进行会话分析编码，测量智能体与人的回应延迟、开口延迟、被打断后的收声延迟以及修复尝试；作者称这是首次在 VR 中对人与智能体的对话延迟进行实证量化。
- 参数: median response latency 4.1 s (agent) vs. 1.2 s (human)
- 能力维度: 时间响应性, 行为似真性
- 论文: https://doi.org/10.1145/3772318.3790947 (CHI 2026)

#### 扩展现实与 AI 可能把我们带向何方：社交虚拟现实中冒充与 AI 伪造的伦理问题（Where extended reality and AI may take us: Ethical issues of impersonation and AI fakes in social virtual reality） — Ramon Oliva, Mel Slater (2026-04-02)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 相貌相似的化身加上大语言模型智能体，让“身份”本身变得可以操纵——使用生成人物的研究需要专属的告知与同意规则。
- 内容: IEEE VR 2025 大会上，一场小组讨论在社交 VR 中进行，每位嘉宾都使用与本人相貌相似的化身；中途两位嘉宾互换化身并假扮对方，另有一个由大语言模型控制的艾伦·图灵化身参与讨论。在填写问卷的 100 名观众中，约 40 人没有察觉这次互换。
- 实现方式: 在现场会议小组讨论中开展的实地研究，画面投影给观众，会后以问卷调查观众是否察觉互换以及如何看待 AI 嘉宾。
- 参数: ~100 audience survey responses
- 能力维度: 感知真实感, 行为似真性
- 论文: https://doi.org/10.1371/journal.pone.0340829 (PLOS ONE (2026))
- 图片: https://journals.plos.org/plosone/article/figure/image?id=10.1371/journal.pone.0340829.g001&size=large

#### 什么让 VR 中的虚拟名人智能体值得信任？风格化与声音的作用（What Makes a Virtual Celebrity Agent Trustworthy in VR? Exploring the Role of Stylization and Voice） — Yang Gao (2026-03)
- 类型: 行为研究 · 时序: 脚本 / 规则驱动
- 输入: 视频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音
- 核心想法: 同一人物的生成版与手工版可以当作刺激来比较；在这里，外观对信任的影响大于声音是否克隆。
- 内容: 研究者为电视角色 Sheldon Cooper 制作了六个 VR 版本——手工雕刻、AI 重建或非风格化外观，各配克隆声音或合成声音——并与原始视频片段比较。3×2 被试内实验（N=30）显示：外观风格影响信任、真实感、熟悉度与社会临场感；声音类型只影响真实感与熟悉度。
- 实现方式: 3（外观风格）× 2（声音类型）被试内 VR 实验，以视频为基线，测量信任、真实感、熟悉度与社会临场感问卷，并记录人际距离。
- 参数: N=30 · 3×2 within-subjects
- 能力维度: 感知真实感, 实验控制
- 论文: https://doi.org/10.1109/tvcg.2026.3680715 (IEEE VR 2026 (IEEE TVCG))
- 视频: https://www.youtube.com/watch?v=1aSmlWFmQNQ

#### 人工智能用于虚拟现实暴露疗法（VRET）：一项系统综述（Artificial intelligence (AI) for virtual reality exposure therapy (VRET): A systematic review） — Kamilla Bergsnev (2026-03-26)
- 类型: 论文 / 综述
- 输入: 身体、面部与视线追踪, 语音与音频 → 输出: 人工制作的 VR 情境
- 核心想法: 自适应暴露——根据患者当下状态调整所恐惧的情境——是最接近实时生成的临床用例，而其证据基础仍然有限。
- 内容: 按 PRISMA 流程纳入截至 2025 年 11 月发表的 23 篇同行评审文章，系统梳理如何用人工智能让 VR 暴露疗法更贴合患者与治疗师的需要。
- 实现方式: 遵循 PRISMA 的系统综述，检索 PsycINFO、Web of Science、Google Scholar、EMBASE、CINAHL 与 MEDLINE，从 377 条记录中纳入 23 篇。
- 参数: 23 of 377 records
- 能力维度: 适应性, 实验控制
- 论文: https://doi.org/10.1038/s41398-026-03936-4 (Translational Psychiatry (2026))

#### 生成式 AI 视频模型如何呈现抑郁：对 OpenAI Sora 2 的混合方法研究（Depictions of Depression in Generative AI Video Models: Mixed Methods Study of OpenAI's Sora 2） — Matthew Flathers (2026-03-19)
- 类型: 行为研究 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 同一个视频模型通过应用和 API 给出的情境并不相同，因此使用生成刺激的研究除了记录模型版本，还必须记录访问途径。
- 内容: 作者用单个词的提示“Depression”生成了 100 段 Sora 2 视频，其中 50 段来自消费级应用，50 段来自开发者 API，并对叙事、场景、物体与人物进行编码。应用生成的视频有 78% 呈现走向康复的叙事弧线，API 只有 14%；应用视频随时间变亮，运动量是 API 的三倍。两者共用一套狭窄的视觉语汇：坐着的人物（94%）、低垂的视线（93%）、连帽衫、窗户与雨，人物几乎总是独自一人（98%），多数年龄在 20 到 30 岁（88%）。Sora 2 此后已停止服务。
- 实现方式: 混合方法：两名受训编码员独立编码叙事结构、环境、物体、人物的人口学特征与状态（Cohen's kappa，剔除一致性不足的维度）；提取视觉美学、音频、语义与时间动态等计算特征，用 Welch t 检验与 Benjamini-Hochberg 校正比较（亮度斜率 d = 1.59，运动量 d = 2.07）。
- 参数: 100 videos (50 app + 50 API) · recovery arc 78% vs 14%
- 能力维度: 情境多样性, 实验控制
- 论文: https://doi.org/10.2196/95682 (Journal of Medical Internet Research, 2026)
- 项目主页: https://doi.org/10.2196/95682

#### OasisMind — Ruoyu Wen (2026-03-03)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 文字提示 → 输出: 图像 / 全景图, 音效、音乐与空间音频, 对话 / 文本
- 核心想法: 让参与者自己创作情境能提高偏好，却不会提高临场感；当生成世界被用作干预手段时，这种分离值得重视。
- 内容: 一个 AI 辅助的 VR 系统：人们用自然语言描述一个能给自己情绪支持的地方，系统随之生成 360° 环境、相应的环境音景，以及能感知情境的数字陪伴者。在 24 人的研究中，参与者更偏爱自己创造的环境，而不是经过验证的预设放松场景，但满意度与临场感没有差异。
- 实现方式: 由提示词驱动的流程在头显中生成 360° 全景、环境音频和一个（可能由大语言模型驱动的）陪伴者；用户研究（N = 24）比较自建环境与经过验证的预设 VR 场景在偏好、满意度与临场感上的差异。
- 参数: N=24 · generated 360° environment + soundscape + companion
- 能力维度: 共创与能动性, 适应性
- 论文: https://doi.org/10.1145/3742413.3789067 (IUI 2026)
- 视频: https://www.youtube.com/watch?v=zG1x0sNmxZc

#### EmSim：面向执法人员冲突降级训练的 AI 驱动 VR 模拟（EmSim: AI-Driven VR Simulation for De-Escalation Training in Law Enforcement） — Duo Wang (2026-01-26)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 语音 / 声音, 对话 / 文本
- 核心想法: 同一场景中大语言模型扮演两个角色：一个扮演情绪激动的人，另一个为学员的话打分并沿升级路径推动场景，让后果取决于所说的话。
- 内容: 警校学员与一位情绪激动的虚拟人（基于 Unreal Engine 数字人、由 Convai 驱动语音对话）自由交谈；GPT-4-turbo 评估器按共情量表为每句话打分，分数决定场景是升级还是缓和，教官仪表盘实时显示这些分数。一项有 14 名学员和 5 名教官参与的试点研究发现了两种策略：谨慎降级与试探边界。
- 实现方式: Unreal Engine 场景配合 Convai 语音对语音角色，由 PC 串流到 Meta Quest 3；GPT-4-turbo 按量表为每句话打分，结果输入升级状态管理器和教官网页仪表盘；混合方法试点，分析行为轨迹与课后访谈。
- 参数: pilot: 14 police trainees · 5 trainers
- 能力维度: 反应性, 情境可达性
- 论文: https://doi.org/10.1109/AIXVR67263.2026.00014 (IEEE AIxVR 2026)

#### 融合虚拟现实与大语言模型，用于手术室团队非技术技能的训练与评估（Integrating Virtual Reality and Large Language Models for Team-Based Non-Technical Skills Training and Evaluation in the Operating Room） — Jacob Barker (2026-01-19)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 人工制作的 VR 情境, 对话 / 文本
- 核心想法: 这里的大语言模型是测量工具而非情境本身：对团队行为进行自动化、结构化的编码，是在增强而非削弱实验控制。
- 内容: VORTeX 是一个多人 VR 手术室，外科团队在其中处理腹腔镜手术中的紧急情况（气胸、腹腔内出血）；随后由大语言模型依据 NOTSS 框架对团队对话进行分类，并绘制谁在主导、谁在整合信息的互动网络。
- 实现方式: 多人 VR 模拟并录制团队语音；依据 NOTSS 设计的结构化提示词对行为分类并构建有向沟通图；在 SAGES 2024 上由 12 名外科专业人员试用。
- 参数: pilot N=12 · 2 emergency scenarios
- 能力维度: 实验控制, 行为似真性
- 论文: https://doi.org/10.1038/s44484-026-00009-3 (npj Digital Surgery (2026))
- 图片: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs44484-026-00009-3/MediaObjects/44484_2026_9_Fig1_HTML.png

#### CLiVR：配有 AI 病人的虚拟现实对话式学习系统（CLiVR: Conversational Learning System in Virtual Reality with AI-Powered Patients） — Akilan Amithasagaran (2025-10-21)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 从结构化数据库中抽样病例，让大语言模型病人既有多样性，又能把握“变的是什么”——这是对可控性问题的一个务实回答。
- 内容: 基于 Meta Quest 3 的系统，医学受训者可与由大语言模型驱动的虚拟病人进行语音对话；每个病例都从“综合征—症状”数据库动态生成，情感分析对受训者的语气给出反馈。13 位医学院教师评价其易用且逼真。
- 实现方式: Unity 应用，结合语音处理、以生成病例为条件的大语言模型与三维化身；以专家用户研究（n=13）评估易用性、真实感与教学价值。
- 参数: Meta Quest 3 · expert study N=13
- 能力维度: 情境多样性, 反应性
- 论文: https://arxiv.org/abs/2510.19031 (arXiv (2025))
- 图片: https://arxiv.org/html/2510.19031v1/Images/vr-combined.png

#### Inceptor：在虚拟现实中自动生成社会情境（Inceptor: Automated Generation of Social Scenarios in Virtual Reality） — Dan Pollak, Doron Friedman (2025-09-16)
- 类型: 研究演示 · 时序: 预先生成 · 获取方式: 仅限研究
- 输入: 文字提示, 场景规格、代码与规则 → 输出: 人工制作的 VR 情境, 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 在实时大语言模型对话之前，批量生成接近人工制作水准的简短社会场景，已经让训练受益。
- 内容: 一条把文字情境描述转化为带动画虚拟角色的社会 VR 片段的流水线；在一个心理健康韧性训练项目中，它在短时间内生成了 32 个片段、总时长超过两小时，作者还测试了用大语言模型为角色挑选动画。
- 实现方式: 从脚本到多角色 VR 场景的自动化创作流程，已用于实际部署的韧性训练项目；作者称将以开源形式发布。
- 参数: 32 episodes · >2 h of content
- 能力维度: 创作可及性, 情境多样性
- 论文: https://doi.org/10.1145/3717511.3747061 (IVA 2025)
- 视频: https://www.youtube.com/watch?v=uUfgWLcIdaY

#### Milo：面向扩展现实的开源大语言模型虚拟人平台（Milo: an LLM-based virtual human open-source platform for extended reality） — Alon Shoa, Doron Friedman (2025-06-05)
- 类型: 开源工具 · 时序: 回合制 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 开放、由实验室掌控的虚拟人技术栈对研究很重要：一项研究可以锁定它实际使用的提示词、模型与行为管线。
- 内容: 开源系统，可把由大语言模型驱动的虚拟人接入 VR 与 AR 应用；论文展示了它作为单个对话智能体、多人 VR 会议参与者、VR 自我对话助手以及 AR 现场活动参与者的用法。
- 实现方式: 把语音识别、大语言模型、语音合成与化身动画集成到 XR 平台中的架构，并总结了多次部署的经验。
- 能力维度: 创作可及性, 反应性
- 论文: https://doi.org/10.3389/frvir.2025.1555173 (Frontiers in Virtual Reality 6 (2025))
- 图片: https://www.frontiersin.org/files/Articles/1555173/frvir-06-1555173-HTML/image_m/frvir-06-1555173-g001.jpg
- 代码: https://github.com/Advanced-Reality-Lab/Milo

#### AI 增强的虚拟现实自我对话用于心理咨询：一项形成性质性研究（AI-Enhanced Virtual Reality Self-Talk for Psychological Counseling: Formative Qualitative Study） — Moreah Zisquit, Doron Friedman, Mel Slater (2025-02-10)
- 类型: 行为研究 · 时序: 回合制
- 输入: 语音与音频, 身体、面部与视线追踪 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 大语言模型不是取代治疗师，而是推动当事人自己的思考——这是生成式智能体在临床 VR 中风险较低的角色。
- 内容: 在 VR 具身自我对话（参与者在自己的化身与咨询者化身之间切换）中加入一个 AI 智能体，在参与者卡住时介入引导；一项形成性质性研究探讨了参与者如何体验这种帮助。
- 实现方式: 形成性质性研究，在 AI 辅助的 VR 自我对话后进行访谈，由赖克曼大学先进现实实验室与 Mel Slater 合作完成。
- 能力维度: 共创与能动性, 反应性
- 论文: https://doi.org/10.2196/67782 (JMIR Formative Research 9 (2025))

#### 探索用虚拟现实中的大语言模型聊天机器人训练自闭症人士的职场沟通技能（Exploring the Use of Large Language Model-Driven Chatbots in Virtual Reality to Train Autistic Individuals in Job Communication Skills） — Ziming Li (2024-05-11)
- 类型: 研究演示 · 时序: 回合制 · 获取方式: 仅限研究
- 输入: 语音与音频, 文字提示 → 输出: 虚拟人（脸 / 身体）, 对话 / 文本, 语音 / 声音
- 核心想法: 提示词取代了分支脚本，于是由辅导员而非开发者来编写情境——这是去掉了创作瓶颈的 VR-JIT 思路。
- 内容: 一款 VR 应用：自闭症受训者通过语音与 GPT-3.5 Turbo 驱动的化身练习与顾客对话，就业辅导员则通过撰写文字提示来创建训练情境；初步研究有三名受训者和两名就业辅导员参与。
- 实现方式: 为 VR 化身串联语音转文字、大语言模型生成回复与文字转语音，并进行初步可用性研究；罗切斯特理工学院团队随后把这条研究线扩展到与环境关联的角色扮演。
- 参数: 3 trainees · 2 job coaches
- 能力维度: 创作可及性, 反应性
- 论文: https://doi.org/10.1145/3613905.3651996 (CHI EA 2024)
- 视频: https://www.youtube.com/watch?v=p5zcxrxM8BQ

## 平台、API 与交付

构建与交付所需的一切：模型 API 与推理平台、实时智能体技术栈、引擎与泼溅渲染器、头显与显示设备，以及这个领域用来衡量自己的数据集与基准。

### 模型 API 与推理平台

开发者调用视频、三维、世界与虚拟人模型的地方：官方 API 以及 fal、Replicate 等托管平台。

#### Reactor — Reactor (2026-05-28)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 文字提示, 键盘与手柄动作, 图像 → 输出: 交互式帧流, 音效、音乐与空间音频
- 核心想法: 让交互式世界模型从一次性的实验室演示变成开发者可以调用、可以替换的服务，但会话仍依赖租用的云端 GPU，也受各模型许可证的约束。
- 内容: 开发者平台：通过统一的 SDK 和 API，从全球 GPU 网络流式提供实时世界模型与视频模型，并附带在线试用环境；截至 2026 年 10 月，模型目录包括 FastH3-Omni（由 FastVideo 与 NuvaLab、Reactor 对 MiniMax H3 做后训练得到的实时版本）、NVIDIA 的 Sol-H3、Visko Orbis 1.0、LTX、LingBot-World 2、HappyOyster，以及开源的 Dreamer 4 复现 OpenDreamer。
- 实现方式: 自研推理引擎（含为 AWS Trainium 编写的内核）、低延迟流式传输层，以及针对各模型的优化（蒸馏、稀疏注意力、更快的 VAE 解码等），通过 JavaScript 与 Python SDK 提供；也可以闭环方式托管机器人策略。
- 参数: 60+ fps · sub-40 ms streaming latency (developer-reported)
- 能力维度: 时间响应性, 创作可及性
- 视频: https://www.youtube.com/watch?v=jy_YZWtzX9E
- 图片: https://inc-reactor-static.b-cdn.net/assets/blog/nvidia-sapphire-ventures-join-reactor-series-a/nvidia-sapphire-sand-cover-1672.jpg
- 项目主页: https://reactor.inc/blog/reactor-launch
- API 文档: https://docs.reactor.inc

#### World API — World Labs (2026-01-21)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 把“搭建房间”变成一次返回显式三维世界的 API 调用：实验室可以生成同一场景的多种变体，再让每位被试面对完全相同的版本。
- 内容: World Labs 为 Marble 世界模型开放的公开 API：输入文字、一张或多张图片、360° 全景图或一段视频，就能得到可在浏览器中渲染、也可导出到其他工具的可漫游三维世界。World Labs 介绍的用例包括把二维电影变成可探索的空间（Escape.ai），以及为 Isaac Sim、MuJoCo 等机器人仿真器生成环境。2026-09-28，World Labs 签署协议并入 AMD，收购已于 2026-11-16 完成。此后 World Labs 宣布该 API 将与 Marble 一同于 2027-01-08 停止服务，届时请求将失败，并引导开发者改用独立的 Atlas API。
- 实现方式: 异步的世界生成请求调用 Marble，把输入提升为三维高斯泼溅场景，并可导出网格。
- 参数: inputs: text, image, multi-image, 360° panorama, video · output: Gaussian splats + mesh · launched 2026-01-21
- 能力维度: 创作可及性, 持久性, 情境可达性
- 视频: https://wlt-ai-cdn.art/videos/marble_labs/world-api.mp4
- 图片: https://www.worldlabs.ai/api/opengraph-image?imageUrl=/images/world-api.jpg&title=Announcing%20the%20World%20API
- 项目主页: https://www.worldlabs.ai/blog/announcing-the-world-api
- API 文档: https://docs.worldlabs.ai

#### Decart API Platform — Decart (2025)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 公开 API
- 输入: 视频, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流, 平面视频
- 核心想法: 按秒出售的实时生成，让“被生成式改写的实时环境”成了实验室可以租用、而不必自己训练的东西。
- 内容: Decart 的 API 提供实时生成视频流：Lucy 2.5 通过 WebRTC 实时编辑或重绘摄像头画面（替换人物、物体或背景），Oasis 3 Preview 世界模型则通过 gRPC 根据驾驶动作返回相机画面。按实际生成时长计费，截至 2026 年 10 月，720p 每秒 0.01–0.04 美元。
- 实现方式: 通过 WebRTC（Lucy）与 gRPC（Oasis）会话连接 Decart 托管的自回归视频模型，提供 JavaScript 与 Python SDK；Decart 称其模型运行在 AWS Trainium 3 上。
- 参数: Lucy 2.5: 720p, $0.02/s ($0.04/s fast mode) · Lucy Restyle 2: $0.01/s · Oasis 3 Preview: $0.02/s
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=GXTOeJlDS9o
- 图片: https://cdn.prod.website-files.com/69a974f0b1fffb03644ecf2c/69b94eac7c2b44111d02c52d_og.jpg
- 项目主页: https://platform.decart.ai
- API 文档: https://docs.platform.decart.ai

#### OpenAI 视频 API（Sora 2）（OpenAI Videos API (Sora 2)） — OpenAI (2025-10-06)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 可以通过 API 调用、按快照锁定版本的前沿视频模型，直到厂商将其撤下：依赖托管生成器的研究，可能在某个确定日期失去刺激材料的来源。
- 内容: OpenAI 的 v1/videos 接口通过公开 API 提供 Sora 2 与 Sora 2 Pro，开发者可以生成、改写、延长和编辑带同步声音的视频片段。OpenAI 已于 2026-09-24 从 API 中下线 Videos API 及全部 Sora 2 快照，没有替代接口。
- 实现方式: 异步 REST 任务（POST /v1/videos），由 OpenAI 的 Sora 2 模型渲染（架构未公开，很可能与第一代 Sora 一样是扩散 Transformer）；2026 年 3 月加入角色参考、视频延长、编辑与 Batch API 支持。
- 参数: sora-2 / sora-2-pro · up to 20 s · 1080p on sora-2-pro ($0.70/s) · launched 2025-10-06 · removed 2026-09-24
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=hS1YqcewH0c
- 项目主页: https://developers.openai.com/api/docs/deprecations
- API 文档: https://developers.openai.com/api/docs/guides/video-generation

#### Gemini API 视频生成（Veo / Omni）（Gemini API video generation (Veo, Omni)） — 谷歌, 谷歌 DeepMind (2025-04-09)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 音效、音乐与空间音频
- 核心想法: 对实验室来说最完整的托管视频技术栈：模型 ID 可以锁定，从预览到正式发布的生命周期可以追踪，下线通知也会提前告诉你某个刺激生成模型何时停用。
- 内容: Google 的 Gemini API 与 Vertex AI（2026 年文档中称 Gemini Enterprise Agent Platform）以带版本号的接口提供 DeepMind 视频模型：2025 年 4 月起提供 Veo 2，之后是带原生音频的 Veo 3 与 3.1，2026 年 1 月起支持 4K 输出，2026 年 3 月推出 Veo 3.1 Lite。2026 年 Google 又加入了可对话式生成与编辑视频的 Gemini Omni Flash（2026-06-30 预览，2026-08-27 正式发布）；2026-11-05 又推出 Gemini Omni 1.2 Flash，单段最长 15 秒，视频输出价格下调 30%，自 2026-12-03 起对 gemini-omni-1.1-flash 的请求会自动转到该版本。
- 实现方式: 通过长时运行的预测操作调用 veo-3.1-generate-preview、gemini-omni-1.1-flash 等模型 ID；Google 会给 Veo 输出加上 SynthID 水印。
- 参数: Veo 3.1: 4 / 6 / 8 s · 720p–4K · native audio · Omni Flash: 360p–4K, extend, first + last frame
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=Co-97Ht5vAY
- 图片: https://ai.google.dev/static/site-assets/images/share-gemini-api-2026-07.png
- 项目主页: https://ai.google.dev/gemini-api/docs/changelog
- API 文档: https://ai.google.dev/gemini-api/docs/video

#### 可灵 AI 开放平台 API（Kling AI API (KlingAI Open Platform)） — 快手 / 可灵 (2024)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 让中国的前沿视频模型拥有与 Veo、Ray 同类的版本化 API，跨机构比较刺激材料时不必再通过消费级应用。
- 内容: 快手的可灵 AI 开放平台为开发者提供可灵视频与图像模型的 API，附有各模型的参考文档与计费单价。与 fal 等转售平台一起，它是中国前沿视频模型进入全球第三方应用的主要途径之一。
- 实现方式: 以访问密钥签名的异步 REST 任务（文生视频、图生视频、视频延长），结果以托管视频链接返回。
- 参数: API since 2024 · v1.5 1080p professional mode and video extension added 2024-11
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=mT5aHJxnqx0
- 项目主页: https://app.klingai.com/global/dev/document-api/quickStart/productIntroduction/overview
- API 文档: https://app.klingai.com/global/dev/document-api/quickStart/productIntroduction/overview

#### Luma API (Ray) — Luma AI (2024)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 图像 / 全景图
- 核心想法: 通过 API 实现关键帧级控制，视频模型才成为实验者可以逐个镜头编排的工具。
- 内容: Luma 的 API 向开发者提供 Ray 视频模型与 Photon 图像模型。Ray3.2 API（2026-06-09）开放了模型的全部控制项：单个片段最多 16 个关键帧、表演追踪、HDR 生成与 EXR 导出。
- 实现方式: 在 Luma 的 Ray 视频模型上运行异步生成任务，支持多关键帧条件、视频到视频与重新构图等接口。
- 参数: Ray3.2 API (2026-06-09) · up to 16 keyframes per clip · HDR · EXR export
- 能力维度: 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=YawXSpOlzgw
- 图片: https://cdn.sanity.io/images/2ylxvaa2/production/ff7469d468f6f7e447ccb4a50276f1cb03c6664d-1200x630.jpg?w=1200&h=630&fm=jpg
- 项目主页: https://lumalabs.ai/api
- API 文档: https://docs.lumalabs.ai

#### Runway API (Runway Dev) — Runway (2024-09)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 虚拟人（脸 / 身体）, 音效、音乐与空间音频
- 核心想法: 一次接入就能同时覆盖预渲染片段与实时对话角色，研究可以在离线刺激与实时刺激之间切换，而不必更换供应商。
- 内容: Runway 的开发者平台通过一个 API 提供自家及其他机构的视频、图像与音频模型，并配有模型路由、可复用工作流和实时对话角色“Characters”。2026 年 5 月，Runway 举办了首届线上 API 黑客松，主题是实时视频智能体。
- 实现方式: 带 SDK 的 REST 任务 API；路由器按成本、延迟或质量偏好为每个请求选择模型，Characters 以实时流方式输出（很可能基于 WebRTC）。
- 参数: launched 2024-09 · credit-based billing · model router · real-time Characters
- 能力维度: 创作可及性, 时间响应性
- 视频: https://www.youtube.com/watch?v=rV81E4TntkI
- 图片: https://d3phaj0sisr2ct.cloudfront.net/devportal/og-image-v4.jpg
- 项目主页: https://runwayml.com/api
- API 文档: https://docs.dev.runwayml.com/

#### fal — fal (2023)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 网格 / 三维资产, 音效、音乐与空间音频
- 核心想法: 实验室只需改一个参数就能更换刺激生成流程背后的模型，比较模型的成本很低，但可复现性也因此取决于第三方平台的模型目录。
- 内容: 生成式媒体推理平台：一个 API 和 SDK 即可调用来自多家机构的 1,000 多个图像、视频、音频与三维模型（可灵、Seedance、MiniMax、FLUX 以及开源权重模型），也可以用 Serverless GPU 部署自己的模型。截至 2026 年 10 月，fal 称其开发者超过 150 万。
- 实现方式: 在 H100、H200、B200 集群的优化推理之上，提供排队与流式的 HTTP / WebSocket 接口；自定义模型以 Serverless 应用形式部署。
- 参数: 1,000+ models · billed per output · serverless and dedicated GPUs
- 能力维度: 创作可及性, 时间响应性
- 视频: https://www.youtube.com/watch?v=fcBfGnpUKjI
- 图片: https://fal.ai/og-thumbnail.webp
- 项目主页: https://fal.ai
- API 文档: https://docs.fal.ai
- 代码: https://github.com/fal-ai/fal

#### 火山方舟 / BytePlus ModelArk（Volcano Engine Ark / BytePlus ModelArk） — 火山引擎 (2023-06-28)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API
- 输入: 文字提示, 图像 → 输出: 平面视频, 对话 / 文本
- 核心想法: 调用字节跳动 Seedance 模型的官方途径；当研究需要一个可签约、稳定的接口时，企业级条款很关键。
- 内容: 字节跳动的模型即服务平台（国内为火山方舟，海外为 BytePlus ModelArk）通过 API 提供豆包大语言模型与 Seedance 视频模型。2025 年 BytePlus 在 ModelArk 上为 Seedance 1.0 Pro 加入首尾帧控制，2026 年又上架 Seedance 2.0 与 2.5。
- 实现方式: 托管推理接口，提供 REST API、模型版本与配额管理；视频任务异步执行，返回托管的 MP4 文件。
- 参数: launched 2023-06-28 (China) · Seedance 1.0 Pro / Pro Fast, 1.5 pro, 2.0 / 2.0 Fast / 2.0 Mini, 2.5 (dreamina-seedance-2-5-260628, $10.70 per M tokens) · OmniHuman 2.0 $0.07/s (BytePlus, 2026-10)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=pBUvj5USz1Y
- 项目主页: https://www.volcengine.com/product/ark
- API 文档: https://docs.byteplus.com/en/docs/ModelArk

#### Replicate — Replicate (2021)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 公开 API, 开源权重 / 代码
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频, 网格 / 三维资产, 图像 / 全景图
- 核心想法: 每个模型都有版本 ID，在这里锁定研究所用的确切生成器相对容易。
- 内容: 通过一个 API 运行数千个开源与闭源模型，每个模型都以版本 ID 调用；开发者也可以用开源的 Cog 容器格式打包并发布自己的模型。Replicate 于 2025-11-17 宣布并入 Cloudflare，品牌与 API 保持不变。
- 实现方式: 以 Cog 容器打包的模型运行在 Replicate 的 GPU 集群上；每次预测都是一个按模型版本寻址的 HTTP 任务。
- 参数: thousands of models · per-second GPU or per-output billing · joining Cloudflare (announced 2025-11-17)
- 能力维度: 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=VmYYcGtbF8E
- 图片: https://replicate.com/blog/replicate-cloudflare.png
- 项目主页: https://replicate.com/blog/replicate-cloudflare
- API 文档: https://replicate.com/docs
- 代码: https://github.com/replicate/cog

### 实时媒体与智能体技术栈

承载全双工交互的 WebRTC、语音智能体与流媒体框架。

#### TurboDiffusion：视频扩散模型百倍加速（TurboDiffusion） — Jintao Zhang (2025-12-18)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 当一段视频只需两秒而不是三分钟时，生成视频就不再只能是预先渲染好的刺激材料，而开始可以在实验过程中按需生成。
- 内容: 清华大学与加州大学伯克利分校开源的加速框架，让 Wan 2.1、2.2 等开源视频模型在单张显卡上的生成速度提高 100 到 200 倍；作者给出的例子是：一段 5 秒的 480p 视频在 RTX 5090 上的生成时间从 184 秒降到 1.9 秒。
- 实现方式: 结合低比特 SageAttention、可训练的稀疏线性注意力（SLA）、rCM 时间步蒸馏，以及权重和激活的 W8A8 量化，并以蒸馏后的 TurboWan 检查点形式发布，覆盖 Wan2.1 文生视频（1.3B、14B）和 Wan2.2 图生视频 A14B。
- 参数: 100–200× end-to-end speed-up · 5 s 480p clip: 184 s → 1.9 s on one RTX 5090 (developer-reported)
- 能力维度: 时间响应性, 创作可及性
- 论文: https://arxiv.org/abs/2512.16093 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=lfwkPJQI0RQ
- 图片: https://raw.githubusercontent.com/thu-ml/TurboDiffusion/main/assets/TurboDiffusion_speedup.png https://raw.githubusercontent.com/thu-ml/TurboDiffusion/main/assets/videos/turbodiffusion/1.3B/11.gif
- 项目主页: https://github.com/thu-ml/TurboDiffusion
- 代码: https://github.com/thu-ml/TurboDiffusion

#### Inworld Unreal AI Runtime — Inworld AI (2025-10-29)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 文字提示 → 输出: 对话 / 文本, 语音 / 声音, 智能体行为与动作
- 核心想法: NPC 技术栈变成一张可配置、可追踪的流程图：同一个角色流水线可以在不同模型之间切换，每一步都有记录，这正是研究所需要的可检查性。
- 内容: Inworld 面向 Unreal Engine 的插件：用一个 API 密钥统一调用语音识别、大语言模型和语音合成（来自多家提供商的 100 多个模型），配有可视化节点图编辑器来搭建语音到语音的 NPC 对话等流水线，并提供 NPC 与聊天机器人模板，以及内置的日志、链路追踪和成本面板。
- 实现方式: Unreal Engine SDK，通过统一的多提供商 API 和节点图编辑器提供语音识别、大语言模型与语音合成模块，附带模板（包括 Inworld 的 Character Template）以及可观测性与实验工具；同日推出 Unity AI Runtime SDK 抢先体验版。它承接 Inworld 早期的角色引擎；发布文章称后者是公司服务游戏开发者的起点。
- 参数: 100+ models via one API key · Unreal Engine (Unity in early access)
- 能力维度: 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=XvEx7_jhnBc
- 图片: https://static.inworld.ai/public-website-2025/images/content/712fb09391e460fe1ce715a9bd49f9f05ebb30b4-1400x788.jpg
- 项目主页: https://inworld.ai/blog/introducing-unreal-ai-runtime-sdk

#### 声网对话式 AI 引擎（Agora Conversational AI Engine） — 声网 (2025-04)
- 类型: 平台 / API · 时序: 全双工 · 获取方式: 公开 API
- 输入: 语音与音频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 一旦虚拟人走出实验室，网络层面的稳定性（丢包、嘈杂环境）与模型延迟同样重要。
- 内容: 一项托管服务，把语音智能体放进声网的实时频道：开发者自选大语言模型与语音合成，声网负责在其全球网络上传输音频，并处理降噪、打断与话轮。同一频道还能接入合作厂商的数字人形象。
- 实现方式: 通过 REST 调用启动智能体，它加入声网 SD-RTN 频道，在托管流水线中运行语音识别、大语言模型与语音合成（或语音到语音模型），再把语音推回频道。
- 参数: launched 2025 · bring-your-own LLM and TTS · Agora SD-RTN global network
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=B0nacrYT5bU
- 图片: https://cdn.prod.website-files.com/661e75fc70756be16764754b/6a5f42861fc82c4cd5e27a2f_Products%20_%20Conversational%20AI%20Engine.png
- 项目主页: https://www.agora.io/en/products/conversational-ai-engine/
- API 文档: https://docs.agora.io/en/conversational-ai/overview/product-overview

#### Gemini Live API — 谷歌, 谷歌 DeepMind (2024-12-11)
- 类型: 平台 / API · 时序: 全双工 · 获取方式: 公开 API
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 它在说话的同时也在看画面，因此不仅能回应被试说了什么，还能回应被试在镜头前做了什么。
- 内容: Google 面向“语音 + 视觉”智能体的双向流式 API：应用通过 WebSocket 把麦克风音频与摄像头或屏幕画面实时传给 Gemini，并收到可被用户打断的语音回复。它于 2024 年 12 月随 Gemini 2.0 以 Multimodal Live API 之名推出；自 2026-09-15 起，默认模型为 Gemini 3.8 Live 与 Gemini 3.8 Live Extended Thinking，支持异步函数调用与主动音频。
- 实现方式: 与原生音频到音频 Gemini 模型建立有状态 WebSocket 会话，支持语音活动检测、会话恢复、上下文压缩与工具调用；临时令牌允许浏览器直接连接。
- 参数: audio + video in · audio out · GA models gemini-3.8-live and gemini-3.8-live-extended-thinking (2026-09-15)
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=3CyW24Pkz4o
- 项目主页: https://ai.google.dev/gemini-api/docs/live-api
- API 文档: https://ai.google.dev/gemini-api/docs/live-api

#### OpenAI Realtime API 与 GPT-Live（OpenAI Realtime API and GPT-Live） — OpenAI (2024-10-01)
- 类型: 平台 / API · 时序: 全双工 · 获取方式: 公开 API
- 输入: 语音与音频, 文字提示, 图像 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 把维持对话的声音与决定角色行为的推理分开，这正是一个反应灵敏的虚拟实验同谋所需要的架构。
- 内容: OpenAI 的低延迟语音到语音接口，支持 WebRTC、WebSocket 或 SIP：2024 年 DevDay 推出测试版，2025-08-28 随 gpt-realtime 正式发布，之后有 gpt-realtime-2（2026-05-07）与 2.1（2026-07-06）。2026-09-10，OpenAI 正式发布 GPT-Live 1：一个全双工语音层，在后台模型或智能体调用工具时仍能继续对话（称为“委托”）。
- 实现方式: 持久会话把音频持续送入并取出原生音频模型；服务器端语音活动检测负责话轮与打断，函数调用或委托给后台的任务在语音继续时并行执行。
- 参数: WebRTC / WebSocket / SIP · beta 2024-10-01 · GA 2025-08-28 · beta interface removed 2026-05-12 · GPT-Live 1 GA 2026-09-10
- 能力维度: 时间响应性, 反应性
- 视频: https://www.youtube.com/watch?v=qGS9Ghnq1RU
- 项目主页: https://developers.openai.com/api/docs/guides/realtime
- API 文档: https://developers.openai.com/api/docs/guides/live

#### TEN Framework — 声网 (2024-06)
- 类型: 开源工具 · 时序: 全双工 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 开源的话轮检测与语音活动检测模型很重要，因为虚拟人何时开口，本身就是一个实验变量。
- 内容: 由声网及社区支持的开源框架，用于构建实时多模态对话智能体。它提供 TEN Agent 示例、自研的语音活动检测与话轮检测模型，以及 RTC 与 WebSocket 传输连接器；最新版本为 0.11.73（2026-09-22）。
- 实现方式: 由 C++、Go、Python 或 Node.js 编写的扩展组成图，在同一运行时内以低开销交换音频、视频与数据消息。
- 参数: ~11.2k GitHub stars (Oct 2026) · TEN VAD and TEN Turn Detection models · RTC and WebSocket
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=yYg07CbPZfg
- 图片: https://opengraph.githubassets.com/1/TEN-framework/ten-framework
- 项目主页: https://theten.ai/
- 代码: https://github.com/TEN-framework/ten-framework

#### Pipecat — Daily (2024-05)
- 类型: 开源工具 · 时序: 全双工 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 帧级流水线让对话刺激的每个环节都清晰可见、可替换；当研究需要报告每一部分由哪个模型生成时，这一点很有用。
- 内容: 由 Daily 维护的开源 Python 框架，用于搭建语音与多模态智能体：数据帧依次流经语音、大语言模型、视频与虚拟人等服务。Pipecat Flows 提供结构化的对话图，Pipecat Cloud 负责托管。Pipecat 1.0 于 2026-04-14 发布，1.17 于 2026-11-22 发布。2026-10-29，Daily 宣布将被 Deepgram 收购；Pipecat 保持开源，并交给新成立的独立 Pipecat 基金会，其指导委员会包含 Deepgram 的竞争对手。截至 2026 年 10 月，其视频（虚拟人）服务包括 Anam、bitHuman、HeyGen、Protoface、Simli 和 Tavus。
- 实现方式: 由处理器组成的异步流水线，通过 Daily WebRTC、WebSocket 或电话等传输层交换音频、视频、文本与控制帧；Flows 负责描述对话状态与转移。
- 参数: ~17.4k GitHub stars (Nov 2026) · v1.0.0 on 2026-04-14 · v1.17.0 on 2026-11-22 · Deepgram acquisition of Daily announced 2026-10-29
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=tAQW319_h-s
- 图片: https://opengraph.githubassets.com/1/pipecat-ai/pipecat
- 项目主页: https://docs.pipecat.ai/getting-started/introduction
- API 文档: https://docs.pipecat.ai
- 代码: https://github.com/pipecat-ai/pipecat

#### LiveKit Agents — LiveKit (2023-11)
- 类型: 开源工具 · 时序: 全双工 · 获取方式: 开源权重 / 代码, 公开 API
- 输入: 语音与音频, 视频, 文字提示 → 输出: 语音 / 声音, 对话 / 文本, 虚拟人（脸 / 身体）
- 核心想法: 这套底层管线让研究者可以更换虚拟人的声音、模型或形象，同时保持同样的房间、日志与时序行为。
- 内容: 开源的实时语音、视频与物理 AI 智能体框架，智能体以参与者身份加入 LiveKit WebRTC 房间。它把语音识别、大语言模型、语音合成（或语音到语音模型）以及虚拟人服务串进同一会话，并提供话轮检测、打断处理、电话接入与评测工具；1.0 版于 2025-04-10 发布，1.8.13 版于 2026-11-18 发布，LiveKit Cloud 负责托管部署。Turn Detector v1.1（2026-11-20）在听音频之外还会读取智能体的上一句话，按 LiveKit 自己的 eot-bench，在相同误打断率下比 v1 提前 15–34% 判定话轮结束；开放权重的 v1.1-mini 可在 CPU 上运行。截至 2026 年 10 月，它为 16 家实时虚拟人服务（Anam、Avatario、AvatarTalk、Beyond Presence、bitHuman、D-ID、Keyframe、LemonSlice、LiveAvatar、Protoface、Runway、Simli、Spatius、Synthesia、Tavus、TruGen）提供插件，虚拟人作为独立的房间参与者，由智能体的音频驱动。
- 实现方式: Python 与 Node.js 工作进程通过 WebRTC 连接 LiveKit 媒体服务器；每段对话由插件流水线（语音识别、大语言模型、语音合成、语音活动检测与 Transformer 话轮检测模型）或实时模型处理。
- 参数: ~15.3k GitHub stars (Nov 2026) · 1.0 on 2025-04-10 · 1.8.13 on 2026-11-18 · Turn Detector v1.1 on 2026-11-20
- 能力维度: 时间响应性, 实验控制
- 视频: https://www.youtube.com/watch?v=OZG0oZKctgw
- 图片: https://livekit.com/opengraph-image.png?opengraph-image.10qgazecccxaz.png
- 项目主页: https://docs.livekit.io/agents/
- API 文档: https://docs.livekit.io/agents/
- 代码: https://github.com/livekit/agents

### 引擎、运行时与查看器

把生成内容呈现给人的游戏引擎、WebXR 与泼溅渲染器。

#### Blender 5.3 原生高斯泼溅（Blender 5.3 native Gaussian splats） — Blender Foundation (2026-11-10)
- 类型: 开源工具 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 把扫描或生成的泼溅世界放进默认的免费三维工具，可与网格、灯光和摄像机组合来制作实验刺激，无需自写代码。
- 内容: Blender 5.3 可原生导入 PLY、SPZ（最高第 4 版）、USD 和 glTF 格式的三维高斯泼溅，并在 Workbench、EEVEE 和 Cycles 中渲染；在 Cycles 中，泼溅会出现在反射和间接光照里。目前还不支持导出，发布说明也称其性能和重新打光功能仍较初步。
- 实现方式: 泼溅被存为新的点云类型，带有缩放、旋转与辐射（颜色、不透明度、球谐）属性；EEVEE 和 Workbench 用抖动透明度栅格化，Cycles 沿光线寻找不透明度最大的点进行追踪；几何节点新增“导入 SPZ”和“设置点云类型”节点。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=pvUy69I_Xuk
- 项目主页: https://developer.blender.org/docs/release_notes/5.3/
- 代码: https://projects.blender.org/blender/blender

#### UEFN 与虚幻引擎 5.9 高斯泼溅导入（实验性）（Gaussian splat import in UEFN and Unreal Engine 5.9 (experimental)） — Epic Games (2026-11-03)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 真实地点的扫描如今可以直接拖进覆盖手机和游戏机的游戏引擎，让交互情境中的照片级场景变成一步拖放操作。
- 内容: Epic 在 Fortnite 虚幻编辑器（UEFN 43.00，2026-11-03）中加入实验性的高斯泼溅导入，PLY 与 SPZ 扫描可在包括移动端在内的所有 UEFN 平台上原生渲染；同一功能（含 Niagara 集成）也列入了虚幻引擎 5.9 MegaJam 预览版（2026-11-09）的路线图。此前虚幻引擎只能依靠第三方泼溅插件。
- 实现方式: 引擎内置的高斯泼溅插件从内容浏览器导入 PLY/SPZ 资产，并以原生优化管线渲染；泼溅可由虚幻引擎的粒子与特效系统 Niagara 驱动。
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=V88H3VgCp4g
- 图片: https://framerusercontent.com/images/jJd1vGrfMFpERFa4aXKcCtEhJA.png?width=1920&height=1080
- 项目主页: https://dev.epicgames.com/documentation/fortnite/43-00-fortnite-ecosystem-updates-and-release-notes?lang=en-US

#### Playground（含 Unity Spark）（Playground (with Unity Spark)） — 谷歌, Unity (2026-10-07)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示 → 输出: 三维场景 / 世界, 智能体行为与动作
- 核心想法: 从提示词到可玩游戏，发布与排行榜一并内置；这正是研究者快速制作任务变体所需的创作循环，但产出的是轻量浏览器游戏，而不是沉浸式场景。
- 内容: Google 推出的实验性浏览器平台，2026-10-07 起向 18 岁以上用户开放：用文字描述一款游戏即可立刻试玩，想改物理、规则、角色或环境也只需开口，完成后可以发布到社区画廊，带排行榜，部分类型还支持多人游戏。Google 与 Unity 同日宣布，Unity 的零代码游戏制作工具 Unity Spark（基于 Asset Store 美术资源与网页编辑器）将在 2026 年晚些时候接入 Playground；截至 2026 年 10 月，Spark 只开放了候补名单。
- 实现方式: 通过对话界面，由 Google 未具名的 AI 模型根据提示生成并修改游戏；Play Games 账号提供身份与排行榜，Unity Spark 计划补上 Unity 的运行时与美术师制作的资源。
- 参数: browser-based · 18+ · text-prompt creation · leaderboards, multiplayer in select genres · Unity Spark: waitlist, later in 2026
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=Dxvrvfyicp0
- 图片: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/THUMBNAIL_BLOG.width-1300.png https://cdn.sanity.io/images/fuvbjjlp/production/2d99684e1ccd449afd498dbf61024c79f5ce48d5-1920x1080.png
- 项目主页: https://blog.google/innovation-and-ai/technology/ai/playground-experimental-gaming-platform/

#### Roblox Build 与 AI 创作工具（Roblox Build and AI creation tools） — Roblox (2026-09-11)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示, 图像 → 输出: 三维场景 / 世界, 网格 / 三维资产, 智能体行为与动作
- 核心想法: 在一个每季度 290 亿小时游玩时长的平台上用提示词做游戏，意味着生成的情境能大规模触达玩家：它既是工具，也是招募被试、提升生态效度的渠道。
- 内容: 在 RDC 2026（2026-09-11）上，Roblox 介绍了建在引擎之上的“AI 创作层”：Build 是 Roblox 应用里的一个标签页，任何人都能用提示词做游戏（新西兰内测期间已发布约 9,000 款，现扩展到塞尔维亚和新加坡）；Scene Generator 将于 2026 年晚些时候推出，可把文字提示加参考图变成可在 Studio 中继续编辑的功能性布局。它们与 Studio 的 Assistant 以及开源的 Cube 3D 模型并列。
- 实现方式: 大语言模型智能体与生成式三维模型（Cube）很可能在 Roblox 引擎与云服务中生成 Luau 脚本、资源与布局；游戏可即时发布到 Roblox 的多人在线基础设施上。
- 参数: Build alpha: ~9,000 games by 2026-09-01; 71% of Build creators had never used Studio · Scene Generator: later 2026
- 能力维度: 创作可及性, 共创与能动性
- 视频: https://www.youtube.com/watch?v=AD3I2Vw7l5M
- 图片: https://cms-media.roblox.com/assets/ced9560d-5aa5-42d3-b5d8-8e70abeac00c.png
- 项目主页: https://corp.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play

#### DLSS 5（3D 引导神经渲染）（DLSS 5 (3D-Guided Neural Rendering)） — 英伟达 (2026-03)
- 类型: 产品 / 应用 · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 视频, 场景规格、代码与规则 → 输出: 交互式帧流
- 核心想法: 让生成模型只改变画面的观感，而所有必须保持一致的东西都归引擎管；这正是世界模拟系统在“状态”与“像素”之间的分工。
- 内容: 游戏渲染管线中的一个生成式最终环节：一个紧凑的网络读取引擎渲染出的每一帧及其运动矢量、材质与光照缓冲，为画面加上照片级的光照与材质细节（皮肤次表面散射、穿过头发与树叶的光），而几何、角色身份与游戏状态仍由引擎决定。2026 年 3 月在 GTC 上发布，2026 年 9 月 1 日随《NBA 2K27》在 RTX 50 系列显卡和 GeForce NOW 上推出，开发者可以调节强度并按物体设置遮罩。
- 实现方式: 一个“一帧进、一帧出”的神经渲染器，在 GPU 的 Tensor Core 上确定性地运行，以引擎提供的颜色、反照率、法线、光照缓冲与运动矢量为条件，保证时间上的稳定；通过 NVIDIA Streamline 与 Unreal Engine 5 插件集成，可选择不同模型，调节结构与色调强度，并使用语义或引擎级遮罩。NVIDIA 称 2026 年 10 月的模型约 1.18 亿参数，比发布时快 10 倍。
- 参数: one frame in, one frame out · up to 4K on one RTX 50 GPU · ~118M parameters (October 2026 model) · first game NBA 2K27 (2026-09-01)
- 能力维度: 感知真实感, 实验控制, 时间响应性
- 视频: https://www.youtube.com/watch?v=58FagrSqC4M
- 图片: https://www.nvidia.com/content/dam/en-zz/nvidiaweb/geforce/news/dlss-5-3d-guided-neural-rendering/nvidia-dlss-5-3d-guided-neural-rendering-available-now-in-nba-2k27-ogimage.jpg
- 项目主页: https://www.nvidia.com/en-us/geforce/news/dlss-5-3d-guided-neural-rendering/

#### glTF 高斯泼溅扩展（KHR_gaussian_splatting）（glTF Gaussian Splatting extension (KHR_gaussian_splatting)） — The Khronos Group (2026-02-03)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 高斯泼溅 / 辐射场
- 核心想法: 有了共享的文件格式，生成的世界才能原封不动地从生成它的模型，转到运行研究的任意引擎中。
- 内容: Khronos 的一项扩展，把三维高斯泼溅（位置、旋转、缩放、不透明度与球谐颜色）存为 glTF 2.0 网格图元，为引擎与查看器提供共同的基础格式。Khronos 于 2026-02-03 发布候选版本征求业界意见；截至 2026 年 10 月，规范已标记为完成并获批准，压缩则留给后续扩展。
- 实现方式: 在 glTF 网格图元上为高斯参数增加逐点属性，并规定渲染模型，使泼溅场景可以沿用标准 glTF 工具链。
- 参数: release candidate 2026-02-03 · ratified (status as of Oct 2026) · glTF 2.0 · uncompressed baseline
- 能力维度: 实验控制, 创作可及性
- 视频: https://www.youtube.com/watch?v=EEFIxtBRRBo
- 图片: https://www.khronos.org/assets/uploads/apis/gltf-Square.png
- 项目主页: https://www.khronos.org/news/press/gltf-gaussian-splatting-press-release
- 代码: https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_gaussian_splatting

#### Immersive Web SDK（沉浸式网页 SDK）（Immersive Web SDK (IWSDK)） — Meta (2025)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则, 身体、面部与视线追踪 → 输出: 三维场景 / 世界
- 核心想法: XR 场景可由智能体直接操作，意味着大语言模型不仅能为研究环境写代码，还能从头到尾搭建并测试它。
- 内容: Meta 基于 Three.js 的开源 WebXR 应用框架：实体组件运行时，内置抓取交互、移动、空间音频、物理、场景理解与类 HTML 语法的空间界面，并配有 Spatial Editor。截至 2026 年 10 月，其官网称之为“AI 原生”：编程智能体可以截图、发送手柄输入、检查正在运行的 XR 场景并调试。
- 实现方式: 实体组件架构之下的 Three.js 渲染器，用 UIKitML 编写空间界面，并提供供智能体检查场景、模拟输入的工具接口。
- 参数: v1.0.1 · Three.js-based · Spatial Editor
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=d1PwLkvgP7A
- 图片: https://opengraph.githubassets.com/1/facebook/immersive-web-sdk
- 项目主页: https://iwsdk.dev/
- 代码: https://github.com/facebook/immersive-web-sdk

#### Unity AI 工具（Unity AI tools (Unity AI)） — Unity (2025-08)
- 类型: 平台 / API · 时序: 回合制 · 获取方式: 产品 / 应用, 候补 / 抢先体验
- 输入: 文字提示, 图像, 场景规格、代码与规则 → 输出: 三维场景 / 世界, 网格 / 三维资产
- 核心想法: 当智能体可以直接修改场景图时，情境脚本与它的三维实现就能在同一段对话中一起修改。
- 内容: Unity 为自家引擎提供的 AI 工具：能读取当前场景并执行编辑器操作的智能体助手、AI 网关、MCP 服务器与命令行工具，以及面向 Claude Code、Codex 和 Grok 的官方插件。Unity AI 公开测试于 2026-05-04 向所有 Unity 6 及以上版本开发者开放；此后 Unity 不再使用“Unity AI”这一品牌名，并于 2026-10-07 与 Google 共同宣布无需写代码、用提示词做游戏的 Unity Spark，将在 2026 年晚些时候接入 Google 的 Playground（截至 2026 年 10 月仅开放候补名单）。2026-07-21 公布的 Unity 7 将为编程智能体提供免费的 MCP 服务器，计划 2026 年 12 月进入测试，2027 年第一季度正式发布。
- 实现方式: 一个掌握 Unity 专用工具与项目上下文（场景层级、组件、资源）的大语言模型智能体发出编辑器指令；外部智能体通过 Unity CLI 以 MCP 接入。
- 参数: Unity 6+ · CLI, MCP server and plugins free · in-editor assistant in Pro / Enterprise / Industry, $10/month for Personal after trial · open beta 2026-05-04
- 能力维度: 创作可及性
- 视频: https://www.youtube.com/watch?v=pHRZm2BwNQc
- 图片: https://cdn.sanity.io/images/fuvbjjlp/production/b55d23a7301a66deab7adb111442c13cb6510919-3840x2160.png
- 项目主页: https://unity.com/products/ai

#### NVIDIA Omniverse NuRec 神经重建（NVIDIA Omniverse NuRec） — 英伟达 (2025-06)
- 类型: 平台 / API · 时序: 预先生成 · 获取方式: 产品 / 应用
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 从真实地点到可控仿真的一条路径：把场地重建一次，再让生成模型改变条件，而几何结构保持不变。
- 内容: NVIDIA 面向 Omniverse 的神经重建库：把相机与激光雷达采集的数据重建为以 OpenUSD 打包的三维高斯泼溅场景，并在仿真器（Isaac Sim、CARLA、AlpaSim）中渲染。NVIDIA 还把 NuRec 与 Cosmos 世界模型配合使用，为重建场景生成各种变化。
- 实现方式: 从多传感器记录中进行高斯泼溅重建（据 NVIDIA 介绍基于开源 gsplat），并通过 NCore 数据标准连同轨迹导出为 OpenUSD。
- 参数: OpenUSD output · camera + lidar input · integrations: Isaac Sim, CARLA, AlpaSim
- 能力维度: 感知真实感, 情境可达性, 实验控制
- 视频: https://www.youtube.com/watch?v=e3dfXj6ATA0
- 项目主页: https://developer.nvidia.com/omniverse/nurec

#### Android XR SDK (Jetpack XR) — 谷歌 (2024-12-12)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 候补 / 抢先体验
- 输入: 身体、面部与视线追踪, 透视画面与实时环境, 语音与音频 → 输出: 三维场景 / 世界
- 核心想法: 同一套 Android 工具链覆盖头显与眼镜，研究应用可以从完全沉浸一路延伸到抬头显示的叠加界面。
- 内容: Google 面向 Android XR 应用的 SDK，覆盖头显（Galaxy XR）、有线 XR 眼镜（XREAL AURA）与 AI 眼镜：包括 Jetpack Compose for XR、SceneCore、ARCore for Jetpack XR（带语义标签的平面与物体追踪），以及 Unity、OpenXR 与 WebXR 的开发路径。截至 2026 年 10 月，它处于开发者预览第 4 版。
- 实现方式: 基于 OpenXR 感知栈的 Kotlin Jetpack 库，设备上的应用还可调用 Gemini API。
- 参数: Developer Preview 4 (2026) · targets Galaxy XR, XREAL AURA, AI glasses · Unity / OpenXR / WebXR
- 能力维度: 创作可及性, 情境可达性
- 视频: https://www.youtube.com/watch?v=otzSN5pSNZk
- 项目主页: https://developer.android.com/develop/xr
- API 文档: https://developer.android.com/develop/xr/jetpack-xr-sdk

#### Meta Spatial SDK — Meta (2024-09-25)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 透视画面与实时环境, 场景规格、代码与规则 → 输出: 三维场景 / 世界
- 核心想法: 把开发一款混合现实研究应用的成本降到与 Android 应用相当，还能访问头显摄像头，让 AI 读取被试所处的环境。
- 内容: Meta 推出的 Kotlin / Android 框架，无需游戏引擎即可开发 Quest 上的 Horizon OS 应用：在一个实体组件运行时中整合二维 Android 面板、三维 glTF 内容、混合现实场景理解与透视摄像头访问，并配有桌面端 Spatial Editor。移动开发者可以借此为现有应用加入混合现实功能，包括读取透视摄像头画面的 AI。
- 实现方式: 实体组件系统场景图，配合基于物理的渲染器、Android Activity 生命周期以及 Horizon OS 混合现实 API（场景、锚点、透视摄像头）。
- 参数: Kotlin / Android · Quest 3 and 3S · Spatial Editor · announced 2024-09-25
- 能力维度: 创作可及性, 情境可达性
- 视频: https://www.youtube.com/watch?v=6aKbrPp09jo
- 图片: https://opengraph.githubassets.com/1/meta-quest/Meta-Spatial-SDK-Samples
- 项目主页: https://github.com/meta-quest/Meta-Spatial-SDK-Samples
- 代码: https://github.com/meta-quest/Meta-Spatial-SDK-Samples

#### Unreal Engine 5 — Epic Games (2022-04-05)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 产品 / 应用
- 输入: 场景规格、代码与规则, 视频 → 输出: 三维场景 / 世界, 虚拟人（脸 / 身体）, 动作 / 动画
- 核心想法: 为生成内容提供照片级、可确定复现的运行环境：生成层可以放在 MetaHuman 与脚本里，时序与日志则由引擎精确保证。
- 内容: Epic 的实时引擎，许多高保真 VR 研究与虚拟制片舞台都用它，具备 Nanite 几何、Lumen 光照与 MetaHuman 数字人。Unreal Engine 5.8（2026-06-17）加入了可生成数百人群的 MetaHuman Collections、用网络摄像头即可完成的全身无标记 MetaHuman 动捕、以 MIT 许可开源的 OpenRigLogic，以及一个实验性 MCP 插件，让任意大语言模型都能查看并操控编辑器。Unreal Engine 5.9 MegaJam 预览版（2026-11-09）被 Epic 称为第一个主要靠智能体工作流构建的版本，加入了实验性的 Unreal Canvas（网页端和编辑器内都可用的工作区，用用户自己的模型 API 密钥，根据提示词、参考图或当前场景生成图像、视频和网格）、供编程智能体使用的编辑器内 Unreal Assistant 面板，以及实验性的浏览器构建。
- 实现方式: C++ 引擎，配有 Blueprint 可视化脚本；Nanite 虚拟化几何与 Lumen 全局光照实时渲染，MetaHuman 工具为扫描或生成的角色绑定骨骼并驱动动画。
- 参数: UE 5.0 released 2022-04-05 · UE 5.8 released 2026-06-17 · UE 5.9 MegaJam Preview 2026-11-09 · free, 5% royalty above $1M gross for games
- 能力维度: 感知真实感, 创作可及性, 实验控制
- 视频: https://www.youtube.com/watch?v=ExFF5gXVhDU
- 图片: https://cms-assets.unrealengine.com/AiKUh5PQCTaOFnmJDZJBfz/resize=width:1200/cmqhyducc6qq007n7n99x5sjf
- 项目主页: https://www.unrealengine.com/en-US/news/unreal-engine-5-8-is-now-available

#### WebXR 设备 API（WebXR Device API） — W3C Immersive Web Working Group (2019)
- 类型: 平台 / API · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 身体、面部与视线追踪, 透视画面与实时环境, 键盘与手柄动作 → 输出: 三维场景 / 世界, 360° / 立体视频
- 核心想法: 生成场景门槛最低的交付方式：一个能在头显中打开的网址，这也让远程与大样本 XR 研究变得可行。
- 内容: W3C 的网页标准，让网页可以在头显和手机上开启沉浸式 VR 与 AR 会话，提供位姿追踪、手柄与手势输入，以及用于命中测试、锚点和深度的 AR 模块。Chromium 系浏览器（包括 Meta Quest 浏览器与 Android XR 上的 Chrome）以及 visionOS 上的 Safari 都已实现；核心规范为 W3C 候选推荐草案，最新版本日期为 2026-06-09。
- 实现方式: 一个 JavaScript API，逐帧提供观察者与输入设备的位姿，以及可供渲染的 XR 兼容 WebGL / WebGPU 图层；功能模块补充 AR 能力。
- 参数: W3C Candidate Recommendation Draft (2026-06-09) · editors from Google and Meta
- 能力维度: 情境可达性, 创作可及性
- 视频: https://www.youtube.com/watch?v=C3XDHjam-eI
- 图片: https://opengraph.githubassets.com/1/immersive-web/webxr
- 项目主页: https://www.w3.org/TR/webxr/
- API 文档: https://www.w3.org/TR/webxr/
- 代码: https://github.com/immersive-web/webxr

#### PlayCanvas Engine — PlayCanvas (2014)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 高斯泼溅 / 辐射场, 三维场景 / 世界
- 核心想法: 生成的世界可以以链接形式交付：被试在电脑或头显浏览器中直接打开泼溅场景，无需安装任何东西。
- 内容: 以 MIT 许可开源的网页图形运行时（WebGL、WebGPU、WebXR、glTF），已成为浏览器中渲染高斯泼溅的主要引擎之一；隶属 Snap 的 PlayCanvas 还开发了 SuperSplat 编辑器。引擎 2.20 版（2026 年 6 月）加入了泼溅重打光、软阴影与景深、数十亿泼溅点场景的流式加载，以及基于 WebGPU 的 WebXR。
- 实现方式: JavaScript / TypeScript 引擎，采用实体组件系统，带有在 GPU 上排序并光栅化高斯的泼溅渲染器，并支持 WebXR 会话。
- 参数: MIT · ~17k GitHub stars (Oct 2026) · v2.20 (2026-06) · billions of splats via streaming (PlayCanvas claim)
- 能力维度: 感知真实感, 创作可及性
- 视频: https://www.youtube.com/watch?v=gsLkNo-PBF4
- 图片: https://playcanvas.com/assets/images/og/playcanvas.png
- 项目主页: https://playcanvas.com
- 代码: https://github.com/playcanvas/engine

#### Babylon.js — 微软 (2013)
- 类型: 开源工具 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 场景规格、代码与规则 → 输出: 三维场景 / 世界, 高斯泼溅 / 辐射场
- 核心想法: 另一款成熟的开源网页引擎，可交付泼溅与 WebXR 内容；当研究需要在浏览器中呈现三维内容、又不想绑定单一厂商时很有用。
- 内容: 微软以 Apache-2.0 许可开源的网页 JavaScript 渲染与游戏引擎，支持 WebXR、WebGPU 与高斯泼溅。Babylon.js 9.0 于 2026-03-26 发布。
- 实现方式: TypeScript 引擎，带节点式材质编辑器、物理、WebXR 体验辅助工具与泼溅渲染器，运行于 WebGL2 或 WebGPU。
- 参数: Apache-2.0 · ~26k GitHub stars (Oct 2026) · v9.0 (2026-03-26)
- 能力维度: 创作可及性, 感知真实感
- 视频: https://www.youtube.com/watch?v=Th9mD_D5DrQ
- 图片: https://www.babylonjs.com/assets/videos/newGaussianSplat.jpg
- 项目主页: https://www.babylonjs.com
- API 文档: https://doc.babylonjs.com
- 代码: https://github.com/BabylonJS/Babylon.js

### 头显、眼镜与显示设备

生成世界最终运行的硬件。

#### PICO Space Pro — 字节跳动 PICO (2026-12-02)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 360° / 立体视频, 三维场景 / 世界
- 核心想法: 价格低于 Apple Vision Pro、单眼接近 4K 的轻量头显，让能高保真呈现生成与实拍场景的设备多了一种选择；代价是外接主机和大约两小时的续航。
- 内容: 字节跳动旗下 PICO 的混合现实头显，在 9 月发布会取消之后，于 2026 年 12 月 2 日在中国发售：头显本体重 264 克，配两块单眼 3840 × 3552 的 Micro-OLED 屏、彩色透视以及眼动、手部和面部追踪，通过线缆连接一个容纳处理器和电池的 390 克主机。256 GB 版售价 15,999 元，512 GB 版 17,499 元，企业版 25,000 元起；计划 2027 年在海外发售。
- 实现方式: 分体式设计：显示屏、Pancake 光学、六个追踪摄像头、深度传感器和四个眼动摄像头在头显内，骁龙处理器、16 GB 内存和 7000 mAh 电池放在有线连接的主机里；默认用眼睛和双手操作，可选配手柄。
- 参数: 264 g headset + 390 g puck · 2 × 1.35-inch micro-OLED, 3,840 × 3,552 per eye, 3,875 PPI, 90 Hz · 105° × 85° field of view · 16 GB RAM · 2–2.5 h battery · ¥15,999 / ¥17,499
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.youtube.com/watch?v=QihUhbDRV0M
- 图片: https://i0.wp.com/roadtovr.com/wp-content/uploads/2026/12/pico-space-pro-lifestyle.jpg?fit=1800%2C1200&quality=89&ssl=1
- 项目主页: https://roadtovr.com/pico-space-pro-launch-date-specs-price/

#### Meta VR 眼镜（Meta VR Glasses） — Meta (2026-09-23)
- 类型: 设备 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频, 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 360° / 立体视频, 三维场景 / 世界, 虚拟人（脸 / 身体）
- 核心想法: 把 VR 的重量降到能戴着看完一整部电影、撑过一次长时间体验的程度；对于更长的生成情境，这一点和分辨率同样重要。不过在 2027 年春季之前，它还只是发布，实验室还用不上。
- 内容: Meta 做成眼镜形态的 VR 设备，于 2026-09-23 的 Connect 大会发布：戴在脸上的部分约 100 克，计算、电池与存储放在通过光纤连接的口袋计算盒里；配备 5K Micro-OLED 显示屏（每度 37 像素）、彩色透视，以及眼动、手势与语音操控，Meta 的 AI 智能体直接集成在操作系统中。现有 Quest 应用可以在上面运行，它还新增了照片级真实的“全息影像”视频通话，将于 2027 年春季以 1,299.99 美元开售。
- 实现方式: 分体式设计：眼镜部分只放传感器、Micro-OLED 屏幕与定制的折叠光路（pancake）镜片，经连线接驳的计算盒搭载高通骁龙 Reality Elite，负责计算并内置电池，Meta 称可连续播放视频最长三小时。
- 参数: ~100 g glasses + tethered puck · 5K micro-OLED · 37 ppd · Snapdragon Reality Elite · up to 3 h media playback · $1,299.99 · on sale spring 2027
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.youtube.com/watch?v=xyD_bmMy5nQ
- 图片: https://about.fb.com/wp-content/uploads/2026/09/Introducing-Meta-VR-Glasses_-A-Cinema-Courtside-Seat-and-Workspace-in-Just-100-GramsIntroducing-Meta-VR-Glasses_-A-Cinema-Courtside-Seat-and-Workspace-in-Just-100-Grams_social.jpg?w=1200
- 项目主页: https://about.fb.com/news/2026/09/introducing-meta-vr-glasses-3d-movies-immersive-live-sports-100-grams/

#### Steam Frame — Valve (2025-11-12)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 键盘与手柄动作 → 输出: 三维场景 / 世界, 人工制作的 VR 情境
- 核心想法: 无线 PC 串流让头显可以显示由台式机 GPU 生成的世界；在实时世界模型仍需工作站或数据中心硬件的阶段，这一点很重要。
- 内容: Valve 的一体式、以串流为主的 VR 头显，2025-11-12 发布，2026 年 9 月开售（256 GB 版 1,059 美元，1 TB 版 1,299 美元）。它在骁龙 8 Gen 3 上运行 SteamOS，并通过眼动追踪注视点串流无线传输 PC VR 画面；它本身不带生成式功能，但能把 PC 渲染的世界送到无线头显上。
- 实现方式: 骁龙 8 Gen 3 与 16 GB LPDDR5X 内存，单眼 2160×2160 LCD，由内向外追踪与眼动追踪，并配有专用无线适配器用于 PC 串流。
- 参数: 2160×2160 LCD per eye · 72–144 Hz · Snapdragon 8 Gen 3 · 16 GB · $1,059 / $1,299
- 能力维度: 感知真实感
- 视频: https://www.youtube.com/watch?v=OmKrKTwtukE
- 图片: https://clan.fastly.steamstatic.com/images/45479024/41ac1feaa13a1396844a31be91beb068eb2e509f.jpg
- 项目主页: https://store.steampowered.com/sale/steamframe

#### Samsung Galaxy XR — 三星, 谷歌 (2025-10-21)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 三维场景 / 世界, 360° / 立体视频
- 核心想法: 首款由操作系统默认把平面媒体生成为空间内容的大众市场头显。
- 内容: 首款 Android XR 头显，由三星与 Google、高通合作打造，2025-10-21 上市，售价 1,799.99 美元。它内置能看到佩戴者所见画面的多模态助手 Gemini、把二维照片和视频转成三维的媒体自动空间化功能，以及沉浸式 Google 地图。
- 实现方式: 骁龙 XR2+ Gen 2，配 micro-OLED 显示屏、眼动与手势追踪，以及外置电池。
- 参数: Snapdragon XR2+ Gen 2 · micro-OLED, 3,552×3,840 per eye · $1,799.99 · launched 2025-10-21 (US, Korea)
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.youtube.com/watch?v=MPwZscUoly4
- 项目主页: https://www.samsung.com/us/xr/galaxy-xr/galaxy-xr/
- API 文档: https://developer.android.com/develop/xr

#### Apple Vision Pro (M5) — 苹果 (2025-10-15)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 语音与音频, 透视画面与实时环境 → 输出: 360° / 立体视频, 三维场景 / 世界, 虚拟人（脸 / 身体）
- 核心想法: 展示生成场景与视频保真度最高的主流设备，内置眼动与手势追踪，但价格限制了实验室的采购数量。
- 内容: Apple 的混合现实头显，2025-10-15 升级为 M5 芯片，刷新率最高 120 Hz，配 Dual Knit 头带，售价 3,499 美元。在生成内容方面，它搭载 visionOS 26 的空间场景（用生成式深度让二维照片可被探索）、用于视频通话的 Persona、180° / 360° 与广角视频播放，以及 Apple Immersive 视频。在 2026-06-08 的 WWDC 上预览、于 2026 年秋季推出的 visionOS 27，可以把全景照片变成空间场景并用作环境（Environments）。
- 实现方式: 双 micro-OLED 显示屏（共 2,300 万像素），由 M5 与 R1 传感芯片驱动，支持眼动、手势与空间追踪。
- 参数: M5 + R1 · micro-OLED, 23M pixels total · up to 120 Hz · $3,499 · on sale 2025-10-22
- 能力维度: 感知真实感, 情境可达性
- 视频: https://www.apple.com/newsroom/videos/2025/autoplay/10/apple-vision-pro-immersive-experience/large_2x.mp4
- 图片: https://www.apple.com/newsroom/images/2025/10/apple-vision-pro-upgraded-with-the-m5-chip-and-dual-knit-band/tile/Apple-Vision-Pro-hero-251015-lp.jpg.og.jpg?202608191813
- 项目主页: https://www.apple.com/newsroom/2025/10/apple-vision-pro-upgraded-with-the-m5-chip-and-dual-knit-band/
- API 文档: https://developer.apple.com/visionos/

#### Meta Ray-Ban Display — Meta (2025-09-17)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 语音与音频, 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 对话 / 文本, 图像 / 全景图
- 核心想法: 在日常活动中显示生成文字与图像的抬头通道：它不是沉浸式显示，却随时可用。
- 内容: Meta 首款内置显示屏的消费级眼镜：Ray-Ban 镜框中带一块单眼全彩镜片内显示，由 Meta Neural Band 肌电腕带操控，售价 799 美元。在生成内容方面，它可以在佩戴者视野中显示带图像的 Meta AI 回答、实时字幕与翻译，以及导航。2026-09-23 的 Connect 大会上，Meta 开放了线上订购，新增英国、加拿大、法国、意大利与德国市场，并推出抢先体验的“Hologram”：在 WhatsApp 通话中用语音驱动佩戴者照片级真实的面部形象。
- 实现方式: 右侧镜片内置投影与波导，镜框上有摄像头与麦克风，腕带通过表面肌电解码手指手势。
- 参数: monocular in-lens display, 600×600 px · $799 incl. Neural Band · US launch 2025-09-30
- 能力维度: 情境可达性, 时间响应性
- 视频: https://www.youtube.com/watch?v=hrj4NQuE93M
- 图片: https://about.fb.com/wp-content/uploads/2025/09/Meta-Ray-Ban-Display_Social-Share.jpg?w=1200
- 项目主页: https://about.fb.com/news/2025/09/meta-ray-ban-display-ai-glasses-emg-wristband/

#### SPECS（Snap 消费级 AR 眼镜）（SPECS (Snap consumer AR glasses)） — Snap Inc. (2025-06-10)
- 类型: 设备 · 获取方式: 候补 / 抢先体验
- 输入: 语音与音频, 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 三维场景 / 世界, 对话 / 文本
- 核心想法: 无需连线的 AR 眼镜，把生成内容放进佩戴者的真实环境；出品方已经在手机端大规模运行生成式滤镜。
- 内容: Snap 面向消费者的一体式光学透视 AR 眼镜，2025-06-10 宣布将于 2026 年推出，2026-06-16 在 AWE 上开放预订（2,195 美元），并在 2026-09-16 的 SPECS 发布会上正式亮相（带蜂窝网络充电盒套装 2,395 美元），2026 年秋季晚些时候在美国、英国和法国发货。它运行 SPECS OS 与 Lens Studio 开发的应用（包括生成式 AI 滤镜），并搭载横跨 iPhone、Mac 与眼镜的预判式 AI 服务 SPECS Intelligence。
- 实现方式: 计算单元集成在眼镜上，无需外接计算盒，采用光学透视波导显示，支持手势与语音输入；以 Lens Studio 为创作工具，并调用云端 AI 服务。
- 参数: 51° FOV · pre-order $2,195 (from 2026-06-16) · ships fall 2026 (US, UK, France) · standalone, no puck
- 能力维度: 情境可达性, 反应性
- 视频: https://www.youtube.com/watch?v=_RHEDU7neds
- 项目主页: https://investor.snap.com/news/news-details/2026/SPECS-Make-Computing-More-Human-with-New-Experiences-Partnerships-and-SPECS-Intelligence/default.aspx
- API 文档: https://developers.snap.com/spectacles/home

#### XREAL AURA — XREAL, 谷歌 (2025-05-20)
- 类型: 设备 · 获取方式: 候补 / 抢先体验
- 输入: 身体、面部与视线追踪, 透视画面与实时环境, 语音与音频 → 输出: 三维场景 / 世界, 360° / 立体视频
- 核心想法: 把完整的 Android XR 应用带到眼镜级重量的硬件上，让混合现实刺激能以人们愿意在公共场合佩戴的形态走出实验室。
- 内容: 与 Google 合作开发的光学透视 Android XR 眼镜（原名 Project Aura），配骁龙计算盒，并由 Gemini 提供辅助。截至 2026 年 10 月处于预约阶段，预计 2026 年秋季在美国、加拿大、日本和韩国上市，标价 1,279 美元（12 GB / 256 GB）或 1,499 美元（16 GB / 512 GB）。
- 实现方式: 骁龙（Reality Elite）计算盒加上眼镜内的 X1S 空间协处理器，驱动 70° 光学透视显示。
- 参数: 70° FOV · Sony micro-OLED 1920×1200 per eye · 95 g · 3 ms motion-to-photon · listed $1,279 / $1,499
- 能力维度: 情境可达性
- 视频: https://www.youtube.com/watch?v=qIQ7Qga61QI
- 图片: https://resource.xreal.com/www-xreal-com/images/aura/AuraPic_Mobile.webp
- 项目主页: https://www.xreal.com/aura
- API 文档: https://developer.android.com/develop/xr

#### PICO 4 Ultra — 字节跳动 PICO (2024-08-20)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 透视画面与实时环境 → 输出: 360° / 立体视频, 三维场景 / 世界
- 核心想法: 一款带深度感知透视的头显，出自同时开发 Seedance 与 SeedRealtime 的公司，因而是字节跳动的生成视频、语音与世界进入头显最直接的路径；2026 年 9 月有媒体报道称字节跳动计划中的实时世界模型面向 PICO，但尚无官方公告。
- 内容: 字节跳动目前的混合现实头显：两颗 3200 万像素摄像头提供彩色透视，配有 iToF 深度传感器，支持拍摄和播放空间视频（也能播放 iPhone 和 Vision Pro 拍摄的空间视频），并提供“AI 生成环境”功能，用于创建自定义的虚拟环境。截至 2026 年 10 月它仍是 PICO 的旗舰；据 Road to VR 报道，PICO 在 2026 年 8 月表示，其后继机型 PICO Space Pro（Project Swan）将推迟到 2026 年第四季度发布。
- 实现方式: 基于骁龙 XR2 Gen 2、12 GB 内存的一体机头显，配有四颗环境追踪摄像头、两颗 3200 万像素彩色透视摄像头和一颗 iToF 深度摄像头，运行 PICO 自研的环境建图算法。
- 参数: Snapdragon XR2 Gen 2 · 12 GB RAM · 2160×2160 per eye · 90 Hz · spatial video 2048×1536 at 60 fps
- 能力维度: 情境可达性, 感知真实感
- 视频: https://www.youtube.com/watch?v=MMLs3ii9_uw
- 项目主页: https://www.picoxr.com/global/products/pico4-ultra

#### Meta Quest 3 / Quest 3S — Meta (2023-06-01)
- 类型: 设备 · 获取方式: 产品 / 应用
- 输入: 身体、面部与视线追踪, 透视画面与实时环境, 键盘与手柄动作 → 输出: 三维场景 / 世界, 人工制作的 VR 情境
- 核心想法: VR 研究默认的交付设备：价格低到可以批量部署，摄像头访问又能让生成内容回应被试所在的真实房间。
- 内容: Meta 的一体式混合现实头显：Quest 3（2023-06-01 发布，2023-10-10 上市，售价 499 美元）与更便宜的 Quest 3S（2024-09-25，起价 299.99 美元），均采用骁龙 XR2 Gen 2 与彩色透视。它们在 VR 研究实验室中使用广泛；Horizon OS 允许应用访问透视摄像头以运行 AI，并支持 Meta 的 Hyperscape 照片级场景采集。
- 实现方式: 骁龙 XR2 Gen 2，具备由内向外追踪、手势追踪与彩色透视；Quest 3 采用 pancake 透镜并配有深度传感器，Quest 3S 采用菲涅耳透镜。
- 参数: Quest 3: 2064×2208 per eye, $499 at launch · Quest 3S: 1832×1920 per eye, from $299.99
- 能力维度: 情境可达性
- 视频: https://www.youtube.com/watch?v=Exu7r2vZpcw
- 项目主页: https://about.fb.com/news/2023/09/meet-meta-quest-3-mixed-reality-headset/

### 数据集与基准

这些模型学习所用的数据，以及比较它们的测试。

#### WorldAtlas：面向世界智能的统一大规模世界生成基准（WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence） — Juanxi Tian (2026-12-17)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 图像, 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流, 平面视频
- 核心想法: 把各类世界生成模型放到同一把尺子上，评的是画面背后的那个世界，而不是单帧好不好看。
- 内容: WorldAtlas 是一个基准和公开排行榜，用同一套任务测试不同类型的世界生成模型：通用视频模型、相机可控视频、3D 与 4D 场景生成，以及交互式世界模型。它考察的是模型的输出是否像同一个持久的世界：物理是否合理、时空是否一致、是否听从相机与动作指令、画质能否保持，以及镜头回来时是否还记得原来的场景。数据包括 5000 个以图像为条件的世界规格、960 个记忆测试输入和 4961 段参考视频，目前已评测 44 个模型及变体，排行榜上有 113 次运行。一项发现是：时长从 30 秒延长到 60 秒时，19 个模型中有 18 个的严格动作准确率下降。由 OpenEnvision 研究社区发起，南洋理工大学的研究者牵头；代码以 MIT 许可开源，数据公开 35%，其余留作排行榜的私有测试。
- 实现方式: 每个测试用例是一份世界规格，由当前观察、下一状态提示和布局组成。指标分为五组：物理合理性、时空一致性、可控性（包括按键动作准确率）、生成质量和记忆（物体恒存，以及重访某处时的还原度）。赛道包括静态世界、动态世界，以及 30 秒和 60 秒的长序列。
- 参数: 5,000 core world specifications · 960 memory inputs · 4,961 reference videos · 44 models and variants, 113 leaderboard runs · 35% public / 65% private split · MIT-licensed code
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2612.29238 (Technical report (arXiv))
- 图片: https://arxiv.org/html/2612.29238v1/teaser.png https://arxiv.org/html/2612.29238v1/WorldAtlas_Overview.png
- 项目主页: https://openenvision.org/WorldAtlas
- 代码: https://github.com/OpenEnvision/WorldAtlas

#### DuplexWorld-Omni：在日常任务上实时评测全双工视听智能体（DuplexWorld-Omni: Live Benchmarking of Full-Duplex Audio-Visual Agents on Everyday Tasks） — Aryan Vijay Bhosale (2026-12-09)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频, 视频 → 输出: 语音 / 声音, 智能体行为与动作
- 核心想法: 检验助手能否在周围场景不断变化时把对话维持下去，结果发现现有系统漏掉了大部分本该看到的东西。
- 内容: 一个把语音助手放进实时全双工通话的基准：助手必须同时看视频流、听、说并调用工具。它包含 360 个三阶段任务，分布在五个模拟环境中（操作桌面电脑、智能家居、Minecraft、为行人在城市街道上引路、车内助手），每个任务都设有音频和视觉线索，助手需要把它们与干扰信息区分开。在九个系统、总计 1,133 小时的实时通话中，表现最好的视听语音系统只在 31.7% 的任务中完成全部三个阶段，对应当响应的视觉线索只响应了 32.6%。由马里兰大学与 Centific 完成，代码和数据已公开。
- 实现方式: 在 τ²-bench 框架上加入流式视频和可交互的模拟环境；由模拟用户通过实时全双工连接呼叫各个系统，按三个阶段的工具使用情况和对三个视听线索的响应来评分。
- 参数: 360 tasks · 5 simulated worlds · 9 systems · 1,133 hours of live evaluation · best full-task completion 31.7%
- 能力维度: 时间响应性, 反应性, 实验控制
- 论文: https://arxiv.org/abs/2612.14354 (arXiv 2026)
- 视频: https://duplexworld.github.io/omni/project_page/xp/sample/pedestrian/main.mp4
- 图片: https://duplexworld.github.io/omni/project_page/xp/poster.webp
- 项目主页: https://duplexworld.github.io/omni/
- 代码: https://github.com/duplexworld/duplexworld-benchmark

#### WBench-Long：从一分钟到一小时的交互世界模型基准（WBench-Long: Benchmarking Interactive World Models from Minute to Hour） — Kaining Ying, 美团 (2026-12-03)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿 → 输出: 交互式帧流
- 核心想法: 测量一个生成的世界能把一个地点记住多久、能持续听从操控多久；结果是十分钟之后，即使最好的模型也大多已经忘了。
- 内容: 复旦大学与美团 LongCat 团队推出的基准，专门测试交互世界模型在长时间体验中的表现：120 个环境中的 840 段第一人称导航，时长从一分钟到一小时。受测的 17 个开源权重模型中，近一半在几分钟内就达到生成上限；最强的模型在 2 分钟内重访同一地点时通过率为 82.52%，超过 10 分钟后只有 19.39%。代码和数据均已公开。
- 实现方式: 所有模型接受同样时长的逆动作脚本，回到起点本身就是一项测试；局部运动估计用来抑制位姿漂移的累积，带门控的重访校验排除静止或崩溃的生成结果，各项指标经过受控失效测试和人工研究的验证。
- 参数: 840 sessions · 120 environments · 1 min to 1 h · 17 open-weight models · best revisit success 82.52% within 2 min, 19.39% beyond 10 min
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2612.05396 (arXiv 2026)
- 视频: https://meituan-longcat.github.io/WBench/long/static/hero.mp4
- 图片: https://meituan-longcat.github.io/WBench/long/static/teaser.png
- 项目主页: https://meituan-longcat.github.io/WBench/long/
- 代码: https://github.com/meituan-longcat/WBench

#### StreamEval：交互式流式视频生成评测基准（StreamEval） — StreamEval Team (2026-10-20)
- 类型: 数据集 / 基准 · 时序: 实时流式 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 语音与音频, 镜头路径 / 位姿 → 输出: 交互式帧流, 虚拟人（脸 / 身体）
- 核心想法: 衡量实时系统能否在被要求的时刻完成请求、并在之后保持下去；首轮结果中最好的世界模型也很难遵循文字请求（世界生成总分最高 33.4 分，满分 100），这对任何需要按时机插入事件的研究都很关键。
- 内容: 一个面向交互式流式视频的开源基准和月度排行榜：300 段时长 15 到 300 秒的脚本化会话，在视频生成过程中不断插入新请求，覆盖数字人对话、数字人表演、世界生成和实时编辑；首轮评测了 37 个系统。
- 实现方式: 每个用例规定初始素材、按时间到达的多模态请求，以及要求发生或保持的状态；十项指标覆盖任务执行、状态一致性、视觉保真度和音画协调。世界生成任务中 MemFlow（33.36 分）、Rolling Forcing、Krea Realtime、HY-World 1.5 WorldPlay 和 HappyOyster 领先；数字人与编辑任务由 Vidu S2 领先（据论文结果）。
- 参数: 5 tasks · 300 cases · 15–300 s sessions · 10 metrics · 37 systems in round 1 · monthly updates
- 能力维度: 时间响应性, 持久性, 实验控制
- 论文: https://arxiv.org/abs/2610.28402 (arXiv 2026)
- 图片: https://raw.githubusercontent.com/StreamEval/StreamEval/main/assets/construction.jpg https://raw.githubusercontent.com/StreamEval/StreamEval/main/assets/statistics.png
- 项目主页: https://streameval.ai/
- 代码: https://github.com/StreamEval/StreamEval

#### AA-3D — Artificial Analysis (2026-10-12)
- 类型: 数据集 / 基准 · 获取方式: 产品 / 应用
- 输入: 文字提示 → 输出: 三维场景 / 世界
- 核心想法: 衡量的是通往生成世界的“写代码”路线：由智能体搭建、显式且可编辑的场景，而不是视频模型输出的像素；排名靠前的模型都很早就开始查看自己场景的渲染图。
- 内容: Artificial Analysis 推出的基准，评测 AI 模型搭建交互式三维场景的能力：每个模型作为智能体在离线沙盒里工作（配有 Blender、Rapier 物理引擎、Python、无头浏览器与 CC0 资源库），最长三小时、250 轮，把一份文字需求变成一个 three.js 网页。招募的评审在同一需求生成的两个场景之间盲选；上线时（v1.0），Claude Sonnet 5.5 以 1,194 Elo 居首，与另外三个 Anthropic 和 OpenAI 模型在统计上并列。
- 实现方式: 55 个需求覆盖地标、机械、自然现象、人体、游戏、太空与故事等领域；智能体编写代码、渲染并查看截图后再修改；人工盲选两两投票拟合为带 95% 置信区间的 Elo 分数，并报告每个场景的成本（0.20–32.08 美元）。
- 参数: 55 briefs · 1,000+ scenes · 20+ models · ≤3 h / 250 turns per scene · output: three.js page · Elo from blind votes
- 能力维度: 创作可及性, 感知真实感
- 视频: https://x.com/ArtificialAnlys/status/2109791341802885209
- 图片: https://artificialanalysiscdn.com/article-assets/2026/aa-3d.jpg
- 项目主页: https://artificialanalysis.ai/articles/aa-3d

#### DyaFDB — Sungnyun Kim (2026-10-06)
- 类型: 数据集 / 基准 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 轮流发言、重叠与打断是两个说话者共同造成的，所以虚拟人必须在会作出反应的对象面前测试；每个模型都会改变对方的表现。
- 内容: DyaFDB 不再让全双工语音模型面对录音或照本宣科的考官，而是让两个模型按分配的角色直接对话，目标或一致或冲突（订会议室、守住秘密），再由外部评审在事后为双方打分。
- 实现方式: 用 80 毫秒步进同步的桥接把两个全双工模型连起来，各自拿到一份私密的角色说明，处在同一情境中；共四类任务（如信息汇集、秘密的攻防），140 个场景、7,560 段录制对话，覆盖 PersonaPlex、MiniCPM-o 与 Raon-SpeechChat 的六种自对与互对组合，由外部评审打分。场景、角色提示与录制规程已宣布将公开。
- 参数: 4 tasks · 140 scenarios · 7,560 conversations · 80 ms lockstep
- 能力维度: 时间响应性, 行为似真性
- 论文: https://arxiv.org/abs/2610.08125 (arXiv 2026)
- 视频: https://dyafdb.github.io/media/dyafdb-promo.mp4
- 图片: https://dyafdb.github.io/og.png
- 项目主页: https://dyafdb.github.io/
- 代码: https://github.com/sungnyun/dyafdb

#### TurnBench — Sesame (2026-08-25)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 人在对方说完前约 151 毫秒（中位数）就开始接话；榜上没有一个系统能做到这一点而不频繁抢话，这限定了生成的对话伙伴能有多自然。
- 内容: 由 Sesame 牵头、联合多位学界作者推出的轮流发言基准：30 小时录音棚录制的双人对话，覆盖六种对话类型，每段由三人独立标注“说完一轮”与“打断”事件，并设公开排行榜，按召回率、误报率与延迟打分。排行榜把专门的话轮检测器与 Tavus Sparrow-2、Gemini 3.1 Live、OpenAI Realtime 和 Moshi 放在一起比较。
- 实现方式: 双声道双人对话录音（154 段对话、106 名演员，Fleiss κ = 0.78），测试集标签不公开；系统输出事件时间点，在误报率不超过 0.15 的约束下评分；另附按同一规范标注的 104 小时训练集；论文发表于 IEEE SLT 2026。
- 参数: 30 h test corpus · 6 conversation types · 104 h training set · metrics: recall, FPR, p50 latency · 14 systems in paper
- 能力维度: 时间响应性, 实验控制
- 论文: https://arxiv.org/abs/2608.25218 (IEEE SLT 2026)
- 图片: https://www.sesame.com/assets/images/blog/turnbench-og.png https://arxiv.org/html/2608.25218v2/figs/scoring-schematic.png
- 项目主页: https://www.sesame.com/blog/turnbench
- 代码: https://github.com/SesameAILabs/turnbench

#### 语音智能体竞技场（Speech Agent Arena） — Artificial Analysis (2026-08-24)
- 类型: 数据集 / 基准 · 获取方式: 产品 / 应用
- 输入: 语音与音频 → 输出: 语音 / 声音, 对话 / 文本
- 核心想法: 人们更愿意交谈的模型，不一定是能把事办成的那个：一个听起来很到位的智能体，可能在工具调用失败后仍声称已经完成。
- 内容: Artificial Analysis 为语音智能体设立的竞技场：经过筛选的付费参与者在同一情境下分别与两个匿名的语音到语音模型或级联系统实时对话（15 个需要调用工具的任务，如点外卖；20 个不需要的任务），再选出更喜欢的一方。上线时，Gemini 3.1 Flash Live 在偏好上领先，Grok Voice 与 GPT-Realtime 系列在任务完成率上领先；它与该公司 2026-06-23 推出的 Speech to Speech Index 互为补充，后者综合了 Big Bench Audio、Full-Duplex-Bench 的一部分与 τ-Voice。
- 实现方式: 参与者分别完成两段实时对话后进行盲选两两投票，拟合为 Elo 分数；另以最终工具调用是否正确来计算任务完成率。为减少过拟合，大多数情境提示与工具定义不公开。
- 参数: 35 scenarios (15 agentic, 20 non-agentic) · preference Elo + task success rate · native and cascaded systems
- 能力维度: 时间响应性, 行为似真性
- 图片: https://cdn.sanity.io/images/6vfeftx9/articles/d0023e187a3cc35d55aa8f6c6763688741f63c18-1254x1254.png?w=1200
- 项目主页: https://artificialanalysis.ai/articles/announcing-the-speech-agent-arena

#### PlayWorld：以智能体玩家评测世界模型的长时目标基准（PlayWorld） — Kaixin Ding, 快手 / 可灵 (2026-08-13)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 文字提示 → 输出: 交互式帧流
- 核心想法: 以智能体能在世界模型里完成什么来评判它；对于控制方式各异的模型，这比回放固定动作序列更公平。
- 内容: 快手与香港大学推出的基准：让多模态 AI 智能体在 171 个情境中操控世界模型、追求长时程目标，例如原地转一圈检查场景是否一致，或走进水里看是否出现涟漪。在包括 Genie 3、HappyOyster 与 HY-World 2 在内的九个模型上测试后发现，它们在长时程交互上仍不可靠。
- 实现方式: 智能体玩家自行选择动作以达成每个情境的目标；模型从几何一致性、交互保真度以及视野内与视野外的演化等维度评分，并辅以视频质量与可控性等基础指标。
- 参数: 171 scenarios · 4 core dimensions · 9 models
- 能力维度: 持久性, 反应性
- 论文: https://arxiv.org/abs/2608.13552 (arXiv 2026)
- 视频: https://kxding.github.io/project/PlayWorld/hero-mosaic.mp4
- 图片: https://kxding.github.io/project/PlayWorld/og.jpg
- 项目主页: https://kxding.github.io/project/PlayWorld/
- 代码: https://github.com/kxding/PlayWorld

#### GENEA 手势生成挑战赛 2026（GENEA Challenge 2026） — Rajmund Nagy (2026-08-11)
- 类型: 数据集 / 基准 · 获取方式: 仅限研究
- 输入: 语音与音频 → 输出: 动作 / 动画
- 核心想法: 生成的身体还不会“听”：手势模型动作可以很自然，却对谈话对象视而不见，而社交情境检验的恰恰是这一点。
- 内容: 第四届 GENEA Challenge：对语音驱动手势生成的大规模人工评测。五支队伍的系统都在 Meta 的双人对话数据集 Seamless Interaction 上训练，共开展四项用户研究（869 名评审、23,000 多票）。在每项研究中，真实动作捕捉都是上限；在语音对齐上，最好的系统得分 32%，真实动作为 62%；在双人研究中，没有一个系统在回应对方方面明显高于随机水平。
- 实现方式: 通过解耦的众包研究分别评估动作真实感与语音对齐；在双人错配研究中替换对话者以检验“倾听”；并在 Grounded Gestures 子集上新增文本错配研究，检验语义手势。
- 参数: 5 systems · 4 user studies · 23,000+ votes · 869 raters · Seamless Interaction dataset
- 能力维度: 行为似真性, 反应性
- 论文: https://arxiv.org/abs/2608.10839 (arXiv 2026)
- 图片: https://arxiv.org/html/2608.10839v1/seamless-humanlikeness__pairwise_win_fraction.png
- 项目主页: https://genea-workshop.github.io/2026/challenge/

#### CaliBench — Odyssey (2026-08-10)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 平面视频
- 核心想法: 一个每次都以同样方式展开的生成情境，并不是对偶然性的模拟；对依赖结果多样性的研究来说，校准与真实感同样重要。
- 内容: Odyssey 推出的基准，问的是视频世界模型能否复现物理结果的正确分布，而不只是生成一段看似合理的视频：从同一起始帧出发，模型对高尔顿板、岔路、骰子、扑克牌或轮盘生成多次推演，再把结果与已知分布比较。在六个图生视频模型（包括 Veo 3.1、Seedance 2.0 与 Runway Gen-4.5）上，Odyssey 报告普遍存在模式坍缩，Veo 3.1 在每个随机种子下都掷出同一个点数。
- 实现方式: 由视觉语言模型（Gemini 3.1 Pro，与人工标注一致率约 93%）从每段生成视频中读出结果，报告“可判读率”（结果清晰可读的比例）与“校准度”（与解析分布之间的归一化总变差距离）；论文发表于 TMLR。
- 参数: 9 scenes · 32 generations per model and scene · 6 image-to-video models · metric: mnTV
- 能力维度: 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2608.16829 (TMLR 2026)
- 视频: https://framerusercontent.com/assets/3Qzar3JAlowjShHI2HIZ40khA4.mp4
- 图片: https://framerusercontent.com/assets/uvhuHUqb9mf5tVnGa97Xmjqne58.jpg
- 项目主页: https://odyssey.ml/introducing-calibench
- 代码: https://github.com/odysseyml/CaliBench

#### WorldRoamBench — Ting-Bing Xu (2026-06-30)
- 类型: 数据集 / 基准 · 获取方式: 仅限研究
- 输入: 键盘与手柄动作, 图像 → 输出: 交互式帧流
- 核心想法: 一个模型可以在平均意义上很好地沿路径行进，却仍会漏掉单次按键；而遵守碰撞约束又可能让它偏离预定路线。平均分掩盖了参与者真正会感受到的东西。
- 内容: 由高德地图（阿里巴巴）与南京大学、清华大学、北京大学共同推出的基准，用 1,000 多个第一人称与第三人称测试用例（室内、自然、城市场景）检验交互式世界模型在 10–60 秒推演中的表现。它对逐帧动作跟随、画面漂移、交互物理（碰撞、穿模、重力、反射、阴影）与记忆分别打分，并维护一个包含 Genie 3 在内、覆盖 10 多个开源与闭源模型的排行榜；截至 2026 年 10 月，数据集下载仍标注为“即将推出”。
- 实现方式: 在统一的测试集上运行各模型，由动作、视觉、物理与记忆四个模块打分；记忆通过重建场景点云来衡量，从而把“遗忘”与动作跟随偏差区分开。
- 参数: 1,000+ cases · 10–60 s rollouts · 4 dimensions · 10+ models (open and closed)
- 能力维度: 持久性, 反应性
- 论文: https://arxiv.org/abs/2606.31672 (arXiv 2026)
- 视频: https://worldroam.amap.com/scoring_gallery/memory/case2-Urban-0016/Urban-0016-Good-Genie3.mp4
- 图片: https://worldroam.amap.com/figs/evaluation_framework.png
- 项目主页: https://worldroam.amap.com/

#### WRBench：当前世界模型缺少持久的状态核心（WRBench） — Jinpeng Lu (2026-06-18)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 镜头路径 / 位姿, 文字提示, 键盘与手柄动作 → 输出: 交互式帧流, 平面视频
- 核心想法: 把“看起来一致”与“真正是一个世界”区分开：即使无人注视，事件也应继续发展，而当今的模型做不到。
- 内容: 一个诊断性基准，检验相机移开时生成的世界是否仍在继续演化。在来自 23 个模型、四种控制范式的 9600 段视频中，它发现当前系统表现得像跟拍镜头：重新看到的物体停留在被离开时的状态，而不是让原本进行中的事件继续推进。
- 实现方式: 把相机运动视为对“可观测性”的干预，并按经人工校准的链条逐级评分：相机是否执行了要求的动作，场景在视野内是否连续且可辨认，以及重新出现的目标是否与此前启动的事件相符。
- 参数: 9,600 videos · 23 models · 4 control paradigms
- 能力维度: 持久性, 行为似真性
- 论文: https://arxiv.org/abs/2606.20545 (arXiv 2026)
- 视频: https://jinplu.github.io/WRBench/videos/cat_expected_inspatio_yaw_rl60.mp4
- 项目主页: https://jinplu.github.io/WRBench/
- 代码: https://github.com/JinPLu/WRBench

#### MBench — Shengjun Zhang, 腾讯 (2026-05-30)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 键盘与手柄动作 → 输出: 平面视频, 交互式帧流
- 核心想法: 把生成世界是否保住了物体、场地与因果规则分开衡量；这正是参与者回到原处时会检查的三件事。
- 内容: 清华大学与腾讯微信视觉团队推出的基准，检验视频世界模型“记不记得住”：它把记忆拆成实体、环境与因果三类一致性，下设十二个子维度，从物体几何、人物身份到对极几何一致性、光照与状态演化，测试素材是精选的真实拍摄长视频。论文评测了八个文本条件续写模型与六个动作条件世界模型（包括 Matrix-Game 3.0、HY-WorldPlay 与 Yume-1.5），发现长期保持状态是它们共同的短板。
- 实现方式: 测试用例取自真实长视频，评分结合基于规则的指标（如对极几何与重投影一致性）和视觉语言模型问答，文本条件与动作条件模型分开评测。
- 参数: 3 dimensions · 12 sub-dimensions · 8 text-conditioned + 6 action-conditioned models · dataset on Hugging Face
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2606.00793 (arXiv 2026)
- 视频: https://huggingface.co/datasets/PeanutUp/PeanutUpproject-page-videos/resolve/main/assets/geometry_1.mp4
- 图片: https://peanutup.github.io/MBench-project/assets/dimension.jpg
- 项目主页: https://peanutup.github.io/MBench-project/
- 代码: https://github.com/study-overflow/MBench

#### WBench：交互视频世界模型多轮评测基准（WBench） — Kaining Ying, 美团 (2026-05-25)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 镜头路径 / 位姿, 键盘与手柄动作 → 输出: 交互式帧流, 平面视频
- 核心想法: 按体验实际展开的方式逐轮测试世界模型，并让文字、位姿与键盘驱动的模型在同一批用例上比较。
- 内容: 复旦大学与美团 LongCat 团队推出的交互世界模型多轮基准：289 个用例、1058 个交互轮次（导航、主体动作、事件编辑、视角切换），从视频质量、设定遵循、交互遵循、一致性与物理合理性五个维度打分。它设有公开排行榜，论文发现受测的 20 个模型没有一个在所有维度上都表现出色。
- 实现方式: 每个用例规定一个世界设定和一段第一或第三人称的多轮交互序列；导航指令在文字、六自由度位姿与离散动作之间统一；22 项自动子指标结合专用视觉模型与多模态大模型，并经过人工评判校验。
- 参数: 289 cases · 1,058 turns · 5 dimensions · 22 sub-metrics · leaderboard: 44 Navigation and 16 Full entries (updated 2026-10-12), several top entries self-evaluated
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2605.25874 (arXiv 2026)
- 视频: https://meituan-longcat.github.io/WBench/video/multi.mp4
- 项目主页: https://meituan-longcat.github.io/WBench/
- 代码: https://github.com/meituan-longcat/WBench

#### iWorld-Bench：交互世界模型基准（iWorld-Bench） — Jianjie Fang, 清华大学 FIB 实验室 (2026-05-05)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 镜头路径 / 位姿, 文字提示 → 输出: 交互式帧流, 平面视频
- 核心想法: 把同一个测试翻译成各个模型自己的控制方式，使相机、键盘与文字驱动的世界模型能在距离感知与记忆上比较。
- 内容: 清华大学在 ICML 2026 发表的世界模型交互能力基准：收集 33 万段视频，精选 2100 个覆盖不同视角、天气与场景的样本，构造六类任务共 4900 个测试样本，涵盖画面质量、轨迹跟随与记忆。它用一个“动作生成框架”让控制接口不同的模型能被同样测试，公开排行榜上有 14 个模型。
- 实现方式: “动作生成框架”把每个任务转换为模型可接受的输入形式；六类任务用亮度与色温一致性、轨迹对齐、记忆对称性等指标评分。
- 参数: 330K clips · 2.1K curated samples · 4.9K test samples · 6 task types · 14 models
- 能力维度: 实验控制, 持久性
- 论文: https://arxiv.org/abs/2605.03941 (ICML 2026)
- 视频: http://iWorld-Bench.com/static/videos/MemorySymmetry_Good_0.818159_0a0b1ce8a70f8c0c_batch001_mem4.mp4
- 图片: http://iWorld-Bench.com/static/images/overview.png
- 项目主页: http://iWorld-Bench.com
- 代码: https://github.com/EmbodiedCity/iWorld-Bench

#### WorldArena：具身世界模型评测基准（WorldArena） — Yu Shang, 清华大学 FIB 实验室 (2026-02-09)
- 类型: 数据集 / 基准 · 时序: 预先生成 · 获取方式: 开源权重 / 代码
- 输入: 键盘与手柄动作, 图像, 文字提示 → 输出: 平面视频
- 核心想法: 发现了“感知与功能的落差”：视频看起来最好的世界模型，并不是最能帮助智能体做决策的那个，这提醒人们不要凭演示视频挑选世界模型。
- 内容: 一个面向具身世界模型的公开基准和排行榜，既评估生成的机器人视频看起来有多真实（16 项指标），也评估它们作为数据引擎、策略评估器和动作规划器是否有用；2026 年 5 月的 WorldArena 2.0 加入了触觉等模态和真实机器人平台，并举办了 CVPR 2026 挑战赛。
- 实现方式: 从视频质量的六个子维度、三种下游具身用途（合成训练数据、策略评估、规划）和人工评分三方面评测 14 个世界模型，并合成为单一的 EWMScore 指标；排行榜发布在 world-arena.ai。
- 参数: 14 models · 16 perception metrics · 3 functional tasks · EWMScore
- 能力维度: 实验控制, 行为似真性
- 论文: https://arxiv.org/abs/2602.08971 (arXiv 2026)
- 视频: https://world-arena.ai/assets/videos/realworld/pour_success.mp4
- 图片: https://world-arena.ai/assets_common/photos/policy_success.png
- 项目主页: https://world-arena.ai/
- 代码: https://github.com/tsinghua-fib-lab/WorldArena

#### Arena 视频竞技场（Arena Video Arena (LMArena)） — Arena (formerly LMArena) (2026-01-21)
- 类型: 数据集 / 基准 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 人类两两偏好是衡量感知真实感最接近的公开指标，但它奖励的是惊艳的短片，而不是长时间交互中的一致性。
- 内容: Arena 的众包视频生成排行榜：访客输入提示词，并排观看两个匿名模型生成的片段并投票，票数汇总为文生视频与图生视频的评分。它于 2026 年 1 月在 lmarena.ai 上线；此后公司已由 LMArena 更名为 Arena（arena.ai）。
- 实现方式: 公众用户的盲测两两比较，用 Bradley-Terry 模型汇总为带置信区间的评分。
- 参数: text-to-video and image-to-video leaderboards · blind pairwise votes
- 能力维度: 感知真实感, 实验控制
- 视频: https://www.youtube.com/watch?v=6Z1z6ztfx60
- 项目主页: https://arena.ai

#### Embody 3D 动作与行为数据集（Embody 3D） — Meta (2025-10-17)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描 → 输出: 动作 / 动画, 语音 / 声音
- 核心想法: 以三维方式记录的多人、带情绪的日常互动，并为每人单独录音：这正是虚拟人学会倾听与回应、而不只是比划手势所需的训练素材。
- 内容: Meta Codec Avatars 实验室发布的动作与行为数据集：在多机位采集棚中记录了 439 名参与者共 500 人·小时的三维动作追踪数据（超过 5,400 万帧）。除了指定动作、手势与行走，它还记录了多人讨论、不同情绪状态下的对话、协作活动以及在类公寓空间中的共同生活，并提供手部追踪、体型、文字标注和每位参与者单独的音轨。
- 实现方式: 多机位同步采集并完成标定，估计每位参与者的体型，进行多人三维姿态追踪，并用麦克风波束成形分离每位说话者的声音。
- 参数: 500 person-hours · 439 participants · 54M+ frames · body + hands + shape · per-person audio · text annotations
- 能力维度: 行为似真性, 情境多样性
- 论文: https://arxiv.org/abs/2510.16258 (arXiv 2025)
- 图片: https://arxiv.org/html/2510.16258v1/imgs/teaser.jpg https://arxiv.org/html/2510.16258v1/imgs/dyadic_conversation.png
- 项目主页: https://www.meta.com/emerging-tech/codec-avatars/embody-3d

#### WorldScore — Haoyi Duan (2025-04-01)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像, 镜头路径 / 位姿 → 输出: 三维场景 / 世界, 平面视频, 动态三维 / 4D
- 核心想法: 把视频模型与显式三维生成器放在同一把尺子上比较镜头控制与一致性；在选择通往可探索世界的技术路线时，正需要这种比较。
- 内容: 斯坦福提出的世界生成统一基准，让三维场景生成器、4D 生成器与视频模型在同一任务上接受评测：按布局与镜头轨迹指令生成一连串场景。它在 3,000 个测试样例上从可控性、质量与动态三方面打分，并维护公开排行榜；论文评测了 19 个模型。
- 实现方式: 把世界生成拆解为带显式镜头轨迹布局的“下一个场景”任务，由自动指标评估镜头与物体控制、内容对齐、三维与光度一致性、风格、主观质量与运动。
- 参数: 3,000 test examples · 19 models evaluated · ICCV 2025
- 能力维度: 持久性, 实验控制
- 论文: https://arxiv.org/abs/2504.00983 (ICCV 2025)
- 视频: https://haoyi-duan.github.io/WorldScore/assets/videos/overview.mp4
- 图片: https://haoyi-duan.github.io/WorldScore/assets/images/overview/dataset_overview.jpg
- 项目主页: https://haoyi-duan.github.io/WorldScore/
- 代码: https://github.com/haoyi-duan/WorldScore

#### VBench-2.0 — Dian Zheng, Ziqi Huang (2025-03-27)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示 → 输出: 平面视频
- 核心想法: 它追问生成的事件是否符合物理与常识，而这正决定了一个生成情境在行为上是否可信。
- 内容: VBench 的后续基准，检验的是“内在可信度”而非表面画质：18 个维度分为人物保真、可控性、创造力、物理与常识五类，由视觉语言模型、大语言模型与异常检测器打分。
- 实现方式: 按维度设计的提示集，由视觉语言模型 / 大语言模型评审与专用检测器评估，并与人类标注对照检验一致性。
- 参数: 18 dimensions in 5 categories · arXiv 2025-03
- 能力维度: 行为似真性, 实验控制
- 论文: https://arxiv.org/abs/2503.21755 (arXiv 2025)
- 视频: https://www.youtube.com/watch?v=kJrzKy9tgAc
- 图片: https://vchitect.github.io/VBench-2.0-project/assets/vbench/images/figures/fig_paper_teaser.jpg
- 项目主页: https://vchitect.github.io/VBench-2.0-project/
- 代码: https://github.com/Vchitect/VBench

#### Full-Duplex-Bench — Guan-Ting Lin (2025-03-06)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 语音与音频 → 输出: 语音 / 声音
- 核心想法: 把“这像不像一场对话”变成实验室可以复现的数字：模型何时等待、何时附和、何时让出话轮。
- 内容: 台湾大学与加州大学伯克利分校推出的开源全双工口语对话模型评测套件，评估停顿处理、附和回应、顺畅的轮流发言与用户打断（v1，ASRU 2025）。后续版本加入重叠语音（v1.5）、通过 WebRTC 由自动 AI 考官主持的实时多轮会话（v2），以及在真实不流利语音下的工具调用（v3，2026 年）；Artificial Analysis 在其 Speech to Speech Index 中用它的一部分来评“对话动态”。
- 实现方式: 把预先录制的（从 v2 起也包括实时的）用户音频流式输入模型，基于时间对齐转写的自动指标（接管率、延迟、附和频率）为每种行为打分；v2 另加一个与模型对话并评分的大语言模型考官。
- 参数: v1 (2025-03) · v1.5 (2025-07) · v2 (2025-10, WebRTC examiner) · v3 (2026-04, tool use + disfluency)
- 能力维度: 时间响应性, 反应性
- 论文: https://arxiv.org/abs/2503.04721 (ASRU 2025)
- 图片: https://daniellin94144.github.io/FDB-v3-demo/FDBv3.drawio.png
- 项目主页: https://github.com/DanielLin94144/Full-Duplex-Bench
- 代码: https://github.com/DanielLin94144/Full-Duplex-Bench

#### Artificial Analysis 视频竞技场（Artificial Analysis Video Arena） — Artificial Analysis (2024)
- 类型: 数据集 / 基准 · 获取方式: 产品 / 应用
- 输入: 文字提示, 图像, 视频 → 输出: 平面视频
- 核心想法: 把质量评分与各服务商的价格和延迟放在一起，这正是实验室选择托管生成器时要权衡的三个数字。
- 内容: 独立评测公司 Artificial Analysis 运营的视频模型盲投竞技场，分设文生视频、图生视频与视频编辑排行榜，并附有各 API 服务商的价格与速度对比。视频模型厂商发布新模型时常引用它的排名。
- 实现方式: 对同一提示生成的片段进行人类两两偏好投票，汇总为 Elo 式评分，并给出各服务商实测的生成时间与标价。
- 参数: text-to-video · image-to-video · video editing · online since at least 2024-10
- 能力维度: 感知真实感, 实验控制
- 图片: https://artificialanalysis.ai/opengraph-image.png?ab13fbb533329573
- 项目主页: https://artificialanalysis.ai/text-to-video/arena

#### 3D 竞技场（3D Arena）（3D Arena） — Dylan Ebert (2024-06)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 图像 → 输出: 网格 / 三维资产, 高斯泼溅 / 辐射场
- 核心想法: 规模最大的生成三维资产公开人类评判，可用来决定场景道具该信任哪个生成器。
- 内容: Hugging Face 上的一个开放 Space：人们对比同一张输入图片生成的两个匿名图生三维结果（网格或高斯泼溅）并投票。2025 年的论文报告，自 2024 年 6 月上线以来，共有 8,096 名用户为 19 个模型投出 123,243 票，结果显示人们更偏好高斯泼溅与带纹理的输出。
- 实现方式: 在网页三维查看器中，以 100 个提示的 iso3d 数据集进行两两偏好投票，配合统计学作弊检测，汇总为 Elo 评分。
- 参数: 123,243 votes · 8,096 users · 19 models · iso3d: 100 prompts
- 能力维度: 感知真实感, 实验控制
- 论文: https://arxiv.org/abs/2506.18787 (arXiv 2025)
- 图片: https://cdn-thumbnails.huggingface.co/social-thumbnails/spaces/3d-arena/3d-arena.png
- 项目主页: https://huggingface.co/spaces/dylanebert/3d-arena

#### Panda-70M 视频字幕数据集（Panda-70M） — Tsai-Shien Chen, Snap Inc. (2024-02-29)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 平面视频
- 核心想法: 开源视频模型对场景如何运动的认识，很大一部分来自这类语料：自动加字幕的网络片段，也带着网络内容的偏差。
- 内容: 包含 7,070 万段带字幕视频片段（约 16.7 万小时）的数据集，片段切自 380 万条 YouTube 长视频，由 Snap Research 联合加州大学默塞德分校等在 CVPR 2024 发布。它被广泛用作开源视频生成模型的预训练数据。
- 实现方式: 先把长视频切成语义连贯的片段，再由多个跨模态“教师”模型（输入画面、标题与字幕的图像和视频描述模型）为每段提出候选字幕，最后由微调过的检索模型挑出最合适的一条。
- 参数: 70.7M clips · ~167k hours · from 3.8M videos (HD-VILA-100M) · CVPR 2024
- 能力维度: 情境多样性
- 论文: https://arxiv.org/abs/2402.19479 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=m2NQ5k1oTcs
- 项目主页: https://snap-research.github.io/Panda-70M
- 代码: https://github.com/snap-research/Panda-70M

#### DL3DV-10K — Lu Ling (2023-12-26)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 多视角拍摄 / 扫描, 视频 → 输出: 三维场景 / 世界
- 核心想法: 这种规模的真实场景多样性，才让重建模型与世界模型能泛化到少数基准房间之外。
- 内容: 包含 10,510 段视频（5,120 万帧）的数据集，覆盖 65 类地点的真实室内外场景，反射、透明与光照条件各异，用于训练和评测新视角合成与三维重建。它已成为前馈式重建与镜头可控视频模型的标准训练数据之一。
- 实现方式: 用手机与无人机拍摄视频，以运动恢复结构估计相机位姿，按场景复杂度标注，并划出新视角合成的评测子集。
- 参数: 10,510 videos · 51.2M frames · 65 location types · CVPR 2024
- 能力维度: 情境多样性, 感知真实感
- 论文: https://arxiv.org/abs/2312.16256 (CVPR 2024)
- 视频: https://dl3dv-10k.github.io/DL3DV-10K/assets/img/teaser1080-2x.mp4
- 图片: https://dl3dv-10k.github.io/DL3DV-10K/assets/img/Scene_Category_by_secondary_POI.png
- 项目主页: https://dl3dv-10k.github.io/DL3DV-10K/
- 代码: https://github.com/DL3DV-10K/Dataset

#### VBench — Ziqi Huang (2023-11-29)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 文字提示, 图像 → 输出: 平面视频
- 核心想法: 把“视频质量”拆成可以分别测量的维度；不过时间平滑度得分高，也可能是在奖励几乎不动的视频。
- 内容: 一套视频生成评测基准，从主体一致性、运动平滑度、时间闪烁、动态程度、空间关系等 16 个维度为文生视频模型打分，每个维度都有专门的提示集与自动评估器，并以人类偏好标注加以校验。许多视频模型发布时都会引用它的公开排行榜；VBench++（2024）又加入了图生视频与可信度测试。
- 实现方式: 按维度设计的提示集，由基于预训练视觉模型的自动指标打分（特征相似度、光流、检测器、美学预测器），并用逐维度的人类偏好标注加以验证。
- 参数: 16 dimensions · CVPR 2024 Highlight · VBench++ arXiv 2411.13503
- 能力维度: 实验控制, 感知真实感
- 论文: https://arxiv.org/abs/2311.17982 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=7IhCC8Qqn8Y
- 图片: https://vchitect.github.io/VBench-project/assets/vbench/images/dim_results/fig_teaser_new.jpg
- 项目主页: https://vchitect.github.io/VBench-project/
- 代码: https://github.com/Vchitect/VBench

#### Objaverse-XL — Matt Deitke (2023-07-11)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入:  → 输出: 网格 / 三维资产
- 核心想法: 为生成世界提供道具的资产生成器，对物体的理解很大程度上来自这一语料，也继承了它的偏差与参差不齐的授权。
- 内容: 艾伦人工智能研究所从公开来源收集的开放数据集，包含 1,000 多万个去重的三维物体（手工建模物体、摄影测量扫描以及历史文物的专业扫描）。它是图生三维与多视角扩散模型的主要预训练语料之一；论文用其中超过 1 亿张渲染图训练了 Zero123-XL。
- 实现方式: 爬取并去重公开三维资源库，附带元数据与渲染脚本；每个物体的授权各不相同。
- 参数: 10M+ objects · NeurIPS 2023 Datasets and Benchmarks
- 能力维度: 情境多样性
- 论文: https://arxiv.org/abs/2307.05663 (NeurIPS 2023 Datasets and Benchmarks)
- 视频: https://objaverse.allenai.org/objaverse-xl/image-to-3d.mp4
- 图片: https://objaverse.allenai.org/objaverse-xl/objaverse-xl.jpg
- 项目主页: https://objaverse.allenai.org/
- 代码: https://github.com/allenai/objaverse-xl

#### RealEstate10K — Tinghui Zhou (2018)
- 类型: 数据集 / 基准 · 获取方式: 开源权重 / 代码
- 输入: 镜头路径 / 位姿, 视频 → 输出: 三维场景 / 世界, 平面视频
- 核心想法: 普通的看房视频加上恢复出的镜头路径，让新视角合成与镜头可控视频模型学会了人在室内移动时空间如何展开。
- 内容: 约 8 万段 YouTube 房产看房视频片段、约 1,000 万帧的相机轨迹数据集，由 Google 随 Stereo Magnification 论文发布。它成为新视角合成、以及后来镜头可控视频生成的标准测试集。
- 实现方式: 对看房视频进行 SLAM 与光束法平差，恢复逐帧相机内参与位姿；数据集提供位姿与视频 ID，不包含视频本身。
- 参数: ~10M frames · ~80K clips · SIGGRAPH 2018
- 能力维度: 情境多样性, 实验控制
- 论文: https://arxiv.org/abs/1805.09817 (SIGGRAPH 2018 (ACM TOG))
- 图片: https://tinghuiz.github.io/projects/mpi/images/teaser.png
- 项目主页: https://google.github.io/realestate10k/

## 资源与链接：人物、机构与网站

### 研究者

- **Albert "Skip" Rizzo** (美国洛杉矶) — 南加州大学创意技术研究所（ICT）医疗虚拟现实主任，主导了用于创伤后应激障碍的 Bravemind VR 暴露疗法，以及用于临床培训的虚拟标准化病人。 代表作: Bravemind / Virtual Iraq (2005–); SimCoach (2011); Virtual standardized patients. https://ict.usc.edu/about-us/leadership/research-leadership/albert-skip-rizzo/
- **Aleksander Holynski** (美国纽约) — 哥伦比亚大学教授，同时在 Google DeepMind 领导生成式三维与世界模型团队；InstructPix2Pix、CAT3D 与 CAT4D 的共同作者，这些方法用多视角扩散把少量图像变成三维与四维场景。 代表作: CAT3D (NeurIPS 2024); CAT4D (CVPR 2025); InstructPix2Pix (CVPR 2023). https://holynski.org/
- **Alexandre Défossez** (法国巴黎) — Kyutai 创始成员、首席探索官（Chief Exploration Officer）；Moshi 的主要作者，此前在 Meta 主导了 EnCodec 音频编解码器、Demucs 音源分离与 MusicGen。 代表作: Moshi (2024); EnCodec (2022); MusicGen (NeurIPS 2023); Demucs (2019). https://ai.honu.io/
- **Angjoo Kanazawa** (美国伯克利) — 加州大学伯克利分校副教授，领导 Kanazawa AI Research（KAIR）实验室；其团队开发了众多高斯泼溅项目所依赖的开源工具（Nerfstudio、gsplat），以及从随手拍视频中进行人物与场景 4D 重建的方法。她曾担任 Luma AI 与 Wonder Dynamics 的顾问。 代表作: Nerfstudio (SIGGRAPH 2023); gsplat (2024); Shape of Motion (2024); Plenoxels (CVPR 2022). https://people.eecs.berkeley.edu/~kanazawa/
- **Antonia Hamilton** (英国伦敦) — 伦敦大学学院认知神经科学研究所社会神经科学教授，借助动作捕捉与虚拟角色研究面对面互动中的模仿、注视与非语言协调。 代表作: Why and how to use virtual reality to study human social interaction (with Pan, 2018); Social neuroscience of mimicry. https://antoniahamilton.com/
- **Ashley Edwards** — Google DeepMind 高级研究科学家，研究强化学习与基础世界模型。她早期关于仅从观察中学习潜在动作的工作，是 Genie 潜在动作模型的基础，使世界模型可以用无标注视频训练。 代表作: Imitating Latent Policies from Observation (ICML 2019); Genie (ICML 2024, co-first author). https://ashedwards.github.io/
- **Ben Mildenhall** (美国旧金山) — World Labs 联合创始人，NeRF 第一作者；这篇 2020 年的论文开启了神经辐射场视角合成的时代。2021 至 2023 年他在 Google Research 任研究科学家。 代表作: NeRF (ECCV 2020); Mip-NeRF 360 (CVPR 2022); DreamFusion (ICLR 2023). https://bmild.github.io/
- **Bernhard Kerbl** (丹麦哥本哈根) — 3D 高斯泼溅（3DGS）第一作者：该方法让照片级辐射场可以实时渲染，引发了高斯泼溅热潮。他现任哥本哈根大学终身轨助理教授，并在维也纳工业大学担任项目首席研究员。 代表作: 3D Gaussian Splatting for Real-Time Radiance Field Rendering (SIGGRAPH 2023 Best Paper); A Hierarchical 3D Gaussian Representation for Real-Time Rendering of Very Large Datasets (SIGGRAPH 2024). https://snosixtyboo.github.io/
- **Bill Peebles** (美国旧金山) — OpenAI 研究科学家、Sora 负责人，扩散 Transformer（DiT）的共同作者；DiT 是当今多数视频模型采用的架构。OpenAI 于 2026 年 4 月关闭 Sora 应用、9 月关闭其 API，Sora 转为面向世界模拟的研究项目。 代表作: Scalable Diffusion Models with Transformers (DiT, ICCV 2023); Sora (2024); Sora 2 (2025). https://www.wpeebles.com/
- **Botao 'Amber' Hu / 胡博涛** — 设计师与研究者，主持现实设计实验室（Reality Design Lab），在中国美术学院教授混合现实设计；开源 HoloKit 头显及本图库的创作者。 代表作: HoloKit (open-source MR headset); EchoVision; Generative Reality Inspire (2026). https://amber.botao.hu/
- **Christoph Lassner** (美国旧金山) — World Labs 联合创始人，此前在 Epic Games 与 Meta Reality Labs Research 领导研究团队，研究可交互的辐射场重建与渲染以及三维人体模型。 代表作: Keep it SMPL / SMPLify (ECCV 2016); Pulsar: Efficient Sphere-based Neural Rendering (CVPR 2021). https://christophlassner.de/
- **Daniel Freeman** (英国牛津) — 牛津大学临床心理学教授，用 VR 研究和治疗偏执；他的 gameChange 试验检验了由虚拟教练引导的自动化 VR 疗法对精神病患者的效果。 代表作: gameChange automated VR therapy trial (Lancet Psychiatry, 2022); Automated VR treatment for fear of heights (Lancet Psychiatry, 2018). https://en.wikipedia.org/wiki/Daniel_Freeman_(psychologist)
- **Eloi Alonso** — General Intuition 联合创始人，DIAMOND 第一作者：这个开源扩散世界模型完全在“想象”中训练 Atari 智能体，并生成了可玩的 Counter-Strike 地图。他在日内瓦大学 François Fleuret 组完成博士学业。 代表作: DIAMOND: Diffusion for World Modeling (NeurIPS 2024 Spotlight); IRIS: Transformers are Sample-Efficient World Models (ICLR 2023). https://eloialonso.github.io/
- **Fei-Fei Li / 李飞飞** (美国斯坦福 / 旧金山, 1976–) — 斯坦福大学教授，ImageNet 的创建者，空间智能公司 World Labs 的联合创始人兼首席执行官（推出 Marble）；她主张语言模型之后的下一步是能生成并推理三维世界的模型。 代表作: ImageNet (CVPR 2009); World Labs Marble (2025); From Words to Worlds: Spatial Intelligence (essay, 2025). https://profiles.stanford.edu/fei-fei-li
- **George Drettakis** (法国索菲亚-安提波利斯) — 法国国家信息与自动化研究院（Inria）索菲亚-安提波利斯中心 GraphDeco 组负责人，3D 高斯泼溅的通讯作者；他数十年的基于图像的渲染研究为该方法奠定了基础。 代表作: 3D Gaussian Splatting (SIGGRAPH 2023); Deep Blending for Free-Viewpoint Image-Based Rendering (SIGGRAPH Asia 2018). https://www-sop.inria.fr/members/George.Drettakis/
- **Gordon Wetzstein** (美国斯坦福) — 斯坦福大学教授，领导计算成像实验室，研究横跨三维感知生成模型、神经渲染以及面向 AR / VR 的全息近眼显示。 代表作: EG3D (CVPR 2022); Holographic glasses for virtual reality (SIGGRAPH 2022); SIREN (NeurIPS 2020). https://stanford.edu/~gordonwz/
- **Guido Makransky** (丹麦哥本哈根) — 哥本哈根大学教育心理学教授；他提出的 CAMIL 模型解释了沉浸式 VR 何时有助于学习，他的实验还发现临场感更强有时反而学得更少。 代表作: CAMIL: Cognitive Affective Model of Immersive Learning (Educational Psychology Review, 2021); Adding immersive VR to a science lab simulation causes more presence but less learning (2019). https://researchprofiles.ku.dk/en/persons/guido-makransky/
- **Hao Li / 黎顥** (阿联酋阿布扎比 / 美国洛杉矶, 1981–) — Pinscreen 联合创始人兼首席执行官、穆罕默德·本·扎耶德人工智能大学（MBZUAI）计算机视觉教授并主持元宇宙中心；他开发即时照片级虚拟形象，也经常就深度伪造问题发声。 代表作: paGAN (SIGGRAPH Asia 2018); Pinscreen avatars; Realistic Dynamic Facial Textures from a Single Image using GANs (ICCV 2017). https://en.wikipedia.org/wiki/Hao_Li
- **Ioannis Patras** (英国伦敦) — 伦敦玛丽女王大学计算机视觉与人体感知教授、Tavus 研究负责人；他是 Griffin（2026）的共同作者，这是一个实时“人类交互模型”，Tavus 报告称 48% 的研究参与者把它当成了真人。 代表作: Griffin human interaction model (Tavus, 2026); Facial expression and affect analysis. https://www.qmul.ac.uk/eecs/people/profiles/patrasioannis.html
- **Jack Parker-Holder** (英国伦敦) — Google DeepMind 研究总监，负责扩展世界模型；共同主导了 Genie、Genie 2 与 Genie 3，这些模型能把一段提示变成可以在其中行动的环境。他同时是 UCL DARK 的荣誉讲师。 代表作: Genie: Generative Interactive Environments (ICML 2024); Genie 2 (2024); Genie 3 (2025). https://jparkerholder.github.io/
- **Jake Bruce** (英国伦敦) — Google DeepMind 伦敦研究科学家，Genie 第一作者。这个 110 亿参数的模型在没有动作标注的情况下，从互联网游戏视频中学会了生成可玩的 2D 世界；他也参与了 Genie 3。 代表作: Genie: Generative Interactive Environments (ICML 2024 Best Paper); Genie 3 (2025). https://jakebruce.ca/
- **Jaron Lanier** (美国伯克利, 1960–) — 虚拟现实先驱，1985 年创立首家销售 VR 头显与数据手套的公司 VPL Research，现任职于微软；他在著作中倡导“数据尊严”，反对把人当作 AI 的燃料。 代表作: VPL Research DataGlove and EyePhone (1980s); Dawn of the New Everything (2017); Who Owns the Future? (2013). https://www.jaronlanier.com/
- **Jean-Louis van Gelder** (德国弗莱堡) — 弗莱堡马克斯·普朗克犯罪、安全与法律研究所所长，把 VR 引入犯罪学研究，最著名的是让入室盗窃者在虚拟街区中行走的研究。 代表作: Virtual Burglary (Journal of Research in Crime and Delinquency, 2017); Virtual Reality for Criminologists (Crime and Justice, 2023). https://csl.mpg.de/en/jean-louis-van-gelder
- **Jeremy Bailenson** (美国斯坦福) — 斯坦福大学虚拟人交互实验室（VHIL）创始主任；他关于“普罗透斯效应”与“变换的社会互动”的研究揭示了化身如何改变使用它的人。 代表作: The Proteus Effect (Human Communication Research, 2007); Transformed Social Interaction (2004); Experience on Demand (2018). https://vhil.stanford.edu/people/jeremy-bailenson
- **Jim Blascovich** (美国圣塔芭芭拉) — 加州大学圣塔芭芭拉分校心理学杰出荣休教授；他 2002 年的论文把沉浸式虚拟环境确立为社会心理学的方法工具，在实验控制与日常真实性之间取得平衡。 代表作: Immersive virtual environment technology as a methodological tool for social psychology (Psychological Inquiry, 2002); Infinite Reality (with Bailenson, 2011). https://psych.ucsb.edu/people/emeriti/jim-blascovich
- **Jon Barron** (美国旧金山) — Google DeepMind 旧金山首席研究科学家，带领一个主要研究 NeRF 的小团队；NeRF 及 Mip-NeRF、Zip-NeRF 系列的共同作者，也参与了 DreamFusion、CAT3D 等生成式三维工作。 代表作: Mip-NeRF (ICCV 2021); Zip-NeRF (ICCV 2023); CAT3D (NeurIPS 2024). https://jonbarron.info/
- **Jonathan Gratch** (美国洛杉矶) — 南加州大学创意技术研究所教授，主持情感计算组；他为虚拟人构建情绪计算模型，并研究人们为何更愿意向虚拟人吐露心声。 代表作: EMA: a process model of appraisal dynamics (2009); It's only a computer: virtual humans increase willingness to disclose (2014); SimSensei Kiosk (AAMAS 2014). https://people.ict.usc.edu/~gratch/
- **Joon Sung Park** (美国帕洛阿尔托) — 提出“生成式智能体”（由 25 个大模型角色组成的 Smallville 小镇）的计算机科学家，后又根据访谈模拟了 1,052 位真实个体；他现在经营 Simile，一家在帕洛阿尔托提供群体规模行为模拟的公司。 代表作: Generative Agents (UIST 2023 Best Paper); Generative Agent Simulations of 1,000 People (2024); Social Simulacra (UIST 2022). https://www.joonsungpark.com/
- **Justin Johnson** (美国旧金山) — World Labs 联合创始人、密歇根大学教员；以风格迁移的感知损失、CLEVR 推理基准和由场景图生成图像等工作著称。 代表作: Perceptual Losses for Real-Time Style Transfer (ECCV 2016); CLEVR (CVPR 2017); Image Generation from Scene Graphs (CVPR 2018). https://www.worldlabs.ai/about
- **Linxi "Jim" Fan / 范麟熙** (美国圣克拉拉) — NVIDIA 高级研究科学家、AI 智能体负责人（GEAR 实验室）；他的 Minecraft 智能体 MineDojo 与 Voyager 展示了大模型驱动的智能体在游戏世界里学习开放式技能。 代表作: Voyager (2023); MineDojo (NeurIPS 2022 Outstanding Paper); Eureka (ICLR 2024). https://jimfan.me/
- **Louis-Philippe Morency** (美国匹兹堡) — 卡内基梅隆大学 Leonardo 副教授，主持 MultiComp 实验室；他参与打造了 SimSensei——一个通过读取非语言线索筛查心理困扰的虚拟访谈者，并研究社会行为的多模态模型。 代表作: SimSensei Kiosk (AAMAS 2014); Multimodal Machine Learning: A Survey and Taxonomy (TPAMI 2019). https://www.cs.cmu.edu/~morency/
- **Mar Gonzalez-Franco** — 神经科学家与计算机科学家，在 Google 管理人机交互与智能眼镜方向的团队，主导了 Android XR 的输入与交互体验；此前在微软研究院主持化身具身研究，并开放了 Rocketbox 虚拟人库。 代表作: The Rocketbox Library (Frontiers in VR 2020); Avatar Embodiment questionnaire (Frontiers 2018); Android XR input and interaction. https://margonzalezfranco.github.io/
- **Maria V. Sanchez-Vives** (西班牙巴塞罗那) — 巴塞罗那 IDIBAPS 研究所的 ICREA 研究教授，领导系统神经科学组，长期与 Event Lab 的 Mel Slater 合作；她研究临场感、身体拥有感，以及虚拟身体如何改变行为。 代表作: From presence to consciousness through virtual reality (Nat. Rev. Neurosci., 2005); Enhancing Our Lives with Immersive Virtual Reality (Frontiers in Robotics and AI, 2016). https://ca.wikipedia.org/wiki/Mavi_S%C3%A1nchez-Vives
- **Matthias Nießner** (德国慕尼黑, 1986–) — 慕尼黑工业大学教授，领导视觉计算与人工智能实验室，Synthesia 联合创始人；其团队在人脸重演与高斯化身方面的工作，同时推动了深度伪造检测与可驱动三维头像。 代表作: Face2Face (CVPR 2016); ScanNet (CVPR 2017); GaussianAvatars (CVPR 2024). https://niessnerlab.org/
- **Mel Slater** (西班牙巴塞罗那) — 在巴塞罗那大学领导 Event Lab 的虚拟现实研究者；他提出的“位置错觉与合理性错觉”定义了临场感，他的虚拟米尔格拉姆实验与旁观者研究表明，人们会对虚拟他人做出真实反应。 代表作: Place illusion and plausibility (Phil. Trans. R. Soc. B, 2009); A Virtual Reprise of the Stanley Milgram Obedience Experiments (PLoS ONE, 2006); Bystander responses to a violent incident in an immersive virtual environment (PLoS ONE, 2013). https://www.ub.edu/eventlab/EventLab/
- **Michael Bernstein** (美国斯坦福) — 斯坦福大学计算机科学教授（人机交互组），《Generative Agents》与《Social Simulacra》的通讯作者；他研究如何使用（以及如何误用）模拟的人来为社会系统做原型。 代表作: Generative Agents (UIST 2023); Social Simulacra (UIST 2022); Generative Agent Simulations of 1,000 People (2024). https://hci.stanford.edu/msb/
- **Michael J. Black** (德国图宾根) — 马克斯·普朗克智能系统研究所感知系统部门创始所长、Meshcapade 联合创始人；他的 SMPL 人体模型是大多数三维人体生成与动作研究的通用骨架。 代表作: SMPL (SIGGRAPH Asia 2015); SMPL-X (CVPR 2019); AMASS (ICCV 2019). https://en.wikipedia.org/wiki/Michael_J._Black
- **Neil Zeghidour** (法国巴黎) — 巴黎实验室 Kyutai 联合创始人、其语音衍生公司 Gradium（2025 年 12 月成立）的首席执行官；SoundStream、AudioLM 与 Moshi 的共同作者，Moshi 是首个开源的全双工语音模型，可以边听边说。 代表作: SoundStream (2021); AudioLM (2022); Moshi (2024). https://scholar.google.com/citations?user=fiJamZ0AAAAJ
- **Noah Snavely** (美国纽约) — 康奈尔科技校区教授、Google DeepMind 研究员，研究从 Photo Tourism（2006）一直到 RealEstate10K 相机轨迹数据集与随手视频的 4D 重建；如今多数相机可控视频与场景模型都用这些数据训练。 代表作: Photo Tourism (SIGGRAPH 2006); Stereo Magnification / RealEstate10K (SIGGRAPH 2018); MegaSaM (CVPR 2025). https://www.cs.cornell.edu/~snavely/
- **Percy Liang** (美国斯坦福) — 斯坦福大学教授、基础模型研究中心（CRFM）主任；《Generative Agents》与“1000 人模拟”的共同作者，也主持了 HELM 评测框架。 代表作: HELM (2022); Generative Agents (UIST 2023); On the Opportunities and Risks of Foundation Models (2021). https://cs.stanford.edu/~pliang/
- **Ruiqi Gao** — Google DeepMind 研究科学家，研究生成模型；CAT3D 第一作者，该方法可在约一分钟内由一张或几张图像生成三维场景。 代表作: CAT3D: Create Anything in 3D with Multi-View Diffusion Models (NeurIPS 2024); Understanding Diffusion Objectives as the ELBO (NeurIPS 2023). https://ruiqigao.github.io/
- **Ryo Suzuki** (美国博尔德) — 科罗拉多大学博尔德分校（ATLAS 研究所）助理教授，此前任教于卡尔加里大学，领导可编程现实实验室（Programmable Reality Lab）；其团队开发用 AI 从物理世界生成交互内容的 AR 系统。 代表作: RealitySketch (UIST 2020); Augmented Physics (UIST 2024); RealityCanvas (UIST 2023). https://ryosuzuki.org/
- **Shlomi Fruchter** — Google DeepMind 研究总监，曾参与领导 Veo 与 Imagen 3，并合著 GameNGen：一个无需游戏引擎、实时运行 DOOM 的扩散模型。 代表作: GameNGen: Diffusion Models Are Real-Time Game Engines (ICLR 2025); Veo (2024); Imagen 3 (2024). https://shlomifruchter.github.io/
- **Sylvia Xueni Pan** (英国伦敦) — 伦敦大学金史密斯学院虚拟现实教授，共同主持该校虚拟与增强现实硕士项目；她用虚拟角色研究社会互动，并训练医生应对棘手病人。 代表作: Why and how to use virtual reality to study human social interaction (British Journal of Psychology, 2018); GPs' responses to patient demand for antibiotics in VR (2016). https://www.panxueni.com/
- **Thomas Müller** — instant-ngp 与 tiny-cuda-nn 的作者；其多分辨率哈希编码把 NeRF 训练从数小时缩短到数秒。他曾任 NVIDIA 首席研究科学家，现为独立研究者。 代表作: Instant Neural Graphics Primitives (SIGGRAPH 2022 Best Paper); tiny-cuda-nn (2021). https://tom94.net/
- **Tim Brooks** (美国旧金山) — 在 Meta 超级智能实验室（Meta Superintelligence Labs）领导媒体生成（Muse Image 与 Muse Video 模型）。此前他在 Google DeepMind 领导全模态模型团队，并在 OpenAI 共同领导 Sora；在伯克利读博期间提出了 InstructPix2Pix。 代表作: Sora: Video generation models as world simulators (2024); InstructPix2Pix (CVPR 2023); Generating Long Videos of Dynamic Scenes (NeurIPS 2022). https://timothybrooks.com/
- **Tim Rocktäschel** (英国伦敦) — 伦敦大学学院（UCL）人工智能教授，Recursive 联合创始人兼首席科学家；此前领导 Google DeepMind 的开放式学习（Open-Endedness）团队，Genie 即出自该团队。他主张智能体持续学习需要开放式环境，而不是固定数据集。 代表作: Genie (ICML 2024); Open-Endedness is Essential for Artificial Superhuman Intelligence (ICML 2024); The NetHack Learning Environment (NeurIPS 2020). https://rockt.ai/
- **Vincent Sitzmann** (美国马萨诸塞州剑桥) — MIT CSAIL 副教授，领导场景表示组（Scene Representation Group），研究神经场景表示，以及能在时间上保持三维结构与记忆的视频世界模型。 代表作: SIREN (NeurIPS 2020); Scene Representation Networks (NeurIPS 2019); Diffusion Forcing (NeurIPS 2024). https://www.vincentsitzmann.com/
- **Yann LeCun** (美国纽约 / 法国巴黎, 1960–) — 图灵奖得主、纽约大学教授，2025 年 12 月离开 Meta 首席 AI 科学家职位，联合创办 Advanced Machine Intelligence（AMI）Labs。他主张智能体需要预测式世界模型（JEPA），而非逐像素生成。 代表作: A Path Towards Autonomous Machine Intelligence (2022); I-JEPA (2023); V-JEPA 2 (2025). https://en.wikipedia.org/wiki/Yann_LeCun
- **Yaser Sheikh** (美国匹兹堡) — 创立了 Meta 匹兹堡 Reality Labs 实验室，2015 至 2025 年任 Meta 副总裁期间主导发明了 Codec Avatars（实时照片级远程临场化身）。现为卡内基梅隆大学顾问教授，并创办了一家尚未公开的 AI 公司。 代表作: Codec Avatars (2019–2025); OpenPose (CVPR 2017); Panoptic Studio (ICCV 2015). https://www.cs.cmu.edu/~yaser/
- **Zhu Jun / 朱军** (中国北京) — 清华大学计算机系教授，生数科技首席科学家。其团队提出的 U-ViT 架构是 Vidu 的基础；Vidu 于 2024 年 4 月发布，团队称其为继 Sora 之后首个 Sora 级视频生成模型。 代表作: U-ViT: All are Worth Words (CVPR 2023); Vidu (2024); ProlificDreamer (NeurIPS 2023). https://ml.cs.tsinghua.edu.cn/~jun/index.shtml
- **Ziwei Liu / 刘子纬** (新加坡) — 南洋理工大学副教授（MMLab@NTU、S-Lab），其团队构建了被广泛使用的视频生成评测基准 VBench，并发布了多个开源三维与虚拟人生成模型。 代表作: VBench (CVPR 2024); LGM: Large Multi-View Gaussian Model (ECCV 2024); DeepFashion (CVPR 2016). https://liuziwei7.github.io/

### 创始人与建造者

- **Amit Jain** (美国旧金山) — Luma AI 联合创始人兼首席执行官；Luma 从 NeRF 拍摄应用起步，推出 Dream Machine 与 Ray 系列视频模型，如今把使命描述为“通用物理 AI”。 代表作: Luma NeRF capture app (2022); Dream Machine (2024); Ray3 (2025). https://x.com/gravicle
- **Brendan Iribe** (美国旧金山, 1979–) — Oculus 联合创始人，后又联合创办语音伴侣公司 Sesame；其对话语音模型（CSM，2025）让 AI 声音能像人一样停顿、发笑和打断。Sesame 也在开发智能眼镜。 代表作: Oculus Rift (2012–2016); Sesame CSM / Maya and Miles (2025). https://en.wikipedia.org/wiki/Brendan_Iribe
- **Cristóbal Valenzuela** (美国纽约, 1989–) — Runway 联合创始人兼首席执行官；Runway 把视频生成从研究带进电影制作工具（Gen-1 至 Gen-4.5），并在 2025 年转向通用世界模型。 代表作: Runway Gen-2 (2023); Gen-4 (2025); GWM-1 world model (2025). https://en.wikipedia.org/wiki/Crist%C3%B3bal_Valenzuela
- **Dean Leitersdorf** (美国旧金山 / 以色列特拉维夫) — Decart 联合创始人兼首席执行官，公司开发实时生成视频：与 Etched 合作的可玩类 Minecraft 世界模型 Oasis，以及实时视频风格转换 MirageLSD。 代表作: Oasis (2024); MirageLSD (2025). https://x.com/dleitersdorf
- **Ethan (Yuanming) Hu / 胡渊鸣** — Meshy 创始人兼首席执行官，Meshy 是文本 / 图像生成三维资产的工具；此前他在 MIT 读博期间创造了面向图形学的 Taichi 编程语言。 代表作: Taichi (SIGGRAPH Asia 2019); Meshy (2023–); DiffTaichi (ICLR 2020). https://yuanming.taichi.graphics/
- **Hassaan Raza** (美国旧金山) — Tavus 联合创始人兼首席执行官；Tavus 的对话式视频接口把感知、轮流发言与人脸模型组合在一起，并于 2026 年 10 月推出被其称为“人类交互模型”的 Griffin。 代表作: Tavus CVI (2024); Phoenix / Raven / Sparrow models; Griffin (2026). https://www.tavus.io/griffin
- **Joshua Xu** (美国洛杉矶) — HeyGen 联合创始人兼首席执行官；HeyGen 是虚拟人视频平台，其交互式虚拟人把说话人像生成带入实时对话。 代表作: HeyGen avatar video (2020–); HeyGen Interactive Avatar / LiveAvatar. https://x.com/joshua_xu_
- **Mati Staniszewski** (英国伦敦, 1995–) — ElevenLabs 联合创始人兼首席执行官；其富有表现力的文本转语音、声音克隆与智能体平台，成为许多生成角色默认的声音层。 代表作: ElevenLabs TTS (2023); Eleven v3 (2025); ElevenLabs Agents platform. https://en.wikipedia.org/wiki/Mati_Staniszewski
- **Oliver Cameron** (美国旧金山) — Odyssey 联合创始人兼首席执行官，公司开发可流式输出交互视频的基础世界模型；此前他在 Voyage 与 Cruise 从事自动驾驶。 代表作: Odyssey interactive video (2025); Voyage self-driving (2017–2021). https://x.com/olivercameron
- **Victor Riparbelli** (英国伦敦) — Synthesia 联合创始人兼首席执行官，该虚拟人视频公司由他与研究者 Lourdes Agapito、Matthias Nießner 等共同创立；它较早倡导合成人物的知情同意规则。 代表作: Synthesia avatars (2017–); Synthesia Expressive Avatars (2024). https://x.com/vriparbelli
- **Yan Junjie / 闫俊杰** (中国上海, 1989–) — MiniMax 联合创始人兼首席执行官；这家上海公司推出了海螺（Hailuo）视频模型与 Speech 系列语音合成模型。 代表作: Hailuo Video-01 (2024); Hailuo 02 (2025); MiniMax Speech-02 (2025). https://en.wikipedia.org/wiki/Yan_Junjie

### 艺术家与导演

- **Hsin-Chien Huang / 黄心健** (中国台湾台北, 1966–) — 台湾新媒体艺术家，其 VR 作品（包括与 Laurie Anderson 合作的《To the Moon》以及《Bodyless》）是威尼斯等影展上沉浸式叙事的代表作。 代表作: La Camera Insabbiata / Chalkroom (with Laurie Anderson, Venice 2017); To the Moon (2018); Bodyless (2019). https://hsinchienhuang.com/
- **Ian Cheng** (美国纽约, 1984–) — 创作“实时模拟”的艺术家：开放式的虚拟生态，其中的智能体无剧本地持续行动和变化，是生成式智能体世界在艺术领域的对应物。 代表作: Emissaries trilogy (2015–2017); BOB (Bag of Beliefs) (2018–2019); Life After BOB (2021). https://iancheng.com/
- **Keiichi Matsuda** (英国伦敦) — 设计师与电影人，短片《Hyper-Reality》描绘了一座被增强现实广告与助手智能体淹没的城市；他之后的工作为日常混合现实设计 AI 智能体。 代表作: Hyper-Reality (2016); Merger (2018). http://km.cx/
- **Nonny de la Peña** (美国洛杉矶) — 记者与电影人，被誉为“沉浸式新闻”的开创者；Emblematic Group 创始人，其 VR 作品如《Hunger in Los Angeles》让观众亲身置于重建的真实事件之中。 代表作: Hunger in Los Angeles (Sundance 2012); Project Syria (2014); Immersive Journalism (Presence, 2010). https://en.wikipedia.org/wiki/Nonny_de_la_Pe%C3%B1a
- **Paul Trillo** (美国洛杉矶) — 编剧兼导演，最早受邀用 Sora 创作影片的创作者之一，包括 2024 年为 Washed Out 的《The Hardest Part》制作的音乐录影带，整部片由一次穿过生成场景的无尽推镜构成。 代表作: The Hardest Part (Washed Out, made with Sora, 2024). https://paultrillo.com/
- **Refik Anadol** (美国洛杉矶, 1985–) — 媒体艺术家，其工作室把大规模数据转化为沉浸式、房间尺度的生成作品；“大自然模型”（Large Nature Model）与洛杉矶 Dataland 美术馆把 AI 生成的自然变成人们可以走进去的环境。 代表作: Unsupervised (MoMA, 2022); Large Nature Model (2024); Dataland (Los Angeles). https://refikanadol.com/

### AI 实验室与公司

- **AgiBot (AGIBOT) / 智元机器人** (中国上海) — 上海的人形机器人公司，开源机器人数据（AgiBot World）和机器人世界模型，包括 Genie Envisioner 平台和 GE-Sim 2.0 闭环视频世界模拟器。 代表作: AgiBot World dataset (2025); Genie Envisioner (2025); GE-Sim 2.0 (2026). https://www.agibot.com/
- **AI at Meta (FAIR & Superintelligence Labs)** (美国门洛帕克) — Meta 的人工智能研究部门，发布了 V-JEPA 2 世界模型、刻画双人面对面行为的 Seamless Interaction 数据集与模型，以及 SAM 3D；其研究主页现以 2026 年的 Muse 系列模型为首。 https://ai.meta.com/research/
- **Alibaba Tongyi Wan / 阿里通义万相** (中国杭州) — 阿里巴巴通义实验室的视频模型系列；Wan 2.1 与 2.2 以开源权重发布，成为开源视频研究与微调的常用底座。 https://wan.video/
- **Anam** (英国伦敦) — 位于伦敦、为对话智能体开发实时虚拟人扩散模型（Cara-3、Cara-4、Cara-4.1 Express）的公司；它也发布由自己执行的、跨厂商的虚拟人 API 延迟与评分基准。 代表作: CARA-4 (2026); Cara-4.1 Express (2026); Avatar API latency benchmark (2026). https://anam.ai/
- **Beyond Presence** (德国慕尼黑) — 位于慕尼黑的公司，其 Genesis 实时虚拟人模型为现有语音智能体提供“脸”（语音转视频），也可作为销售、招聘、辅导和教学的托管视频智能体运行。 代表作: Genesis 2.0 (2025). https://www.beyondpresence.ai/
- **ByteDance Seed / 字节跳动 Seed** (中国北京) — 字节跳动 2023 年成立的基础模型团队，推出了 Seedance 视频模型、音频驱动人体动画 OmniHuman 以及 Seed3D。 https://seed.bytedance.com/en/
- **D-ID** (以色列特拉维夫) — 以让老照片动起来而为公众所知的以色列说话人头公司，如今通过 API、LiveKit 插件和私有部署出售实时对话虚拟人（V4 Expressive Visual Agents，2026）。 代表作: Deep Nostalgia (2021); V4 Expressive Visual Agents (2026). https://www.d-id.com/
- **Decart** (美国旧金山 / 以色列特拉维夫) — 实时生成视频实验室：Oasis（2024）是一款类 Minecraft 游戏的可玩世界模型，MirageLSD（2025）能对实时摄像头画面进行实时风格转换。 https://decart.ai/
- **Deemos (Hyper3D Rodin) / 影眸科技（Hyper3D Rodin）** (中国上海) — 上海公司，推出 Rodin 三维生成模型（从研究模型 CLAY 到 Gen-2.5）和 Hyper3D 平台，后者在 2026 年加入了智能体模式和世界生成。 代表作: CLAY / Rodin Gen-1 (2024); Rodin Gen-2 (2025); Hyper3D WorldGen (2026). https://hyper3d.ai/
- **ElevenLabs** (英国伦敦 / 美国纽约) — 语音 AI 公司，其文本转语音、声音克隆、音效、音乐与对话智能体平台，为许多生成角色与虚拟人提供声音。 https://elevenlabs.io/
- **General Intuition** — 由 DIAMOND 作者 Eloi Alonso 联合创立的世界模型实验室，利用大量游戏录像训练智能体与世界模型，自称“在空间与时间中行动的前沿实验室”。 https://www.generalintuition.com/
- **Google DeepMind** (英国伦敦) — Google 的人工智能实验室，也是本图库中里程碑作品最多的来源：Genie 世界模型（Genie 1 至 3）、能原生生成声音的 Veo 视频模型、CAT3D 以及 SIMA 游戏智能体。 https://deepmind.google/
- **Gradium** (法国巴黎) — 2025 年 12 月从 Kyutai 分拆出的巴黎语音 AI 公司，由 Neil Zeghidour 领导；它把 Moshi 一脉的研究转化为面向智能体的实时语音 API（低延迟语音合成、转写、实时翻译与声音克隆）。 https://gradium.ai/
- **HeyGen** (美国洛杉矶) — 以照片生成虚拟人视频和视频翻译著称的 AI 虚拟人视频公司；其 LiveAvatar API 为语音智能体实时推流虚拟人，并可接入 LiveKit 和 Pipecat。 代表作: Avatar IV / Avatar V; Interactive Avatar / LiveAvatar (2025). https://www.heygen.com/
- **Hume AI** (美国纽约) — 以情绪科学为基础的语音 AI 公司，推出共情语音接口 EVI 与 Octave 语音合成；现在也提供 600 多个维度的表情测量，用于评估语音智能体，也可用于研究中的情感编码。 https://www.hume.ai/
- **Kling AI (Kuaishou) / 可灵 AI（快手）** (中国北京) — 快手的视频生成产品，于 2024 年 6 月上线，此后快速迭代多个可灵版本，多次位居公开视频竞技场榜首或前列。 https://kling.ai/
- **Kyutai** (法国巴黎) — 巴黎的非营利开放科学 AI 实验室，发布了首个开源全双工语音模型 Moshi，以及实时语音翻译 Hibiki 与语音系统 Unmute；其语音技术于 2025 年分拆为 Gradium 公司。 https://kyutai.org/
- **Luma AI** (美国旧金山) — 从手机上的 NeRF 与高斯泼溅捕捉起步，之后发布 Dream Machine 与 Ray 系列视频模型；其网站现在主推面向创意工作的 AI 智能体。 https://lumalabs.ai/
- **Meta Reality Labs Research** (美国雷德蒙德 / 匹兹堡) — Meta 的 AR / VR 研究部门，Codec Avatars（照片级远程临场化身）、基于高斯泼溅的 Hyperscape 房间捕捉以及 Aria 科研眼镜都出自这里。 https://tech.facebook.com/reality-labs/
- **Microsoft Research** (美国雷德蒙德) — 微软的研究机构，推出了由一张照片生成逼真说话人脸的 VASA-1、与 Xbox 合作的 Muse（WHAM）游戏世界模型，以及被大量 VR 研究使用的开源 Rocketbox 虚拟人库。 https://www.microsoft.com/en-us/research/
- **MiniMax / MiniMax（稀宇科技）** (中国上海) — 上海人工智能公司，旗下海螺（Hailuo）视频模型与 Speech 语音合成模型在公开视频与语音竞技场中名列前茅。 https://www.minimax.io/
- **Moonshot AI / 月之暗面** (中国北京) — 开发 Kimi 助手和开源 Kimi K 系列模型的北京人工智能公司；其开源的 Kimi-Audio（2025）在一个模型中完成语音理解、生成和语音对话。 代表作: Kimi-Audio (2025); Kimi K2 / K3 open models. https://www.moonshot.ai/
- **Mursion** (美国旧金山) — 沉浸式模拟公司，员工可以与会“顶嘴”的虚拟人练习棘手对话；它起初由真人模拟专家为虚拟人配音和操控，如今主推 AI 驱动的技能提升平台。 https://www.mursion.com/
- **Nuance Labs** (美国西雅图) — 由前苹果研究人员在西雅图创办的初创公司，开发全双工视听模型 Nuplex；其第一个角色 Emma（2026-11-09）可在浏览器中免费视频聊天，模型以测试版 API 形式开放。 代表作: Nuplex 1.0 and Emma (2026). https://app.nuancelabs.ai/try
- **NVIDIA Spatial Intelligence Lab** (加拿大多伦多) — NVIDIA 研究感知、建模并与物理世界交互的 AI 的实验室（原多伦多 AI 实验室），推出了 GEN3C、Lyra 等三维一致的视频与世界生成方法，以及 3DGUT 渲染器。 https://research.nvidia.com/labs/sil/
- **OpenAI** (美国旧金山) — 推出了 Sora（2024，把视频模型定位为“世界模拟器”）和能同步生成声音的 Sora 2（2025），以及 gpt-realtime 语音到语音 API。2026 年 4 月关闭 Sora 应用、9 月关闭 Sora API，团队转向世界模拟研究。 https://openai.com/
- **PixVerse (AISphere) / PixVerse（爱诗科技）** (中国北京) — 北京创业公司，其 PixVerse 应用和 API 可生成带声音的短视频（V5 至 V6，2025–2026），并研发实时世界模型（R1、R2）。 代表作: PixVerse V6 (2026); PixVerse R1 / R2 real-time world models (2026). https://pixverse.ai/
- **Robbyant (Ant Group) / 蚂蚁灵波科技** (中国杭州) — 蚂蚁集团旗下的具身智能公司，开源 LingBot 系列模型：LingBot-World 交互式世界模型（2026 年 7 月的 2.0 版可持续交互一小时，并由智能体驱动）和 LingBot-Map 前馈式重建模型。 代表作: LingBot-World (2026); LingBot-World 2.0 (2026); LingBot-Map (2026). https://technology.robbyant.com/
- **Runway** (美国纽约) — 纽约公司，把视频生成变成电影制作工具（Gen-1 至 Gen-4.5、Act-Two、Aleph），并于 2025 年 12 月推出通用世界模型 GWM-1；它还主办 AI 电影节（AIF）。 https://runway.com/
- **Shanghai AI Laboratory / 上海人工智能实验室** (中国上海) — 2020 年成立的国家支持的研究机构，发布开源模型与评测基准，包括与南洋理工 S-Lab 合作、支撑 VBench 排行榜的 Vchitect 视频生成项目。 https://www.shlab.org.cn/
- **Shengshu Technology (Vidu) / 生数科技** (中国北京) — 源自清华大学的北京公司，推出 Vidu 视频模型（2024 年 4 月首发），以“参考生视频”保持角色一致性见长。 https://www.vidu.com/
- **Silicon Intelligence (Duix) / 硅基智能** (中国南京) — 中国数字人公司，打造面向直播带货和客服的 Duix 平台；它开源了 Duix-Avatar（离线视频克隆，前身为 HeyGem）和 Duix Mobile，后者无需云服务器即可在手机和终端机上运行交互式数字人。 代表作: Duix Mobile (open source); Duix-Avatar / HeyGem (open source). https://www.duix.com/
- **Simile** (美国帕洛阿尔托) — 由“生成式智能体”作者 Joon Sung Park 创立的帕洛阿尔托公司，提供关于顾客、员工或人群如何回应变化的模拟服务；2026 年宣布完成 2 亿美元 B 轮融资，估值 20 亿美元。 https://www.simile.com/
- **Simli** (美国旧金山) — 作为语音智能体“脸部层”的实时虚拟人 API，采用高斯泼溅虚拟人（Trinity-1），每分钟价格低于 1 美分，是 2026 年虚拟人服务中公开报价最低的。 代表作: Trinity-1 (2025). https://www.simli.com/
- **Skywork AI (Kunlun Tech) / 昆仑万维 Skywork** (中国北京) — 北京昆仑万维的人工智能部门，其 Matrix-Game 系列（2025 年的 2.0，2026 年的 3.0 和 4.0）与 Matrix-3D，是实验室真正可以下载并运行的开源交互式世界模型之一。 代表作: Matrix-Game 2.0 (2025); Matrix-3D (2025); Matrix-Game 4.0 (2026). https://www.skywork.ai/
- **StepFun / 阶跃星辰** (中国上海) — 上海的人工智能公司，除 Step 系列语言模型和开源视频模型 Step-Video-T2V 外，还发布开源的语音到语音与音频模型（Step-Audio、Step-Audio 2、StepAudio 3）。 代表作: Step-Video-T2V (2025); Step-Audio 2 (2025); StepAudio 3 Realtime (2026). https://www.stepfun.com/
- **Synthesia** (英国伦敦) — 企业级 AI 视频公司，其虚拟人主讲培训和沟通视频；2026 年推出 Sessions（带 AI 反馈的实时虚拟人角色扮演和语音问卷）以及交互式虚拟人 API。 代表作: AI avatar video for enterprise; Sessions (2026). https://www.synthesia.io/
- **Tavus** (美国旧金山) — 对话视频 AI 公司，其模型序列从离线复刻视频（Phoenix，2024）经过实时对话视频接口和 Phoenix、Raven、Sparrow 系列模型，发展到处于研究预览阶段的全双工视频到视频模型 Griffin（2026）；它也面向个人用户提供 AI 伙伴 PALs。 代表作: Conversational Video Interface (2024); Phoenix-3 / Raven-0 / Sparrow-0 (2025); PALs (2025); Griffin (2026). https://www.tavus.io/
- **Tencent Hunyuan / 腾讯混元** (中国深圳) — 腾讯的基础模型团队，是该领域最活跃的开源权重来源之一：HunyuanVideo、Hunyuan3D、HunyuanWorld 以及游戏视频模型 GameCraft。 https://hunyuan.tencent.com/
- **VAST (Tripo AI) / VAST 光影焕像（Tripo AI）** (中国北京) — 北京的三维生成公司，推出 Tripo 产品和一系列开源模型（TripoSR、TripoSG、TripoSplat、UniRig）；其 Project Eden 研究组于 2026 年 10 月发布了实时生成式渲染器 EdenLive。 代表作: TripoSR (2024); Tripo 3.0 (2025); EdenLive (2026). https://www.tripo3d.ai/
- **World Labs** (美国旧金山) — 由李飞飞、Justin Johnson、Ben Mildenhall 与 Christoph Lassner 创立的空间智能公司；其产品 Marble 能由文字、图像、视频和三维布局生成持久、可编辑的三维世界。 https://www.worldlabs.ai/
- **XGEN Labs / 原初之境科技** (中国香港) — 成立于 2026 年的世界模型公司，以 XGEN Labs Limited（原初之境科技有限公司）在香港运营；2026 年 9 月发布“生成式世界模拟”，由保存共享世界状态与自主角色的引擎 DAO，以及基于 MiniMax-H3 的开源第一人称音视频模型 JING 组成。公司未公开创始人与投资方；计划于 2026 年 11 月开始一款面向消费者的产品内测。 https://xgenlabs.ai/
- **Xiaomi MiMo / 小米 MiMo** (中国北京) — 小米的基础大模型团队，发布开源的语言、视觉与音频模型；MiMo-Audio（2025）展示了大规模音频预训练带来的少样本语音续写和声音转换能力，之后又推出面向智能体的 MiMo-V2 与 V2.5 TTS 模型。 代表作: MiMo-Audio (2025); MiMo-V2.5-TTS series (2026). https://mimo.xiaomi.com/
- **Zhipu AI (Z.ai) / 智谱** (中国北京) — 源自清华大学的北京人工智能公司，GLM 系列模型的开发者；其开源视频工作从 CogVideoX（2024）延续到 SCAIL 角色动画模型（2025–2026），还发布了开源语音对话模型 GLM-4-Voice。 代表作: CogVideoX (2024); GLM-4-Voice (2024); SCAIL-2 (2026). https://z.ai/

### 高校实验室

- **Event Lab (Universitat de Barcelona)** (西班牙巴塞罗那) — Mel Slater 在巴塞罗那领导的“神经科学与技术中的虚拟环境”实验室，以身体拥有感、具身以及人们对虚拟他人反应的研究著称。 https://www.ub.edu/eventlab/EventLab/
- **Inria GraphDeco** (法国索菲亚-安提波利斯) — George Drettakis 在 Inria 索菲亚-安提波利斯中心的图形学研究组，3D 高斯泼溅在此诞生（SIGGRAPH 2023 最佳论文）并开源发布。 https://team.inria.fr/graphdeco/
- **Max Planck Institute for the Study of Crime, Security and Law / 马克斯·普朗克犯罪、安全与法律研究所** (德国弗莱堡) — 位于弗莱堡的研究所，其犯罪学部门由 Jean-Louis van Gelder 领导，用虚拟现实在接近真实的条件下研究犯罪、受害与决策。 https://csl.mpg.de/en
- **MMLab@NTU / S-Lab** (新加坡) — 南洋理工大学多媒体实验室（吕健勤、刘子纬），大量开源视频、三维与虚拟人生成模型以及 VBench 评测基准的来源。 https://www.mmlab-ntu.com/
- **Reality Design Lab / 现实设计实验室** — 胡博涛（Botao “Amber” Hu）的设计研究实验室，研究混合现实与生成式沉浸体验，开发开源 HoloKit 工具包；本图库 Generative Reality Inspire 即由其制作。 https://reality.design/
- **Stanford Virtual Human Interaction Lab (VHIL)** (美国斯坦福) — Jeremy Bailenson 的实验室，研究 VR 与化身会对人产生什么影响，从普罗透斯效应到“Zoom 疲劳”与大规模 VR 课程。 https://vhil.stanford.edu/
- **Stanford Vision and Learning Lab (SVL)** (美国斯坦福) — 斯坦福大学由李飞飞、吴佳俊等人组成的实验室，构建具身智能体的模拟环境与基准（BEHAVIOR、OmniGibson），以及 WorldScore 等世界生成评测。 https://svl.stanford.edu/
- **UCL Virtual Environments and Computer Graphics (VECG)** (英国伦敦) — 伦敦大学学院计算机系研究组，临场感研究在 1990–2000 年代的大量奠基工作在此完成，包括 Slater 的虚拟米尔格拉姆实验（2006）与以阿森纳球迷为对象的旁观者研究（2013）；至今仍研究 VR、协同虚拟环境与图形学。 http://vecg.cs.ucl.ac.uk/
- **USC Institute for Creative Technologies** (美国洛杉矶) — 由美国陆军资助的南加州大学研究中心，二十多年来为训练与治疗构建交互式虚拟人，包括 Bravemind VR 暴露疗法与 SimSensei 虚拟访谈者。 https://ict.usc.edu/
- **ZJU3DV (Zhejiang University 3D Vision group) / 浙江大学三维视觉组（ZJU3DV）** (中国杭州) — 浙江大学 CAD&CG 国家重点实验室周晓巍团队，持续产出开源的三维、四维重建与体积视频工作，从长时体积视频到 FreeTimeGS、InfiniSplat 和 RealMe。 代表作: FreeTimeGS (2025); InfiniSplat (2026); RealMe (SIGGRAPH Asia 2026). https://github.com/zju3dv

### 会议与研讨会

- **ACM CHI** — ACM 人机交互大会，规模最大的人机交互会议，生成式 XR 系统、大模型智能体研究与 VR 用户研究在此发表。 https://chi2027.acm.org/
- **ACM IVA (Intelligent Virtual Agents)** — ACM 智能虚拟智能体会议：关注具身对话角色、非语言行为生成，以及它们在训练、健康与研究中的应用。 https://iva.acm.org/
- **ACM SIGGRAPH & SIGGRAPH Asia** — 最重要的计算机图形学会议，NeRF 时代的渲染、3D 高斯泼溅、虚拟人与动作生成论文在此发表，并设有沉浸式展区与 Real-Time Live 实时演示。 https://s2026.siggraph.org/
- **ACM UIST** — ACM 用户界面软件与技术研讨会，《Generative Agents》于 2023 年在此获最佳论文，许多 AR 创作与人机协同 AI 系统在此首次发表。 https://uist.acm.org/
- **AIF (Runway AI Festival)** — Runway 主办的年度节展，2023 年以“AI 电影节”名义创办，放映使用生成式视频工具制作的短片。 https://aif.runwayml.com/
- **CVPR** — IEEE/CVF 计算机视觉与模式识别会议，规模最大的视觉会议，视频生成、三维 / 四维重建与世界生成论文和研讨会的主要阵地。 https://cvpr.thecvf.com/
- **I/ITSEC** (美国奥兰多) — 奥兰多举办的跨军种 / 产业训练、模拟与教育会议，军事与工业模拟训练领域规模最大的会议，ICT 的虚拟人训练系统曾在此发表。 https://www.iitsec.org/
- **ICCV & ECCV** — 国际计算机视觉大会与欧洲计算机视觉会议，隔年交替举办（ICCV 奇数年，ECCV 偶数年）；NeRF 发表于 ECCV 2020，DiT 发表于 ICCV 2023。 https://iccv.thecvf.com/
- **ICLR** — 国际学习表征会议，采用 OpenReview 公开评审；GameNGen 以及许多视频与世界模型论文发表于此。 https://iclr.cc/
- **IEEE ISMAR** — IEEE 混合与增强现实国际研讨会，AR / MR 研究的主要会议，生成式与大模型驱动的 XR 论文日益增多。 https://ismar.net/
- **IEEE VR** — IEEE 虚拟现实与三维用户界面会议，VR 系统、临场感与具身研究的主要会议；其论文发表于 IEEE TVCG。 https://ieeevr.org/
- **NeurIPS** — 神经信息处理系统大会，大量世界模型、扩散模型与智能体研究在此发表，并设有数据集与基准赛道。 https://neurips.cc/
- **Venice Immersive** (意大利威尼斯) — 威尼斯国际电影节的沉浸式单元，自 2017 年起是 VR、MR 与沉浸式作品最重要的展映与竞赛平台。 https://www.labiennale.org/en/cinema/2026/venice-immersive

### 期刊

- **ACM Transactions on Graphics (TOG)** — 最重要的图形学期刊，刊载 SIGGRAPH 与 SIGGRAPH Asia 的技术论文，包括 3D 高斯泼溅与 instant-ngp。 https://en.wikipedia.org/wiki/ACM_Transactions_on_Graphics
- **Advances in Simulation** — 欧洲医学模拟应用学会（SESAM）主办的开放获取期刊，关注医疗领域基于模拟的教育与研究，包括 AI 驱动的模拟病人与团队成员。 代表作: The next frontier in healthcare simulation is human-AI teaming (2026). https://advancesinsimulation.biomedcentral.com/
- **Computers in Human Behavior** — 爱思唯尔出版的计算机使用心理学期刊，常发表关于虚拟人、化身以及 VR 对行为影响的研究。 https://en.wikipedia.org/wiki/Computers_in_Human_Behavior
- **Frontiers in Virtual Reality** — 2020 年创刊的开放获取期刊，涵盖 VR / AR 技术及其在心理学、健康与训练中的应用。 https://www.frontiersin.org/journals/virtual-reality
- **IEEE Transactions on Visualization and Computer Graphics (TVCG)** — IEEE 期刊，刊载 IEEE VR 与 ISMAR 的期刊论文，是 VR 系统与感知研究的主要存档渠道。 https://www.computer.org/csdl/journal/tg
- **PRESENCE: Virtual and Augmented Reality** — 麻省理工学院出版社期刊，1992 年以 Presence: Teleoperators and Virtual Environments 之名创刊，临场感理论、沉浸式新闻与大量早期 VR 行为研究在此发表。 https://en.wikipedia.org/wiki/Presence:_Teleoperators_%26_Virtual_Environments

### 通讯、播客与媒体

- **80 Level** — 面向游戏与三维美术从业者的行业网站，追踪生成式三维、高斯泼溅与实时工具进入生产流程的进展。 https://80.lv/
- **Bilawal Sidhu** — 内容创作者，曾任 Google 地图 / AR 产品经理；其 YouTube 与社交账号演示并讲解三维捕捉、高斯泼溅与生成视频。 https://www.youtube.com/@bilawalsidhu
- **Radiance Fields** — 专注辐射场的新闻网站与通讯：高斯泼溅、NeRF，以及基于它们的捕捉工具与平台。 https://radiancefields.com/
- **Road to VR** — 老牌 XR 新闻网站，报道头显、平台与沉浸式软件，包括 Quest、Vision Pro 与 Android XR 上的生成式功能。 https://roadtovr.com/
- **Two Minute Papers** — Károly Zsolnai-Fehér 的 YouTube 频道，用短视频讲解图形学与 AI 新论文；快速看到视频生成、高斯泼溅与模拟新成果实际运行效果的途径。 https://www.youtube.com/@TwoMinutePapers
- **UploadVR** — XR 新闻网站，报道 VR 与 AR 硬件、应用与平台变化，常对新的沉浸式功能进行上手测试。 https://www.uploadvr.com/
- **Voices of VR Podcast** — Kent Bye 主持的播客，以一千多期访谈记录 XR 的口述历史，受访者包括沉浸式艺术家、研究者与开发者，也涉及 XR 伦理与 AI。 https://voicesofvr.com/

### 社区与目录

- **Awesome 3D Gaussian Splatting** — MrNeRF 维护、持续更新的高斯泼溅论文、代码与工具清单，按主题分类，从压缩到虚拟人与 4D。 https://github.com/MrNeRF/awesome-3D-gaussian-splatting
- **Awesome Talking Head Generation** — GitHub 上的说话人像与音频驱动人像生成论文、数据集与代码精选清单。 https://github.com/harlanhong/awesome-talking-head-generation
- **Awesome Video Diffusion** — 新加坡国立大学 Show Lab 维护的视频扩散论文与代码清单，从文生视频到编辑、控制与长视频。 https://github.com/showlab/Awesome-Video-Diffusion
- **Awesome World Models** — GitHub 上的世界模型论文精选清单，涵盖游戏、具身智能、自动驾驶与视频生成。 https://github.com/knightnemo/Awesome-World-Models
- **C2PA (Content Credentials)** — 内容来源与真实性联盟（C2PA），维护开放的“内容凭证”（Content Credentials）标准；多家视频与图像生成服务会在输出中附加该凭证，标明内容由 AI 生成。 https://c2pa.org/
- **Hugging Face Daily Papers** — Hugging Face 上每日更新、按投票排序的 arXiv 新论文列表，由 AK（@_akhaliq）发起，并关联模型、数据集与演示 Space；追踪生成视频、三维与世界模型新发布最快的途径。 https://huggingface.co/papers
- **Hugging Face Spaces** — 开源模型的在线演示平台，许多视频、三维、虚拟人与语音模型在发布当天即可在浏览器中试用。 https://huggingface.co/spaces

### 排行榜与竞技场

- **3D Arena** — Hugging Face 上的竞技场，用户在成对的生成三维模型之间投票，为图生三维模型排名。 https://huggingface.co/spaces/3d-arena/3d-arena
- **Arena (formerly LMArena)** — 从 Chatbot Arena 与 LMArena 发展而来的众包投票模型排名网站；除文本模型外，也对文生视频、图生视频与图像模型排名。 https://arena.ai/
- **Artificial Analysis Speech Arena** — 盲测人类偏好竞技场，对文本转语音模型与声音进行排名，并比较价格与延迟。 https://artificialanalysis.ai/text-to-speech/arena
- **Artificial Analysis Video Arena** — 盲测两两比较的人类偏好竞技场，为文生视频与图生视频模型（含声音与不含声音）给出 Elo 排名，并附价格与速度数据。 https://artificialanalysis.ai/video/arena
- **TTS Arena** — Hugging Face 社区竞技场，听众在两段文本转语音输出之间投票，覆盖开源与商业声音。 https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2
- **VBench Leaderboard** — VBench 排行榜，从主体一致性、运动平滑度、物理合理性等 16 个维度为视频生成模型打分。 https://huggingface.co/spaces/Vchitect/VBench_Leaderboard
- **WBench Leaderboard** (中国上海) — WBench 的公开排行榜。WBench 是复旦大学与美团 LongCat 团队推出的交互视频世界模型多轮评测基准，用 289 个案例从画质、设定遵循、交互、一致性与物理五个方面评分，分为 Full 与 Navigation 两条赛道。2026 年 10 月共有 44 个 Navigation 条目与 16 个 Full 条目，包括 XGEN-JING 与 Murea-Pro 在内的多个领先条目标注为自评结果。 https://meituan-longcat.github.io/WBench/
- **WorldScore** — 斯坦福推出的世界生成统一评测基准与排行榜，从可控性、质量与动态性比较三维场景生成、四维生成与视频模型。 https://haoyi-duan.github.io/WorldScore/

## 机构与创作者

- **NVIDIA** (48) — GPU 与人工智能计算公司. GPU 厂商，并推出 ACE：一套面向游戏角色的语音、语言与面部动画模型；其研究团队还开发了 Voyager 与 NitroGen 等游戏智能体。 https://research.nvidia.com
- **Meta** (47) — Meta AI 研究院 / FAIR / Reality Labs 现实实验室. Meta 的 AI 研究（FAIR）与 Reality Labs 团队；在三维资产方面发布了 Meta 3D Gen、SAM 3D Objects 与 Body、ShapeR 以及 Meta Motivo 人形模型。 https://ai.meta.com
- **Google DeepMind** (46) — 谷歌旗下的人工智能研究实验室. 谷歌的人工智能实验室（Gemini、Genie、Veo）。其 SIMA 项目训练能在商业三维游戏中听从语言指令的智能体，SIMA 2 还进入了 Genie 3 生成的世界；它也维护用于生成式社会模拟的 Concordia 库。 https://deepmind.google
- **ByteDance Seed** (43) — 字节跳动的基础模型研究团队. 构建字节跳动基础模型（豆包、Seedance、UI-TARS）的研究团队；2025 年发布游戏智能体 Game-TARS 与 Lumine。 https://seed.bytedance.com
- **Google** (31) — 谷歌研究院、Google Labs 与 Google AR. 谷歌在 DeepMind 之外的研究与产品团队；谷歌研究院发表了 DreamFusion，这篇 2022 年的论文开启了借助二维扩散模型的文生三维路线。 https://research.google
- **Tencent Hunyuan** (25) — 腾讯的基础模型团队. 腾讯混元团队发布覆盖文本、图像、视频、三维（混元3D 1.0 至 3.x、HY 3D Studio）和动作（HY-Motion）的开源与闭源模型。 https://hunyuan.tencent.com
- **Alibaba Tongyi (Qwen)** (24) — 阿里巴巴通义实验室与 Qwen 团队. 阿里巴巴通义实验室开发千问 Qwen 系列、万相 Wan 视频模型以及 Fun-Audio / CosyVoice 语音模型，其中许多以开源权重发布。 https://wan.video
- **Kuaishou** (20) — 短视频公司（可灵团队）. 快手开发可灵视频模型并开源了 LivePortrait，其可灵团队还发布了实时自回归数字人模型 MIDAS。 https://www.kuaishou.com
- **Microsoft** (18) — 微软研究院. 微软研究院发布了 TRELLIS（2024）和 TRELLIS.2（2025），两者都是基于结构化三维潜变量、采用 MIT 许可的三维生成模型。 https://www.microsoft.com/research
- **Mel Slater** (16) — 虚拟现实研究者，巴塞罗那大学 EventLab 联合主任. 从计算机科学转向临场感研究，提出“地点错觉”与“似真错觉”，主持了虚拟米尔格拉姆、旁观者与身体拥有感等一系列实验。
- **Tripo AI (VAST)** (13) — 三维生成公司（VAST）. VAST 开发 Tripo 三维生成模型与 Tripo Studio，并发布 TripoSR（与 Stability AI 合作）、TripoSG、UniRig、TripoSplat 等开源研究。 https://www.tripo3d.ai/
- **OpenAI** (12) — 人工智能研究与产品公司. GPT、Sora 与实时语音模型的开发者；2019 年的多智能体捉迷藏研究展示了智能体在三维物理世界中自发学会使用工具。 https://openai.com
- **Tencent ARC Lab** (11) — 腾讯 PCG 应用研究中心. 腾讯从事视觉生成与编辑研究的实验室，成果包括 StereoCrafter 与 Rolling Forcing。 https://arc.tencent.com
- **Runway** (10) — AI 视频公司. Gen 与 Aleph 视频模型的开发者，也做世界模型研究（GWM-1）；同时提供应用与开发者 API。 https://runwayml.com
- **Snap Inc.** (10) — 相机公司；Snapchat、Lens Studio 与 Spectacles / SPECS AR 眼镜. Snapchat 镜头（每天使用数十亿次）的开发者，也推出独立 AR 眼镜：面向开发者的 Spectacles（2024）与消费级 SPECS（2026）。 https://research.snap.com
- **Stability AI** (9) — 开源生成模型公司. Stable Diffusion 的开发公司，也发布了开源三维模型：TripoSR（与 Tripo AI 合作）、Stable Fast 3D、SPAR3D 和 Stable Video 3D。 https://stability.ai
- **Adobe** (8) — 创意软件公司（Adobe 研究院）. Photoshop 和 Substance 3D 的开发商；Adobe 研究院参与了 LRM，这是首个用于单张图像三维重建的大型重建模型。 https://research.adobe.com
- **Alaya Lab** (8) — AI 游戏与世界模型实验室. 一家研究 AI 游戏创作、世界模型与游戏智能体的实验室，发布了 Yume 交互世界模型（2025）、Sekai 探索数据集以及开源的 AlayaWorld 框架（2026）。 https://alayalab.ai/
- **Apple** (8) — 消费科技公司. Apple Vision Pro 会为佩戴者生成 Persona：一个由面部扫描重建、由头显传感器驱动的三维化身。 https://machinelearning.apple.com
- **Odyssey** (8) — 世界模型 AI 实验室. 由 Oliver Cameron 与 Jeff Hawke 于 2023 年创立的 AI 实验室，致力于通用世界模型，先后发布 Odyssey-1、-2、-3、多智能体 Agora 系列模型及 API。 https://odyssey.ml
- **Tavus** (8) — 实时对话视频 AI 公司. Tavus 开发面对面 AI 对话所需的模型：Phoenix（渲染）、Raven（感知）、Sparrow（轮流发言），以及 2026 年 10 月发布的统一全双工视频到视频模型 Griffin。其对话视频接口（CVI）API 和面向个人用户的 PALs 都基于这些模型。 https://www.tavus.io
- **World Labs** (8) — 空间智能公司. 由李飞飞等人创立，开发 Marble 世界模型与 Spark 泼溅渲染器。 https://www.worldlabs.ai
- **Ant Group** (7) — 中国金融科技与人工智能公司（支付宝）. 蚂蚁集团是支付宝的运营方，通过 inclusionAI 组织发布开源 AI 模型，其中包括 2026 年的 Realtime-Venus 全双工交互模型；其具身智能业务为 Robbyant。 https://www.antgroup.com/
- **ElevenLabs** (7) — AI 音频公司. ElevenLabs 开发语音合成、声音克隆、对话智能体、音效与音乐模型，在媒体制作中被广泛使用。 https://elevenlabs.io
- **Jeremy Bailenson** (7) — 斯坦福大学虚拟人交互实验室（VHIL）创始主任. 传播学学者，研究化身、虚拟身体与沉浸式媒体如何改变态度与行为，从“普罗透斯效应”到大规模 VR 实地研究。 https://vhil.stanford.edu/
- **MiniMax** (7) — 大模型公司（海螺 AI）. 海螺视频模型、MiniMax 语言模型与语音模型的开发者；2026 年 7 月以开源权重发布 H3 视频模型。 https://www.minimax.io
- **Roblox** (7) — 在线游戏平台. 用户在此搭建并游玩各类体验的平台；其基础 AI 团队开发了部分开源的 Cube 三维基础模型，以及在游戏内使用的三维与 4D 生成功能。 https://corp.roblox.com
- **Shengshu Technology (Vidu)** (7) — 源自清华大学的视频生成公司. 由清华大学研究者创立；2024 年 4 月发布 Vidu，此后推出 Q 系列与实时 S 系列模型。 https://www.vidu.com
- **Decart** (6) — 构建实时生成视频与世界模型的 AI 实验室. 初创公司，推出实时生成的类 Minecraft 世界 Oasis 与实时视频到视频模型 MirageLSD，并通过 API 提供。 https://decart.ai
- **Deemos (Hyper3D Rodin)** (6) — Hyper3D Rodin 背后的三维生成公司. 源自上海科技大学的公司，开发 Rodin 系列三维生成模型（Gen-1 基于 CLAY 研究模型，之后有 Gen-1.5、Gen-2、Gen-2.5）和 ChatAvatar 人脸生成，通过 hyper3d.ai 和 API 提供服务。 https://hyper3d.ai
- **Meituan** (6) — 科技公司（MeiGen / LongCat 团队）. 美团的 MeiGen 团队发布了 MultiTalk 和 InfiniteTalk，这是用于音频驱动说话视频与配音的开源模型。 https://www.meituan.com
- **Meshy** (6) — AI 三维生成公司. Meshy 的开发公司，提供文生三维、图生三维、AI 贴图、自动绑定与动画的网页、应用和 API；模型从 Meshy-1（2023 年）迭代到 Meshy 7.1（2026 年 9 月）。 https://www.meshy.ai/
- **Shanghai AI Laboratory** (6) — 位于上海的公共人工智能研究机构. 大型公共科研机构（又称浦江实验室），研究基础模型、具身智能与三维视觉，π³ 重建模型出自这里。 https://www.shlab.org.cn/
- **StepFun** (6) — 中国基础模型公司. 阶跃星辰开发 Step 系列语言、多模态与音频模型，并开源了其中多款。 https://www.stepfun.com
- **USC Institute for Creative Technologies** (6) — 南加州大学下属的大学附属研究中心. 1999 年在美国陆军资助下成立，把人工智能、图形与叙事结合用于训练和健康；虚拟人工具包、SimSensei 与 Bravemind 均出自这里。 https://ict.usc.edu/
- **Alibaba Token Hub (ATH)** (5) — 阿里巴巴集团旗下推出 HappyHorse 与 HappyOyster 的事业群. 阿里巴巴集团旗下事业群，其 AI 创新事业部（前身为淘天集团未来生活实验室）研发通过阿里云百炼提供的 HappyHorse 音视频模型；2026 年还推出了世界模型产品 HappyOyster。 https://www.happyoyster.cn/
- **Epic Games** (5) — 游戏开发商与引擎厂商（Fortnite、Unreal Engine）. Fortnite 与 Unreal Engine 的开发商；2025 年在 Fortnite 中上线可语音对话的 AI 达斯·维达，随后以 Persona 装置（后更名 Conversations）向创作者开放这项技术。 https://www.unrealengine.com
- **Jean-Louis van Gelder** (5) — 马克斯·普朗克犯罪、安全与法律研究所所长；莱顿大学教授. 犯罪学家与心理学家，用 VR 研究犯罪决策（虚拟入室盗窃项目）和“未来自我”干预。 https://csl.mpg.de/en
- **Kyutai** (5) — 非营利开放科学 AI 实验室. Kyutai 是位于巴黎的非营利研究实验室，由 Iliad、CMA CGM 与 Schmidt Sciences 资助，语音模型均公开发布。 https://kyutai.org
- **Luma AI** (5) — 生成式 AI 公司（三维拍摄、视频）. 以 NeRF 拍摄应用和 Genie 文生三维起家，之后把重心转向视频生成（Dream Machine、Ray 系列模型）。 https://lumalabs.ai
- **PixVerse** (5) — AI 视频公司（爱诗科技）. 总部位于北京的 PixVerse 视频生成器与应用的开发者，由爱诗科技打造；2026 年推出实时世界模型 R1 与 R2。 https://pixverse.ai
- **Skywork (Kunlun Tech)** (5) — 昆仑万维旗下人工智能业务. 昆仑万维的人工智能业务，开源 SkyReels 视频模型与 Matrix 世界模型。 https://www.skywork.ai
- **ZJU3DV** (5) — 浙江大学三维视觉组. 浙江大学 CAD&CG 国家重点实验室周晓巍、彭思达团队，长期研究动态人体与场景捕捉。 https://zju3dv.github.io/
- **Hong-Xing (Koven) Yu** (4) — 斯坦福大学研究者. 斯坦福大学吴佳俊组的计算机视觉研究者，WonderJourney 与 WonderWorld 的第一作者。 https://kovenyu.com
- **Pika** (4) — 面向大众的视频生成初创公司. 2023 年由斯坦福博士生创立，以 Pika 1.0 和趣味化编辑特效著称。 https://pika.art
- **Robbyant** (4) — 蚂蚁集团具身智能公司. 蚂蚁集团旗下的具身智能公司，发布面向机器人与空间感知的开源 LingBot 系列模型。 https://technology.robbyant.com
- **Tencent** (4) — 中国科技与游戏公司. 总部位于深圳的互联网与游戏公司；除混元外，其多个研究团队也发表交互式视频方面的工作。 https://www.tencent.com
- **Wayve** (4) — 具身智能自动驾驶公司. 总部位于伦敦的公司，开发端到端驾驶模型，并自 2023 年起推出 GAIA 系列生成式驾驶世界模型。 https://wayve.ai
- **4DV.ai** (3) — 4D 高斯视频创业公司. 基于高斯泼溅开发 4D 视频拍摄、播放与编辑工具的创业公司，CEO 孙佳明是 FreeTimeGS 的合著者。据 Radiancefields.com 报道，其 Infinite Studio 演示获得 SIGGRAPH 2025 Real-Time Live 最佳展示奖。 https://www.4dv.ai
- **Amap (Alibaba)** (3) — 阿里巴巴集团旗下的地图与导航服务，其视觉实验室（CV Lab）研发生成式三维地球与世界模型. 高德是阿里巴巴集团的数字地图与导航服务；其视觉实验室于 2026 年发布了生成式三维地球模型 ABot-Earth。 https://abot-earth.amap.com/
- **Artificial Analysis** (3) — 独立 AI 基准评测公司. 跨服务商评测模型的质量、价格与速度，并运营图像与视频盲投竞技场。 https://artificialanalysis.ai
- **Character.AI** (3) — 面向大众的 AI 角色平台. Character.AI 运营一个大型 AI 角色聊天平台，并开发视频模型（AvatarFX、TalkingMachines）为角色配上面孔。 https://character.ai
- **Doron Friedman** (3) — 赖克曼大学先进现实实验室负责人. 研究虚拟人、远程临场与面向心理健康的 VR；其实验室开发由大语言模型驱动的虚拟人和自动化情境生成流程。
- **Fish Audio** (3) — 语音 AI 公司（Hanabi AI Inc.）. Fish Audio 运营语音合成与声音克隆平台，并发布开源权重的语音合成模型，从 Fish Speech 到 Drama 3。 https://fish.audio
- **HeyGen** (3) — AI 视频虚拟人平台. HeyGen 提供 AI 虚拟人视频制作，并通过 LiveAvatar 提供实时虚拟人流式 API。 https://www.heygen.com
- **Hume AI** (3) — 语音 AI、表达测量与评测公司. Hume AI 开发共情语音接口 EVI、Octave 语音合成模型以及开源的 TADA 模型；2026 年其主打表达测量 API（50 多种语言、600 多个表达维度），以及用于评测真实场景语音 AI 的工具与基准，包括 RW-Voice-EQ Bench。 https://www.hume.ai
- **Jiwen Yu** (3) — 香港大学研究者. 香港大学博士研究者，与快手可灵团队合作研究交互式视频生成。 https://yujiwen.github.io
- **Joon Sung Park** (3) — 人机交互研究者，Simile 联合创始人兼 CEO. 斯坦福大学计算机科学博士，2023 年以 Smallville 论文提出生成式智能体，随后用 1,052 名美国人的两小时访谈构建个体智能体。与 Michael Bernstein、Percy Liang 共同创办 Simile。
- **Lei Zhang** (3) — 人机交互研究者（密歇根大学博士，现任职于新泽西理工学院）. 研究沉浸式创作中的人机共创，从 VRCopilot（密歇根大学）到 Capybara（与普林斯顿 HCI 实验室合作）。
- **Lightricks** (3) — 创意应用公司，LTX 模型开发者. Facetune 与 LTX Studio 的开发者，发布开源的 LTX-Video、LTX-2 与 LTX-2.5 模型。 https://ltx.io
- **MBZUAI Institute of Foundation Models** (3) — 穆罕默德·本·扎耶德人工智能大学（MBZUAI）的基础模型研究院. MBZUAI 下属研究院；2026 年 9 月，其世界模型团队发布了 LOCI（空间线性记忆）与 Memorizon（超出上下文窗口的训练）。
- **Niantic Spatial** (3) — 从 Niantic 独立出来的地理空间 AI 公司. 在 Niantic 于 2025 年出售游戏业务后，专注大型地理空间模型、视觉定位与 AR 地图。 https://www.nianticspatial.com/
- **Ryo Suzuki** (3) — 科罗拉多大学博尔德分校 ATLAS 研究所与计算机系助理教授，Programmable Reality Lab 负责人. 人机交互研究者，研究 AR/VR、实体界面与 AI 的交叉；实验室的“生成式 AR”方向希望把物理世界变成生成式 AI 的画布。 https://ryosuzuki.org
- **SpAItial** (3) — 三维世界模型初创公司（Echo）. 由慕尼黑工业大学教授 Matthias Niessner 联合创立的初创公司，研发空间基础模型；2025 年获 1300 万美元种子轮融资，先后发布 Echo（2025 年 12 月）和 Echo-2（2026 年 4 月）。 https://www.spaitial.ai
- **Tsinghua University FIB Lab** (3) — 清华大学电子工程系研究实验室. 由李勇领导的实验室，研究城市科学与大语言模型智能体；2025 年发布 AgentSociety 模拟器。
- **Zhipu AI** (3) — 源自清华大学的大模型公司. GLM 语言模型及开源 CogVideoX 视频模型（“清影”产品底座）的开发者。 https://www.zhipuai.cn
- **ASU Narrative and Emerging Media Program** (2) — 亚利桑那州立大学的沉浸式叙事研究生项目与实验室. 叙事与新兴媒体（NEM）项目隶属于亚利桑那州立大学 Sidney Poitier 新美国电影学院，由创办人、沉浸式新闻先行者 Nonny de la Peña 主持。其实验室从事体积捕捉与空间叙事的制作和教学。 https://open4dgs.asunemlabs.com/
- **AgiBot (AGIBOT)** (2) — 自研机器人世界模型的人形机器人公司. 2023 年成立于上海的机器人公司，生产远征（A 系列）、灵犀（X 系列）和精灵（G 系列）机器人，并开源机器人数据集（AgiBot World）和模型（Genie Operator-1、Genie Envisioner）。 https://www.agibot.com/
- **Agora** (2) — 实时互动平台. 运营面向音视频 SDK 的全球实时网络，推出对话式 AI 引擎，并支持开源 TEN Framework。 https://www.agora.io
- **Akio Kodaira** (2) — 实时扩散流水线开发者. StreamDiffusion 的主要作者，与 UC Berkeley 等研究者合作完成。
- **Albert "Skip" Rizzo** (2) — 南加州大学创意技术研究所医学虚拟现实部门主任. 临床心理学家，开发了用于 PTSD 暴露疗法的 Virtual Iraq/Afghanistan 与 Bravemind，并主持虚拟病人研究。
- **Baidu** (2) — 中国搜索与人工智能公司（文心）. 百度开发文心（ERNIE）系列模型和百度智能云，其研究人员参与了复旦 Hallo 系列等开源人像动画模型的研发。 https://www.baidu.com/
- **Bernhard Kerbl** (2) — Inria / 维也纳工业大学研究者. 3D 高斯泼溅（SIGGRAPH 2023）共同第一作者，也是其超大场景层级版本的第一作者。
- **Black Forest Labs** (2) — 生成式媒体实验室，FLUX 系列模型的开发者. Black Forest Labs 由 Stable Diffusion 背后的研究者 Robin Rombach、Andreas Blattmann 和 Patrick Esser 于 2024 年创立，开发 FLUX 图像模型；2026 年起推出 FLUX 3，用同一个模型家族覆盖图像、视频、音频和机器人动作。 https://bfl.ai
- **Botao 'Amber' Hu** (2) — 牛津大学研究者；Reality Design Lab 创始人；HoloKit 发明者. 设计师与研究者（清华大学本科、斯坦福大学人工智能硕士），主持 Reality Design Lab 在具身与社交混合现实、思辨设计和生成式未来构想方面的研究；实验室作品曾在 SIGGRAPH、CHI、TEI 与 Ars Electronica 展出。 https://reality.design
- **Chuan Guo** (2) — 人体动作生成研究者. 研究者（阿尔伯塔大学，后进入业界），创建了 HumanML3D 数据集（CVPR 2022）和 MoMask（CVPR 2024）。 https://ericguo5513.github.io/
- **Chuanrui Zhang** (2) — 南洋理工大学博士研究者，字节跳动 Seed 实习生. SIMART（SIGGRAPH 2026）第一作者，该工作在字节跳动 Seed 实习期间与南洋理工大学合作完成。 https://simart-mllm.github.io/
- **Convai** (2) — 面向游戏与 XR 角色的对话式 AI 平台. 为 Unreal Engine、Unity 与网页三维场景提供能说话、感知和行动的角色引擎与插件；2023 年与英伟达用 ACE 合作制作了 Kairos 演示。 https://convai.com/
- **Daniel Freeman** (2) — 牛津大学临床心理学教授. 主持牛津大学针对恐高、偏执以及精神病患者广场回避（gameChange）的自动化 VR 治疗研究。 https://gamechangevr.com/
- **Domna Banakou** (2) — 虚拟具身研究者（巴塞罗那大学 EventLab）. 研究虚拟身体与场景的渐进变化如何改变知觉、态度与焦虑。
- **Duo Wang** (2) — 伊利诺伊大学厄巴纳-香槟分校传媒学院研究者. EmSim 的第一作者：这是一个由大语言模型评分、在警校学员中试用的 VR 冲突降级模拟器。
- **Evonne Ng** (2) — 双人互动行为与手势生成研究者. Evonne Ng（加州大学伯克利分校，后加入 Meta）主导了 Learning to Listen（CVPR 2022）和 Audio2Photoreal（2024），建模对话中倾听者的脸和身体如何回应。 https://evonneng.github.io
- **Fudan Generative Vision Lab** (2) — 复旦大学的生成式视觉研究团队. 复旦大学 Siyu Zhu 带领的研究团队，发布了多款开源的音频驱动人像动画模型，包括 Hallo 系列（2024–2025）和 Hallo-Live（2026），其中多项与百度合作完成。 https://fudan-generative-vision.github.io/
- **Guy Tevet** (2) — 特拉维夫大学研究者. 特拉维夫大学研究者（与 Amit Bermano、Daniel Cohen-Or 合作），人体动作扩散模型 MDM（ICLR 2023）第一作者。 https://guytevet.github.io/
- **Haozhe Xie** (2) — 南洋理工大学 S-Lab 研究者. 南洋理工大学刘子纬 S-Lab 的研究者，CityDreamer 与 CityDreamer4D 的第一作者。 https://www.infinitescript.com
- **Huadai Liu** (2) — 音频生成研究者（浙江大学）. Huadai Liu 在浙江大学研究文本、视频与空间音频的生成。
- **InSpatio** (2) — 构建三维与 4D 世界模型的中国空间智能初创公司. 其 INSPATIO-WORLD 论文与浙江大学三维视觉研究者（章国锋、鲍虎军）合著；公司发布了 InSpatio-World、InSpatio-WorldFM、QuerySplat 等开源模型。 https://www.inspatio.com/
- **Inria GraphDeco** (2) — Inria 图形学研究组. 由 George Drettakis 领导的 Inria 蔚蓝海岸大学研究组，3D 高斯泼溅及其层级扩展的出处。 https://team.inria.fr/graphdeco/
- **Inworld AI** (2) — 实时 AI 公司，前身是游戏 AI 角色引擎. 2021 年成立，最初为游戏 AI 角色打造引擎，育碧 NEO NPC 与英伟达 Covert Protocol 演示都使用了它。到 2026 年，它主要推广实时语音模型（TTS、STT、语音到语音）以及面向消费级 AI 应用的运行时。 https://inworld.ai/
- **JD.com** (2) — 中国电商与科技公司. 中国零售与科技集团，其 JoyAI 团队通过 jd-opensource 发布开源模型。 https://www.jd.com
- **Jia-Peng Zhang** (2) — 清华大学研究者. 清华大学研究者，与 VAST 合作的 UniRig（SIGGRAPH 2025）第一作者。 https://zjp-shadow.github.io/
- **Jianyuan Wang** (2) — 牛津 VGG / Meta AI 研究者. VGGT（CVPR 2025 最佳论文）与 VGGT-Ω（CVPR 2026 Oral）第一作者，牛津视觉几何组与 Meta 的合作工作。
- **Jiawei Ren** (2) — 南洋理工大学 S-Lab / NVIDIA 研究者. DreamGaussian4D 与 L4GM（NeurIPS 2024，与 NVIDIA 合作）的第一作者。
- **Jim Blascovich** (2) — 社会心理学家，加州大学圣塔芭芭拉分校. 共同创办加州大学圣塔芭芭拉分校的虚拟环境与行为研究中心，倡导把沉浸式 VR 作为社会心理学的研究方法。
- **Jiraphon Yenphraphai** (2) — 普渡大学博士研究者. 普渡大学博士研究者（导师 Raymond A. Yeh），与 Snap Research 合作完成的 ShapeGen4D（ICLR 2026）第一作者。 https://domejiraphon.github.io/
- **Jonathan T. Barron** (2) — Google DeepMind 研究科学家. Google 研究者，mip-NeRF、mip-NeRF 360、Zip-NeRF 等工作以及多项辐射场质量基准的作者。
- **Jonathon Luiten** (2) — Meta 研究者. Dynamic 3D Gaussians（3DV 2024）第一作者，在 Meta 参与了 BulletGen。
- **Joonghyuk Shin** (2) — 首尔大学研究者，与 Roblox 合作的“有状态视频世界模型”研究第一作者. 论文《视频世界模型能追踪看不见的世界状态吗？》（2026）的第一作者，合作者为 Roblox 的 Yicong Hong 与 Xun Huang。 https://joonghyuk.com/
- **Junchao Huang** (2) — 香港中文大学（深圳）研究者，SolarWM 第一作者. SolarWM（2026）的第一作者，该工作为长时视频世界模型提供完全开放的数据与训练技术栈；他也是 WorldCast 的合作者。 https://junchao-cs.github.io/SolarWM-Web/
- **Junxuan Li** (2) — Meta Codec Avatars 实验室研究科学家. Junxuan Li 是 URAvatar（SIGGRAPH Asia 2024）和大规模 Codec Avatars（CVPR 2026）的第一作者。 https://junxuan-li.github.io
- **KRAFTON** (2) — 电子游戏发行商. 韩国游戏公司，发行《绝地求生》与 inZOI；与英伟达 ACE 合作推出运行在本地小语言模型上的“可共玩角色”（CPC）。 https://www.krafton.com/
- **Kaining Ying** (2) — 复旦大学研究者，WBench 第一作者. WBench（2026）的第一作者。WBench 是复旦大学与美团 LongCat 团队构建的交互视频世界模型多轮评测基准，并设有公开排行榜。 https://meituan-longcat.github.io/WBench/
- **Kandinsky Lab** (2) — Kandinsky 图像与视频模型的研发团队. 发布 Kandinsky 图像、视频与世界模型的研究团队，多数模型为开源权重；Kandinsky 6.0 Video（2026）可生成带同步音频的视频。 https://kandinskylab.ai
- **Keiichi Ihara** (2) — Programmable Reality Lab（科罗拉多大学博尔德分校）与筑波大学博士生. 人机交互研究者，构建把电影、教学视频等二维媒介转化为空间内容的混合现实系统。
- **Lihe Yang** (2) — 香港大学研究者. 香港大学赵恒爽组的博士研究者，与字节跳动（TikTok）合作的 Depth Anything 与 Depth Anything V2 的第一作者。 https://liheyoung.github.io
- **Manycore Tech** (2) — 杭州公司，运营酷家乐室内设计平台，并开源空间智能模型. 群核科技运营酷家乐室内设计平台，并开源了 SpatialLM（2025）和 SpatialGen（2025）等空间智能模型。 https://manycoretech.com/
- **Mar Gonzalez-Franco** (2) — XR 研究科学家（Google；曾任职于微软研究院）. 从事化身、具身与社交 XR 研究的神经科学家与工程师，主导了米尔格拉姆范式的 VR 复现研究。
- **Matthew Tancik** (2) — 研究者，Nerfstudio 联合创建者. NeRF 合著者，在伯克利主导了 Nerfstudio，后加入 Luma AI。
- **Michael Wiesing** (2) — 巴塞罗那大学 EventLab 研究员. 研究 VR 体验如何延续到物理现实中的信念与行动。
- **Mingyu Ouyang** (2) — 人工智能研究者（新加坡国立大学）. 新加坡国立大学研究者；Player-1（2026）的第一作者，该工作完成于腾讯 ARC 实验室实习期间。
- **NAVER LABS Europe** (2) — NAVER 的欧洲研究院. 韩国 NAVER 公司位于格勒诺布尔的研究中心，DUSt3R / MASt3R 系列三维基础模型的出处。 https://europe.naverlabs.com/
- **PICO** (2) — 字节跳动旗下的 VR 与混合现实头显厂商. 2021 年被字节跳动收购的头显公司，产品包括 PICO 4 Ultra 混合现实头显、PICO G3 与 Neo3 系列以及 PICO OS。 https://www.picoxr.com/global
- **PlayCanvas** (2) — 网页图形引擎公司（Snap 旗下）. 开发开源 PlayCanvas 引擎与 SuperSplat 高斯泼溅编辑器。 https://playcanvas.com/
- **Qianqian Wang** (2) — 加州大学伯克利分校研究者. 伯克利研究者，Shape of Motion 与 CUT3R 第一作者。
- **RVC-Boss** (2) — 开源语音 AI 开发者（RVC、GPT-SoVITS）. 以 GitHub 账号 RVC-Boss 为人所知的中国开发者，是 Retrieval-based Voice Conversion WebUI（2023）和 GPT-SoVITS（2024）的主要开发者之一，这两个项目都是 GitHub 上星标最多的开源语音项目之一。
- **Reality Design Lab** (2) — 由 Botao 'Amber' Hu 主持的混合现实独立设计研究实验室. 以“设计新现实”为宗旨，创作混合现实艺术作品，开发开源工具（HoloKit、HoloMask、Unity 版 MultipeerConnectivity），并开展教学项目；作品曾在 SIGGRAPH、CHI、IEEE VR 与 Ars Electronica 展出。 https://reality.design
- **Runjia Li** (2) — 牛津大学 VGG 博士研究者，VMem 第一作者. VMem（ICCV 2025 Highlight）的第一作者；该工作与 Philip Torr、Andrea Vedaldi、Tomas Jakab 合作，提出以面元为索引的视图记忆，使交互式场景视频保持一致。
- **Ruofei Du** (2) — Google XR 交互感知与图形负责人. 研究面向 XR 的交互图形与 AI，主导 XR Blocks，参与 Thing2Reality 与 Sensible Agent。 https://duruofei.com
- **Samsung Electronics** (2) — 电子公司；Galaxy XR 头显制造商. 与谷歌、高通共同开发 Android XR，并于 2025 年 10 月推出 Galaxy XR 头显。 https://www.samsung.com
- **Sand AI** (2) — 视频生成初创公司. 2025 年 4 月开源了 240 亿参数的自回归视频模型 MAGI-1。 https://sand.ai
- **Seedleap.ai** (2) — 推出 Zing 世界模型及其 Loopit 网页应用的 AI 公司. 2026 年 9 月发布开源权重的实时世界模型 Zing-0.5，支持键盘与文字联合控制，并提供基于 SGLang 的服务部署方案以及网页应用 zing.loopit.me。 https://zing.loopit.me/
- **SenseTime** (2) — 人工智能公司（日日新 SenseNova 大模型、商汤绝影）. 2014 年成立、在香港上市的人工智能公司，以计算机视觉、日日新 SenseNova 大模型和智能驾驶业务商汤绝影闻名，其“开悟”世界模型可生成驾驶和机器人场景。 https://www.sensetime.com/en
- **Sesame** (2) — 语音 AI 与硬件公司. Sesame 由 Oculus 联合创始人 Brendan Iribe 参与创立，开发对话式语音智能体与对话语音模型 CSM，并已宣布眼镜产品。 https://www.sesame.com
- **Shenyuan Gao** (2) — 香港科技大学博士研究者. 香港科技大学研究者，研究世界模型：与 OpenDriveLab 合作研究驾驶，并与美国的合作者研究潜动作模型。
- **Silicon Intelligence (Duix)** (2) — 数字人公司. 硅基智能以 Duix 品牌为直播带货、客服和营销打造数字人，并开源了 Duix-Avatar（离线视频克隆，前身为 HeyGem）和 Duix-Mobile（端侧实时交互数字人）。 https://www.duix.com
- **Soul AI Lab** (2) — 社交应用 Soul 的 AI 实验室. Soul AI Lab 是社交平台 Soul 的研究部门，开源了 14B 实时流式虚拟人模型 SoulX-FlashTalk。
- **Stijn Spanhove** (2) — In The Pocket 公司 XR 开发者；Snap Spectacles 创作者. 持续发布把 AR 眼镜、Vision Pro 与生成模型结合起来的短小概念验证。
- **Suno** (2) — AI 音乐公司. Suno 打造了被广泛使用的歌曲生成器，能根据提示写出并演唱完整歌曲。 https://suno.com
- **Synthesia** (2) — 企业级 AI 视频与虚拟人平台. Synthesia 为企业培训和内部沟通制作 AI 虚拟人视频，2026 年加入实时交互虚拟人和用于角色扮演与访谈的 Sessions 平台。 https://www.synthesia.io
- **Tabitha Peck** (2) — 戴维森学院计算机科学家. 研究虚拟具身与化身效应，2013 年与 Mel Slater 团队合作的“黑人化身与内隐偏见”研究的第一作者。
- **Tesla** (2) — 电动汽车、能源与机器人公司（完全自动驾驶 FSD、Optimus 人形机器人）. 开发端到端的完全自动驾驶网络和 Optimus 人形机器人，训练数据来自其车队视频；2025 年介绍了一个神经世界模拟器，能根据驾驶动作生成整车所有摄像头的画面。 https://www.tesla.com/AI
- **Unity** (2) — 游戏引擎公司. Unity 引擎的开发者，大量 XR 与移动游戏以及许多 VR 研究实验室都在用它。 https://unity.com
- **Wangbo Yu** (2) — 北京大学博士研究者. ViewCrafter（2024，TPAMI 2025）及其后续视频世界模型 WorldCrafter（2026）的第一作者。
- **Weihao Tan** (2) — 人工智能研究者，游戏智能体方向. Cradle（2024）与 Lumine（2025，字节跳动 Seed）的第一作者：前者通过截图和键鼠输出游玩《荒野大镖客 2》，后者能实时完成数小时的《原神》任务。
- **Wenqiang Sun** (2) — 香港科技大学博士研究者. DimensionX 的共同第一作者，这是香港科技大学与清华大学的开源图像到三维 / 4D 场景方法。
- **XPeng** (2) — 拥有自研驾驶世界模型团队的电动汽车公司. 总部位于广州的电动汽车与机器人公司，其智能驾驶团队开发视觉-语言-动作驾驶策略，并由 GWM 团队构建用于训练和测试这些策略的生成式世界模型。 https://www.xpeng.com/
- **Xiaomi** (2) — 拥有 MiMo 大模型团队的中国消费电子公司. 小米生产手机、智能家居设备和电动汽车；其 MiMo 团队发布开源的语言、视觉、具身和音频模型，其中包括 MiMo-Audio（2025）。 https://www.mi.com/
- **Xinyu Wang** (2) — 流式视频编辑研究者. 清华大学研究者，LiveEdit（ECCV 2026）第一作者。 https://live-edit.github.io/
- **Yang-Tian Sun** (2) — 香港大学博士研究者. Yang-Tian Sun是 Stereo World Model（CVPR 2026）的第一作者，该工作由香港大学与 VAST、字节跳动 Pico 合作完成。 https://sunyangtian.github.io/
- **Yanqin Jiang** (2) — 中国科学院自动化研究所博士研究者. Consistent4D 与 Animate3D 的第一作者，这两项工作分别是视频到 4D 和为现有三维模型添加动画的早期参照。
- **Yihang Luo** (2) — 南洋理工大学 S-Lab 博士研究者. 南洋理工大学 S-Lab 吕健勤（Chen Change Loy）课题组研究者，4RC（ICML 2026）第一作者。 https://yihangluo.com/
- **Zhaoxi Chen** (2) — 南洋理工大学 S-Lab 博士研究者. 前馈式图像到 4D 模型 4DNeX 的第一作者。 https://frozenburning.github.io
- **Zheng-Hui Huang** (2) — Alaya Lab 研究者. Alaya Lab（Alaya Studio）的研究者，研究世界渲染以及带显式、可执行状态的世界模型。
- **Zijie Wu** (2) — 华中科技大学博士研究者. AnimateAnyMesh（ICCV 2025，与阿里巴巴达摩院合作）和 R-DMesh（SIGGRAPH 2026，与腾讯混元合作）的第一作者。
- **Ziming Li** (2) — 罗切斯特理工学院研究员. Roshan Peiris 实验室中面向自闭症人士的大语言模型 VR 职场沟通训练研究（CHI EA 2024）的第一作者。
- **Ziqi Huang** (2) — 南洋理工大学 S-Lab 研究者. 在刘子纬课题组研究视频生成及其评测，VBench 与 VBench++ 的第一作者。 https://ziqihuangg.github.io
- **xAI (SpaceXSI)** (2) — Grok 背后的 AI 公司；其 2026 年的页面使用 SpaceXSI 名称. xAI 开发 Grok 系列模型，以及 Grok Voice 语音到语音与语音转写 API。 https://x.ai
- **1X Technologies** (1) — 人形机器人公司. 挪威与美国背景的人形机器人公司，产品包括 EVE 与 NEO。 https://www.1x.tech
- **ACE Robotics** (1) — 开悟（Kairos）世界模型背后的具身智能公司. 由商汤联合创始人王晓刚于 2025 年创立的具身智能公司，与商汤共同开发开悟（Kairos）世界模型，以及 ACE-Brain 系列机器人基础模型。 https://www.acerobotics.com/
- **ARVORE Immersive Experiences** (1) — VR 游戏与沉浸式体验工作室. ARVORE 是 VR 三部曲《Pixel Ripped》、《Yuki》和《The Boys: Trigger Warning》的开发工作室；通过《Fabula Rasa》转向由大语言模型角色驱动的叙事体验。 https://arvore.io
- **Aashish Rai** (1) — 布朗大学交互式三维视觉与学习实验室博士研究者. PackUV（CVPR 2026）与 UVGS 的第一作者，这两项工作把高斯泼溅映射为 UV 图像，使其能像视频一样存储与传输。
- **Adventists AI** (1) — 语音智能体公司（Sophon-Realtime、DuplexJev）. Adventists AI 为 AI 陪伴设备和应用开发语音智能体软件与模型，在墨尔本、深圳和上海设有办公室。2026 年秋，它以 Apache 2.0 许可开源了语音决策模型 DuplexJev 和全双工语音模型系列 Sophon-Realtime。 https://www.adventists.ai/
- **Ailing Zeng** (1) — 人体动作与角色生成研究者. Ailing Zeng 是 LPM 1.0（2026）的第一作者和共同负责人，这是一个面向实时对话的 17B 视频角色表演模型。 https://large-performance-model.github.io
- **Akilan Amithasagaran** (1) — CLiVR（2025）第一作者. 与医学教育合作者一起开发了 CLiVR——一个基于 Meta Quest 3、由大语言模型驱动的虚拟病人系统。
- **Alessio Grancini** (1) — AR 工程师；Snap Spectacles 开发者关系. AR 工程师（曾任职 Magic Leap），制作并讲解 Spectacles 实验项目。 https://www.alessiograncini.com
- **Alexander Raistrick** (1) — 普林斯顿视觉与学习实验室研究者. 普林斯顿大学邓嘉组的博士研究者，Infinigen、Infinigen Indoors 与 ProcFunc 的第一作者。 https://infinigen.org
- **Alexander Scarlatos** (1) — 马萨诸塞大学阿默斯特分校博士研究者，在 Google DeepMind 实习期间完成 ReaLJam. ReaLJam（CHI 2025）第一作者。ReaLJam 是让音乐人与经强化学习微调的 Transformer 实时即兴合奏的应用与协议。
- **Alibaba Quark** (1) — 阿里巴巴夸克 / 千问应用研究团队. 阿里巴巴千问应用事业群的夸克团队与中国科学技术大学合作发布了 14B 流式虚拟人模型 Live Avatar。
- **Alibaba Taobao & Tmall Group (TaoLive AIGC)** (1) — 阿里巴巴电商直播 AI 团队. 阿里巴巴淘天集团的淘宝直播 AIGC 团队为直播带货开发数字人模型，并开源了实时音视频数字人模型系列 TaoMate（2026）。
- **Allen Institute for AI (Ai2)** (1) — 非营利 AI 研究机构. 非营利研究机构，开发了 AI2-THOR、ProcTHOR、Objaverse 与 Holodeck。 https://allenai.org
- **Alon Shoa** (1) — 赖克曼大学先进现实实验室研究员. 开源 XR 大语言模型虚拟人平台 Milo 的开发者。
- **Altera (Fundamental Research Labs)** (1) — AI 智能体初创公司. 构建自主数字人的初创公司；2024 年推出 Project Sid，在 Minecraft 中模拟 10 到 1,000 多个 LLM 智能体。其 YouTube 频道现名 Fundamental Research Labs。
- **Alvaro Collet** (1) — 微软研究者（2015）. 《High-Quality Streamable Free-Viewpoint Video》（SIGGRAPH 2015）第一作者，该系统是微软混合现实捕捉工作室的基础。
- **Amazon** (1) — 亚马逊（AWS 与 Amazon AGI）. 亚马逊开发 Nova 系列基础模型，在 AWS Bedrock 上提供服务。 https://aws.amazon.com/ai/generative-ai/nova/
- **Amina Kobenova** (1) — 人机交互研究者；与微软合作者完成 Social Conjuring 的第一作者. 研究虚拟世界中借助生成式 AI 的多人社交创作；合作者包括 Judith Amores 与 Jaron Lanier。
- **Amir Bar** (1) — Meta FAIR 研究员，导航世界模型第一作者. 计算机视觉研究者（Meta FAIR、特拉维夫大学），研究视觉预测与世界模型。 https://www.amirbar.net
- **Amir Mann** (1) — 以色列理工学院研究者. 以色列理工学院研究者（与 Or Litany 合作），VideoMDM 第一作者；该工作用视频中的二维姿态训练三维动作扩散模型。 https://videomdm.github.io/
- **Anam** (1) — 实时交互虚拟人公司. Anam 开发 CARA 系列实时虚拟人扩散模型，并提供面对面 AI 智能体的 API。 https://anam.ai
- **Andreessen Horowitz (a16z)** (1) — 风险投资机构（a16z 基础设施团队）. 风险投资机构，其基础设施团队于 2023 年与 Convex 合作发布 AI Town：一个 MIT 许可、可在浏览器中运行的 LLM 角色小镇起步套件。 https://a16z.com/
- **Andrew Liu** (1) — Google Research 研究者. Infinite Nature（ICCV 2021）的第一作者，与 Noah Snavely、Angjoo Kanazawa 等在 Google Research 合作。
- **Andy Serkis** (1) — 演员、导演，Imaginarium Productions 联合创始人. 以动作捕捉表演闻名的演员与导演（咕噜、凯撒），其伦敦工作室 Imaginarium 从事表演捕捉与沉浸式叙事。 http://www.imaginariumuk.com
- **Angela L. Jimenez** (1) — 普渡大学 Christos Mousas 虚拟现实实验室研究者. ISMAR 2026 一项工作的第一作者：把录制的讲座视频转换为带大语言模型教学智能体的 VR 讲座，并开展对比研究。
- **Anuttacon** (1) — AI 游戏工作室. 由米哈游联合创始人蔡浩宇创办的 AI 原生游戏工作室；2025 年发布《Whispers from the Star》。 https://www.anuttacon.com/
- **Anything World** (1) — AI 绑定与动画公司. 为任意三维模型（包括动物和交通工具）提供自动绑定与动画的公司，提供网页应用和游戏引擎插件。 https://anything.world/
- **Applied Intuition** (1) — 车辆软件与自动驾驶仿真公司. 为汽车、卡车和国防客户提供仿真、自动驾驶与车辆软件工具，并以 Applied Intuition Research 名义发表研究。 https://www.appliedintuition.com/
- **AppliedVR** (1) — 数字疗法公司. RelieVRx 的开发商，这是一款经美国 FDA De Novo 途径授权、用于慢性下背痛的居家 VR 项目。 https://www.appliedvr.io/
- **Arash Javanbakht** (1) — 韦恩州立大学压力、创伤与焦虑研究诊所精神科医生. 曾在 HoloLens 上开展针对蜘蛛与犬类恐惧症的增强现实暴露疗法随机试验，并开发了 ExpandXR：一个角色可由 AI 角色扮演智能体驱动的 AR 暴露平台。
- **Arcturus** (1) — 体积视频软件公司. HoloSuite 的开发者，这套工具用于编辑、压缩与流式传输体积视频，后来转向基于高斯泼溅的体育回放。 https://arcturus.studio/
- **Arena (formerly LMArena)** (1) — 众包 AI 评测平台. 源自加州大学伯克利分校的 LMSYS Chatbot Arena，运营文本、视觉、图像与视频模型的公开盲投排行榜。 https://arena.ai
- **Ars Electronica Futurelab** (1) — Ars Electronica 的艺术与科技研究实验室. 处于艺术、技术与社会交叉点的跨学科实验室，以 Deep Space 8K 及与产业伙伴的合作闻名。 https://ars.electronica.art/futurelab/en/
- **Art from the Machine** (1) — 独立模组开发者. 以化名活动的开发者，开发了开源模组 Mantella，让《上古卷轴 V：天际》与《辐射 4》中的 NPC 能进行由语言模型驱动的语音对话。
- **Aryan Vijay Bhosale** (1) — 马里兰大学帕克分校研究者. DuplexWorld-Omni 的共同第一作者，该工作在 Centific 实习期间与马里兰大学 Dinesh Manocha 团队合作完成。 https://aryanvib.github.io
- **Astronex** (1) — 机器人与世界模型团队. 开源实时世界模型基座 Astronex-World 1.0（2026）的发布团队，通过 GitHub 组织 Astronex-Robotics 发布；其他公开信息很少。 https://world.astronex.com.cn/
- **Atlantic Studios** (1) — 由 Anthony Geffen 创立的纪实与沉浸式内容制作公司. 伦敦制作公司（原名 Atlantic Productions），以与 David Attenborough 合作的自然历史影片和 VR、XR 纪录片知名。 https://www.atlanticstudios.co.uk
- **Autodesk Research** (1) — Autodesk 的研究部门. 专注设计、制造与人机交互的产业研究团队，长期在 UIST 和 CHI 发表创作工具方面的研究。 https://www.research.autodesk.com/
- **Avaturn Live** (1) — 实时交互虚拟人公司. Avaturn Live 开发实时交互虚拟人，发布了包含模型权重、渲染器和服务后端的开源方案 AVTR-1。 https://avaturn.live
- **Aviad Dahan** (1) — 特拉维夫大学研究者. Aviad Dahan 是 SepGen（2026）的第一作者。该工作来自特拉维夫大学，合作者包括 Lior Wolf、Raja Giryes 和谷歌的研究者，是一个多音轨音视频生成与分离模型。 https://sepgen.github.io/
- **Axon** (1) — 公共安全科技公司（TASER 电击器、执法记录仪）. TASER 电击武器与警用执法记录仪的制造商，也为警员提供 VR 训练。 https://www.axon.com/products/vr
- **Bangbang Yang** (1) — 字节跳动 PICO 混合现实团队研究者. 研究面向 XR 的神经渲染与场景编辑。 https://ybbbbt.com/
- **Barbara Olasov Rothbaum** (1) — 埃默里大学精神病学教授. 临床心理学家，她 1995 年的试验是最早的虚拟现实暴露疗法对照研究之一。
- **Beijing Academy of Artificial Intelligence (BAAI)** (1) — 非营利人工智能研究机构. 位于北京的非营利研究机构；其智能体团队发布了 Cradle，一个在商业游戏与软件中测试的通用计算机控制框架。 https://www.baai.ac.cn/
- **Ben Mildenhall** (1) — 研究者，World Labs 联合创始人. NeRF（2020）第一作者，后在 Google Research 工作，现为 World Labs 联合创始人。
- **Ben Poole** (1) — 谷歌研究科学家. 谷歌研究员，DreamFusion 第一作者，该论文提出了用于文生三维的分数蒸馏采样（SDS）。
- **Beyond Presence** (1) — 实时 AI 虚拟人公司. Beyond Presence（Beyond Presence GmbH，2024 年成立）开发 Genesis 实时虚拟人模型，既作为现有语音智能体的“语音转视频”层出售，也提供面向销售、招聘、辅导和教学的托管视频智能体。 https://www.beyondpresence.ai
- **Biao Jiang** (1) — 复旦大学研究者. 复旦大学研究者，与腾讯合作的 MotionGPT（NeurIPS 2023）第一作者。
- **Binbin Huang** (1) — 上海科技大学研究者. 2D 高斯泼溅（SIGGRAPH 2024）第一作者。
- **Bing Li** (1) — 山东大学研究者. CyberSelf 的第一作者：在这个 VR 系统中，人们与一个外貌和声音都像自己的大语言模型化身对话。
- **Binyang Han** (1) — 新西兰坎特伯雷大学研究者. IEEE VR 2026 一项研究的第一作者：在 XR 中，一个大语言模型驱动的具身智能体在目标冲突的两人之间进行调解。
- **Blender Foundation** (1) — 开源三维创作软件 Blender 的非营利管理机构. Blender 基金会与 Blender 研究所负责协调 Blender 的开发。Blender 是免费开源的三维套件，涵盖建模、动画、模拟与渲染，被工作室、学校和爱好者广泛使用。 https://www.blender.org
- **Blockade Labs** (1) — Skybox AI 的开发者. 开发 Skybox AI 的初创公司：一个生成 360° 等距柱状天空盒与环境的网页工具和 API。 https://www.blockadelabs.com
- **Bodyswaps** (1) — 软技能培训公司. 为学生和员工打造在 VR 与浏览器中进行的 AI 化身角色扮演，并提供自动反馈。 https://bodyswaps.co/
- **Bohong Chen** (1) — 浙江大学 CAD&CG 国家重点实验室研究者. 浙江大学 CAD&CG 国家重点实验室周昆课题组研究者，EchoAvatar（SIGGRAPH 2026）第一作者。 https://github.com/RobinWitch
- **Boson AI** (1) — 语音与音频人工智能公司（Higgs 系列模型）. Boson AI 由 Alex Smola 与李沐于 2023 年创立，开发 Higgs 系列语音、音频与虚拟人模型以及智能体平台，团队分布在圣克拉拉、多伦多和巴里。 https://www.boson.ai/
- **Bowen Xue** (1) — 斯坦福大学研究者. Bowen Xue 是 Ring Forcing（ECCV 2026）的第一作者，该工作在斯坦福大学完成，合作者包括张吕敏（Lvmin Zhang）、Maneesh Agrawala 以及字节跳动的研究者。 https://ringforcing.com
- **Bowen Zhang** (1) — 中国科学技术大学博士研究者. 与微软亚洲研究院合作的视频到 4D 扩散模型 Gaussian Variation Field Diffusion（ICCV 2025）的第一作者。
- **Boyuan Chen** (1) — 麻省理工学院研究者，Diffusion Forcing 第一作者. 麻省理工学院的博士研究者，研究视频世界模型与机器人学习。 https://boyuan.space
- **Brian Nlong Zhao** (1) — 伊利诺伊大学厄巴纳-香槟分校博士研究者. 伊利诺伊大学厄巴纳-香槟分校 James M. Rehg 课题组研究者，与斯坦福大学 Jiajun Wu、剑桥大学 Shangzhe Wu 合作完成的 Kirin（ECCV 2026）共同第一作者。 https://briannlongzhao.github.io/
- **Byungjun Kim** (1) — 首尔大学博士研究者. Twin-in-the-Loop 的第一作者，该工作在首尔大学 Hanbyul Joo 实验室与英伟达研究者合作完成。 https://twin-in-the-loop.github.io/
- **CAMEL-AI** (1) — 开源多智能体研究社区. CAMEL 多智能体框架与 OASIS 背后的开源社区；OASIS 是可容纳一百万个 LLM 智能体的社交媒体模拟器。 https://www.camel-ai.org/
- **Canyu Zhao** (1) — 浙江大学与腾讯 ARC Lab 研究者. JiT-World 的共同第一作者，该工作由浙江大学与腾讯 ARC Lab、南京大学合作完成。 https://volcverse.github.io/JiT-World/
- **Chan In Sio** (1) — 香港理工大学研究者. 与 Lik-Hang Lee 合作，ISMAR 2026 一项比较消息、网页纪念与 VR 仪式三种数字宠物告别方式的研究的第一作者。
- **Chang Hoon Lee** (1) — 韩国文化产业振兴院（KOCCA）新内容学院研究者、制作人. 带领三人团队制作了一件把电影、可漫游三维空间与大语言模型聊天机器人连在一起的装置，并与临场感理论学者 Kwan Min Lee（新加坡南洋理工大学）合作撰文分析。
- **Chao Liu** (1) — NVIDIA 研究科学家. Causal PDD 的共同第一作者，来自 NVIDIA 的生成式 AI 研究组，合作者来自伊利诺伊大学厄巴纳-香槟分校、多伦多大学和斯坦福大学。 https://chaoliucxcl.github.io/
- **Chaoyang Wang** (1) — Snap Research 研究科学家. Snap 4D 视频扩散模型系列 4Real-Video 与 4Real-Video-V2 的第一作者。
- **Chaoyue Song** (1) — 南洋理工大学博士研究者. 南洋理工大学研究者，与字节跳动 Seed 合作的 Puppeteer（NeurIPS 2025 亮点论文）和 MagicArticulate 第一作者。 https://chaoyuesong.github.io/
- **Chen Geng** (1) — 斯坦福大学博士研究者. 斯坦福大学 Jiajun Wu 课题组研究者，NeuROK（CVPR 2026）第一作者。 https://chen-geng.com
- **Chen Tessler** (1) — 英伟达研究科学家. 英伟达研究科学家，研究基于物理的角色控制；MaskedMimic（SIGGRAPH Asia 2024）第一作者，并维护 ProtoMotions。
- **Chen Yang** (1) — 长春理工大学研究者. 与 Chunyi Chen 合作研究协同虚拟环境，《One Word, One World》（Virtual Reality，2026）第一作者。
- **Cheng Peng** (1) — 清华大学研究者. FlexAvatar（CVPR 2026）及其扩展版 FlexAvatar++ 的共同第一作者，来自清华大学 Yebin Liu 的研究组，并与字节跳动合作。 https://pengc02.github.io/
- **Cheng-Chih Tsai** (1) — 台湾科技大学研究者. 与 Tse-Yu Pan、Ping-Hsuan Han 合作研究生成式 VR 原型工具，DreamCraft（IEEE VR 2026）第一作者。
- **Cheng-Kuang Chang** (1) — 麻省理工学院 CSAIL 研究者. Cheng-Kuang Chang 是 D2（2026）的第一作者。该工作在麻省理工学院 CSAIL 与 MIT-IBM Watson AI Lab 合作完成，把回合制口语语言模型转换为全双工模型。 https://d2-duplex-demo.github.io/
- **Chengqian Ma** (1) — 北京大学研究者. Chengqian Ma 是 Motion-Omni（2026）的第一作者。这是一个开源的语音对话模型，可在生成语音的同时生成面部、手部和全身动作。 https://step-out.github.io/Motion-Omni-Page/
- **Chenxu Zhou** (1) — 浙江大学 CAD&CG 国家重点实验室研究者. 浙江大学周晓巍团队（ZJU3DV）的研究者，研究体积视频与 4D 重建。
- **Chong Bao** (1) — 浙江大学 CAD&CG 国家重点实验室研究者. Chong Bao 是浙江大学 CAD&CG 国家重点实验室的研究者，Archon（CVPR 2026）的第一作者；该统一多模态数字人模型与 Google 和 Google DeepMind 合作完成。 https://zju3dv.github.io/archon/
- **Chuhan Zhang** (1) — Google DeepMind 研究科学家. D4RT 的第一作者，该论文获 CVPR 2026 最佳论文奖，研究前馈式 4D 重建与追踪。
- **Chuqiao Li** (1) — 图宾根大学博士研究者. 图宾根大学与图宾根 AI 中心 Gerard Pons-Moll 课题组研究者，FrankenMotion（CVPR 2026）第一作者。 https://coral79.github.io/
- **Claire Nee** (1) — 朴次茅斯大学司法心理学教授. 研究入室盗窃者的专业技能与决策，共同领导虚拟入室盗窃项目。
- **Cong Wei** (1) — 滑铁卢大学博士研究者. Cong Wei 是滑铁卢大学的博士研究者，MoCha（2025）的第一作者。该工作与 Meta GenAI 团队合作完成，可根据语音和文本生成电影风格的说话角色，包括两个角色之间的对话。 https://congwei1230.github.io/MoCha/
- **Connor Powelson** (1) — 刑事司法研究者. 2025 年一项关于警察在精神健康协同出警中如何决策的 VR 出声思维研究的第一作者。
- **Cyrus Vachha** (1) — 加州大学伯克利分校电子工程与计算机系研究者. 研究沉浸式三维创作与辐射场（NeRF、高斯泼溅），与 Björn Hartmann 合作。
- **D-ID** (1) — 数字人与可视化 AI 智能体公司. D-ID 能让照片中的人脸动起来，并提供实时的可视化 AI 智能体；2026 年推出面向交互与脚本场景的 V4 Expressive 虚拟人。 https://www.d-id.com
- **Daily** (1) — WebRTC 音视频基础设施公司. 提供实时视频 API，维护开源智能体框架 Pipecat 与 Pipecat Cloud。 https://www.daily.co
- **Dan Pollak** (1) — 赖克曼大学先进现实实验室研究员. Inceptor 的第一作者，该流程可为心理健康训练生成社会 VR 片段。
- **Daniel Duckworth** (1) — Google DeepMind 研究工程师. Google 研究者，SMERF 第一作者，这是一种可在浏览器中流式加载大场景的辐射场。
- **Daniel Holden** (1) — Epic Games 首席动画程序员，机器学习角色动画研究者. 《Phase-Functioned Neural Networks for Character Control》（SIGGRAPH 2017，爱丁堡大学）第一作者，后在育碧 La Forge 提出 Learned Motion Matching；其动画编程笔记流传很广。 https://theorangeduck.com/
- **Daniel Watson** (1) — Google DeepMind 研究科学家. 4DiM 及谷歌早期三维新视角扩散工作 3DiM 的共同第一作者。
- **Danijar Hafner** (1) — 研究科学家，Dreamer 系列智能体作者. Google DeepMind 研究科学家，以 Dreamer 系列世界模型智能体闻名。 https://danijar.com
- **Danlin Huang** (1) — 设计研究者，中国美术学院创新设计学院. 与 Reality Design Lab 合作创作以身体为中心的思辨混合现实作品，如 Body Oracle 与 FungiSync。
- **Danqing Shi** (1) — 隆德大学研究者（与剑桥大学合作）. 2026 年一项关于人们如何判断 AI 生成视频真实感的眼动研究的第一作者。
- **David Charatan** (1) — 麻省理工学院博士研究者. 麻省理工学院研究者，pixelSplat（CVPR 2024）第一作者。
- **David DeVault** (1) — 南加州大学创意技术研究所自然语言对话研究者. 主持 SimSensei Kiosk 虚拟人访谈者项目。
- **David Ha** (1) — 研究者，《World Models》（2018）第一作者. 机器学习研究者，时任职于 Google Brain，后联合创立 Sakana AI；与 Jürgen Schmidhuber 合著《World Models》。 https://worldmodels.github.io
- **David-Paul Pertaub** (1) — 伦敦大学学院研究者（2002 年）. 2002 年与 Mel Slater、Chris Barker 合作的虚拟听众演讲实验的第一作者。
- **DeepMotion** (1) — AI 动作捕捉与动画公司. 以基于视频的无标记动作捕捉（Animate 3D）和文生三维动画工具 SayMotion 著称。 https://www.deepmotion.com/
- **Dehui Kong** (1) — 卡尔斯鲁厄理工学院研究员. CoEmpaTeam（CHI 2026）的第一作者，这是一个用大语言模型化身训练认知共情的 VR 系统。
- **Denis Rozumny** (1) — Meta 研究者. Meta 研究者，BulletGen 第一作者。
- **Dian Zheng** (1) — 上海人工智能实验室、中山大学研究者. VBench-2.0 的第一作者，该基准检验生成视频在物理与常识上的可信度。
- **Dohui Lee** (1) — 韩国科学技术院（KAIST）元宇宙研究生院研究者. 与 Sang Ho Yoon（KAIST）和 Qi Sun（纽约大学）合作研究 VR 交互设计，HOICraft（CHI 2026）第一作者。
- **Duotun Wang** (1) — 香港科技大学（广州）博士研究者. 与 Zeyu Wang、Mingming Fan 合作研究面向混合现实的生成式 AI，2026 年 IJHCI 视觉生成式 AI 与 MR 综述第一作者。
- **Duowen Chen** (1) — 仿真与图形学研究者（佐治亚理工学院）. Duowen Chen 在佐治亚理工学院 Bo Zhu 课题组研究生成式三维世界中的仿真与声音。
- **Dylan Ebert** (1) — Hugging Face 机器学习工程师. 在 Hugging Face 从事三维机器学习，3D Arena 的创建者。
- **Dynamics Lab** (1) — 生成式游戏引擎初创公司. 推出 Mirage（2025 年 7 月）与 Mirage 2（2025 年 8 月）这两款可在浏览器中游玩的生成式世界引擎的初创公司；2026 年 10 月核查时，其网站与发布帖均已下线。
- **Edoardo Cocco** (1) — 洛桑大学刑事司法学院研究者. 借助基于激光雷达扫描的洛桑夜间 VR 复制城区与回顾性出声思维访谈，研究犯罪恐惧。
- **Egon Brunswik** (1) — 心理学家，加州大学伯克利分校（1903–1955）. 出生于匈牙利的心理学家，提出概率功能主义与“透镜模型”，主张实验应像抽样被试一样认真地抽样情境。
- **Eloi Alonso** (1) — 研究者，DIAMOND 第一作者. 日内瓦大学的机器学习研究者，研究用于强化学习的扩散世界模型。
- **Emergence AI** (1) — 带有研究实验室的智能体系统公司. 总部位于纽约的公司，为企业构建自主智能体系统。其研究实验室运营 Emergence World，一个长期运行的大语言模型智能体社会模拟。 https://www.emergence.ai/
- **Enigma Labs** (1) — AI 初创公司，多人世界模型 Multiverse 的开发者. 由几位以色列工程师（前 8200 部队成员）组成的小团队，2025 年 5 月发布开源双人世界模型 Multiverse，训练数据来自《GT 赛车 4》；到 2026 年 10 月，其网站已迁至 enigma.inc，转向机器人方向。 https://enigma.inc/blog
- **Enyao Chang** (1) — 北京交通大学软件学院研究者. 2026 年一项关于 VR 演讲练习中大语言模型驱动的“教练评委”的随机研究的第一作者。
- **Erzhen Hu** (1) — 弗吉尼亚大学计算机系博士研究者. 研究 XR 通信，与 Google XR 合作者完成 Thing2Reality 的第一作者。
- **Esen K. Tütüncü** (1) — 巴塞罗那大学神经科学研究所研究者. HCI 与 XR 研究者，PlayWrite 的第一作者，该项目与 Autodesk Research（多伦多、旧金山）合作完成。
- **Etched** (1) — AI 芯片公司. 设计 Transformer 专用推理芯片 Sohu 的初创公司，与 Decart 合作开发了 Oasis。 https://www.etched.com
- **Evercoast** (1) — 4D 体积捕捉公司. 旗下 Mavericks 采集软件与 Cloudbreak 处理软件可把同步多相机画面转换为 4D 空间视频，用于音乐、体育、虚拟制片与机器人数据。 https://evercoast.com/
- **Eyeline Labs (Netflix)** (1) — Netflix 旗下 Eyeline 制作技术团队的研究实验室. 隶属 Netflix 的研究实验室，研究面向影视制作的生成式视频与拍摄技术，成果包括 Vista4D（CVPR 2026 Highlight）。 https://eyeline-labs.github.io/Vista4D/
- **Fangfu Liu** (1) — 研究者，Gamma-World 第一作者（与 NVIDIA 合作）. Gamma-World（2026）的第一作者；该多智能体交互世界模型来自 NVIDIA Research 空间智能实验室。
- **Fernanda De La Torre** (1) — 麻省理工学院脑与认知科学系研究者；与微软合作的 LLMR 第一作者. 主导 LLMR：微软用语言模型创建与修改交互式混合现实世界的框架。
- **Fernanda Herrera** (1) — 斯坦福虚拟人交互实验室研究员. 主导了比较 VR 与传统换位思考的大规模《Becoming Homeless》研究。
- **Figmin XR** (1) — 混合现实创作应用 Figmin XR 背后的独立团队. 开发 Figmin XR：一款跨平台（Quest、Vision Pro、HoloLens）的应用，用于搭建和分享混合现实场景、玩具与可编程物体。 https://figmin.com
- **Floreo** (1) — 为自闭症及神经多样性学习者提供临床设计课程的 VR 平台. 在头显上提供 VR 课程（社交技能、安全、与警察互动），由辅导者跟进并引导学习者；联合创始人兼 CEO 为 Vijay Ravindran。 https://floreovr.com/
- **Florian Hahlbohm** (1) — 不伦瑞克工业大学计算机图形学实验室研究者. 不伦瑞克工业大学 Marcus Magnor 课题组研究者，4EVER（2026）第一作者，该工作与维尔茨堡大学和马克斯·普朗克信息学研究所合作完成。 https://fhahlbohm.github.io/4ever
- **Franziska Grießenauer** (1) — 萨尔茨堡大学心理学研究者. 在 Thomas Probst 的心理治疗研究组从事放松与意象技术研究；2026 年一项 VR 中 AI 生成个人安全之地随机试验的第一作者。
- **Gale Lucas** (1) — 南加州大学创意技术研究所研究员. 社会心理学家，发现人们在相信虚拟人由计算机控制时会披露更多。
- **Gavriel Habib** (1) — OriginAI 研究者. Gavriel Habib 是 PixReenact（2026）的第一作者。该工作来自 OriginAI，合作者包括英伟达的 Dvir Samuel，是一个流式头像重演模型。 https://gavriel-habib.github.io/pixreenact/
- **Gene Chou** (1) — 康奈尔大学博士研究者（工作完成于 Apple）. Gene Chou 是康奈尔大学的博士研究者，FastFrames（2026）的第一作者；该工作在 Apple 完成，合作者包括 Guandao Yang、Lars Mescheder、Stephan Richter 和 Vladlen Koltun。 https://genechou.com/
- **General Intuition** (1) — 研究在时空中行动的智能体的 AI 实验室. 从游戏片段平台 Medal 分拆出来的 AI 实验室，利用大规模游戏视频档案训练智能体与世界模型。 https://generalintuition.com
- **Genmo** (1) — 开源视频模型初创公司. 发布了 100 亿参数、Apache 2.0 许可的开源文生视频模型 Mochi 1。 https://www.genmo.ai
- **Geon Yeong Park** (1) — KAIST AI 博士研究者. Seoul World Model 2 的第一作者，该真实城市世界模拟器与 NAVER AI Lab 和 NAVER LABS 合作完成。 https://seoul-world-model-2.github.io/
- **Georgy Savva** (1) — 纽约大学研究者，Solaris 第一作者. Solaris（2026）的第一作者。Solaris 是纽约大学推出的《我的世界》多人视频世界模型，配套一套自动化的多智能体数据采集系统。 https://solaris-wm.github.io/
- **Giacomo Vallasciani** (1) — 博洛尼亚大学研究者. ISMAR 2026 VRdrobe 研究的第一作者，合作者包括 Pasquale Cascarano、Riccardo Bovo、Daniele Giunchi、Gustavo Marfia 等。
- **GoodAI** (1) — 人工智能研究公司与游戏开发商. 总部位于布拉格的人工智能研究公司，由 Marek Rosa（Keen Software House 创始人）创办；开发了由大语言模型驱动 NPC 的沙盒游戏 AI People。 https://www.goodai.com/
- **Gracia** (1) — 体积高斯视频公司. 将 4D 高斯泼溅视频流式传输到 Quest、Pico、Apple Vision Pro、桌面与浏览器的公司，2026 年起把重点表述为面向物理 AI 的世界重建模型。 https://gracia.ai/
- **Gradium** (1) — 由 Kyutai 的 Moshi 研究者创立的语音 AI 公司. Gradium 为语音智能体提供流式语音合成、语音识别、翻译与声音设计；到 2026 年 7 月其种子轮融资达到 1 亿美元。 https://gradium.ai
- **Guan-Ting Lin** (1) — 台湾大学研究者. 李宏毅课题组的语音研究者，Full-Duplex-Bench 的第一作者，该基准与加州大学伯克利分校的合作者共同开发。
- **Guanjun Wu** (1) — 华中科技大学研究者. 《4D Gaussian Splatting for Real-Time Dynamic Scene Rendering》（CVPR 2024）第一作者。
- **Guanzhi Wang** (1) — 人工智能研究者（加州理工学院、英伟达）. 加州理工学院博士研究者，与英伟达合作；Voyager（2023）的第一作者，该智能体通过编写并保存代码技能来探索 Minecraft。
- **Guian Fang** (1) — 新加坡国立大学研究者. DONK 的共同第一作者；这个多人世界模型由新加坡国立大学与香港中文大学完成。 https://enderfga.cn/
- **Guibao Shen** (1) — 立体转换研究者. 香港科技大学（广州）研究者，StereoPilot 第一作者，该工作在快手可灵团队实习期间完成。
- **Guido Makransky** (1) — 哥本哈根大学教育心理学教授. 研究沉浸式 VR 中的学习，合作提出 CAMIL 模型，解释临场感与能动性何时促进、何时妨碍学习。
- **Guoxi Huang** (1) — 交互式视频世界模型研究者. Nostos 的唯一作者，该工作为流式视频世界模型加入地点记忆。
- **Gustav Bøg Petersen** (1) — 与斯坦福虚拟人交互实验室合作的研究者. 研究 VR 中的学习与环境态度，OceanSpeak 对话式 AI 研究的第一作者。
- **Guying Lin** (1) — 卡内基梅隆大学博士研究者. PAT3D（ICLR 2026）第一作者，该工作由卡内基梅隆大学与香港大学、香港科技大学合作完成。
- **Habin Lim** (1) — 高丽大学研究者. Habin Lim 是 FacePlex（2026）的共同第一作者。该模型来自高丽大学与 Klleon，可全双工地生成语音与面部动作，并用高斯泼溅渲染。 https://hahminlew.github.io/faceplex
- **Haiyu Zhang** (1) — 研究者，WorldPlay2 第一作者. WorldPlay2（2026）的共同第一作者；该工作是腾讯混元实时世界模型 WorldPlay 的后续研究，作者与 WorldPlay 多有重合。
- **Hal Hershfield** (1) — 加州大学洛杉矶分校安德森管理学院市场营销与行为决策教授. 研究“未来自我”心理学；与斯坦福 VHIL 合作发现，见到自己变老的化身会增加储蓄。
- **Hangwei Zhang** (1) — 南洋理工大学与阿里巴巴高德（AMAP）研究者. Plan4D（NeurIPS 2026）第一作者，该工作在南洋理工大学 Physical Vision Group 与阿里巴巴高德完成，合作者包括 Chuanxia Zheng。 https://fogradio.github.io/plan4d-project/
- **Hanlin Wang** (1) — 香港科技大学研究者，WorldDirector 第一作者. WorldDirector（2026）的第一作者。WorldDirector 是香港科技大学与蚂蚁集团合作的可控视频世界模型，能持久记住运动物体。 https://worlddirector.github.io/
- **Hanmo Chen** (1) — 音视频联合生成研究者（西安电子科技大学与 vivo 蓝图影像实验室）. Hanmo Chen 在西安电子科技大学和 vivo 蓝图影像实验室研究音视频联合生成。
- **Hansen Jin Lillemark** (1) — 哈佛大学与加州大学圣迭戈分校研究者，Flow Equivariant World Models 第一作者. 与 Benhao Huang 共同担任 Flow Equivariant World Models（ICML 2026）的第一作者，合作者包括哈佛大学的 Fangneng Zhan、Yilun Du 与 T. Anderson Keller。 https://flowequivariantworldmodels.github.io/
- **Hanwen Liang** (1) — 多伦多大学研究者. 多伦多大学的博士研究者，与 Snap Research 合作完成 Wonderland 并任第一作者。
- **Hanxiao Jiang** (1) — 哥伦比亚大学博士研究者（李韵竹课题组）. PhysTwin（ICCV 2025）第一作者。PhysTwin 只需几段视频，就能为绳子、布料和毛绒玩具建立带物理模拟、用高斯泼溅渲染的数字孪生。 https://jianghanxiao.github.io/
- **Hanxue Liang** (1) — 剑桥大学 / NVIDIA 研究者. NVIDIA 前馈式子弹时间重建模型 BTimer 的第一作者。
- **Hao He** (1) — 香港中文大学 MMLab 博士研究者. 计算机视觉研究者，与字节跳动 Seed 合作研究镜头可控的视频生成（CameraCtrl、CameraCtrl II）。 https://hehao13.github.io
- **Hao Yu** (1) — 浙江大学 CAD&CG 国家重点实验室（ZJU3DV）博士研究者. Hao Yu 是 SplatAnything（InfiniSplat v3）的第一作者，该工作由腾讯混元研究者与浙江大学彭思达课题组合作完成。 https://ritianyu.github.io/
- **Haocheng Xi** (1) — 加州大学伯克利分校博士研究者. Haocheng Xi 是 Video DeltaNet（2026）的第一作者。该工作是 MiniMax H3 的开源混合注意力版本，在加州大学伯克利分校完成，部分工作在 Impossible, Inc. 实习期间进行。 https://openvdn.github.io/
- **Haotian Mao** (1) — 上海交通大学研究者. Haotian Mao 是 LIVE-GS（IEEE VR 2026，TVCG）的第一作者，合作者包括上海交通大学的 Xubo Yang 等人以及上海人工智能实验室的 Nianchen Deng。 https://arxiv.org/abs/2412.09176
- **Haotong Lin** (1) — 字节跳动 Seed / 浙江大学研究者. Depth Anything 3 第一作者。
- **Haoxuan Che** (1) — 香港科技大学研究者，GameGen-X 第一作者. GameGen-X（2024）的第一作者；该模型是用于生成并交互控制开放世界游戏视频的扩散 Transformer。
- **Haoyi Duan** (1) — 斯坦福大学研究者. 与吴佳俊、李飞飞合作，WorldScore 的第一作者。 https://haoyi-duan.github.io
- **Haoyi Zhu** (1) — 上海人工智能实验室研究者. 上海人工智能实验室开源几何感知世界模型 Aether 的第一作者。
- **Haoyu Wang** (1) — 伦敦帝国理工学院戴森设计工程学院研究者. 研究混合现实中的触觉与生成式 AI，与多伦多大学 Dynamic Graphics Project 合作者共同完成 Prop-Chromeleon。
- **Haoyuan Li** (1) — 研究者，PanoWorld 第一作者. PanoWorld（2026）的第一作者；该具备长程记忆的全景世界模型由 Insta360 研究团队与中国科学院自动化研究所合作完成。
- **HeartMuLa team** (1) — 开源音乐基础模型项目. 以“HeartMuLa Teams”署名的团队于 2026 年 1 月发布了一套开源音乐模型：音频与文本对齐模型、12.5 Hz 音乐编解码器、歌词识别模型，以及 HeartMuLa 歌曲生成模型，以 Apache 2.0 许可在 GitHub、Hugging Face 和魔搭发布。论文未注明所属机构。 https://heartmula.github.io/
- **Hedra** (1) — 生成式角色视频公司. Hedra 开发音频驱动的角色视频模型（Character-3）和制作会说话角色的工作室。 https://www.hedra.com
- **Heng Yu** (1) — 卡内基梅隆大学博士研究者. 4Real（NeurIPS 2024）第一作者，与 Snap Research 合作完成。
- **Hezhen Hu** (1) — 得克萨斯大学奥斯汀分校研究者. Hezhen Hu是 HumanNOVA（CVPR 2026 Highlight）的第一作者，与得克萨斯大学奥斯汀分校的 Georgios Pavlakos、Zhangyang Wang 合作；HumanNOVA 是一个由单张照片前馈生成三维人体化身的模型。 https://humannova.github.io
- **Ho Kei Cheng** (1) — 计算机视觉研究者（伊利诺伊大学厄巴纳-香槟分校）. Ho Kei（Rex）Cheng 以视频目标分割（XMem、Cutie）以及与 Sony AI 合作开发的 MMAudio 视频配音模型而知名。 https://hkchengrex.com
- **Hongxin Zhang** (1) — 麻省大学阿默斯特分校博士研究者. 麻省大学阿默斯特分校 Chuang Gan 具身智能实验室研究者，同时隶属 Genesis AI，GS-Agent（2026）第一作者。 https://icefoxzhx.github.io/
- **Hongyuan Chen** (1) — 西湖大学研究者. 西湖大学 Anpei Chen 课题组研究者，Motion 3-to-4（CVPR 2026）第一作者。 https://hyuanchen.github.io/
- **Hongze Chen** (1) — 香港科技大学研究者. BeST（Beyond-the-Window）的共同第一作者，来自香港科技大学 Jun Zhang 的研究组，合作者来自 LIGHTSPEED。 https://stopaimme.github.io/Beyond-the-Window/
- **Hongzhou Zhu** (1) — 清华大学博士研究者. Hongzhou Zhu是 Causal Forcing（ICML 2026）的第一作者，来自清华大学朱军教授的机器学习组，也是生数科技 Vidu S2 技术报告的作者之一。 https://zhuhz22.github.io/
- **Horizon Robotics** (1) — 中国的车载与机器人 AI 芯片及软件公司. 地平线研发 AI 处理器与智能驾驶软件；其机器人团队开源了 EmbodiedGen 工具包（2025）和 EmbodiedGen V2（2026）。
- **Huan Ling** (1) — 英伟达多伦多 AI 实验室研究科学家. 英伟达基于动态三维高斯的文本到 4D 方法 Align Your Gaussians 的第一作者。 https://www.cs.toronto.edu/~linghuan/
- **Hugues Bruyère** (1) — Dpt.（蒙特利尔）合伙人与创新负责人. 创意技术专家，用实时生成模型制作交互装置与混合现实体验原型。
- **Hunter Hoffman** (1) — 华盛顿大学研究科学家. 与 David Patterson 合作开发 SnowWorld，在烧伤换药时分散患者对疼痛的注意。
- **Insta360** (1) — 拥有 AI 研究团队的全景相机厂商. 消费级全景相机厂商；其研究团队与中国科学院自动化研究所合作，于 2026 年发布全景世界模型 PanoWorld。 https://www.insta360.com/
- **Iris van Sintemaartensdijk** (1) — 特温特大学犯罪学与心理学研究者. 研究虚拟现实中入室盗窃者的决策；此前的工作让有经验的入室盗窃者进入虚拟街区，检验监护线索的作用。
- **Israel Ben David** (1) — 耶路撒冷希伯来大学研究者. StereoGraft 的第一作者，来自耶路撒冷希伯来大学 Dani Lischinski 的研究组，合作者中有康奈尔大学的研究者。 https://www.ibendavid.com/
- **Jacob Barker** (1) — VORTeX（2026）第一作者. 开发用于训练和评估外科团队协作的“虚拟手术室团队体验”（VORTeX）。
- **Jaejun Park** (1) — 浦项工科大学（POSTECH）交互实验室研究者. Jaejun Park 是 GenTouchVR（IEEE VR 2026，TVCG）的第一作者，合作者为 POSTECH 触觉与虚拟现实实验室的 Soyeon Nam、Jeongwoo Kim、Uison Ju 和 Seungmoon Choi。
- **Jaewook Lee** (1) — 华盛顿大学 Makeability Lab 博士研究者. 研究 AI 驱动的增强现实，与 Niantic Spatial 合作主导 ImaginateAR。
- **Jaeyeon Kim** (1) — 视听学习研究者（首尔大学）. Jaeyeon Kim 在首尔大学视觉与学习实验室研究视听生成。 https://jaeyeonkim99.github.io/visage/
- **Jaeyoung Chung** (1) — 首尔国立大学计算机视觉实验室研究者. 首尔国立大学 Kyoung Mu Lee 实验室的研究者，LucidDreamer 的共同第一作者。
- **Jawset** (1) — Postshot 开发商. 开发 Postshot 的小型软件公司，Postshot 是在本地 GPU 上训练和编辑辐射场与高斯泼溅的桌面应用。 https://www.jawset.com/
- **Jeff Tan** (1) — 斯坦福大学研究者（吴佳俊实验室）. Jeff Tan 是 DyCraft 的第一作者，合作者来自斯坦福大学和剑桥大学，包括 Shangzhe Wu 和吴佳俊。 https://dy-craft.github.io/
- **Ji Xia** (1) — MBZUAI 基础模型研究院研究者，LOCI 第一作者. LOCI（2026）的第一作者。LOCI 是采用混合空间记忆的流式世界模型，出自 MBZUAI 基础模型研究院的同一团队，该团队还发表了 Memorizon。 https://xiaji2021.github.io/LOCI/
- **Jiacong Xu** (1) — 约翰斯·霍普金斯大学研究者，与 Adobe Research 合作. Wonder（2026）的共同第一作者。Wonder 是 Adobe Research 的实时、可控镜头、具备长时记忆的视频世界模型。 https://wonder-world-model.github.io/
- **Jiahao Lu** (1) — 香港科技大学博士研究者. GAE（2026）的共同第一作者；该工作与腾讯 ARC 实验室合作，为世界生成提出了几何原生的潜空间。 https://jiah-cloud.github.io/GAE.github.io/
- **Jialong Zuo** (1) — 华中科技大学研究者. Film World Model 的第一作者，该工作由华中科技大学与阿里巴巴 Token Hub 的 HappyWan 团队及另外五所高校合作完成。 https://filmworldmodel.github.io
- **Jianan Jiang** (1) — 宾夕法尼亚州立大学 SNeC 实验室博士研究者. 研究扩展现实中的生成式三维创作，在宾州州立大学与 Bin Li 合作。 https://horizonjohn.github.io/
- **Jianhong Bai** (1) — 镜头可控视频研究者. 浙江大学研究者，与快手可灵团队合作完成 ReCamMaster。 https://jianhongbai.github.io/
- **Jianjie Fang** (1) — 清华大学研究者，iWorld-Bench 第一作者. iWorld-Bench（ICML 2026）的第一作者。该基准与排行榜用于评测世界模型的交互能力，在清华大学 EmbodiedCity 项目下发布。 http://iWorld-Bench.com
- **Jiaxiang Tang** (1) — 北京大学博士研究者. 北京大学研究者，DreamGaussian（ICLR 2024 口头报告）第一作者，是较早把三维高斯泼溅用于生成的工作。 https://me.kiui.moe/
- **Jiaxin Huang** (1) — 浙江大学 X-D Lab（廖依伊课题组）研究者. Gen3R（CVPR 2026）的第一作者，该工作把视频扩散模型与 VGGT 重建模型耦合在一起。 https://xdimlab.github.io/Gen3R/
- **Jiayuan Wen** (1) — 伦敦大学学院虚拟环境与计算机图形组研究者. 与 Anthony Steed、Daniele Giunchi 和 Eyal Ofek 合作研究 VR 中的自适应音频。
- **Jin Zhou** (1) — 乔治梅森大学研究者. 与 Jie Li、Abdallah El Ali、Bo Han、Songqing Chen 合作，ISMAR 2026 一项关于性别线索如何影响社交 VR 中骚扰体验的研究的第一作者。
- **Jing Tan** (1) — 沉浸式视频生成研究者. 香港中文大学研究者，Imagine360 第一作者。
- **Jingcheng Ni** (1) — 布朗大学博士研究者. 布朗大学 Srinath Sridhar 课题组研究者，与麻省理工学院、耶鲁大学和香港大学合作完成的 Sonic-AMG（2026）第一作者。 https://jingchengni.com/
- **Jingjing Jiang** (1) — 名古屋大学研究者. Jingjing Jiang 是 Moshi-Face（Interspeech 2026）的第一作者，来自名古屋大学信息学研究科东中龙一郎（Ryuichiro Higashinaka）的对话系统团队。 https://arxiv.org/abs/2606.21970
- **Jingwei Ma** (1) — 全景视频合成研究者. 华盛顿大学研究者，与 Google DeepMind 合作的 VidPanos（SIGGRAPH Asia 2024）第一作者。 https://vidpanos.github.io/
- **Jingyi Zhang** (1) — 伦敦大学学院虚拟环境研究者. 与 Anthony Steed 合作，2026 年一项 VR 研究的第一作者，考察虚拟人的控制权在人与程序之间切换时，感知能动性会如何变化。
- **Jinhyeok Choi** (1) — KAIST AI 研究者（Seungryong Kim 实验室）. Jinhyeok Choi 与 JoungBin Lee 并列为 L3G-World 的第一作者，该工作来自 KAIST AI 的 Seungryong Kim 计算机视觉实验室。 https://wlsguur.github.io/
- **Jinpeng Lu** (1) — 研究者，WRBench 第一作者. 论文《Current World Models Lack a Persistent State Core》（2026）的第一作者，该文提出诊断性基准 WRBench；项目主页列出的参与机构包括中国科学技术大学、中国科学院自动化研究所、X-Humanoid 与德累斯顿工业大学。 https://jinplu.github.io/WRBench/
- **Jintao Zhang** (1) — 清华大学朱军团队（TSAIL）博士研究者. 清华大学研究者，研究生成模型的高效注意力与推理加速，是 SageAttention 和 TurboDiffusion 的第一作者。
- **Jonathan Steuer** (1) — 传播学研究者（1992 年时在斯坦福大学）. 1992 年发表论文，以“远程临场”体验及其两个决定因素——生动性与交互性——来定义虚拟现实。
- **Jonathan Tseng** (1) — 斯坦福大学研究者. 斯坦福大学研究者（与 C. Karen Liu 合作），由音乐生成可编辑舞蹈的 EDGE（CVPR 2023）第一作者。 https://edge-dance.github.io/
- **Joseph P. McCleery** (1) — 费城的自闭症研究者. 临床科学家，自 2018 年起与费城儿童医院自闭症研究中心合作，在自闭症青少年与成人中测试 Floreo 的 VR 警察安全模块。
- **Juanxi Tian** (1) — 南洋理工大学与 OpenEnvision 研究者. OpenEnvision（连接高校与产业实验室的研究社区）WorldAtlas 项目的负责人，设计了评测方案并撰写技术报告。 https://openenvision.org/WorldAtlas
- **Juming Jiang** (1) — 香港都会大学健康教育研究者. 2026 年 JMIR 一篇关于医疗卫生教育中生成式 AI 虚拟病人的系统综述的第一作者。
- **Jungbin Cho** (1) — 宾夕法尼亚大学研究者. SeeMo 的第一作者，部分工作在 LG AI Research 实习期间完成，合作者来自延世大学、KAIST 和卡内基梅隆大学。 https://lgai-research.github.io/SeeMo
- **Junhao Chen** (1) — 清华大学研究者. CSVR 的共同第一作者，该工作由清华大学与南洋理工大学、南京大学、香港理工大学、香港科技大学合作完成。 https://yisuanwang.github.io/
- **Junliang Guo** (1) — 微软研究院研究者，MineWorld 第一作者. MineWorld（2025）的第一作者；MineWorld 是微软研究院开源的 Minecraft 实时交互世界模型。
- **Junlong Chen** (1) — 剑桥大学工程系博士研究者. 与 Per Ola Kristensson 合作研究大语言模型辅助的沉浸式场景编辑。
- **Junyi Chen** (1) — 上海交通大学与上海人工智能实验室研究者. 上海交通大学与上海人工智能实验室的研究者，研究 4D 世界模型，所在团队也开发了 Aether。
- **Junyi Wu** (1) — 研究者，World-T3 第一作者. World-T3（2026）的第一作者；该实时视频世界模型采用测试时训练记忆，由伊利诺伊大学芝加哥分校与 Meta Reality Labs 合作完成。
- **Junyi Zhang** (1) — 加州大学伯克利分校博士研究者. MonST3R（ICLR 2025）第一作者。
- **Justin Cui** (1) — 长视频生成研究者. 加州大学洛杉矶分校研究者，Self-Forcing++ 第一作者，该工作与字节跳动 Seed 合作完成。
- **K R Prajwal** (1) — 唇形同步与语音驱动视频研究者. K R Prajwal 当时在印度海得拉巴国际信息技术学院（IIIT Hyderabad），是 Wav2Lip（ACM Multimedia 2020）的第一作者。
- **K. Anders Ericsson** (1) — 心理学家，佛罗里达州立大学（1947–2020）. 瑞典心理学家，开创了专家表现研究，并界定了“刻意练习”的概念。
- **Kaifeng Zhao** (1) — 苏黎世联邦理工学院博士研究者. 苏黎世联邦理工学院研究者（与 Siyu Tang 合作），在英伟达完成的 ARDY（SIGGRAPH 2026）第一作者。 https://research.nvidia.com/labs/sil/projects/ardy/
- **Kaixin Ding** (1) — 研究者，PlayWorld 第一作者. PlayWorld（2026）的第一作者。PlayWorld 是快手与香港大学推出的基准，让多模态智能体在世界模型中追求长时程目标。 https://kxding.github.io/project/PlayWorld/
- **Kaixin Yao** (1) — 上海科技大学与影眸科技研究者. CAST（SIGGRAPH 2025 最佳论文）的第一作者，该工作由上海科技大学与影眸科技完成。
- **Kaiyi Huang** (1) — 香港大学博士研究者. 香港大学刘希慧团队的研究者，研究组合式与交互式视频生成。 https://karine-huang.github.io/
- **Kamilla Bergsnev** (1) — 2026 年一篇关于 AI 用于 VR 暴露疗法的系统综述的第一作者. 系统梳理了人工智能如何被用来定制 VR 暴露疗法的研究者。
- **Kartik Teotia** (1) — 马克斯·普朗克信息学研究所研究者. Kartik Teotia 在马克斯·普朗克信息学研究所 Christian Theobalt 团队研究对话式三维头部化身，是 STEER（SIGGRAPH Asia 2026）的第一作者。 https://kartik-teotia.github.io/STEER/
- **Ke Xing** (1) — 立体视频生成研究者. 北京交通大学研究者（与 Dzine AI 合作），StereoWorld（CVPR 2026）第一作者。 https://ke-xing.github.io/StereoWorld/
- **Kevin Xie** (1) — NVIDIA 多伦多 AI 实验室研究者. NVIDIA 多伦多 AI 实验室研究者，VideoPanda 共同第一作者。 https://research.nvidia.com/labs/toronto-ai/VideoPanda/
- **Keyframe Labs** (1) — 实时虚拟人模型公司. Keyframe Labs 开发面向实时视频通话的照片级、富有表情的说话人头模型 Persona 系列，并通过 API 按分钟计费出售。 https://keyframelabs.com
- **Khiem Vuong** (1) — 卡内基梅隆大学研究者. Surround 的第一作者，该工作在 Meta 实习期间完成，合作者来自 Meta 与卡内基梅隆大学。 https://kvuong2711.github.io/
- **Kim Youwang** (1) — POSTECH 博士研究者. Kim Youwang 是 POSTECH 的博士研究者，FiCA（2026）的第一作者。该工作在 Meta Codec Avatars 实验室实习期间完成，可从一张人像照片生成可驱动的高斯 Codec Avatar。 https://youwangk.github.io/FiCA.html
- **Kiwhan Song** (1) — MIT 研究者，《历史引导视频扩散》第一作者. 《历史引导视频扩散》（ICML 2025）的第一作者；该工作与 Boyuan Chen、Max Simchowitz、Yilun Du、Russ Tedrake、Vincent Sitzmann 合作提出 Diffusion Forcing Transformer。
- **Koichi Toida** (1) — 2026 年一项立体 180° 沉浸式视频研究的第一作者. 与 Shinnosuke Furuya、Shimpei Miura、Yuki Kobayashi、Shingo Meguro 合作，一项对沉浸式视频与 2D 视频进行两周随访比较的研究的第一作者。
- **Koji Inoue** (1) — 京都大学研究者. Koji Inoue 在京都大学河原达也（Tatsuya Kawahara）实验室研究对话机器人与虚拟人的语音对话和倾听行为（附和、话轮转换、点头）。
- **Koki Nagano** (1) — 英伟达研究院研究科学家. Koki Nagano 在英伟达研究院从事数字人研究，是 DyaPlex（NeurIPS 2026）的共同第一作者；DyaPlex 是面向双人互动的全双工语音与动作模型。 https://research.nvidia.com/labs/amri/projects/DyaPlex/
- **Kolby Nottingham** (1) — 人工智能研究者. 研究游戏中的语言模型智能体；与 Max Robinson 共同开发 Mindcraft，后者的 YouTube 频道 Emergent Garden 让这个机器人广为人知。 https://kolbynottingham.com/
- **Krea** (1) — 实时创意 AI 工具公司. 以实时图像生成著称的创意工具公司；2025 年 10 月发布开源的 Krea Realtime 14B 视频模型。 https://www.krea.ai
- **Kunhao Liu** (1) — 流式视频生成研究者. 南洋理工大学研究者，Rolling Forcing（ICLR 2026）第一作者，该工作与腾讯 ARC 实验室合作完成。 https://kunhao-liu.github.io/
- **Kyle Johnsen** (1) — 计算机科学家（佛罗里达大学，后任职于佐治亚大学）. 与 Benjamin Lok 团队合作构建并验证了用于医学问诊训练的真人大小虚拟病人。
- **Laith Tahboub** (1) — 马里兰大学帕克分校研究者. WorldTour（Tour the World Using Internet Photos）的第一作者，来自马里兰大学 Jia-Bin Huang 的研究组。 https://tour-the-world.net/
- **Leia Inc.** (1) — 3D 显示与空间 AI 公司（Immersity）. 可切换 2D/3D 光场显示屏与 Immersity 平台的开发者，其软件估计普通照片和视频的深度，从而以 3D 方式呈现。 https://www.immersity.ai
- **LemonSlice** (1) — 交互式虚拟人模型公司. LemonSlice 开发用于交互式虚拟人的实时视频扩散模型（2025 年的 LemonSlice-2、2026 年的 Character World Model-1），可从一张图像驱动任意角色。 https://lemonslice.com
- **Leo Keber** (1) — 慕尼黑工业大学研究者. SceneRoll 的第一作者，与慕尼黑工业大学的 Matthias Nießner、Yu Chi 合作完成。 https://leokeber.github.io/
- **Li Hu** (1) — 阿里巴巴通义实验室研究者，WanToFight 第一作者. WanToFight（2026）的第一作者。WanToFight 是阿里巴巴通义实验室用视频模型生成的实时双人格斗游戏引擎。 https://humanaigc.github.io/wantofight/
- **Liangyang Ouyang** (1) — 东京大学博士研究者，HelloWorld 第一作者. HelloWorld（2026）的第一作者；该视频世界模型让画面中的角色能对用户做出社交回应，由 Alaya Lab 与东京大学佐藤洋一实验室合作完成。
- **Light in the Head** (1) — Marc Da Costa 与 Matthew Niederhauser 的工作室. 使用机器学习、VR 与装置创作的艺术家二人组，也是 Sensorium 的联合创始人。
- **Lihan Jiang** (1) — 中国科学技术大学 / 上海人工智能实验室研究者. AnySplat（SIGGRAPH Asia 2025）第一作者。
- **Lingen Li** (1) — 全景视频生成研究者. 香港中文大学研究者，CubeComposer（CVPR 2026）第一作者，该工作与腾讯 ARC 实验室合作完成。 https://lg-li.github.io/
- **Linxi (Jim) Fan** (1) — 人工智能研究者（英伟达）. 英伟达研究科学家，研究具身智能体与机器人基础模型；MineDojo（2022）的第一作者，也是 Voyager（2023）的合作者。 https://jimfan.me/
- **Linxi Xie** (1) — 斯坦福大学研究者，Generated Reality 第一作者. Generated Reality（CVPR 2026 Findings）的第一作者。该工作是由头部与手部追踪控制的 VR 视频世界模型，出自斯坦福大学 Gordon Wetzstein 团队，合作者来自上海纽约大学与北卡罗来纳大学。 https://codeysun.github.io/generated-reality/
- **Linyi Jin** (1) — 密歇根大学 / Google DeepMind 博士研究者. Stereo4D（CVPR 2025）第一作者，与 Google DeepMind 合作，利用互联网 VR180 视频构建。
- **Linzhan Mou** (1) — 普林斯顿大学博士研究者. 普林斯顿大学图形学研究者（与 Adam Finkelstein、Szymon Rusinkiewicz 合作），UniMate（SIGGRAPH Asia 2026）第一作者。 https://linzhanmou.com/unimate/
- **Liquid City** (1) — 由 Keiichi Matsuda 创立的设计工作室. 由设计师、电影人 Keiichi Matsuda（Hyper-Reality、Merger）领导的工作室，设计 AR、AI 智能体与空间界面。 https://www.liquid.city
- **LiveKit** (1) — 实时音视频基础设施公司. 开发开源 WebRTC 媒体服务器、LiveKit Agents 框架与 LiveKit Cloud。 https://livekit.io
- **Liyuan Zhu** (1) — 斯坦福大学博士研究者. 斯坦福大学博士研究者（与 Iro Armeni、Gordon Wetzstein 合作），与 NVIDIA 合作完成的 World from Motion（NeurIPS 2026）第一作者。 https://www.zhuliyuan.net/
- **Longwen Zhang** (1) — 上海科技大学 / 影眸科技研究者. CLAY（SIGGRAPH 2024）第一作者，该原生三维生成模型后来成为 Rodin Gen-1。
- **Lu Ling** (1) — 普渡大学研究者. DL3DV-10K 的第一作者，这是一个面向三维视觉的大型真实场景视频数据集。 https://dl3dv-10k.github.io/DL3DV-10K/
- **Lukas Höllein** (1) — 慕尼黑工业大学研究者. 慕尼黑工业大学 Matthias Niessner 视觉计算与 AI 实验室的博士研究者，Text2Room 的第一作者。 https://lukashoel.github.io
- **Lvmin Zhang** (1) — 可控生成研究者. 斯坦福博士研究者，ControlNet、IC-Light 与 FramePack 的作者。
- **Madis Vasser** (1) — 塔尔图大学研究者. 为心理学研究开发 VR 工具，并与 Jaan Aru 合作评述沉浸式 VR 干预的检验方式。
- **Marcel Binz** (1) — 认知科学家（慕尼黑亥姆霍兹中心）. 慕尼黑亥姆霍兹中心“以人为本人工智能研究所”的研究者，构建人类认知的机器学习模型；Centaur（《自然》，2025）的第一作者。
- **Martin de La Gorce** (1) — 微软研究者. 微软研究者，VoluMe（2025）第一作者。
- **Massimiliano Pascoli** (1) — 乌迪内大学人机交互实验室研究者. 与 Fabio Buttussi、Luca Chittaro 合作，ISMAR 2026 一项关于沉浸式与桌面虚拟环境中暴力人群模拟的研究的第一作者。
- **Math Magic (Hi3D)** (1) — Hi3D 背后的三维生成公司. 深圳公司，开发 Hi3D（原名 Hitem3D）图生三维平台，面向游戏、设计和 3D 打印，提供模型拆分和多色打印准备等功能。 https://www.hi3d.ai
- **Matt Deitke** (1) — AI 研究者（Objaverse、Objaverse-XL）. 在艾伦人工智能研究所主导了 Objaverse 与 Objaverse-XL 三维数据集。 https://mattdeitke.com
- **Matt Gottsacker** (1) — 中佛罗里达大学研究者. 2026 年 VERA 论文的第一作者，该研究让 263 名参与者用自己的头显远程完成晕动症实验。
- **Matt Zhou** (1) — 剑桥大学研究者. Articraft 第一作者；该系统由剑桥大学 Shangzhe Wu 课题组与牛津大学视觉几何组（VGG）合作完成，用智能体生成可活动的三维资产。 https://articraft3d.github.io/
- **Matthew Flathers** (1) — 贝斯以色列女执事医疗中心数字精神病学部研究者. 与 John Torous 等人合作，JMIR 一项审查 OpenAI 的 Sora 2 如何通过应用与 API 呈现抑郁的研究的第一作者。
- **Matthew J. Smith** (1) — 社会工作研究者（西北大学，后任职于密歇根大学）. 以虚拟面试官 Molly Porter 为核心的虚拟现实求职面试训练试验的第一作者。
- **Max Kinateder** (1) — 研究火灾与疏散中人类行为的研究者. 用 VR 研究疏散决策的心理学家；2016 年的真实与虚拟环境对比研究是他与 William H. Warren 在布朗大学完成的。
- **Mehdi Moussaïd** (1) — 马克斯·普朗克人类发展研究所研究科学家. 研究人群行为与集体动力学，包括让真实参与者在共享虚拟环境中进行人群疏散实验。
- **Mehrnaz Hosseinzadeh** (1) — 认知与行为科学研究者. 2026 年一篇关于心理学与认知神经科学中沉浸式 VR 实验搭建工具的范围综述的第一作者。
- **Meng-Li Shih** (1) — 研究者（弗吉尼亚理工，后至华盛顿大学）. 《3D Photography using Context-aware Layered Depth Inpainting》（CVPR 2020）的第一作者，合作者包括黄嘉斌与 Johannes Kopf。 https://shihmengli.github.io
- **Mengxu Pan** (1) — 研究社交 VR 中大语言模型智能体的人机交互研究者. CHI 2026 一项研究的第一作者：英语学习者在社交 VR 中与基于大语言模型的具身智能体练习；合作者来自维多利亚大学、不列颠哥伦比亚大学与东北大学。
- **Michal Geyer** (1) — 视频合成研究者. 魏茨曼科学研究所研究者，Eye2Eye 第一作者（工作在 Google DeepMind 完成）。 https://video-eye2eye.github.io/
- **Midjourney** (1) — 独立图像与视频生成实验室. 自筹资金的实验室，以审美导向的图像模型著称；2025 年 6 月发布首个视频模型。 https://www.midjourney.com
- **Mirelo** (1) — 制作视频生成音效模型的音频 AI 公司. Mirelo 开发为视频添加音效、拟音与环境声的生成模型，通过在线工作室、API 和剪辑软件插件提供。 https://mirelo.ai
- **MiroFish** (1) — 盛大集团孵化的开源多智能体模拟项目. 由 BettaFish 的开发者于 2025 年 11 月发起的开源项目，用种子文档构建由大模型智能体组成的模拟社会，获得盛大集团的孵化支持。 https://mirofish.ai
- **Moonshot AI** (1) — 开发 Kimi 系列模型的中国人工智能公司. 月之暗面开发了 Kimi 助手和开放权重的 Kimi K 系列语言模型；2025 年 4 月发布了开源音频基础模型 Kimi-Audio，用于语音理解、生成和对话。 https://www.moonshot.cn/
- **Moonvalley** (1) — 面向影视创作者的视频生成公司. 与工作室 Asteria 一同开发只用授权素材训练的视频模型 Marey。 https://www.moonvalley.com
- **Moreah Zisquit** (1) — 赖克曼大学研究员. 2025 年一项在 VR 自我对话咨询中加入 AI 智能体的形成性研究的第一作者。
- **Moxin** (1) — 基于 NPU 构建世界模型的公司. MoWorld（2026）的开发公司；它称 MoWorld 是首个基于神经网络处理器（NPU）构建的实时交互世界模型，曾在 2026 年世界人工智能大会展出，并于 2026 年 9 月开源。 https://moxin-tech.github.io/moworld/
- **Moxu Duan** (1) — 北京交通大学研究者. Swerve 的第一作者，该方法无需训练，缩短了按键与交互式视频世界模型作出回应之间的延迟；合作单位为中关村学院和清华大学。 https://paprikkam9.github.io/swerve-project/
- **Murea Labs** (1) — 构建智能体驱动的交互式音视频世界的实验室. 2026 年 10 月发布 Murea-Inworld 的研究实验室；官网未说明所在地，演示内容为中文。 https://murea.ai
- **Mursion** (1) — 沉浸式模拟训练公司. 源于“人在回路”教学模拟器的研究；由受过训练的模拟专员实时为化身配音并操控其行为，公司如今主打 AI 驱动的模拟。 https://www.mursion.com/
- **Muyao Niu** (1) — 东京大学博士研究者，与 Alaya Lab 合作. WorldSculpt（2026）的第一作者，该项目由 Alaya Lab 与东京大学合作完成。 https://alaya-lab.github.io/WorldSculpt/
- **Muzhe Wu** (1) — 密歇根大学博士研究者. 与 Anhong Guo、Xu Wang 合作，研究为现实任务生成的 AI 指导。
- **Naisha Agarwal** (1) — 加州大学洛杉矶分校研究者；微软研究院合作者. 与微软研究院的 Judith Amores、Andrew D. Wilson 合作主导 Storycaster。
- **Nathalia Gomez** (1) — 德雷塞尔大学人机交互研究者. 与 Tiffany D. Do 合作研究 VR 中的具身对话智能体；《Listening and Mirroring》（VRST 2026）的第一作者。
- **Nels Numan** (1) — 伦敦大学学院博士研究者；微软研究院合作者. 研究协作式混合现实与远程临场，SpaceBlender 第一作者，也是 XR Blocks 的合作者。
- **NetEase Games** (1) — 电子游戏开发商与发行商. 中国游戏公司，旗下有《逆水寒》《蛋仔派对》《永劫无间》；2023 年在《逆水寒》手游中上线 LLM 驱动的 NPC，2025 年在《永劫无间》手游 PC 版中上线基于英伟达 ACE、本地运行的 AI 队友。 https://www.neteasegames.com/
- **Nick Yee** (1) — 化身与网络游戏研究者（斯坦福 VHIL；后联合创办 Quantic Foundry）. 在斯坦福读博期间与 Jeremy Bailenson 一起提出“普罗透斯效应”，之后大规模研究玩家动机。
- **Nicolas Moenne-Loccoz** (1) — NVIDIA 研究者. NVIDIA 研究者，3D Gaussian Ray Tracing（3DGRT）第一作者。
- **Nicolas von Lützow** (1) — 慕尼黑工业大学视觉计算与人工智能实验室博士研究者. GaussianGPT（ECCV 2026 口头报告）的第一作者，该工作完成于慕尼黑工业大学 Matthias Niessner 的研究组。 https://nicolasvonluetzow.github.io/GaussianGPT/
- **Nikhil Keetha** (1) — 卡内基梅隆大学 / Meta 博士研究者. MapAnything 第一作者，这是 Meta 与卡内基梅隆大学合作的公制三维重建模型。
- **Nima Zargham** (1) — 不来梅大学数字媒体实验室研究者. 人机交互与游戏研究者，任职于 Rainer Malaka 领导的数字媒体实验室，研究游戏中的语音交互与对话智能体。
- **Noiz AI** (1) — 音视频生成式 AI 公司. 与香港科技大学合作发布 HelixWorld（2026）的公司；HelixWorld 是一个同时生成视频与空间立体声的实时世界模型。 https://helixworld.org/
- **Nonny de la Peña** (1) — 沉浸式新闻工作者，亚利桑那州立大学叙事与新兴媒体项目负责人. 记者与导演，自《洛杉矶的饥饿》（2012）起制作可以走进去的纪实作品，现主持亚利桑那州立大学的叙事与新兴媒体项目。 https://www.sundance.org/blogs/2027-sundance-film-festival-announces-new-frontier-program/
- **Nozomu Iwai** (1) — Preferred Networks 研究者. Preferred Networks 研究者，与 Fabrice Matulic 合作完成 AR 会说话物件研究（CHI 2025 扩展摘要）的第一作者。
- **Nuance Labs** (1) — 全双工视听 AI 实验室. 由前苹果研究人员Fangchang Ma、Edward Zhang 和 Karren Yang 在西雅图创办的初创公司；2026 年 9 月完成由 Lightspeed 领投的 5000 万美元 A 轮融资，开发面向视频角色的全双工视听模型 Nuplex（与 Nuance Communications 无关）。 https://nuancelabs.ai
- **OpenBMB** (1) — 面壁智能与清华 NLP 实验室的开源模型社区. OpenBMB 是 MiniCPM 系列模型背后的开源项目，由面壁智能与清华大学自然语言处理实验室主导。 https://www.openbmb.cn
- **Ophilus.AI** (1) — AI 公司，多智能体世界模型 Khora 的联合开发方. 与 RhOS.ai 联合开发 Khora：一个从同一份共享世界状态渲染任意数量玩家画面的世界模型（2026 年 8 月发布技术报告）。
- **Orit Shaer** (1) — 韦尔斯利学院人机交互研究者. 2026 年一项比较共享画布与 VR 工作空间中生成式 AI 辅助小组构思的研究的第一作者。
- **Overworld** (1) — 开源世界模型初创公司. 发布可在消费级显卡本地运行的开源实时扩散世界模型（Waypoint）及开源客户端 Biome 的初创公司。 https://over.world
- **Pao-Ju Chen** (1) — 亚东科技大学护理教育者. 从事基于模拟的护理教育研究；2026 年一项关于产科共情沟通的 AI 增强 VR 模拟随机研究的第一作者。
- **Parallel Domain** (1) — 面向自动驾驶与机器人的合成数据和传感器仿真公司. 成立于 2017 年，团队分布在旧金山、卡尔斯鲁厄和温哥华。Parallel Domain 提供合成数据以及相机、激光雷达和毫米波雷达仿真，用于训练和测试自动驾驶汽车、无人机与机器人的感知系统。 https://paralleldomain.com
- **Patrick Kenny** (1) — 南加州大学创意技术研究所研究员（2000 年代）. 在 USC ICT 主持虚拟人与虚拟病人项目，包括 2007 年 I/ITSEC 上关于构建训练用交互式虚拟人的综述。
- **Patrick McClanahan** (1) — 犯罪学研究者，宾夕法尼亚虚拟入室盗窃项目（马克斯·普朗克犯罪、安全与法律研究所）. 主导虚拟入室盗窃项目的宾夕法尼亚分支，把 VR 盗窃任务带进美国监狱，并以开放获取方式公开了虚拟街区。
- **Patrick Pui Kin Kor** (1) — 香港理工大学护理学研究者. 研究护理教育与老年护理；主持了 2026 年一项比较沉浸式 VR 护理模拟后生成式 AI 复盘与教师复盘的研究。
- **Pau Mora** (1) — 瓦伦西亚理工大学研究者. 在 Mariano Alcañiz 的研究组开发用于心理健康的生成式 VR 工具；Refugio（2026）的第一作者。
- **Paul Engstler** (1) — 牛津大学视觉几何组（VGG）博士研究者. 与 Iro Laina、Christian Rupprecht 和 Andrea Vedaldi 合作研究三维场景生成，SynCity（2025）与 SynCity 3000（2026）作者。 https://research.paulengstler.com/
- **Paweł Kobyliński** (1) — 波兰国家信息处理研究所（OPI PIB）研究者. VRrec 的第一作者；这是一款记录 VR 头部、手部与身体追踪数据的开源工具，2026 年发表于 Behavior Research Methods。
- **Peiwen Sun** (1) — 空间音频生成研究者（香港科技大学）. Peiwen Sun 在香港科技大学研究语言驱动的音频生成。 https://peiwensun2000.github.io/bewo/
- **Peng Dai** (1) — 立体与空间视频研究者. 香港大学研究者，与 Google 合作的 S²VG 第一作者。 https://daipengwa.github.io/S-2VG_ProjectPage/
- **Pengfei Zhang** (1) — 中国政法大学研究者. 2026 年发表于 Police Quarterly 的一项随机对照试验的作者，该研究在 VR 缓和冲突训练之后对警员进行了一年的跟踪。
- **Pengjun Fang** (1) — 音频生成研究者（香港科技大学与 Noiz AI）. Pengjun Fang 在香港科技大学和初创公司 Noiz AI 研究视频到音频的生成。
- **Philippa Garety** (1) — 伦敦国王学院临床心理学教授. 临床心理学家，主持了针对精神病患者痛苦幻听的数字化身疗法 AVATAR2 试验。
- **Polycam** (1) — 三维捕捉应用公司. 一款覆盖 LiDAR、摄影测量与高斯泼溅的手机、网页与无人机三维捕捉应用的开发商。 https://poly.cam/
- **Pratham Arora** (1) — Plaksha 大学人机技术交互实验室研究者. 2026 年一项 VR 研究的第一作者，该研究分离比较了大语言模型智能体生成回复时哪种等待反馈最有效。
- **Preferred Networks** (1) — 日本人工智能公司. 总部位于东京的 AI 公司，开发深度学习模型与 AI 芯片，并开展包括 AR 与角色交互在内的应用研究。 https://www.preferred.jp/en/
- **Princeton Vision & Learning Lab** (1) — 普林斯顿大学邓嘉的计算机视觉实验室. 由邓嘉领导的高校实验室，开发了 Infinigen 程序化世界生成器。 https://pvl.cs.princeton.edu
- **Proxima** (1) — 独立游戏工作室. 《Suck Up!》背后的小型工作室；在这款喜剧游戏里，玩家要说服由 AI 驱动的镇民让吸血鬼进门。 https://www.playsuckup.com/
- **Qi Wu** (1) — NVIDIA 研究者. NVIDIA 研究者，3DGUT（CVPR 2025）第一作者。
- **Qian Wang** (1) — 全景视频生成研究者. 北京大学深圳研究生院研究者，360DVD 第一作者。
- **Qirui Wu** (1) — 西蒙菲莎大学博士研究者，英伟达实习生. 西蒙菲莎大学研究者（与 Angel X. Chang 合作），与英伟达学习与感知研究组合作完成的 GATOR 第一作者。 https://research.nvidia.com/labs/lpr/gator/
- **Rachel Poonsiriwong** (1) — MIT 媒体实验室研究者. 与 Pat Pataranutaporn 合作，一项关于具身对话 AI 化身与环保选择的大规模随机实验的第一作者。
- **Rafail Fridman** (1) — 魏茨曼科学研究所研究者（Tali Dekel 课题组）. SceneScape（NeurIPS 2023）的第一作者，该工作以统一网格实现文本驱动的无限场景生成。 https://scenescape.github.io/
- **Raina Cao** (1) — 不列颠哥伦比亚大学人机交互研究者. 与 Mirjana Prpa、Alexandra Kitson 合作研究社交 VR 中大语言模型智能体的对话时序；《Quantifying Latencies》（CHI 2026）的第一作者。
- **Rajmund Nagy** (1) — 瑞典皇家理工学院博士研究者. 在瑞典皇家理工学院与 Gustav Eje Henter 合作研究手势生成，GENEA Challenge 2026 报告的第一作者。 https://genea-workshop.github.io/2026/challenge/
- **Ramon Oliva** (1) — 巴塞罗那大学 EventLab 研究员. 与 Mel Slater 团队开发 VR 系统并开展社交 VR 研究，包括 2026 年关于会议小组讨论中化身互换与大语言模型驱动的艾伦·图灵的研究。
- **Rashawn Ray** (1) — 马里兰大学社会学家；应用社会科学研究实验室（LASSR）执行主任. 研究种族、警务与不平等；其实验室用 VR 模拟让在职警察参与，研究内隐偏见与冲突降级。
- **Reactor** (1) — 面向实时世界模型与生成式视频的开发者平台与 GPU 云. 由 Alberto Taiuti（CEO，Luma AI 联合创始人）和 Bryce Schmidtchen（CTO）创立，两人都曾是 Apple Vision Pro 的技术负责人；2026 年 5 月 28 日结束隐身，获得 Lightspeed 领投的 5900 万美元，2026 年 10 月 NVIDIA 与 Sapphire Ventures 加入其 A 轮。 https://reactor.inc
- **Remy Sabathier** (1) — Meta 与伦敦大学学院研究者. ActionMesh（CVPR 2026）的第一作者，这是 Meta 的开源模型，可将视频、图像或文字变成动画三维网格。 https://remysabathier.github.io/
- **Replicate** (1) — 模型托管平台（并入 Cloudflare）. 以带版本号的 HTTP 接口运行开源与闭源模型，Cog 容器格式的创建者。 https://replicate.com
- **RhOS.ai** (1) — AI 公司，多智能体世界模型 Khora 的联合开发方. 与 Ophilus.AI 联合开发多智能体世界模型 Khora，于 2026 年 8 月发布技术报告与在线演示。 https://rhos.ai/research/khora
- **Ritik Vatsal** (1) — 不列颠哥伦比亚大学计算机科学系研究者. 在不列颠哥伦比亚大学与 Robert Xiao 合作研究 VR 交互，Look2React（IEEE TVCG 2026）第一作者。
- **Roberto Coviello** (1) — XR 与 AI 工程师；QuestCameraKit 作者. 维护 QuestCameraKit：基于 Meta Quest 透视摄像头 API 的开源示例集。 https://xrdevrob.com
- **Robin S. Rosenberg** (1) — 临床心理学家；斯坦福虚拟人交互实验室的合作者. 研究“超级英雄心理学”的心理学家，2013 年斯坦福虚拟人交互实验室“在 VR 中像超级英雄一样飞行”研究的第一作者。
- **Ruijie Zhu** (1) — 新加坡南洋理工大学博士研究者（腾讯 ARC Lab 实习）. MotionCrafter（CVPR 2026 Highlight）第一作者，该方法用 4D VAE 从单目视频重建 4D 几何与场景流。
- **Ruili Feng** (1) — 阿里通义实验室研究者，The Matrix 第一作者. The Matrix（2024）的第一作者；该世界模拟器由阿里通义实验室与香港大学、滑铁卢大学和 Vector Institute 合作完成。
- **Ruiqi Gao** (1) — Google DeepMind 研究科学家. Google DeepMind 的生成模型研究者，CAT3D 与 CAT4D 的共同第一作者。
- **Ruiqi Wu** (1) — 南开大学博士研究者. 南开大学程明明、郭春乐团队的研究者，与美团合作研究交互式世界模型。 https://rq-wu.github.io/
- **Rundi Wu** (1) — 哥伦比亚大学 / Google DeepMind 博士研究者. CAT4D（CVPR 2025）第一作者，在 Google DeepMind 完成。
- **Runjia Qian** (1) — Riemann Dynamics 研究者. RoboForcing 的第一作者，该工作由 Riemann Dynamics 与来自 NTU、上海交通大学、中国科学技术大学、香港中文大学和清华大学的研究者合作完成。 https://unia0735.github.io/roboforcing/
- **Ruoshi Liu** (1) — 哥伦比亚大学博士研究者. 哥伦比亚大学研究者（Carl Vondrick 实验室，与丰田研究院合作），Zero-1-to-3 第一作者。 https://ruoshiliu.github.io/
- **Ruoyu Wen** (1) — 坎特伯雷大学人机交互研究者. 与 Thammathip Piumsomboon、Mark Billinghurst 合作研究用于情绪支持的生成式 AI 与 VR；OasisMind（IUI 2026）的第一作者。
- **Ryan Po** (1) — 斯坦福大学博士研究者，《长上下文状态空间视频世界模型》第一作者. 《长上下文状态空间视频世界模型》（2025）的第一作者，合作者来自斯坦福大学、普林斯顿大学与 Adobe Research。
- **Ryu Furusawa** (1) — 影像艺术家. Ryu Furusawa 是日本影像艺术家，擅长在时间与空间上重组拍摄的影像。 https://ryufurusawa.com
- **Ryutaro Kurai** (1) — Cluster 公司研究者（Cluster Metaverse Lab）. 日本社交 VR 平台 Cluster 的研究者，为平台用户开发基于大语言模型的创作工具。
- **SHOTPROS** (1) — 欧盟“地平线 2020”VR 警务训练研究项目（2019–2022）. 由警务机构、大学与企业组成的联合体，研究压力下的决策与行动，并构建了一套 VR 训练框架。 https://shotpros.eu/
- **Samuel Garcin** (1) — 爱丁堡大学博士研究者，PERSIST 第一作者. PERSIST（ICML 2026）的第一作者。PERSIST 是一个带有持久潜在三维状态的世界模型，与微软研究院游戏智能团队合作完成。 https://francelico.github.io/persist.github.io/
- **Sandra C. Sandoval** (1) — 马里兰大学研究者. 研究语言、因果推断与警务；2026 年一项分析警察在 VR 模拟中如何与虚拟角色对话的研究的第一作者。
- **Sarah Roßkopf** (1) — 雷根斯堡大学心理学家（临床心理学与心理治疗）. 在 Andreas Mühlberger 的研究组中，研究虚拟版特里尔社会应激测试中的社会应激、临场感与声音真实感。
- **Sensen Gao** (1) — 南洋理工大学研究者. PixWorld（2026）的共同第一作者，该工作由南洋理工大学与 PixVerse 背后的爱诗科技合作完成。 https://sensengao.github.io/PixWorld/
- **Seung Wook Kim** (1) — 英伟达研究员，GameGAN 第一作者. 英伟达多伦多 AI 实验室研究员，研究游戏与驾驶的神经模拟。
- **Shaira Berg** (1) — 得克萨斯大学奥斯汀分校与剑桥大学精神病学与行为神经科学研究者. 与 Paul Fletcher、Trevor Robbins、Amy Milton 合作，2026 年一篇把电影级游戏引擎 VR 情境用作行为神经科学实验工具的框架论文的第一作者。
- **Shaoting Peng** (1) — 蚂蚁集团与伊利诺伊大学厄巴纳-香槟分校研究者. 隶属蚂蚁集团和伊利诺伊大学厄巴纳-香槟分校（Katherine Driggs-Campbell 团队）的机器人研究者，研究面向接触密集型操作的学习式世界模拟器。 https://shaotingpeng.github.io
- **Shenghai Yuan** (1) — 实时视频生成研究者. 北京大学研究者（袁粒课题组，与字节跳动合作），Helios 第一作者。
- **Shengjun Zhang** (1) — 清华大学研究者. 与张章共同担任 MBench 第一作者，来自清华大学段岳圻课题组，并与腾讯微信视觉团队合作。
- **Shenhan Qian** (1) — 慕尼黑工业大学博士研究者. Shenhan Qian 在慕尼黑工业大学 Matthias Niessner 组，是 GaussianAvatars（CVPR 2024）的第一作者。 https://shenhanqian.github.io
- **Sherry Yang** (1) — 研究者，UniSim 第一作者. 研究者（发表 UniSim 时任职于 Google DeepMind 与加州大学伯克利分校），研究把视频模型用作真实世界模拟器。
- **Sherwin Bahmani** (1) — 多伦多大学博士研究者. 4D-fy 的第一作者，这是 2023—2024 年被引用最多的文本到 4D 方法之一。 https://sherwinbahmani.github.io/
- **Shijie Zhou** (1) — 加州大学洛杉矶分校研究者. 加州大学洛杉矶分校 Achuta Kadambi 实验室的博士研究者，DreamScene360 的第一作者。
- **Shiqian Li** (1) — 北京大学与腾讯混元研究者. Shiqian Li是 4DStreamCtrl（2026）的第一作者。该工作来自北京大学与腾讯混元，是一个可用三维方式控制镜头和物体的流式视频生成器。 https://4dstreamctrl.github.io/
- **Shitao Tang** (1) — 西蒙菲莎大学研究者. 西蒙菲莎大学 Yasutaka Furukawa 组的博士研究者，MVDiffusion 的第一作者。
- **Shuai Yang** (1) — 长视频生成研究者. 就职于 NVIDIA 与香港科技大学（广州）的研究者，LongLive 第一作者。
- **Shuai Yang** (1) — 上海交通大学与上海人工智能实验室研究者. LayerPano3D（SIGGRAPH 2025）的第一作者，合作者来自香港中文大学、斯坦福与南洋理工。
- **Shuhong Zheng** (1) — 多伦多大学与 Vector Institute 博士生. DangerWorld 的第一作者，该工作在 NVIDIA Research 实习期间完成，合作者来自多伦多大学、Vector Institute、哈佛大学、约翰斯·霍普金斯大学和斯坦福大学。 https://zsh2000.github.io/
- **Shunsuke Saito** (1) — Meta Codec Avatars 实验室研究科学家. Shunsuke Saito 在 Meta 主导高斯 Codec Avatars 研究，包括可重光照高斯 Codec Avatars（CVPR 2024）和大规模 Codec Avatars（CVPR 2026）。 https://shunsukesaito.github.io
- **Shuyuan Tu** (1) — 复旦大学研究人员. 复旦大学吴祖煊、姜育刚团队的研究人员，开源模型 StableAvatar（无限时长音频驱动数字人视频，NeurIPS 2026）和 Prism（与腾讯混元合作的 2K 音视频联合训练）的第一作者。
- **Shuzhe Wang** (1) — 阿尔托大学 / NAVER LABS Europe 研究者. DUSt3R（CVPR 2024）第一作者，该工作在 NAVER LABS Europe 完成。
- **Siddharth Ahuja** (1) — BlenderMCP 开发者. 独立开发者，发布了开源的 BlenderMCP：连接语言模型与 Blender 的 Model Context Protocol 桥接工具。
- **SideFX** (1) — 程序化三维软件 Houdini 的开发商. 加拿大软件公司（Side Effects Software），其 Houdini 是电影和游戏工作室在视觉特效、程序化建模与游戏内容制作中的标准工具。 https://www.sidefx.com/
- **Sihui Ji** (1) — 香港大学研究人员. 香港大学 Hengshuang Zhao 团队的研究人员，MemFlow（2025）的第一作者；MemFlow 是与快手可灵团队、香港科技大学（广州）合作完成的流式长视频生成记忆机制。 https://sihuiji.github.io/
- **Sijie Zhao** (1) — 立体视频生成研究者. 腾讯研究者，StereoCrafter 共同第一作者。
- **Simile** (1) — 人类行为模拟公司. 由 Joon Sung Park、Michael Bernstein 与 Percy Liang 创办，把生成式智能体研究做成对客户与人群的模拟。2026 年 2 月公开亮相。 https://www.simile.com/
- **Simli** (1) — 实时虚拟人 API 公司（Simli AS）. Simli 提供语音转视频 API，为实时语音智能体加上一张口型同步的人脸，并提供 LiveKit 与 Pipecat 插件；2025 年 7 月推出基于高斯泼溅的虚拟人模型 Trinity-1。 https://www.simli.com/
- **Sixiao Zheng** (1) — 可控视频世界模型研究者. 复旦大学研究者，与腾讯 ARC 实验室合作的 VerseCrafter（CVPR 2026）第一作者。 https://sixiaozheng.github.io/VerseCrafter_page/
- **Siyin Wang** (1) — 清华大学博士研究者. Siyin Wang 是清华大学张超团队的博士研究者，ELLSA 2（2026）的第一作者。该模型与字节跳动合作，基于 SALMONN-omni 系列构建，是一个同时生成手势和面部表情的全双工对话模型。
- **Sofia Adelaide Osimo** (1) — 虚拟具身研究者（巴塞罗那大学 EventLab）. 2015 年“自我咨询”研究的第一作者：参与者在自己的身体与西格蒙德·弗洛伊德的身体之间切换。
- **Sofia Seinfeld** (1) — 虚拟具身研究者（巴塞罗那大学 EventLab）. 让家暴罪犯“进入”受害者身体的那项研究的第一作者。
- **Solène Neyret** (1) — 巴塞罗那大学 EventLab 研究员. 研究 VR 中的具身换位思考如何改变从众行为与群体中的伤害行为。
- **Sonia Jawaid Shaikh** (1) — 研究人机协作团队与医疗模拟的学者. 与模拟教育学者 Walter Eppich 合作，2026 年 Advances in Simulation 一篇关于人机协作团队的观点文章的第一作者。
- **Sony Group** (1) — 电子与娱乐集团（Sony AI、Creative AI Lab）. 索尼的 Creative AI Lab 研究生成式音频，包括音效生成和 SpecMaskFoley 等视频生成音频模型。 https://www.sony.com
- **Soul Machines** (1) — 具备自主动画能力的数字人公司（2026 年被 AppDirect 收购）. Soul Machines 由 Mark Sagar 与 Greg Cross 于 2016 年创立，源自奥克兰大学的 Laboratory for Animate Technologies（BabyX 研究的所在地）；公司出售由模拟“数字大脑”驱动面部动画的 Digital People。AppDirect 于 2026-09-28 宣布收购该公司。 https://www.soulmachines.com/
- **Speridlabs (Sperid)** (1) — 研发三维基础模型的空间智能初创公司. Sperid 最初把博物馆扫描成可漫游的高斯泼溅世界；其研究部门 Speridlabs 开发用于三维重建与生成的基础模型，包括 Iris 图像模型和 Idol 图像转泼溅模型。 https://speridlabs.com
- **Sruti Srinidhi** (1) — 卡内基梅隆大学 WiSE 实验室博士研究者. 在卡内基梅隆大学与 Anthony Rowe 合作研究 XR 系统，GenAssist（IEEE VR 2026）第一作者。 https://wise.ece.cmu.edu/
- **Stanislaw Szymanowicz** (1) — 牛津大学视觉几何组研究者. 牛津大学视觉几何组的博士研究者（Splatter Image、Flash3D），与 Google 合作完成 Bolt3D 并任第一作者。 https://szymanowiczs.github.io
- **Stanley J. Hamstra** (1) — 医学教育研究者（渥太华大学；美国毕业后医学教育认证委员会）. 研究基于模拟的训练，2014 年重新审视模拟“保真度”一文的第一作者。
- **StreamEval Team** (1) — 由清华大学牵头的评测基准联合团队. 发布 StreamEval 基准的团队；论文首列清华大学，合作方包括 NVIDIA、卡内基梅隆大学、加州大学伯克利分校、普林斯顿大学、新加坡国立大学和 Reactor。 https://streameval.ai/
- **Strivr** (1) — 沉浸式培训公司. 2015 年从斯坦福 VHIL 衍生，先用 360° VR 训练运动员，后把 VR 培训推广到沃尔玛等企业；截至 2026 年主推基于智能眼镜的 AI 质检。 https://www.strivr.com/
- **Studio Atelico** (1) — 面向游戏的本地端 AI 引擎开发商. 由来自 Uber、Meta、世嘉与 Creative Assembly 的 AI 与游戏从业者创办的工作室，开发让角色在玩家自己的 GPU 上运行的 Atelico AI 引擎。 https://atelico.studio
- **Suhyeon Lee** (1) — KAIST 博士研究者（与 Adobe Research 合作）. Suhyeon Lee 是 KAIST 叶钟哲（Jong Chul Ye）课题组的博士研究者，与 Adobe Research 合作完成的 MoviEdit（2026）的第一作者。 https://multi-shot-edit.github.io/
- **Suibi Che-Chuan Weng** (1) — 科罗拉多大学博尔德分校 ATLAS 研究所人机交互研究者. 研究创意混合现实与生成式 AI，Editing Reality（DIS 2026）第一作者。
- **Sungnyun Kim** (1) — 韩国科学技术院（KAIST）金在哲人工智能研究生院博士研究者. 在 KAIST AI 与 Se-Young Yun 合作研究语音与对话模型，DyaFDB（2026）第一作者。
- **Sylvia Xueni Pan** (1) — 伦敦大学金史密斯学院虚拟社会互动研究者. 研究人与虚拟角色的社会互动，与 Antonia Hamilton 合写了用 VR 研究社会互动的经典综述。
- **Taekyung Ki** (1) — 韩国科学技术院（KAIST）博士研究者. Taekyung Ki 是 Avatar Forcing（CVPR 2026）的第一作者，该模型是能对用户声音与动作作出反应的实时交互头部虚拟人。 https://taekyungki.github.io
- **Talespin** (1) — 沉浸式软技能培训公司，现已并入 Cornerstone. 开发带虚拟人的 VR 软技能模拟和无代码创作工具 CoPilot Designer；talespin.com 现已跳转至 Cornerstone 的沉浸式学习平台。 https://www.cornerstoneondemand.com/platform/immersive-learning/
- **Tareq Alsaleh** (1) — 多伦多都会大学交通创新实验室（LiTrans）研究者. Bilal Farooq 领导的 LiTrans 实验室的交通研究者，该实验室用 VR 与 XR 做出行行为实验。
- **Tencent Music Lyra Lab** (1) — 腾讯音乐娱乐集团的 AI 实验室. 天琴实验室是腾讯音乐娱乐集团的音频与多媒体 AI 实验室，2024 年开源了视频模型 MuseV 和实时口型同步模型 MuseTalk。
- **Teng Hu** (1) — 上海交通大学博士研究者. CoWorld 的第一作者，该工作为多智能体视频世界模型提供数据集与模型，涵盖真实第一人称录像与多人游戏。 https://sjtuplayer.github.io/projects/CoWorld/
- **The Khronos Group** (1) — 图形与空间计算标准联盟. 制定 glTF、OpenXR、Vulkan 与 WebGL 的开放行业联盟。 https://www.khronos.org
- **Thinking Machines Lab** (1) — 人工智能研究与产品公司. 2025 年由 OpenAI 前首席技术官 Mira Murati 创立，开发 Inkling 系列多模态模型，并于 2026 年 12 月发布 Inkling Interaction。 https://thinkingmachines.ai/
- **Thomas Müller** (1) — NVIDIA 研究者. NVIDIA 研究者，Instant Neural Graphics Primitives（instant-ngp）第一作者。
- **Tianqi Liu** (1) — 华中科技大学与南洋理工大学 S-Lab 博士研究者. Free4D（ICCV 2025）与 Light-X 的第一作者，研究借助视频模型的 4D 场景生成与渲染。
- **Tianwei Yin** (1) — 快速生成模型研究者. MIT 博士研究者，DMD 蒸馏与 CausVid 的第一作者。
- **Tianye Li** (1) — Meta Reality Labs 研究者. Neural 3D Video Synthesis（DyNeRF，CVPR 2022）第一作者，该工作在 Meta Reality Labs Research 完成。
- **Tianyi Xiao** (1) — 苏黎世联邦理工学院制图与地理信息研究所研究者. 研究空间认知、草图地图与增强现实。
- **Tianyu Song** (1) — 慕尼黑工业大学计算机辅助医疗程序研究所研究者. 与 Nassir Navab 团队合作，ISMAR 2026 一项比较点云与网格渲染下人控与 AI 驱动虚拟化身的研究的第一作者。
- **Tianyuan Zhang** (1) — 麻省理工学院 CSAIL 博士研究者. PhysDreamer（ECCV 2024 口头报告）的第一作者，该方法让静态三维物体获得从视频模型中学到的物理响应。
- **Ting-Bing Xu** (1) — 高德地图视觉实验室（阿里巴巴）研究者. WorldRoamBench 的第一作者；该基准由高德地图视觉实验室与南京大学、清华大学、北京大学共同构建。
- **Ting-Hsuan Chen** (1) — 360° 视频生成研究者. 南加州大学研究者，与博世研究院、阳明交通大学合作的 Pantheon360（CVPR 2026）共同第一作者。 https://koi953215.github.io/pantheon360_page/
- **Tinghui Zhou** (1) — 计算机视觉研究者（加州大学伯克利分校博士）. Stereo Magnification（SIGGRAPH 2018）的第一作者，该论文提出了多平面图像表示与 RealEstate10K 数据集。 https://tinghuiz.github.io
- **Tom Craig** (1) — 伦敦国王学院社会精神病学教授. 主持 AVATAR 疗法试验：幻听者与由治疗师配音、代表其“迫害者”的化身对话。
- **Tomoki Itamiya** (1) — 爱知工科大学教授. 开发 AR 与 VR 防灾教育工具，例如叠加在真实房间与街道上的洪水和地震模拟。
- **Tong Wu** (1) — 斯坦福大学研究者. 斯坦福大学 Gordon Wetzstein 组的研究者，研究具备三维感知的视频生成。
- **Transitional Forms** (1) — 由 Pietro Gagliano 创立的 AI 娱乐工作室. 围绕实时 AI 智能体创作故事与游戏的工作室，作品从与加拿大国家电影局合作的动态电影 Agence，到多智能体故事模拟。 https://www.transforms.ai
- **Tsai-Shien Chen** (1) — 加州大学默塞德分校 / Snap Research 研究者. Panda-70M 的第一作者，该工作完成于其在 Snap Research 实习期间。
- **Tsehaye Haidemariam** (1) — 挪威 BI 商学院研究者. 研究虚拟现实、元宇宙与社会身份；2026 年“合成具身”框架（关于 AI 生成的身份线索）的第一作者。
- **Tu Anh Nguyen** (1) — 语音研究者（Meta AI / ENS–Inria）. Tu Anh Nguyen 在 Meta AI 与巴黎认知机器学习团队从事无文本口语语言建模研究。
- **Ubisoft** (1) — 电子游戏发行商. 《刺客信条》《全境封锁》的法国发行商；其巴黎团队在 2024 年展示 NEO NPC 原型，2025 年推出可游玩的 Teammates 实验。 https://www.ubisoft.com/
- **Uneeq** (1) — 面向企业角色扮演培训的数字人公司. 总部位于美国得克萨斯州奥斯汀的数字人公司，首席执行官为 Danny Tomsett，在美国、加拿大、葡萄牙、日本、澳大利亚和新西兰设有团队；其 Immersive Training Platform 让员工与实时渲染的三维角色演练销售、客服和领导力对话，角色由自研动画系统 Synanim 驱动。 https://www.uneeq.com
- **Uriel Singer** (1) — Meta AI 研究科学家. Meta 研究者，Make-A-Video 与 MAV3D（文本到 4D，2023）的第一作者。
- **Uthana** (1) — AI 人体动作公司. Uthana 提供文生动作、视频转动作、自动绑定与动作重定向模型，面向游戏动画和人形机器人训练，可通过网页应用、API 以及 Blender、Maya 和 Unity AI 插件使用。 https://uthana.com/
- **Valve** (1) — 游戏公司、Steam 运营方. 运营 Steam，生产 Index、Steam Deck 与 Steam Frame 头显。 https://store.steampowered.com
- **Varjo** (1) — XR 头显与重建公司. 芬兰高分辨率 XR 头显厂商，推出了 Teleport 云服务，把手机或相机素材转换为高斯泼溅场景。 https://varjo.com/
- **Video Rebirth** (1) — 视频基础模型初创公司. 2024 年底成立于新加坡，创始人刘威曾任腾讯混元首席 AI 科学家；公司开发 BACH 视频模型，并开源了 MiniMax H3 的 HyperFlow 蒸馏版本。 https://www.videorebirth.com
- **Viggle** (1) — 可控视频初创公司. 成立于 2023 年的多伦多公司，开发以动作控制为核心的视频模型（Viggle-Animate、Remake），通过 Meme Maker 应用、PINOC 动作捕捉和 API 提供服务，自称拥有 5000 万用户。 https://viggle.ai
- **Vincent Leroy** (1) — NAVER LABS Europe 研究者. NAVER LABS Europe 研究者，MASt3R（ECCV 2024）第一作者。
- **Visko** (1) — 开发实时“活模型”（Live Model）视频生成的创业公司. Visko Platform Inc. 由 Qing（Will）Yin 于 2025 年创立，发布了 Orbis：一个在用户随时修改提示词时仍持续流式生成视频的模型。公司于 2026 年 9 月 1 日宣布完成 1000 万美元种子前轮融资。 https://www.visko.ai/
- **Volcano Engine (BytePlus)** (1) — 字节跳动旗下云平台. 字节跳动的云服务与模型即服务业务，海外品牌为 BytePlus。 https://www.volcengine.com
- **Volinga** (1) — 面向虚拟制片的高斯泼溅工具公司. 从 Arquimea 研究中心分拆出来的西班牙公司，2023 年 1 月推出 Unreal Engine 的 NeRF 插件，同年转向高斯泼溅，此前销售训练套件与 Unreal 渲染器。2026 年 11 月，公司宣布许可证销售将于 2026-12-01 终止，技术并入集团旗下面向自主系统的 Arquimea AI。 https://volinga.ai/
- **W3C Immersive Web Working Group** (1) — 网页标准组织. 万维网联盟（W3C）中负责制定 WebXR 设备 API 及其模块的工作组。 https://www.w3.org/immersive-web/
- **Waymo** (1) — Alphabet 旗下的自动驾驶公司. Alphabet 旗下的自动驾驶公司，在多座美国城市运营无人驾驶网约车。 https://waymo.com
- **Wei Liu** (1) — 斯坦福大学博士研究者（吴佳俊课题组）. RealWonder（2026）的共同第一作者。该系统可从单张图像出发，把外力、风和机器人动作实时转化为符合物理的视频。 https://liuwei283.github.io/RealWonder/
- **Weiqi Zhang** (1) — 清华大学软件学院研究者. 清华大学刘玉身课题组研究者，GAMMA 与 TESLA（均为 NeurIPS 2026）的第一作者。 https://weiqi-zhang.github.io/GAMMA
- **Weiwei Jiang** (1) — 南京信息工程大学研究者. 研究人机协同设计与虚拟现实的 HCI 学者，与日本、澳大利亚、丹麦和德国的合作者共同完成 CoGen3D。
- **Weixi Feng** (1) — 加州大学圣巴巴拉分校研究者. 加州大学圣巴巴拉分校王威廉组的博士研究者，LayoutGPT 的第一作者。 https://weixi-feng.github.io
- **Weiyu Li** (1) — 香港科技大学博士研究者，Meta AI 研究实习生. 香港科技大学研究者（与谭平合作），与 Meta AI 合作完成的 MeshFlow（CVPR 2026 Highlight）第一作者。 https://wyysf-98.github.io/
- **Willi Menapace** (1) — 可控视频生成研究者（特伦托大学、Snap Research）. 《Playable Video Generation》（CVPR 2021）、《Playable Environments》（CVPR 2022）与《Promptable Game Models》（2023）的第一作者，这些工作与 Snap Research 创意视觉组合作完成。
- **XGEN Labs** (1) — 世界模型实验室. 成立于 2026 年的世界模型公司，以 XGEN Labs Limited（原初之境科技有限公司）在香港运营；2026 年 9 月发布“生成式世界模拟”（世界引擎 DAO 与开源体验模型 JING，技术报告于 10 月发布），并发表了评估智能体与世界模型协同工作的 Dual Exam。 https://xgenlabs.ai/
- **XREAL** (1) — AR 眼镜公司. 中国显示眼镜厂商（原名 Nreal），与 Google 合作开发 Android XR 眼镜 XREAL AURA。 https://www.xreal.com
- **Xiangyue Zhang** (1) — 东京大学与通义实验室（阿里巴巴）研究者. StreamTalk（ECCV 2026）以及此前伴随语音手势模型 SemTalk（ICCV 2025）、EchoMask（ACM MM 2025）的第一作者，也是 FloodDiffusion 2 的合著者。 https://www.xiangyuezhang.com/
- **Xianhao Carton Liu** (1) — 明尼苏达大学 HCI 研究者. 研究增强现实中通过代理界面操作现实物体的 HCI 学者，与陈朱天（Zhu-Tian Chen）、Mar Gonzalez-Franco 合作。
- **Xiaofeng Mao** (1) — 研究者，Yume 第一作者. Yume（2025）与 Yume 1.5 的第一作者；这两个开源交互世界生成模型后来以 Alaya Lab 的名义发布。
- **Xiaoran Yang** (1) — 研究 XR 中大语言模型智能体的人机交互研究者. ISMAR 2026 一项研究的第一作者，研究 VR 中的具身对话智能体如何提示不确定性与信息来源。
- **Xindi Wu** (1) — 普林斯顿大学与英伟达研究者. 普林斯顿大学博士研究者，与英伟达合作研究视频世界模型的记忆机制。
- **Xinhang Liu** (1) — 香港科技大学与字节跳动 Seed 研究者. Xinhang Liu 是 Trace Anything 的第一作者，合作者包括 Yuxi Xiao、Donny Y. Chen、冯佳时、戴宇荣、邓智强和 Bingyi Kang（香港科技大学与字节跳动 Seed）。 https://trace-anything.github.io/
- **Xinyang Li** (1) — 厦门大学 MAC 实验室博士研究者. FlashWorld 的第一作者，该工作与腾讯混元合作完成。
- **Xinyu Ning** (1) — 生成式 AI 与 XR 系统综述的第一作者（Lik-Hang Lee 团队）. 梳理了 2023–2025 年生成式 AI 与扩展现实结合研究的研究者。
- **Xmax AI** (1) — 实时交互视频公司. 开发在视频流进行过程中对摄像头画面和视频流进行实时变换的模型，通过 API 与 SDK 提供，并推出了面向直播（XLive）、视频通话（FaceNow）和虚拟试穿（Try&Buy）的应用。2026 年 12 月发布 Xmax X2.2。 https://xmax.ai/
- **Xuanchi Ren** (1) — NVIDIA 研究科学家. NVIDIA 多伦多 AI 实验室研究者，GEN3C 的第一作者，Lyra 的合作者。 https://xuanchiren.com
- **Xudong Xu** (1) — 视听学习研究者. Xudong Xu 研究视听学习与三维感知生成；Sounding Bodies 与 Meta Reality Labs Research 合作完成。
- **Xuemeng Yang** (1) — 上海人工智能实验室自动驾驶团队研究者. 上海人工智能实验室自动驾驶团队（PJLab-ADG）的研究者，研究生成式驾驶仿真。
- **Xueyang Wang** (1) — 清华大学研究者. 研究跨现实创作与空间锚定的生成，Roomify（CHI 2026）第一作者。
- **Xun Huang** (1) — 生成式视频研究者. 研究科学家（Self Forcing 发表时任职于 Adobe Research），以 AdaIN 风格迁移和实时视频扩散研究著称。
- **Yang Gao** (1) — 北京航空航天大学研究者. IEEE VR 2026 一项研究的第一作者，研究 AI 重建外观与克隆声音如何影响人们对虚拟名人智能体的信任。
- **Yang Zhou** (1) — 优酷 Orange 3DV 团队研究者，MoVerse 第一作者. MoVerse（2026）的第一作者。MoVerse 是一个从单张图像构建全景三维高斯骨架的实时世界模型，出自优酷 Moku Lab 的 Orange 3DV 团队（阿里巴巴虎鲸文娱集团）。 https://orange-3dv-team.github.io/MoVerse/
- **Yanke Song** (1) — Roblox 研究者. Yanke Song 是 Roblox 的研究者，与 Xun Huang 团队合作完成的 Back to Pixels（PixVid，2026）的第一作者。 https://yankeesong.github.io/
- **Yanni Mei** (1) — 达姆施塔特工业大学博士研究者. 研究增强现实中感知操控的 HCI 学者，与 Jan Gugenheimer、Florian Müller 合作。
- **Yawen Luo** (1) — 香港中文大学研究人员. 香港中文大学 Tianfan Xue 团队的研究人员，与快手可灵团队合作完成的 ShotStream（ECCV 2026）的第一作者。 https://luo0207.github.io/ShotStream/
- **Yehonathan Litman** (1) — 卡内基梅隆大学博士研究者. Lift4D（SIGGRAPH Asia 2026）的第一作者，该方法把形变物体的单目视频提升为完整的 4D 高斯。
- **Yi-Hua Huang** (1) — 香港大学博士研究者. 香港大学齐晓娟课题组研究者，与 VAST 合作完成的 AniGen（SIGGRAPH 2026）第一作者。 https://yihua7.github.io/website/
- **Yichen Chai** (1) — 香港理工大学研究者. 与 Henry Been-Lirn Duh 合作研究混合现实设计工具，GenerativeSurface（IEEE TVCG 2026）第一作者。
- **Yicong Hong** (1) — Adobe 研究院研究科学家. Adobe 研究院研究员，《LRM：用于单张图像三维重建的大型重建模型》（ICLR 2024）第一作者。
- **Yifan Wang** (1) — 浙江大学研究者. 浙江大学三维视觉组研究者，FreeTimeGS（CVPR 2025）第一作者。
- **Yifan Wang** (1) — 香港科技大学研究者（与蚂蚁集团合作）. Yifan Wang 是香港科技大学与蚂蚁集团的研究者，与陈启峰、沈宇军合作完成的 Découpage（2026）的第一作者。 https://wyf0824.github.io/decoupage/
- **Yijie Jin** (1) — 上海交通大学 DENG Lab 研究者. Yijie Jin 是 Wave Forcing（2026）的第一作者，来自上海交通大学邓志杰的实验室，该实验室研究高效生成模型。 https://sjtu-deng-lab.github.io/WaveForcing/
- **Yiliu Tang** (1) — 伊利诺伊大学厄巴纳-香槟分校信息科学学院研究者. 与 Yun Huang 合作研究 XR 中的生成式 AI，《Empowered XR through Generative AI》（CHI 2026）第一作者。
- **Yiming Huang** (1) — 宾夕法尼亚大学研究者. CrowdDirector 的第一作者，合作者来自 Meta，导师为宾夕法尼亚大学的 Lingjie Liu；同时是 SeeMo 的合作者。 https://yh2371.github.io/
- **Yixuan Zhu** (1) — 清华大学博士研究者. 清华大学鲁继文、周杰团队的研究者，与快手可灵团队合作研究视频世界模型。 https://eternalevan.github.io/
- **Yiyi Cai** (1) — ShandaAI 东京研究院研究者. FloodDiffusion（CVPR 2026）与 FloodDiffusion 2（2026）的第一作者，两者都是 ShandaAI 东京研究院与东京大学的流式文本生成动作模型；第二版通过 Alaya Lab 的 GitHub 与 Hugging Face 账号发布。
- **Yongzhen Hu** (1) — 浙江大学三维视觉组研究者. InfiniSplat v2（2026）共同第一作者，这是一个可接受任意数量输入视角的前馈式高斯重建模型。
- **Yoojin Han** (1) — 延世大学建筑与环境心理学研究者. 利用沉浸式 360° 刺激研究绿植等室内空间特征如何影响人；主持了 2026 年一项把生成式 AI 全景用作实验刺激的验证研究。
- **You-Zhe Xie** (1) — 阳明交通大学与 Alaya Lab 研究者. OuroWorld（2026）的第一作者，该方法把静态三维高斯世界变成循环播放的三维动态照片。 https://www.youzhexie.me/
- **Yu Han** (1) — Meta Reality Labs 研究者. Yu Han 是 FaceGAN（《No Distillation Needed》，2026）的第一作者。该工作来自 Meta Reality Labs，是一个单次前向的实时说话头像模型，合作者包括 Alexander Richard、Wojciech Zielonka 和 Michael Zollhoefer。 https://wojciechzielonka.com/facegan/
- **Yu Shang** (1) — 清华大学 FIB 实验室博士研究者. 清华大学李勇老师 FIB 实验室的研究者，研究具身世界模型及其评测。
- **Yu Zhang** (1) — 华东师范大学研究者. Yu Zhang 是 EmbodiedHead（ECCV 2026）的第一作者。该工作来自华东师范大学计算机科学与技术学院，为大模型智能体提供可实时倾听和说话的头部虚拟人。 https://vpx-ecnu.github.io/EmbodiedHead-Website/
- **Yuanpeng Tu** (1) — 香港大学博士研究者. 香港大学赵恒爽团队的研究者，与阿里巴巴达摩院合作研究视频与世界生成。
- **Yudong Jin** (1) — 浙江大学与蚂蚁灵波科技博士研究者. 4DAnyone（SIGGRAPH Asia 2026）的共同第一作者，该方法把一段随手拍的人物视频变成 4D 高斯人体。
- **Yue Yang** (1) — 宾夕法尼亚大学研究者. 宾夕法尼亚大学的博士研究者，与艾伦人工智能研究所合作主导了 Holodeck。 https://yueyang1996.github.io
- **Yupei Duan** (1) — 密苏里大学学习技术研究者. 为护理教育设计沉浸式 VR 环境；2026 年一项关于生成式 AI 虚拟标准化病人的 AIxVR 研究的第一作者。
- **Yusheng Dai** (1) — 音视频生成研究者（莫纳什大学）. Yusheng Dai 是莫纳什大学的研究者（同时隶属生数科技），研究视频生成音频；他是 LiveFoley（2026）的第一作者，合作者来自坦佩雷大学、南京大学、阿里巴巴和清华大学。
- **Yuting Wen** (1) — 口腔医学教育研究者. 2026 年一项随机试验的第一作者，比较了 VR 牙科技能训练中 ChatGPT 指导与教师现场指导的效果。
- **Yuwei Guo** (1) — 视频生成研究者. 香港中文大学研究者，AnimateDiff（ICLR 2024）第一作者。
- **Yuxuan Bian** (1) — 香港中文大学博士研究者（与字节跳动合作）. Yuxuan Bian 是香港中文大学的博士研究者，与字节跳动智能创作团队合作完成的 Video-As-Prompt（ICLR 2026）的第一作者。 https://bytedance.github.io/Video-As-Prompt/
- **Yuxuan Zhang** (1) — 香港中文大学与阿里巴巴千问事业部研究人员. LiveAnimate（2026）的第一作者；该实时姿态驱动人体动画系统由阿里巴巴千问事业部与香港中文大学 Liwei Wang 团队合作完成。 https://liveanimate.github.io/
- **Yuxue Yang** (1) — 中国科学院自动化研究所与 CreateAI 博士研究者. NeoVerse（CVPR 2026 Highlight）的第一作者，这是一个在真实单目视频上训练的 4D 世界模型。
- **Yuyang Zhao** (1) — 新加坡国立大学研究者. 新加坡国立大学 Gim Hee Lee 课题组研究者，与微软合作完成的 GenXD（ICLR 2025）第一作者。
- **Yvain Tisserand** (1) — 日内瓦大学瑞士情感科学中心研究者. 为 VR 训练与情感研究构建虚拟人；2026 年一项研究的第一作者，该研究用日内瓦警察测试了一个基于规则的虚拟嫌疑人。
- **Zehao Yu** (1) — 图宾根大学研究者. Andreas Geiger 团队的博士研究者，Mip-Splatting 第一作者。
- **Zehuan Huang** (1) — 北京航空航天大学博士研究者. 北京航空航天大学软件学院 Lu Sheng 课题组研究者，与 VAST 合作完成的 AnimaX（2025）第一作者。
- **Zeqi Xiao** (1) — 研究者，WorldMem 第一作者. 南洋理工大学 S-Lab 研究者，研究一致的视频世界模拟。 https://xizaoqu.github.io
- **Zhan Li** (1) — 波特兰州立大学 / OPPO 美国研究院研究者. Spacetime Gaussian Feature Splatting（CVPR 2024）第一作者。
- **Zhan Xu** (1) — 研究者（马萨诸塞大学阿默斯特分校，后加入 Adobe）. RigNet（SIGGRAPH 2020）第一作者，该工作完成于马萨诸塞大学阿默斯特分校 Evangelos Kalogerakis 团队。 https://zhan-xu.github.io/
- **Zhen Xu** (1) — 浙江大学研究者. 浙江大学三维视觉组研究者，EasyVolcap 的作者，《Representing Long Volumetric Video with Temporal Gaussian Hierarchy》（SIGGRAPH Asia 2024）第一作者。
- **Zhengqi Li** (1) — Google DeepMind 研究科学家. 研究动态场景重建的 Google 研究者，MegaSaM（CVPR 2025）第一作者。
- **Zhengxuan Wei** (1) — 南京大学研究者. JanusWorld 的共同第一作者，该视频世界模型自己写入记忆。 https://nagara214.github.io/JanusWorld/
- **Zhexiao Xiong** (1) — 圣路易斯华盛顿大学研究者，ActWorld 第一作者. ActWorld（NeurIPS 2026）的第一作者。这是一个支持物体交互的交互式世界模型，完成于其在字节跳动智能创作团队实习期间。 https://interactwm.github.io/ActWorld/
- **Zhibing Li** (1) — 香港中文大学博士研究者. 香港中文大学林达华课题组研究者，与上海人工智能实验室合作完成的 SS4D（SIGGRAPH Asia 2025）共同第一作者。 https://lizb6626.github.io/
- **Zhifei Chen** (1) — 香港科技大学（广州）研究者，ReWorld 第一作者. ReWorld（2026）的第一作者。ReWorld 是香港科技大学（广州）与阿里巴巴 ATH 事业群合作开发的实时交互世界模型，具备长时记忆。 https://zhifeichen097.github.io/ReWorld/
- **Zhiyang Deng** (1) — 人工智能研究者（腾讯、新加坡国立大学）. 新加坡国立大学研究者；WorldMind（2026）的共同第一作者，该工作完成于腾讯研究实习期间。
- **Zhiyang Guo** (1) — 中国科学技术大学博士研究者. Make-It-Animatable（CVPR 2025）第一作者，可在一秒内为人形网格和高斯泼溅完成绑定。 https://jasongzy.github.io/
- **Zhiyuan (Terry) Wei** (1) — 与 Lei Zhang 合作研究 VR 训练的人机交互研究者. UIST 2026 论文第一作者，该系统把观众行为、人群规模与 AI 生成的提问结合为多重压力源的 VR 演讲训练环境。
- **Zhiyuan Li** (1) — 澳门大学与大湾区大学 GVC 实验室研究人员. EditaLive（2026）的第一作者；该面向直播的实时角色视频编辑模型由大湾区大学 GVC 实验室与 vivo 蓝图影像实验室合作完成。 https://huai-chang.github.io/EditaLive/
- **Zhiyuan Li** (1) — 澳门大学与大湾区大学 GVC 实验室博士研究者. 研究基于扩散模型的肖像动画；与 Chi-Man Pun 及 Dzine.ai 合作的 PersonaLive（CVPR 2026）及其全身后续工作 EditaLive 的第一作者。 https://huai-chang.github.io/
- **Zhuangze Hou** (1) — 香港城市大学创意媒体学院研究者. 研究虚拟现实中由 AI 辅助的空间设计，EchoLadder（UIST 2025）第一作者。
- **Zhuo Ning** (1) — 西蒙弗雷泽大学研究者. Zhuo Ning 是 Soundwich（2026）的第一作者。该工作在西蒙弗雷泽大学完成，合作者包括 Ali Mahdavi-Amiri、Daniel Cohen-Or 以及特拉维夫大学和 CYENS 的研究者。 https://soundwich.avdemo.workers.dev/
- **Ziang Cao** (1) — 南洋理工大学（S-Lab）博士研究者. 南洋理工大学刘子纬课题组研究者，PhysX 系列物理三维生成工作的第一作者，包括 PhysX-Anything（CVPR 2026）和 PhysX-Omni。 https://physx-omni.github.io/
- **Zicheng Duan** (1) — 阿德莱德大学研究者，LiveWorld 第一作者. LiveWorld（ECCV 2026）的第一作者。LiveWorld 让生成世界里移动的事物在镜头移开后继续演变，合作者来自澳大利亚国立大学、莫纳什大学、浙江大学与奥克兰大学。 https://zichengduan.github.io/
- **Zikai Liao** (1) — 石溪大学研究者. Zikai Liao 是 GLARE（NeurIPS 2026）的第一作者。该工作来自石溪大学与 Atmanity Inc.，提供倾听头像的数据集与模型。
- **Zitong Lan** (1) — 声学与空间音频研究者（宾夕法尼亚大学）. Zitong Lan 在宾夕法尼亚大学 Mingmin Zhao 课题组研究声学仿真与空间音频。
- **Ziyang Ye** (1) — 香港中文大学（深圳）研究者，WorldCast 第一作者. WorldCast（2026）的第一作者。WorldCast 是面向《反恐精英 2》的分布式多人世界模型，合作者来自香港中文大学（深圳）、SLAI、清华大学深圳国际研究生院、滴滴 Voyager Research 与中国科学技术大学。 https://ziyang-ye.github.io/WorldCast-Page/
- **Ziyi Liu** (1) — 普渡大学博士研究者. Ziyi Liu 是普渡大学的博士研究者，AgentHands（CHI 2026）的第一作者。该工作与 Google XR 合作完成，为 XR 对话智能体配上一双与语音同步、指向真实物体的手。 https://research.google/blog/agenthands-generating-interactive-hand-gestures-for-spatially-grounded-agent-conversations-in-xr/
- **Ziyi Wu** (1) — 生成式三维与视频研究者. 多伦多大学博士研究者；360Anything 第一作者，该工作在 Google DeepMind 完成。
- **Zizhang Li** (1) — 斯坦福大学博士研究者. 吴佳俊组 WonderPlay（ICCV 2025 Highlight）的共同第一作者。
- **Zoooo** (1) — 研发社会世界模型的初创团队. Zoooo-WM 的研发团队；这份技术报告与 Banana Lab、香港科技大学和斯坦福大学合作完成，研究如何把模拟社会的经历渲染成可观看、可游玩的场景。 https://research.zoooo.ai/Zoooo-WM
- **Zun Wang** (1) — 北卡罗来纳大学教堂山分校博士研究者，在 Adobe Research 主持 Synchro 项目. 北卡罗来纳大学教堂山分校 Mohit Bansal 课题组研究者，Synchro（2026）第一作者，该工作与 Adobe Research 和 Roblox 合作完成。 https://synchro-world-model.github.io/
- **Zyphra** (1) — 人工智能公司（ZONOS 语音模型、Zyphra Cloud）. Zyphra 是一家加州人工智能公司，发布开源模型并运营推理服务 Zyphra Cloud；它的 ZONOS 语音合成系列先有 ZONOS2（80 亿参数的混合专家模型），2026 年 11 月又推出活跃参数仅 1 亿的 ZONOS3-Mini。 https://www.zyphra.com/
- **bilibili** (1) — 中国视频平台（Index 团队）. 哔哩哔哩是中国视频社区，其 Index 团队开发开源的 IndexTTS 语音模型。 https://www.bilibili.com
- **bitHuman** (1) — 端侧实时虚拟人公司. bitHuman 开发实时说话虚拟人模型（Essence 与 Expression），其 SDK 可在手机、笔记本、无 GPU 的 Linux 电脑和浏览器中渲染，也可在其云端以及通过 LiveKit、Pipecat 插件运行。 https://www.bithuman.ai
- **fal** (1) — 生成式媒体推理平台. 通过一个 API 托管 1,000 多个图像、视频、音频与三维模型，并提供 Serverless GPU。 https://fal.ai
- **higurashi** (1) — 语音基础模型公司. higurashi（注册名为 DubGuild Inc.，成立于 2024 年 10 月，正在更名为 higurashi Inc.）是一家位于东京的公司，研发语音基础模型；2026 年 11 月发布了开源全双工模型 Haru-4B。 https://www.higurashi.ai/
