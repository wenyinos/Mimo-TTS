import base64
import os
import subprocess
import tempfile

import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("MIMO_API_KEY"),
    base_url="https://api.xiaomimimo.com/v1",
)

QWEN_API_KEY = os.environ.get("QWEN_API_KEY", "").strip()
QWEN_WORKSPACE_ID = os.environ.get("QWEN_WORKSPACE_ID", "").strip()

VOICE_STUDIO_API_KEY = os.environ.get("VOICE_STUDIO_API_KEY", "").strip()
VOICE_STUDIO_MODEL = os.environ.get("VOICE_STUDIO_MODEL", "cosyvoice-v3-flash").strip()
VOICE_STUDIO_BASE = "https://convai-platform.aliyuncs.com"
VOICE_STUDIO_VOICES = {
    "清脆营销女-小洁（慢速版）": "55150124-5f83-4587-8090-ee33e0f0545d",
    "冷静干练女-小珂": "4038c58d-d325-4bef-892c-68499e393e9d",
    "专业自信顾问-翠翠": "1753ca03-8c71-490c-a811-731412c37c15",
    "温柔客服-小满": "503bb6eb-e91c-4e00-85a1-9524b9e1dcb1",
    "疏离催收男-京哥": "f20ffc95-d902-4363-836b-ce44c5fcc83e",
    "川渝催收男-铮哥": "416d0e44-0b49-4921-a718-ff670d85cf86",
    "催收中年男-小川": "27f2c922-a097-4f6c-b3c7-aa4b673069c8",
    "疏离催收女-冰凌": "87e8af50-1342-43d3-9db5-7068fa51cd2f",
    "凌厉催收女-小沛": "673055ba-bbbc-445b-9634-d8dde7ecedb0",
    "严肃催收女-小北": "3da86165-af61-4a65-9a61-b6f7878490e8",
    "高冷催收女-小于": "56f48fde-6982-4d21-8e83-f82794139a30",
    "成熟磁性营销男-志强": "a0bc6b5d-85a1-46b6-8428-3d4483be4e7a",
    "淡定营销女-诗礼": "bfc36756-17fa-42d8-8f0e-18a57757c70c",
    "热情营销女-小琪": "0290e3f4-d878-4103-bb9a-218e0de7bb93",
    "清脆营销女-小洁": "1e0b4334-fc9c-48a5-8230-a7b94a2364e8",
    "沉稳营销女-小卢": "7012cc88-1e81-4b38-b0e8-044b0518c057",
    "沉稳营销女-小胡": "d7e06d2a-0178-4a4c-995c-2569f0c9762d",
    "伶俐营销女-小戴": "23667c13-58be-416e-8d9c-4450e58cbd19",
    "中年营销女-董姐": "b2347bd7-d715-4001-ad52-4d68ee871000",
    "甜美营销女-小岳": "cafeb014-bb1d-4f58-91fb-1204727bb8e6",
    "沉稳可信客服男-小明": "0f47287a-2bca-4c9d-907a-e152a71f2502",
    "清朗温和客服男-阿朗": "c89fbef2-33e1-4a12-8122-e25e26483e39",
    "理性清晰客服男-阿朝": "e56d2fc6-3905-4aa5-8b4d-bbbed6476ba0",
    "开朗热情客服男-帆帆": "6bdc2f29-975d-4837-b133-8a3df6dea983",
    "温柔耐心客服女-lcly": "b3089a58-acbf-429c-95a5-bdae0df95522",
    "温柔干练客服女-lbfs": "c685920e-3305-4f4a-b049-abccc55f0707",
    "柔和稳重客服女-红玉": "97beb80c-f152-4895-a30e-733789e53dfa",
    "活泼清亮客服女-玲玲": "8a3d9efe-ea48-4415-94e4-0dc588c3f094",
    "嗲嗲气泡客服女-小樱": "a14fa0ee-a121-4df1-86e9-532d470dab2c",
    "温柔甜美客服女-小云": "c0520614-2a46-470e-8a3f-a69eea165204",
    "温柔耐心客服女-小雅": "099f6205-8da3-4af5-b2c3-96961aa02bba",
}

VOICES = ["mimo_default", "冰糖", "茉莉", "苏打", "白桦", "Mia", "Chloe", "Milo", "Dean"]
QWEN_VOICES = {
    "qwen-audio-3.1-tts-plus": {
        "龙安灵心_v3.1": "longanlingxin_v3.1",
        "许南川": "xunanchuan_v3.1",
        "龙安欢_v3.1": "longanhuan_v3.1",
        "龙安风悦_v3.1": "longanfengyue_v3.1",
    },
    "qwen-audio-3.1-tts-flash": {
        "龙安欢_v3.1": "longanhuan_v3.1",
        "龙安灵心_v3.1": "longanlingxin_v3.1",
        "龙安风悦_v3.1": "longanfengyue_v3.1",
        "许南川": "xunanchuan_v3.1",
        "于小云": "yuxiaoyun_v3.1",
        "乔小娇": "qiaoxiaojiao_v3.1",
        "夏小晨": "xiaxiaochen_v3.1",
        "安明远": "anmingyuan_v3.1",
        "温怀清": "wenhuaiqing_v3.1",
        "安小岚": "anxiaolan_v3.1",
        "谢舒柔": "xieshurou_v3.1",
        "白清岚": "baiqinglan_v3.1",
        "许玉远": "xuyuyuan_v3.1",
        "安若柔": "anruorou_v3.1",
        "闻怀之": "wenhuaizhi_v3.1",
        "萧行之": "xiaoxingzhi_v3.1",
        "顾云舒": "guyunshu_v3.1",
        "霍拙石": "huozhuoshi_v3.1",
        "叶清禾": "yeqinghe_v3.1",
        "云欢欢": "yunhuanhuan_v3.1",
        "徐小俏": "xuxiaoqiao_v3.1",
        "白安然": "baianran_v3.1",
        "许言初": "xuyanchu_v3.1",
        "叶知晴": "yezhiqing_v3.1",
        "安迪": "andi_v3.1",
        "安语晴": "anyuqing_v3.1",
        "林小灵": "linxiaoling_v3.1",
        "龙菲菲_v3.1": "longfeifei_v3.1",
        "龙婧_v3.1": "longjing_v3.1",
        "龙嫱_v3.1": "longqiang_v3.1",
        "龙颜_v3.1": "longyan_v3.1",
        "龙小白_v3.1": "longxiaobai_v3.1",
        "龙悦_v3.1": "longyue_v3.1",
        "龙橙_v3.1": "longcheng_v3.1",
        "龙老铁_v3.1": "longlaotie_v3.1",
        "龙邵_v3.1": "longshao_v3.1",
        "龙书_v3.1": "longshu_v3.1",
        "龙泽_v3.1": "longze_v3.1",
        "龙浩_v3.1": "longhao_v3.1",
        "龙津_v3.1": "longjin_v3.1",
        "龙楠_v3.1": "longnan_v3.1",
        "龙硕_v3.1": "longshuo_v3.1",
        "龙天_v3.1": "longtian_v3.1",
        "龙小诚_v3.1": "longxiaocheng_v3.1",
        "龙可_v3.1": "longke_v3.1",
        "Bella_v3.1": "loongbella_v3.1",
        "Emily": "Emily_v3.1",
        "Luna": "Luna_v3.1",
        "Eric": "Eric_v3.1",
        "Luca": "Luca_v3.1",
        "Abby": "Abby_v3.1",
        "Annie": "Annie_v3.1",
        "Ava": "Ava_v3.1",
        "Beth": "Beth_v3.1",
        "Betty": "Betty_v3.1",
        "Cally": "Cally_v3.1",
        "Cindy": "Cindy_v3.1",
        "Donna": "Donna_v3.1",
        "Andy": "Andy_v3.1",
        "Brian": "Brian_v3.1",
        "David": "David_v3.1",
        "龙安元妃_v3.1": "longanyuanfei_v3.1",
        "龙杰力豆_v3.1": "longjielidou_v3.1",
        "龙安灵希_v3.1": "longanlingxi_v3.1",
        "龙火火_v3.1": "longhuohuo_v3.1",
        "龙应桃_v3.1": "longyingtao_v3.1",
        "龙安雅_v3.1": "longanya_v3.1",
        "龙婉_v3.1": "longwan_v3.1",
        "龙星_v3.1": "longxing_v3.1",
        "龙华_v3.1": "longhua_v3.1",
        "龙寒_v3.1": "longhan_v3.1",
        "龙安智_v3.1": "longanzhi_v3.1",
        "龙哲_v3.1": "longzhe_v3.1",
        "龙安洋_v3.1": "longanyang_v3.1",
        "李白_v3.1": "libai_v3.1",
        "龙铃_v3.1": "longling_v3.1",
        "龙牛牛_v3.1": "longniuniu_v3.1",
        "龙闪闪_v3.1": "longshanshan_v3.1",
        "龙泡泡_v3.1": "longpaopao_v3.1",
        "loongstella_v3.1": "loongstella_v3.1",
        "龙媛_v3.1": "longyuan_v3.1",
        "龙妙_v3.1": "longmiao_v3.1",
        "龙三叔_v3.1": "longsanshu_v3.1",
        "龙安莉_v3.1": "longanli_v3.1",
        "龙安温_v3.1": "longanwen_v3.1",
        "龙安朗_v3.1": "longanlang_v3.1",
        "龙小夏_v3.1": "longxiaoxia_v3.1",
        "龙安冲_v3.1": "longanchong_v3.1",
    },
}
QWEN_MODELS = list(QWEN_VOICES.keys())
QWEN_LANGUAGES = {
    "自动": "", "中文": "zh", "英语": "en", "日语": "ja", "韩语": "ko",
    "法语": "fr", "德语": "de", "西班牙语": "es", "葡萄牙语": "pt",
    "意大利语": "it", "俄语": "ru", "粤语": "zh-yue", "四川话": "zh-sc",
    "上海话": "zh-sh", "东北话": "zh-ne", "河南话": "zh-ha", "重庆话": "zh-cq",
}


def _convert_to_wav(src_path: str) -> str:
    """将任意音频格式转换为 WAV，返回转换后文件路径。已是 WAV 则直接返回。"""
    if src_path.lower().endswith(".wav"):
        return src_path
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    subprocess.run(
        ["ffmpeg", "-y", "-i", src_path, "-ar", "24000", "-ac", "1", tmp.name],
        capture_output=True, check=True,
    )
    return tmp.name


def _decode_audio(audio_data: str, fmt: str) -> str:
    """解码 base64 音频，写入临时文件并返回路径。"""
    audio_bytes = base64.b64decode(audio_data)
    ext = ".wav" if fmt == "wav" else ".mp3"
    tmp = tempfile.NamedTemporaryFile(suffix=ext, delete=False)
    tmp.write(audio_bytes)
    tmp.close()
    return tmp.name


def tts_preset(text: str, style: str, voice: str, fmt: str):
    """mimo-v2.5-tts 预置音色合成。"""
    if not text.strip():
        return None, "请输入要合成的文本"

    messages = []
    if style.strip():
        messages.append({"role": "user", "content": style.strip()})
    messages.append({"role": "assistant", "content": text.strip()})

    audio_cfg = {"voice": voice, "format": fmt}

    try:
        completion = client.chat.completions.create(
            model="mimo-v2.5-tts",
            messages=messages,
            audio=audio_cfg,
            stream=False,
        )
        msg = completion.choices[0].message
        path = _decode_audio(msg.audio.data, fmt)
        return path, f"成功！格式: {fmt}"
    except Exception as e:
        return None, f"错误：{e}"


def tts_clone(text: str, ref_audio: str, fmt: str):
    """mimo-v2.5-tts-voiceclone 音色克隆合成（始终非流式，API 流式暂未上线）。"""
    if not text.strip():
        return None, "请输入要合成的文本"
    if ref_audio is None:
        return None, "请上传参考音频文件"

    try:
        wav_path = _convert_to_wav(ref_audio)
        with open(wav_path, "rb") as f:
            voice_bytes = f.read()
        if wav_path != ref_audio:
            os.unlink(wav_path)
        voice_b64 = f"data:audio/wav;base64,{base64.b64encode(voice_bytes).decode()}"
    except Exception as e:
        return None, f"读取音频失败：{e}"

    messages = [
        {"role": "user", "content": ""},
        {"role": "assistant", "content": text.strip()},
    ]
    audio_cfg = {"voice": voice_b64, "format": fmt}

    try:
        completion = client.chat.completions.create(
            model="mimo-v2.5-tts-voiceclone",
            messages=messages,
            audio=audio_cfg,
            stream=False,
        )
        msg = completion.choices[0].message
        path = _decode_audio(msg.audio.data, fmt)
        return path, f"成功！格式: {fmt}"
    except Exception as e:
        return None, f"错误：{e}"


def tts_design(text: str, voice_desc: str, optimize: bool, fmt: str):
    """mimo-v2.5-tts-voicedesign 音色设计合成。"""
    if not voice_desc.strip():
        return None, "请输入音色描述"
    if not optimize and not text.strip():
        return None, "请输入要合成的文本（或勾选智能优化）"

    messages = [{"role": "user", "content": voice_desc.strip()}]
    if not optimize:
        messages.append({"role": "assistant", "content": text.strip()})

    audio_cfg = {"optimize_text_preview": optimize, "format": fmt}

    try:
        completion = client.chat.completions.create(
            model="mimo-v2.5-tts-voicedesign",
            messages=messages,
            audio=audio_cfg,
            stream=False,
        )
        msg = completion.choices[0].message
        path = _decode_audio(msg.audio.data, fmt)
        preview = getattr(msg, "final_text_preview", "")
        status = f"成功！格式: {fmt}"
        if preview:
            status += f"\n优化后文本: {preview}"
        return path, status
    except Exception as e:
        return None, f"错误：{e}"


CONFUCIUS_BASE = "https://confucius4-tts.youdao.com/gradio"
CONFUCIUS_LANGUAGES = [
    "zh", "en", "ja", "ko", "de", "fr", "th", "id", "vi", "es", "pt", "it", "ru", "ms",
]


def tts_confucius(text: str, ref_audio: str, language: str):
    """Confucius4-TTS 音色克隆合成。"""
    if not text.strip():
        return None, "请输入要合成的文本"
    if ref_audio is None:
        return None, "请上传参考音频文件"

    try:
        # 1. 上传参考音频（转换为 WAV）
        wav_path = _convert_to_wav(ref_audio)
        with open(wav_path, "rb") as f:
            resp = requests.post(
                f"{CONFUCIUS_BASE}/upload",
                files={"files": ("ref.wav", f, "audio/wav")},
                timeout=30,
            )
        if wav_path != ref_audio:
            os.unlink(wav_path)
        resp.raise_for_status()
        uploaded_path = resp.json()[0]

        file_data = {"path": uploaded_path, "meta": {"_type": "gradio.FileData"}}

        # 2. 注册参考音频，获取 state
        resp_ref = requests.post(
            f"{CONFUCIUS_BASE}/api/_gradio_reference_uploaded",
            json={"data": [file_data]},
            timeout=30,
        )
        resp_ref.raise_for_status()
        ref_result = resp_ref.json()
        state = ref_result["data"][1]

        # 3. 调用合成
        resp_pred = requests.post(
            f"{CONFUCIUS_BASE}/api/_gradio_predict",
            json={"data": [text.strip(), language, file_data, state]},
            timeout=120,
        )
        resp_pred.raise_for_status()
        pred = resp_pred.json()

        audio_info = pred["data"][0]
        status_msg = pred["data"][1]

        # 4. 下载音频文件
        audio_url = f"{CONFUCIUS_BASE}/file={audio_info['path']}"
        resp_audio = requests.get(audio_url, timeout=30)
        resp_audio.raise_for_status()

        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        tmp.write(resp_audio.content)
        tmp.close()
        return tmp.name, status_msg

    except Exception as e:
        return None, f"错误：{e}"


def tts_qwen(text: str, voice: str, model: str, fmt: str, instruction: str = "",
             language: str = "", rate: float = 1.0, volume: int = 50, pitch: float = 1.0):
    """Qwen-Audio-TTS 语音合成（HTTP REST API）。"""
    if not QWEN_API_KEY:
        return None, "错误：未配置 QWEN_API_KEY"
    if not QWEN_WORKSPACE_ID:
        return None, "错误：未配置 QWEN_WORKSPACE_ID"
    if not text.strip():
        return None, "请输入要合成的文本"

    try:
        url = f"https://{QWEN_WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com/api/v1/services/audio/tts/SpeechSynthesizer"
        inp = {
            "text": text.strip(),
            "voice": voice,
            "format": fmt,
            "sample_rate": 24000,
            "volume": int(volume),
            "rate": float(rate),
            "pitch": float(pitch),
        }
        if language:
            inp["language_hints"] = [language]
        if instruction.strip():
            inp["instruction"] = instruction.strip()
        resp = requests.post(
            url,
            headers={
                "Authorization": f"Bearer {QWEN_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"model": model, "input": inp},
            timeout=120,
        )
        if resp.status_code != 200:
            return None, f"HTTP {resp.status_code}: {resp.text}"
        data = resp.json()

        audio_info = data.get("output", {}).get("audio", {})
        audio_data = audio_info.get("data", "")
        audio_url = audio_info.get("url", "")

        if audio_data:
            audio_bytes = base64.b64decode(audio_data)
        elif audio_url:
            audio_resp = requests.get(audio_url, timeout=30)
            audio_resp.raise_for_status()
            audio_bytes = audio_resp.content
        else:
            return None, f"错误：未返回音频数据 | 响应: {data}"

        ext = ".mp3" if fmt == "mp3" else ".wav"
        tmp = tempfile.NamedTemporaryFile(suffix=ext, delete=False)
        tmp.write(audio_bytes)
        tmp.close()
        usage = data.get("usage", {})
        chars = usage.get("characters")
        if chars is None:
            chars = usage.get("total_tokens", 0)
            return tmp.name, f"成功！Token 数: {chars}"
        return tmp.name, f"成功！字符数: {chars}"

    except Exception as e:
        return None, f"错误：{type(e).__name__}: {e}"


def tts_voice_studio(text: str, voice: str, fmt: str = "mp3", instruction: str = "",
                     rate: float = 1.0, volume: int = 50, pitch: float = 1.0):
    """Voice Studio（伶鹊）语音合成。voice 为系统音色或克隆音色的 UUID。"""
    if not VOICE_STUDIO_API_KEY:
        return None, "错误：未配置 VOICE_STUDIO_API_KEY"
    if not text.strip():
        return None, "请输入要合成的文本"
    if not voice or not voice.strip():
        return None, "请选择或输入音色 ID"
    if len(text.strip()) > 2000:
        return None, "错误：文本超过 2000 字符"

    inp = {
        "text": text.strip(),
        "voice": voice.strip(),
        "format": fmt,
        "sample_rate": 24000,
        "volume": int(volume),
        "rate": float(rate),
        "pitch": float(pitch),
    }
    if instruction.strip():
        inp["instruction"] = instruction.strip()

    try:
        resp = requests.post(
            f"{VOICE_STUDIO_BASE}/v1/tts/synthesize",
            headers={
                "Authorization": f"Bearer {VOICE_STUDIO_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"model": VOICE_STUDIO_MODEL, "input": inp},
            timeout=120,
        )
        if resp.status_code != 200:
            return None, f"HTTP {resp.status_code}: {resp.text}"
        data = resp.json()

        audio_url = data.get("output", {}).get("audio", {}).get("url", "")
        if not audio_url:
            return None, f"错误：未返回音频地址 | 响应: {data}"
        audio_resp = requests.get(audio_url, timeout=60)
        audio_resp.raise_for_status()

        ext = ".wav" if fmt == "wav" else ".mp3"
        tmp = tempfile.NamedTemporaryFile(suffix=ext, delete=False)
        tmp.write(audio_resp.content)
        tmp.close()
        chars = data.get("usage", {}).get("characters", 0)
        return tmp.name, f"成功！字符数: {chars}"

    except Exception as e:
        return None, f"错误：{type(e).__name__}: {e}"


def cleanup_audio_cache():
    """清理临时目录中的所有音频文件，返回清理状态。"""
    tmp_dir = tempfile.gettempdir()
    audio_exts = (".wav", ".mp3", ".m4a", ".ogg", ".flac", ".pcm")
    removed = 0
    freed = 0

    for name in os.listdir(tmp_dir):
        if not name.lower().endswith(audio_exts):
            continue
        path = os.path.join(tmp_dir, name)
        if not os.path.isfile(path):
            continue
        try:
            size = os.path.getsize(path)
            os.unlink(path)
            removed += 1
            freed += size
        except OSError:
            continue

    size_str = f"{freed / 1024:.1f} KB" if freed < 1024 * 1024 else f"{freed / 1024 / 1024:.1f} MB"
    return f"已清理 {removed} 个文件，释放 {size_str}" if removed else "无需清理"
