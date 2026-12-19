<div align="center">

# 你好，我是 Ray Tian

**滑铁卢大学数学荣誉学士（Co-op）在读**  
软件工程 · 数据与量化分析 · 开源贡献者

[English](./README.md) | 简体中文

[![个人网站](https://img.shields.io/badge/个人网站-jelly--raytian.github.io-111827?style=flat-square)](https://jelly-raytian.github.io/zh/)
[![English Site](https://img.shields.io/badge/English-jelly--raytian.github.io-374151?style=flat-square)](https://jelly-raytian.github.io/)
[![安全研究](https://img.shields.io/badge/安全研究-安全公告-0D7A52?style=flat-square)](https://jelly-raytian.github.io/zh/security/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ray%20Tian-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ray-tian-604726444/)

</div>

---

平时喜欢把实际痛点做成好用的软件工具，给开源项目修 bug（先复现、再验证），也折腾数学、数据分析和底层系统。代码之外，打**乒乓球**、下**围棋**、弹**钢琴**，也爱玩 **osu!mania**。

### 近期亮点

- **黑客松获奖（2026 年 11 月）**
  - **[K-Dub Hacks 2026](https://kdubhacks.com/recap)**（滑铁卢 48 小时线下赛，41 个项目）—— 赛道 3 第一名（[Stasis](https://github.com/ItsMyHack/Stasis)）、赛道 2 第二名（[DataNexus](https://github.com/ItsMyHack/DataNexus)）、赛道 4 第三名（[CivicVerse](https://github.com/ItsMyHack/CivicVerse)），与 Jun Xi Ni 两人组队。
  - **[CIVIC Hack 2026](https://civic-hack-2026.devpost.com/)**（滑铁卢大学 Future Cities Institute）—— 最佳叙事与可视化奖（[Exodus](https://devpost.com/software/exodus-czjiq5)）。
- **竞赛**
  - **[Kaggle · Santa 2026](https://www.kaggle.com/competitions/santa-2026)** —— 队长（`Waterloo Hackers`），公开榜**前 10.2%**（672 / 6,611 支队伍）。
  - **Euclid 数学竞赛 2025** —— **83 / 100**。
- **研究与安全披露**
  - **Zenodo 预印本** —— [AI 助手记忆迁移研究](https://doi.org/10.5281/zenodo.25234089) · [OEIS A340896 证明与 Lean 4 形式化](https://doi.org/10.5281/zenodo.24671123) · [OEIS A245212 约化恒等式与 Lean 4 形式化](https://doi.org/10.5281/zenodo.24670719)
  - **Zenodo 技术报告** —— [When Startup Failures Look the Same](https://doi.org/10.5281/zenodo.24096966)（Madeira 启动诊断分析）
  - **安全公告署名** —— [`py-pdf/pypdf` GHSA-rv89-cpj4-746j](https://github.com/py-pdf/pypdf/security/advisories/GHSA-rv89-cpj4-746j)

---

## 开源贡献

完整统计见英文主页自动刷新表格 · **[全部 PR 记录 →](OPEN_SOURCE_CONTRIBUTIONS.md)** · **[案例拆解 →](CASE_STUDIES.md)** · **[交互式 PR 墙 →](https://jelly-raytian.github.io/zh/open-source/)**

| 项目 | 代表贡献 | 结果 |
| :--- | :--- | :--- |
| **[PDFCraftTool/pdfcraft](https://github.com/PDFCraftTool/pdfcraft)**（TypeScript） | 修复旋转 PDF 丢失表单/书签/链接（[#266](https://github.com/PDFCraftTool/pdfcraft/pull/266)）、Unicode 页码标签乱码（[#257](https://github.com/PDFCraftTool/pdfcraft/pull/257)）与超大范围卡死（[#264](https://github.com/PDFCraftTool/pdfcraft/pull/264)） | 39 已合并 |
| **[willfaust/Madeira](https://github.com/willfaust/Madeira)**（C、Swift；iOS 上运行 Wine/FEX） | 修复 260+ 字符路径启动内存覆盖并附 ASan/UBSan 复现（[#471](https://github.com/willfaust/Madeira/pull/471)）、Steam 云存档异常保护（[#472](https://github.com/willfaust/Madeira/pull/472)）等 | 4 已合并 · 3 squash · 5 整合 |
| **[Leviidev/Henge](https://github.com/Leviidev/Henge)**（C、Swift；iOS/iPadOS 模拟 macOS） | 修复同路径/硬链接/符号链接截断输入文件，以及重复点击触发二次安装的问题 | 已合并 |
| **[DaKheera47/job-ops](https://github.com/DaKheera47/job-ops)**（TypeScript） | 修复跨时区与夏令时日期偏移（[#788](https://github.com/DaKheera47/job-ops/pull/788)）、新增客户端文本 PDF 导入（[#789](https://github.com/DaKheera47/job-ops/pull/789)） | 3 已合并 |

---

## 代表项目

- **[WatDesk](https://github.com/Jelly-RayTian/WatDesk)** —— 面向滑铁卢学生的本地优先 Edge 扩展，统一聚合 LEARN、Crowdmark 与 Odyssey 截止日期并支持 Google 日历同步（TypeScript、React · [Edge 商店](https://microsoftedge.microsoft.com/addons/detail/watdesk/kbfogfkpplnjkcenbpnjilnhhckkdikb)）。
- **[ctxport](https://github.com/Memoryport/ctxport)** —— 本地优先的 Python 工具与 MCP 服务，用于在不同 AI 助手之间迁移对话与结构化记忆。
- **[QuantLab](https://jelly-raytian.github.io/zh/projects/quantlab/)** 与 **[MathLab](https://jelly-raytian.github.io/zh/projects/mathlab/)** —— 量化研究与交互式数学可视化应用。
- **[WechatSignals](https://github.com/Jelly-RayTian/WechatSignals)** —— 隐私优先的 macOS 本地单聊分析工具（TypeScript、Swift、Keychain）。
- **[CodeCompass](https://github.com/Jelly-RayTian/CodeCompass)** 与 **[Chronicle](https://github.com/Jelly-RayTian/Chronicle)** —— Rust 编写的本地优先桌面应用。
- **黑客松作品（[ItsMyHack](https://github.com/ItsMyHack)）** —— [Stasis](https://github.com/ItsMyHack/Stasis)（第一名）、[DataNexus](https://github.com/ItsMyHack/DataNexus)（第二名）、[CivicVerse](https://github.com/ItsMyHack/CivicVerse)（第三名）、[Exodus](https://github.com/ItsMyHack/exodus)（单项奖）、[SeedFlow](https://github.com/ItsMyHack/Seedtrack)。

---

## 经历与教育

- **Power Swytch** —— 兼职分析师（即将入职 · 量化电力交易 · 远程）
- **上海鑫磊信息技术有限公司（Shinsoft）** —— 软件开发实习生（2026 年 6–8 月 · 上海）：缺陷复现、测试与修复验证。
- **滑铁卢大学（University of Waterloo）** —— 数学荣誉学士，Co-op（2026 年 9 月入学 · 首个 Co-op 学期 2027 年 5–8 月）。

**技术栈**：TypeScript · JavaScript · React · Python · Racket · SQL · C · C++ · Swift · Rust · Git & GitHub Actions
