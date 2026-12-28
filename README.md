<picture>
  <source media="(max-width: 980px)" srcset="assets/hero-mobile.svg">
  <img width="100%" src="assets/hero.svg" alt="Nguyễn Thái Dương · AI engineering, software development and automation">
</picture>

<p align="center">
  <a href="https://github.com/dnt-indiadev">GitHub</a> &nbsp; · &nbsp;
  <a href="https://github.com/dnt-indiadev?tab=repositories">Projects</a> &nbsp; · &nbsp;
  <a href="https://github.com/dnt-indiadev/dnt-indiadev/issues">Say&nbsp;hello</a>
</p>

## About me

I’m **Dương**, a developer working on computer vision, mobile apps and automation. I use Python to investigate why detectors miss cars at night and Flutter to build tools people can use offline.

## Featured projects

### <img width="24" align="absmiddle" src="assets/code.svg" alt=""> Software Development

**[Sổ thu chi · Money Checker][money]** · Flutter, Dart, Hive

An offline expense tracker for multiple wallets and currencies. The [backup tests][backup] verify that imports skip duplicate transactions and leave existing records intact if a file is corrupt.

**yakurtlife** · Offline mobile sync · [Private repo][yakurtlife]

When a connection drops, the Flutter app queues edits locally using Drift and SQLite. It syncs pending changes with a FastAPI backend. Tests cover retries, duplicate requests and database upgrades.

### <img width="24" align="absmiddle" src="assets/vision.svg" alt=""> AI Engineering

**[Night traffic detection][vision]** · Python, YOLOv8, CVAT

After fine-tuning on 12 images, the detector missed more vehicles. Precision rose from 92.5% to 98.8%, but recall fell from 48.9% to 20.6%. The [lab report][report] explains the limits of evaluating against model-generated labels on 20 test images.

**[Robotaxi tracking][tracking]** · 3D annotation, camera and LiDAR

A lab on following a vehicle across frames, checking a 3D bounding box over time and projecting it onto the front camera view to spot alignment errors.

### <img width="24" align="absmiddle" src="assets/flow.svg" alt=""> Automation

**TTKL** · Data migration tools · [Private repo][ttkl]

I wrote Python command-line tools to validate data and preview a migration before writing changes. The tools also support backups and rollback.

**[Telegram reply bot][bot]** · Node.js, Telegraf

The bot sends incoming text to the OpenAI API and posts the reply in the same Telegram chat.

## Tech stack

<p>
  <img src="assets/icons/flutter.svg" width="48" alt="Flutter">
  <img src="assets/icons/dart.svg" width="48" alt="Dart">
  <img src="assets/icons/sqlite.svg" width="48" alt="SQLite">
  <img src="assets/icons/python.svg" width="48" alt="Python">
  <img src="assets/icons/fastapi.svg" width="48" alt="FastAPI">
  <img src="assets/icons/sqlalchemy.svg" width="48" alt="SQLAlchemy">
  <img src="assets/icons/javascript.svg" width="48" alt="JavaScript">
  <img src="assets/icons/nodedotjs.svg" width="48" alt="Node.js">
  <img src="assets/icons/typescript.svg" width="48" alt="TypeScript">
  <img src="assets/icons/threedotjs.svg" width="48" alt="Three.js">
  <img src="assets/icons/git.svg" width="48" alt="Git">
  <img src="assets/icons/githubactions.svg" width="48" alt="GitHub Actions">
</p>

- **Mobile** · Flutter, Dart, Provider, Riverpod, GoRouter
- **Storage & APIs** · SQLite, Drift, Hive, FastAPI, SQLAlchemy
- **Computer vision** · Python, YOLOv8, CVAT, Jupyter
- **Web & bots** · TypeScript, Three.js, Vite, JavaScript, Node.js, Telegraf
- **Testing & CI** · Flutter widget tests, Python unittest, Git, [GitHub Actions][workflow]

## GitHub activity

<picture>
  <source media="(max-width: 980px)" srcset="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/stats-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/stats.svg" alt="Contributions, active days, current and longest streaks, and weekly activity over the last 52 weeks">
</picture>

Each cell represents one day. Read down each column, starting on the left. Brighter cells mark more contributions.

<picture>
  <source media="(max-width: 980px)" srcset="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/snake-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/snake.svg" alt="Animated snake tracing my daily contributions">
</picture>

<details>
<summary>Watch the drone collect the same contributions in a maze</summary>

<picture>
  <source media="(max-width: 980px)" srcset="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/maze-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/dnt-indiadev/dnt-indiadev/visuals/maze.svg" alt="An animated gold drone collecting dots on the contribution calendar">
</picture>

</details>

---

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=dnt-indiadev&amp;label=Profile%20views&amp;color=5345ae&amp;style=flat" alt="Approximate profile views">
</p>

[vision]: https://github.com/dnt-indiadev/K4-L2-DAY08-NguyenThaiDuong-2A202602190-AIAssistedAnnotation
[report]: https://github.com/dnt-indiadev/K4-L2-DAY08-NguyenThaiDuong-2A202602190-AIAssistedAnnotation/blob/main/reports/REPORT.md
[tracking]: https://github.com/dnt-indiadev/K4-L2-DAY14-NguyenThaiDuong-2A202602190-RobotaxiTrackingFusion
[money]: https://github.com/dnt-indiadev/TTCN-G32-PersonalManagementPurchase
[backup]: https://github.com/dnt-indiadev/TTCN-G32-PersonalManagementPurchase/blob/main/test/backup_service_test.dart
[yakurtlife]: https://github.com/dnt-indiadev/yakurtlife "Private repository · Collaborators only"
[ttkl]: https://github.com/dnt-indiadev/TTKL "Private repository · Collaborators only"
[bot]: https://github.com/dnt-indiadev/duong2406_bot
[workflow]: https://github.com/dnt-indiadev/dnt-indiadev/actions/workflows/profile.yml
