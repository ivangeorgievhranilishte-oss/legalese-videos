# How the Shorts are made
1. Voice: `pip install kokoro-onnx soundfile`; download `kokoro-v1.0.onnx` (save as kokoro.onnx) and `voices-v1.0.bin` (save as voices.bin) from github.com/thewh1teagle/kokoro-onnx releases, tag model-files-v1.0. Edit the lines in tts/tts.py, run `python3 tts.py am_michael`, copy lines.json to src/.
2. Sound: `python3 sound.py` mixes music and effects into public/raw.wav (expects ../tts/voice.wav). Then ffmpeg: acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14.5:TP=-1.2:LRA=7, 48 kHz, to public/voice.wav.
3. Picture: `npm i`, scenes in src/index.tsx, characters in src/cast.tsx (Sam, Boss, Ledger, Lex: reuse, do not redraw). One scene per voice line.
4. Look at sample frames with shots.mjs (create shots/ and set BR to the headless Chromium path) before the full render. Render: `npx remotion render src/index.tsx Piano out.mp4 --codec=h264 --crf=19 --browser-executable=$BR`.
5. Put the finished mp4 and png in videos/ and push to main. Metricool fetches them from raw.githubusercontent.com.
Look: navy 14213d, gold fca311, thick ink outlines, hook in frame 1, Lex after the hook, captions above y=1560.
