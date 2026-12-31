# How the Shorts are made
Each Short = `shorts/NAME.json` (voice lines and sound cues) + `src/NAME.tsx` (one scene per voice line). Copy deposit-cash as the pattern. All commands run from studio/.
1. Voice: `pip install --break-system-packages kokoro-onnx soundfile`; download `kokoro-v1.0.onnx` (save as kokoro.onnx) and `voices-v1.0.bin` (save as voices.bin) from github.com/thewh1teagle/kokoro-onnx releases, tag model-files-v1.0, into MODELDIR outside the repo. `python3 tts/make.py shorts/NAME.json MODELDIR` (voice am_michael) writes src/lines-NAME.json.
2. Sound: `python3 sound.py shorts/NAME.json`, then `ffmpeg -y -i public/raw.wav -af "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14.5:TP=-1.2:LRA=7" -ar 48000 public/voice.wav`. Cues are [kind, line, word]; kinds: thud, ding, coins, chord.
3. Picture: `npm i`. Shared pieces in src/kit.tsx (Room, Big, Stamp, Pile, Spray, Paper, captions, makeShort). Characters in src/cast.tsx (Sam, Boss, Ledger, Lex: reuse, do not redraw). Scenes get f (frame) and w(n) (frame when word n is spoken).
4. Check frames: `export BR=/opt/pw-browsers/chromium_headless_shell; node shots.mjs ./src/NAME.tsx COMP 0 75 140 ...` (also makes thumb.png), then `montage shots/*.png -tile 8x -geometry 250x+4+4 shots.jpg`.
5. Render (about 1-2 min): `npx remotion render src/NAME.tsx COMP ../videos/short-NAME.mp4 --codec=h264 --crf=19 --browser-executable=$BR`. Check length, loudness, a contact sheet.
6. Put mp4 and png in videos/ and push to main. Metricool fetches them from raw.githubusercontent.com.
Look: navy 14213d, gold fca311, thick ink outlines, hook in frame 1, Lex after the hook, captions above y=1560.
Note: src/index.tsx, src/lines.json and tts/tts.py are the original piano Short, before kit.tsx existed.
