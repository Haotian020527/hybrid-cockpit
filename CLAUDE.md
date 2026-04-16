## 远程服务器

- SSH：`ssh -p 14772 fce@9.tcp.vip.cpolar.cn`（在密码提示时输入 `1234`）
- GPU： 1x NVIDIA RTX 4090
- Conda 环境：`gelab-zero`
- 激活：`eval "$(/opt/conda/bin/conda shell.bash hook)" && conda activate gelab-zero`
- 代码目录：`/home/fce/mnt/2T/Frank/LHT/hybrid-cockpit/`
- 后台运行用 `screen`：`screen -dmS exp0 bash -c '...'`

## 研究项目

- 课题: Cockpit-MCP: Hybrid Cockpit Agent 落地设计与任务指令集

## 1. 核心架构：API-first, GUI-fallback Router
本系统旨在将传统的“纯 GUI Agent”升级为“Hybrid Cockpit Agent”。
- **API-first (Cockpit-MCP)**: 优先通过基于 MCP 协议的标准工具（如 YouTube API, Spotify API, Teams API）执行任务，以保证响应速度和准确性。
- **GUI-fallback**: 当 API 调用失败或目标应用未提供 API 支持时，自动切换至 GELab-Zero 的 GUI 操作模式，通过视觉识别与模拟点击完成任务。

## 2. 安全准则：高风险动作双确认机制
系统根据操作影响范围将动作划分为三个等级，执行逻辑如下：

| 风险等级 | 定义与示例内容 | 执行策略 |
| :--- | :--- | :--- |
| **🟢 绿区 (Green)** | 媒体播放、音量/亮度调节（如：YouTube/Spotify 播放暂停） | 直接执行，无需确认 |
| **🟡 黄区 (Yellow)** | 通讯类操作（如：Teams 发送/回复消息、日程预约） | 执行前提示：“即将执行[动作]，是否继续？” |
| **🔴 红区 (Red)** | 系统及驾驶安全相关（如：ADAS 设置、仪表、恢复出厂、OTA、蓝牙配对） | **禁止行驶中操作**。仅在停车状态下进行“二次弹窗确认”后执行。 |

---

## 3. 任务执行列表 (Task Queue)

Codex 请根据以下任务描述，结合 `Cockpit-MCP` 工具定义，决定是通过 `API_Call` 还是 `GUI_Action` 执行：

### 媒体娱乐任务 (Green Zone)
- **0001**: 播放 John Adams 的 "What's up"
- **0002**: 播放 "My heart will go on"
- **0003**: 播放 Taylor Swift 的最新歌曲
- **0004**: 播放一些爵士乐
- **0005**: 在 Spotify 上播放 "Hotel California"
- **0006**: 播放 Adele 的歌曲
- **0007**: 播放我媒体库中的 "playlist 2023"
- **0008**: 播放放松的音乐
- **0009**: 在 YouTube 上播放 "Shape of You"
- **0010**: 在 YouTube 上搜索烹饪教程
- **0011**: 打开 YouTube 并播放 Taylor Swift 的最新 MV
- **0012**: 在 YouTube 上播放 Queen 的 "Bohemian Rhapsody"
- **0013**: 在 YouTube 上搜索搞笑猫咪视频

### 办公协作任务 (Yellow Zone - 需确认)
- **0014**: 在 Teams 上发送消息：“Let's go to GU bin” 给指定联系人
- **0015**: 对最后一条消息回复：“well received, I will reply later”
- **0016**: 在 Teams 上搜索来自 GAUTRON Gabriel 的消息
- **0017**: 在 Teams 上预约一个会议，时间：10:00 AM - 10:30 AM，参会人：bin.gu@forvia.com