# Edge TTS Network Test

Minimal Streamlit app to prove whether Microsoft Edge TTS (the `edge-tts`
Python package, voice `bn-BD-PradeepNeural`) can synthesize Bengali speech
on Streamlit Community Cloud's network.

On the build VM the same call is blocked by the egress proxy (the WebSocket
handshake to `speech.platform.bing.com` is mangled), so this test decides
whether BanglaVoice Studio can run on the free host at all.

Click the test button in the app. It reports `OK` with a playable MP3 on
success, or the exact error on failure.
