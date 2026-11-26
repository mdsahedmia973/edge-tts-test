"""Edge TTS network test — minimal Streamlit app.

Purpose: prove whether Microsoft Edge TTS (edge-tts package) can synthesize
Bengali speech on Streamlit Community Cloud's network. On the build VM the
same call is blocked by the egress proxy (WebSocket handshake), so this test
decides whether BanglaVoice Studio can run on the free host at all.

Voices verified to exist (edge-tts --list-voices, 2026-11-26):
- bn-BD-PradeepNeural (Male, Bangladesh) — primary voice
- bn-BD-NabanitaNeural (Female, Bangladesh)
- bn-IN-BashkarNeural (Male, India)
- bn-IN-TanishaaNeural (Female, India)
"""

import asyncio
import os

import streamlit as st

st.set_page_config(page_title="Edge TTS Network Test", layout="centered")
st.title("Edge TTS Network Test")
st.write(
    "এই ছোট অ্যাপটি পরীক্ষা করে Microsoft Edge TTS (edge-tts) এই হোস্টের "
    "নেটওয়ার্কে বাংলা অডিও বানাতে পারে কি না।"
)

VOICE = "bn-BD-PradeepNeural"
TEXT = "আমি বাংলা বলি। এটি একটি পরীক্ষা।"


async def _generate(text: str, voice: str, out_path: str) -> None:
    import edge_tts

    communicate = edge_tts.Communicate(text, voice)
    await asyncio.wait_for(communicate.save(out_path), timeout=90)


def generate() -> str:
    out_path = "test_pradeep.mp3"
    if os.path.exists(out_path):
        os.remove(out_path)
    try:
        asyncio.run(_generate(TEXT, VOICE, out_path))
    except Exception as exc:  # noqa: BLE001 - show the real error for diagnosis
        return f"FAILED: {type(exc).__name__}: {exc}"
    if not os.path.exists(out_path) or os.path.getsize(out_path) < 1000:
        return "FAILED: no audio file produced"
    return f"OK: {out_path} ({os.path.getsize(out_path)} bytes)"


if st.button("পরীক্ষা চালান — bn-BD-PradeepNeural"):
    with st.spinner("অডিও বানানো হচ্ছে..."):
        result = generate()
    st.write(result)
    if result.startswith("OK:"):
        st.success("Edge TTS এই হোস্টে কাজ করে!")
        st.audio("test_pradeep.mp3", format="audio/mp3")
    else:
        st.error("Edge TTS এই হোস্টে কাজ করেনি। উপরের বার্তাটি দেখুন।"

)
