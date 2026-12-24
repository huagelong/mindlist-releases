# MindList

[English](README.md) | **简体中文**

[官网](https://mindlist.devinghub.com/zh) · [下载安装包](https://mindlist.devinghub.com/zh#download) · [使用帮助](https://mindlist.devinghub.com/zh/help) · [套餐与价格](https://mindlist.devinghub.com/zh#pricing) · [隐私政策](https://mindlist.devinghub.com/zh/privacy)

MindList 是一款离线优先的个人工作台，把任务、项目看板、笔记、合集、日历和番茄时钟整合在一起。所有本地功能均免费使用，无需注册账号，数据默认保存在当前设备，断网也能正常工作。

## 下载安装

可前往 [MindList 官网下载区](https://mindlist.devinghub.com/zh#download)（`mindlist.devinghub.com`）或 [GitHub Releases](https://github.com/huagelong/mindlist-releases/releases) 获取最新安装包。

| 系统 | 安装包 |
| --- | --- |
| Windows | x64 / ARM64；安装版或便携 ZIP |
| macOS | Apple 芯片（ARM64）/ Intel（x64）ZIP |
| Linux | x86_64 AppImage 及兼容版；amd64 / arm64 DEB；x86_64 / aarch64 RPM |
| Android | arm64-v8a（多数手机推荐）、armeabi-v7a、x86_64 APK；Google Play 即将上线 |
| iPhone / iPad | App Store 即将上线 |

- **Windows 安装说明**：安装版默认安装到 `%ProgramFiles%\MindList`，启动时会请求管理员权限。因暂未购买商业代码签名证书，系统可能会提示“未知发布者”。
- **版本更新**：在应用内打开「设置 → 关于 → 检查更新」即可查看新版本。桌面端安装前会自动校验文件大小和 SHA256。

## 核心功能

下方截图展示当前 Windows 界面与中文演示数据。九种界面语言的完整截图可在 [mindlist.devinghub.com/zh](https://mindlist.devinghub.com/zh) 查看。

### 任务与收集箱

- 在收集箱随手记录待办，设置优先级、截止日期和独立任务标签；标题输入「明天上午 10 点提交报告」可在本机自动识别截止时间。
- 支持按天、周、月、年重复并设置结束日期，「收集箱」和「全部任务」只显示每个系列中最早未完成的一期。
- 支持按项目、标签、优先级、日期筛选，跨页批量操作，以及归档和按时间清理已完成任务。
- 电脑端连按两次 `Shift` 打开综合搜索，快速跳转任务、项目、笔记和合集。

<img src="screenshots/inbox-zh.png" alt="MindList 任务收集箱" width="760">

### 项目看板

- 用看板拆解和推进项目，默认提供「待开始、进行中、已完成」三列，可自由调整列顺序与完成列设置。
- 拖动任务到完成列会自动标记已完成，移回普通列则改回未完成。
- 已完成的项目可归档，归档期间暂停生成重复任务，随时可恢复查看。

<img src="screenshots/board-zh.png" alt="MindList 项目看板" width="760">

### 笔记与媒体库

- 支持富文本编辑、行首输入 `#` 加空格生成标题、列表、表格、图片与附件，并可用多级文件夹和笔记标签整理。
- 电脑端支持拖入 `.md` / `.markdown` 文件批量导入笔记，也支持导出为 PDF、Word、Markdown 或网页文件。
- 在「媒体库」统一预览、搜索和管理任务、笔记与合集中的图片和附件；在「统计」查看完成率与活跃趋势。

<img src="screenshots/notes-zh.png" alt="MindList 笔记编辑器" width="760">

### 合集

- 将会议提纲、交接信息、清单和参考资料分门别类收进合集。
- 支持用「合集视图」浏览全部合集，或切到「工作台视图」在宽屏下左右对照查看与编辑条目。

<img src="screenshots/collections-zh.png" alt="MindList 合集" width="760">

### 日历与提醒

- 支持月视图与周视图切换，滚动展示未来 30 天的重复任务，并可一键复制按项目汇总的本周周报。
- 内置多地区节假日日历，中国大陆、香港、澳门和台湾地区支持分别开关农历、二十四节气和传统节日。
- 支持截止前提前提醒与到点提醒，可在「设置 → 截止提醒」自定义提前时长。

<img src="screenshots/calendar-zh.png" alt="MindList 日历" width="760">

### 番茄时钟与特殊日子

- 支持 25 分钟番茄计时与正计时，可关联未完成任务，自定义专注/休息时长和每日目标。
- 在「特殊日子」记录生日、纪念日等重要日期，支持当地时间上午 9 点提前提醒与当天提醒。

<img src="screenshots/focus-zh.png" alt="MindList 番茄时钟" width="760">

### 更多跨端体验

- **九种界面语言**：支持简体中文、繁体中文、英语、日语、韩语、德语、法语、西班牙语和葡萄牙语。
- **外观与编辑区**：提供暖陶、蓝图、澄蓝、墨白四套主题与浅色/深色模式，桌面端支持调整正文行宽。
- **离线语音输入**：在「设置 → 应用设置 → 语音输入」下载语音模型后，可在本机离线录音转文字。
- **效率细节**：支持自定义快捷键、Windows 托盘常驻、桌面端右键菜单及移动端左右滑动切换标签与看板列。
- 完整分步骤操作说明见 [MindList 使用帮助](https://mindlist.devinghub.com/zh/help)。

## 连接 AI 助手（MCP）

电脑端打开「设置 → AI 助手连接」并开启「允许本机连接」，即可接入 Codex、Claude Code、Cursor 等支持 MCP 的 AI 助手。配置步骤见 [MCP 配置教程](https://mindlist.devinghub.com/zh/help/mcp)。

- 服务默认关闭，开启后仅在应用运行期间监听本机端口 `17863`。
- 权限按模块细粒度单独授权（任务、项目、笔记、图片/附件、合集）；助手无法删除笔记或附件，也无法读取私密内容。
- 获准读取的内容可能会被助手发送给对应模型提供商；请勿把访问密钥粘贴到聊天窗口。

## 同步方式与套餐

数据默认只保存在当前设备。需要跨设备同步时，可选择**自备 S3 兼容云存储**（AWS S3、Cloudflare R2、阿里云 OSS、腾讯云 COS 等）或**官方云空间**。

| 套餐 | 付费方式 | 官方云空间 | 自定义 S3 同步 |
| --- | --- | --- | --- |
| **免费版** | 免费（无需注册） | 不含 | 每个空间最多 2 台设备 |
| **畅享版** | 一次性付费（官网早鸟价 $19） | 不含 | 永久不限设备 |
| **专业版** | 按月或按年订阅（含 14 天免费试用） | 5 GB | 订阅有效期内不限设备 |
| **旗舰版** | 按月或按年订阅（含 14 天免费试用） | 50 GB | 订阅有效期内不限设备 |

当前价格、折扣和试用资格以 [mindlist.devinghub.com/zh#pricing](https://mindlist.devinghub.com/zh#pricing) 或应用内购买页面为准。

- **不限设备与离线授权**：拥有不限设备权益的设备在下次同步时会自动重新绑定，即使关闭官方同步也不受影响。**畅享版**在购买后的前 30 天内，每台设备每次联网核验后最多可离线使用 24 小时；满 30 天后联网核验一次即可保存永久离线授权。换机、重装或退出登录后需重新登录。
- **账号与订阅管理**：可在 [mindlist.devinghub.com/app](https://mindlist.devinghub.com/app) 或对应应用商店（App Store / Google Play）查看套餐与续费设置。iOS 如遇到商店已购但未生效的情况，可在「设置 → MindList 账号」点击「恢复购买」。
- **删除账号**：会永久清除 MindList 账号、头像和官方云同步数据，并取消 Dodo 订阅；本机与自备存储中的数据不受影响。App Store 和 Google Play 订阅需在对应商店单独取消。

## 数据、备份与隐私

- **同步与备份端到端加密**：`.mindlist` 备份文件及上传到官方云空间或自备存储的文件，均使用独立加密密码加密（密钥存在本机系统安全区域）。加密密码与账号密码相互独立，MindList 无法查看或重置，遗失后无法恢复对应备份和云端数据。
- **本机存储与私密锁**：本机日常工作数据未做整库加密，建议开启系统锁屏，电脑端可在「设置 → 数据保存位置」自定义目录。每台设备可单独设置「私密」密码，隐藏标记项目、笔记和文件夹的正文以防旁人瞥见（标题仍可见），忘记后无法找回。
- **语音与日志**：离线语音录音仅在识别时临时使用，不会保存或上传；运行日志与同步日志仅保存在本机。
- **使用统计**：默认开启，首次发送前会告知用途，可随时在「设置 → 隐私与安全 → 使用统计」关闭。开启时会发送应用版本、系统版本和处理器架构；服务器会记录连接公网 IP 和大致地区，并将含完整公网 IP 的统计明细在数据库留存 7 天后永久转存至限制访问的 Cloudflare R2。详情见 [隐私政策](https://mindlist.devinghub.com/zh/privacy)。

## 发布说明

本仓库的安装包由私有源码仓库打标签后通过 GitHub Actions 自动构建，核对后上传至 GitHub Releases 与 Cloudflare R2，经维护者确认发布后同步到 [mindlist.devinghub.com](https://mindlist.devinghub.com) 与客户端更新检查。
