# MindList

**English** | [简体中文](README.zh-CN.md)

[Website](https://mindlist.devinghub.com) · [Download](https://mindlist.devinghub.com/#download) · [Help Center](https://mindlist.devinghub.com/help) · [Pricing](https://mindlist.devinghub.com/#pricing) · [Privacy Policy](https://mindlist.devinghub.com/privacy)

MindList is a local-first app for managing tasks, project boards, notes, collections, calendars, and focus sessions. All local features are free, require no account, and work offline by default.

## Download

Get the latest packages from the [MindList website](https://mindlist.devinghub.com/#download) (`mindlist.devinghub.com`) or [GitHub Releases](https://github.com/huagelong/mindlist-releases/releases).

| Platform | Packages |
| --- | --- |
| Windows | x64 / ARM64; installer or portable ZIP |
| macOS | Apple silicon (ARM64) / Intel (x64) ZIP |
| Linux | x86_64 AppImage (standard and compatibility); amd64 / arm64 DEB; x86_64 / aarch64 RPM |
| Android | arm64-v8a (recommended for most phones), armeabi-v7a, x86_64 APK; Google Play coming soon |
| iPhone / iPad | App Store coming soon |

- **Windows installer:** Installs to `%ProgramFiles%\MindList` by default and requests administrator permission. Windows may show an "Unknown publisher" warning because the installer does not yet have a commercial code-signing certificate.
- **Updates:** Check for new versions under **Settings → About → Check for updates**. Desktop builds verify package size and SHA256 before installing.

## Features

Screenshots below show the Windows interface with English sample content. Screenshots for all nine interface languages are available on [mindlist.devinghub.com](https://mindlist.devinghub.com).

### Inbox and tasks

- Capture tasks quickly with priorities, due dates, natural-language date detection (such as "Submit report tomorrow at 10 am"), and separate task tags.
- Set daily, weekly, monthly, or yearly recurring tasks with optional end dates. Inbox and All Tasks show the earliest unfinished occurrence of each series.
- Filter by project, tag, priority, or date, run bulk actions across pages, and archive or permanently clean up completed tasks.
- Press `Shift` twice on desktop for global search across tasks, projects, notes, and collections.

<img src="screenshots/inbox.png" alt="MindList task inbox" width="760">

### Projects

- Break work into steps on a Kanban board with customizable columns (To Do, In Progress, Done by default).
- Drag tasks between columns or reorder columns; moving a task to a Done column marks it complete, and moving it back marks it incomplete.
- Archive finished projects to pause recurring tasks while keeping history accessible.

<img src="screenshots/board.png" alt="MindList project board" width="760">

### Notes and media library

- Write rich-text notes with Markdown `#` headings, lists, tables, images, and file attachments; organize with nested folders and note tags.
- Drag `.md` or `.markdown` files onto the desktop notes list to import them, or export notes to PDF, Word, Markdown, or HTML.
- Browse, preview, search, and manage images and attachments across tasks, notes, and collections in the **Media library**, and review completion trends in **Statistics**.

<img src="screenshots/notes.png" alt="MindList note editor" width="760">

### Collections

- Group meeting agendas, handoff notes, checklists, and reference material in structured collections.
- Switch between **Collection view** for browsing and **Workspace view** for reading and editing entries side by side.

<img src="screenshots/collections.png" alt="MindList collections" width="760">

### Calendar and reminders

- Switch between month and week views, track a 30-day rolling schedule of recurring tasks, and copy a weekly report of completed tasks grouped by project.
- Enable regional holiday calendars, including optional lunar dates, solar terms, and traditional festivals for mainland China, Hong Kong, Macao, and Taiwan.
- Get deadline reminders before and at the due time (customizable under **Settings → Deadline reminders**).

<img src="screenshots/calendar.png" alt="MindList calendar" width="760">

### Focus timer and special days

- Run 25-minute pomodoros or count-up sessions, link them to tasks, and customize focus/break durations and daily goals.
- Track birthdays, anniversaries, and other **Special days** with configurable advance and same-day 9 AM reminders.

<img src="screenshots/focus-en.png" alt="MindList focus timer" width="760">

### Cross-platform extras

- **9 interface languages:** English, Simplified Chinese, Traditional Chinese, Japanese, Korean, German, French, Spanish, and Portuguese.
- **Appearance:** Four theme templates (Warm Clay, Blueprint, Aqua, Ink) with light and dark modes, plus adjustable desktop editor content width.
- **On-device voice input:** Download offline speech models under **Settings → Application → Voice input** for local speech-to-text in quick add and editors.
- **Desktop & mobile controls:** Customizable keyboard shortcuts, optional Windows system-tray mode, desktop right-click menus, and mobile tab/column swipe navigation.
- For step-by-step instructions, see the [Help Center](https://mindlist.devinghub.com/help).

## Connect an AI assistant (MCP)

On desktop, enable **Settings → AI assistant connections → Allow local connections** to connect MCP-compatible assistants such as Codex, Claude Code, and Cursor. Follow the [MCP setup guide](https://mindlist.devinghub.com/help/mcp) to get started.

- Connections run locally on port `17863` while MindList is open and are off by default.
- Permissions are granular and opt-in (tasks, projects, notes, images/attachments, and collections). Assistants cannot delete notes or attachments and cannot read private items.
- Assistants may send content you grant them access to to their model provider. Never paste your access token into a chat.

## Sync and plans

By default, all data stays on your device. To sync across devices, choose **your own S3-compatible storage** (AWS S3, Cloudflare R2, Alibaba Cloud OSS, Tencent Cloud COS, etc.) or **MindList official cloud storage**.

| Plan | Price | Official cloud storage | Custom S3 sync |
| --- | --- | --- | --- |
| **Free** | Free (no account required) | None | Up to 2 devices per space |
| **Plus** | One-time payment ($19 early-bird on the web) | None | Unlimited devices (permanent) |
| **Pro** | Monthly or annual subscription (14-day free trial) | 5 GB | Unlimited devices while active |
| **Ultimate** | Monthly or annual subscription (14-day free trial) | 50 GB | Unlimited devices while active |

Check [mindlist.devinghub.com/#pricing](https://mindlist.devinghub.com/#pricing) or the in-app purchase screen for current prices, discounts, and trial eligibility.

- **Unlimited devices & offline licensing:** Devices with unlimited device access rejoin automatically on the next sync even when official sync is off. For **Plus**, during the first 30 days after purchase, each device can use unlimited custom sync offline for up to 24 hours after an online check; after 30 days, one online check saves a permanent local license. Sign in again after switching devices, reinstalling, or signing out.
- **Account & billing:** Manage subscriptions, billing, and account settings at [mindlist.devinghub.com/app](https://mindlist.devinghub.com/app) or in the store where you subscribed (App Store / Google Play). On iOS, use **Restore purchase** under **Settings → MindList account** if a store purchase is missing.
- **Deleting an account:** Permanently deletes your account, avatar, and MindList cloud data, and cancels Dodo subscriptions. Data on your devices and in your own storage remains untouched. Cancel App Store or Google Play subscriptions separately in the relevant store.

## Data, backups, and privacy

- **Encrypted sync and backups:** Backups (`.mindlist`) and files uploaded to official or custom cloud storage are encrypted with an encryption password stored in your device's secure storage. It is separate from your account password—MindList cannot view or reset it, and losing it means encrypted backups and cloud copies cannot be recovered.
- **Local storage & private lock:** Working data on your device is not full-disk encrypted; protect your device with a system screen lock and change the desktop data folder under **Settings → Data storage location** if needed. The optional per-device **Private** password hides marked project/note/folder bodies from casual viewing (titles remain visible) and cannot be recovered if forgotten.
- **Voice & logs:** Audio used for voice input is temporary and never saved or uploaded. Runtime and sync logs stay on your device.
- **Usage statistics:** Enabled by default with an explanation before the first report, and can be turned off under **Settings → Privacy and security → Usage statistics**. When on, the app reports app version, OS version, and CPU architecture; the server records the connection's public IP address and approximate region, keeping individual reports (including full public IP) permanently in restricted Cloudflare R2 storage after 7 days in the database. See the [Privacy Policy](https://mindlist.devinghub.com/privacy) for details.

## Publishing

Release packages in this repository are built from tagged commits in the private source repository through GitHub Actions, uploaded to GitHub Releases and Cloudflare R2, and made available on [mindlist.devinghub.com](https://mindlist.devinghub.com) and the in-app updater after maintainer confirmation.
