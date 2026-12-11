# MiMo TTS Studio

多引擎语音合成应用，支持 MiMo TTS / Confucius4-TTS / Qwen TTS / Voice Studio，提供 Web 版（Gradio）。

## 功能

界面按功能分为三个分区：**预置音色**、**音色克隆**、**音色设计**。

### 预置音色

支持渠道：MiMo TTS / Qwen TTS / Voice Studio。

- **MiMo TTS（mimo-v2.5-tts）** — 9 种内置音色：mimo_default、冰糖、茉莉、苏打、白桦、Mia、Chloe、Milo、Dean；支持风格指令控制（语速、情绪、角色扮演等）
- **Qwen TTS（阿里云百炼）**
  - **qwen-audio-3.1-tts-plus** — 高音质专业版，适合有声书、影视配音等场景，4 个系统音色
  - **qwen-audio-3.1-tts-flash** — 低延迟快速版，适合实时交互场景，88 个系统音色（覆盖中文、多语种与方言）
  - 支持复刻 / 设计音色 ID、语言提示、指令控制、语速 / 音量 / 音高
  - 详见 [音色列表](https://help.aliyun.com/zh/model-studio/qwen-audio-tts-voice-list)
- **Voice Studio（阿里云伶鹊）** — 31 个系统音色（营销、客服、催收等场景）；支持填写克隆音色 ID（UUID）、提示指令、语速 / 音量 / 音高
- 输出格式：mp3 / wav

### 音色克隆

支持三个后端引擎：

- **MiMo VoiceClone**（mimo-v2.5-tts-voiceclone）— 上传参考音频，自动转换为 24kHz WAV 后克隆音色
- **Confucius4-TTS** — 支持 14 种语言（中/英/日/韩/德/法/泰/印尼/越南/西/葡/意/俄/马来）
- **Voice Studio** — 暂未开放克隆 API，需先在 [Voice Studio 控制台](https://ccc.console.aliyun.com/platform/voice-studio/voice-clone) 克隆并保存，再填入克隆音色 ID 合成

### 音色设计（mimo-v2.5-tts-voicedesign）

- 通过自然语言描述生成任意音色
- 支持智能文本优化（optimize_text_preview）

## Web 版（Gradio）

### 1. 配置

```bash
cp .env.example .env
```

编辑 `.env`：

```
MIMO_API_KEY=your_api_key_here           # MiMo API Key
QWEN_API_KEY=your_dashscope_key_here     # 阿里云百炼 API Key（使用 Qwen TTS 时需要）
QWEN_WORKSPACE_ID=your_workspace_id      # 百炼业务空间 ID
VOICE_STUDIO_API_KEY=your_key_here       # Voice Studio API Key（使用 Voice Studio 时需要）
VOICE_STUDIO_MODEL=cosyvoice-v3-flash    # Voice Studio 合成模型（可选）
APP_PASSWORD=your_password                # 访问密码（可选；设置后需在登录页输入密码，且保护全部后端 API）
GRADIO_SHARE=false                        # 是否生成临时公开链接
```

API Key 获取：
- MiMo：[MiMo 开放平台](https://mimo.mi.com/)
- Qwen：[阿里云百炼控制台](https://bailian.console.aliyun.com/)
- Voice Studio：[Voice Studio 控制台](https://ccc.console.aliyun.com/platform/voice-studio) → 系统 → API Key

> Confucius4-TTS 后端无需 API Key，直接调用公开服务。

### 2. 启动

#### 使用 uv（推荐）

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv
uv pip install -r requirements.txt
source .venv/bin/activate
python app.py
```

#### 使用 pip

```bash
pip install -r requirements.txt
python app.py
```

浏览器访问 `http://127.0.0.1:7860`。

> 需要系统安装 ffmpeg：`sudo apt install ffmpeg`（Ubuntu）或 `brew install ffmpeg`（macOS）

### 3. 界面

- 三个功能分区：预置音色 / 音色克隆 / 音色设计
- 预置音色支持多渠道切换，参数按渠道动态显示
- 紫色主题（灵感来自[玟茵开源社区](https://wenyinos.com/)），支持**日间 / 夜间模式**切换（顶栏右上角按钮）
- 响应式布局：宽屏内容区约为屏幕宽度的 3/4 居中显示，手机端全宽
- 全部资源本地化：中文字体（Noto Sans SC）等随项目分发，不引用任何外部 CDN
- 设置 `APP_PASSWORD` 后为单密码登录：登录状态由浏览器记住，刷新无需重输；未登录时所有后端 API（含合成接口）均返回 401，防止绕过界面直接调用

## API 参考

| 模型 | Endpoint | 认证 |
|------|----------|------|
| mimo-v2.5-tts | `https://api.xiaomimimo.com/v1/chat/completions` | MiMo API Key |
| mimo-v2.5-tts-voiceclone | 同上 | MiMo API Key |
| mimo-v2.5-tts-voicedesign | 同上 | MiMo API Key |
| Confucius4-TTS | `https://confucius4-tts.youdao.com/gradio/` | 无需认证 |
| qwen-audio-3.1-tts-plus | `https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/services/audio/tts/SpeechSynthesizer` | DashScope API Key |
| qwen-audio-3.1-tts-flash | 同上 | DashScope API Key |
| Voice Studio TTS | `https://convai-platform.aliyuncs.com/v1/tts/synthesize` | Voice Studio API Key |
