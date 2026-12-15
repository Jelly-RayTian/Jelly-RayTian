# Ray Tian

Honours Mathematics (Co-operative Program) student at the **University of Waterloo**, interested in **software engineering, data science and quantitative development**. I build small, careful tools and contribute fixes to open-source projects, with an emphasis on reproducing a bug first and testing the fix.

**Hackathon wins (November 2026):**
- **[K-Dub Hacks 2026](https://kdubhacks.com/recap)** (48 hours, Waterloo, 41 projects): **1st** in Track 3 with [Stasis](https://github.com/ItsMyHack/Stasis), **2nd** in Track 2 with [DataNexus](https://github.com/ItsMyHack/DataNexus), **3rd** in Track 4 with [CivicVerse](https://github.com/ItsMyHack/CivicVerse); two-person team with Jun Xi Ni.
- **[CIVIC Hack 2026](https://civic-hack-2026.devpost.com/)** (Future Cities Institute, University of Waterloo): **Winner, Best Storytelling and Visualizations** with [Exodus](https://devpost.com/software/exodus-czjiq5), a four-person team project.

**Portfolio:** [jelly-raytian.github.io](https://jelly-raytian.github.io/) · [中文](https://jelly-raytian.github.io/zh/)

## Open-source contributions

Verified against GitHub and upstream `main` history. Each pull request is counted once, under one status.

<!-- BEGIN GENERATED:stats -->
| External PRs | Officially merged | Squashed onto upstream main | Consolidated, commits in upstream main | Open / draft |
|--:|--:|--:|--:|--:|
| **138** | **114** | **3** | **5** | **13 / 1** |
<!-- END GENERATED:stats -->

- **Officially merged** means GitHub marks the PR merged.
- **Squashed** means a maintainer applied my PR to `main` as a commit authored by me and said so; GitHub shows it as closed.
- **Consolidated** means the maintainer folded the PR into a larger integration PR; my authored commits are in `main`'s history. These are not counted as merged.

**[Full record: every PR, status, evidence and maintainer comments →](OPEN_SOURCE_CONTRIBUTIONS.md)** · **[Case studies →](CASE_STUDIES.md)**

### Selected contributions

| Project | Contribution | Outcome |
|---|---|---|
| [willfaust/Madeira](https://github.com/willfaust/Madeira) (C, Swift; Wine/FEX on iOS) | Fixed a startup buffer overwrite for working directories of 260+ characters, with an ASan/UBSan reproduction ([#471](https://github.com/willfaust/Madeira/pull/471)); stopped Steam Cloud sync from treating unreadable saves as local edits ([#472](https://github.com/willfaust/Madeira/pull/472)); Vulkan, TaskbarList and UTF-8 launch-path work ([#400](https://github.com/willfaust/Madeira/pull/400), [#451](https://github.com/willfaust/Madeira/pull/451), [#456](https://github.com/willfaust/Madeira/pull/456), [#465](https://github.com/willfaust/Madeira/pull/465)) | 4 merged, 3 squashed onto `main`, 5 consolidated, 1 experimental draft |
| [PDFCraftTool/pdfcraft](https://github.com/PDFCraftTool/pdfcraft) (TypeScript) | PDF document-integrity fixes: rotate keeps forms, bookmarks and links ([#266](https://github.com/PDFCraftTool/pdfcraft/pull/266)); Unicode page-label prefixes ([#257](https://github.com/PDFCraftTool/pdfcraft/pull/257)); freeze on oversized label ranges ([#264](https://github.com/PDFCraftTool/pdfcraft/pull/264)) | 39 merged, 0 open |
| [DaKheera47/job-ops](https://github.com/DaKheera47/job-ops) (TypeScript) | Timezone/DST-correct posting dates ([#788](https://github.com/DaKheera47/job-ops/pull/788)); text-PDF import ([#789](https://github.com/DaKheera47/job-ops/pull/789)); resume style metadata ([#787](https://github.com/DaKheera47/job-ops/pull/787)) | 3 merged, 5 open |

Many of these were developed with AI coding assistance, which the PR descriptions state. Test results quoted in the case studies are the ones each PR reports; I mark where upstream validation is independent.

## Projects

- **[WatDesk](https://github.com/Jelly-RayTian/WatDesk)**: an Edge side-panel extension that gathers Waterloo deadlines, exams and grades from LEARN, Crowdmark and Odyssey into one timeline. Data stays in the browser; passwords are never read. TypeScript, [v1.11.0 released](https://github.com/Jelly-RayTian/WatDesk/releases/latest) with optional Google Calendar sync; live on [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/watdesk/kbfogfkpplnjkcenbpnjilnhhckkdikb). Independent student project, not a University of Waterloo product.
- **[WechatSignals](https://github.com/Jelly-RayTian/WechatSignals)**: local-first macOS client for analysing one-to-one WeChat chats (read-only access, anonymisation, SQLite, Keychain). TypeScript.
- **[CodeCompass](https://github.com/Jelly-RayTian/CodeCompass)** and **[Chronicle](https://github.com/Jelly-RayTian/Chronicle)**: local-first desktop apps in Rust (Tauri for CodeCompass).
- **[Madeira-Experimental](https://github.com/Jelly-RayTian/Madeira-Experimental)**: an unofficial research fork exploring Windows x64 Vulkan on iPad. Incomplete, and not an official Madeira port.

## Hackathons

Team projects from hackathons, kept together in the [ItsMyHack](https://github.com/ItsMyHack) organization (formerly CommunihacksSeed). SeedFlow and Exodus were built with teammates and with AI coding assistance.

- **[Stasis](https://github.com/ItsMyHack/Stasis)** (K-Dub Hacks 2026) — **1st place, Track 3 "Audit-Ready, Faster"**: gets a small manufacturer ready for ISO 9001 from the documents it already has; staff dump photos, emails, spreadsheets and voice notes, and Stasis maps them to the standard's clauses and shows the gaps. [Live demo](https://csclub.uwaterloo.ca/~j49ni/stasis/).
- **[DataNexus](https://github.com/ItsMyHack/DataNexus)** (K-Dub Hacks 2026) — **2nd place, Track 2 "Your Data, Working for You"**: turns a manufacturer's website, PDF spec sheets and spreadsheets into structured product records, each value linked to its source, with reviewer sign-off before export. [Live demo](https://csclub.uwaterloo.ca/~j49ni/datanexus/).
- **[CivicVerse](https://github.com/ItsMyHack/CivicVerse)** (K-Dub Hacks 2026) — **3rd place, Track 4 "Smalltown Big Portal"**: a demo community portal for St. Jacobs, Ontario, with a map, a grounded assistant and non-emergency reporting that staff handle in a console. [Live demo](https://csclub.uwaterloo.ca/~j49ni/civicverse/).
- **[Exodus](https://github.com/ItsMyHack/exodus)** (CIVIC Hack 2026) — **Winner, Best Storytelling and Visualizations** ([Devpost](https://devpost.com/software/exodus-czjiq5)): plain-language explanations of City of Toronto council decisions, each statement linked to the official record. [Live site](https://csclub.uwaterloo.ca/~j49ni/exodus/).
- **[SeedFlow](https://github.com/ItsMyHack/Seedtrack)** (CommuniHacks 2026, Challenge 3): seed request, inventory and order management for Youth in Food Systems. A prototype with fictional demo data, not an official YFS service.

## Technologies (from the code above)

TypeScript · Rust · C · Swift (small changes) · Python (tests and tooling) · Vulkan/MoltenVK basics · PDF internals (pdf-lib, PDF.js) · Git, GitHub Actions

## Experience

**Software Development Intern — Shinsoft Information Co., Ltd** (Shanghai, China), Jun–Aug 2026, full-time. Software testing and defect investigation: reproduced reported defects in a business application and documented the steps, inputs and conditions needed to trigger them; verified fixes after correction, including a data-saving issue.

## Education

University of Waterloo, Honours Bachelor of Mathematics (Co-operative Program), started September 2026. During my study term I am looking to join an early-stage team part-time (10–15 hours/week) to build real products; my first official Co-op work term is May–Aug 2027.

<sub>Statistics are refreshed by [a scheduled workflow](.github/workflows/update-contributions.yml); see [MAINTAINING.md](MAINTAINING.md).</sub>
