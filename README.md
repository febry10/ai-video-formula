# ai-video-formula

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/febry10/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/febry10/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the make.fun bounty **"Best AI Video Formula for Animation — Lock
Character, Sound & Quality"**
(`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`, $2 pot,
closes 7 Dec 2026 23:30 WIB).

`main.py` writes one repeatable AI-animation formula — prompt template,
workflow, tool chain, settings, character lock, sound lock and quality lock,
applied scene by scene to the example story "Milo the Orange Cat and the
Rain Lantern" — to `/output/entry.txt`.

> FORMULA: LOCKED AI ANIMATION. 1 CHAR SHEET: Milo=small orange tabby, big green eyes, blue knitted scarf; one sheet w/ front/side/close-up; seed 42; same ref img always. 2 PROMPT TEMPLATE: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[STYLE]+[CAMERA]+[MOTION]. 3 TOOLS: Midjourney v7 stills > Kling 2.1 img2vid, 9:16 1080x1920 24fps, 5s/scene, Pixar-style 3D; ElevenLabs voice Milo=warm tenor, 1 voice each friend; CapCut edit; Suno piano score. 4 SOUND: rain loop -18dB, piano 70BPM C-major, meow SFX same take; duck music -6dB under dialogue. 5 MOTION: push-in 0.5x, no pan >15deg, motion brush only on Milo+lantern, cfg 0.6, denoise 0.35. 6 WORKFLOW: sheet > seed stills > approve > video > voice > mix > QC frame-match. 7 SCENES: S1 Milo walks in gentle rain, lantern unlit, grey-blue. S2 lantern glows warm gold, rain turns sparkles, close-up eyes. S3 Milo shares light w/ friends under big umbrella, wide shot. 8 HANDOFF: last frame of scene N = first frame of N+1; re-check sheet+seed+voice each render.

The formula: one character sheet + fixed seed 42 + the same reference image
in every scene locks Milo; one ElevenLabs voice per character, a rain loop at
-18dB, piano at 70BPM in C-major and the same meow take lock the sound; 9:16
1080x1920 at 24fps, a single Pixar-style 3D look and restrained motion
settings lock the quality; and the last frame of each scene becomes the first
frame of the next, so consistency carries scene to scene.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network, no dependencies, deterministic output (998 characters, no
trailing newline).

## License

MIT
