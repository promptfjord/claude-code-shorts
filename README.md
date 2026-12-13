# Code shorts

A free Claude skill and a complete worked example for making vertical animated story shorts **entirely in code**: three.js rendered in headless Chrome, a local open-source voice (Kokoro), and ffmpeg. No video generator and no paid API.

![frame](example/frame.jpg)

The example is *Nia's Light* (59 s, 29 shots): https://youtube.com/shorts/fBhmpMRhu_o

## What is inside
| Path | What it is |
|---|---|
| `SKILL.md` | The six-step pipeline and the rules, including what we measured from 60 shorts |
| `example/index.html` | The whole short: world, characters, 29-shot timeline, captions |
| `example/tts.py` | Narration with Kokoro, writes `voice.wav` and `lines.json` |
| `example/shot.py` | Still sheets for checking, and the full frame-by-frame render |
| `example/lines.json` | The measured line timings the animation is built on |

## Run the example
```
pip install kokoro-onnx soundfile numpy playwright pillow && playwright install chrome
npm install three
# download kokoro-v1.0.onnx and voices-v1.0.bin from the kokoro-onnx releases, save as kokoro.onnx / voices.bin
cd example && python tts.py && python shot.py mids && python shot.py full
```
You need Python 3.10+, Node, Chrome and ffmpeg. It renders on a CPU.

## Use it as a skill
Copy this folder to `~/.claude/skills/code-shorts/` and say: *"Use the code shorts skill and make a short about ..."*.

## Honest limits
- The look is simple block characters. It reads as a toy world next to the best channels.
- The music in the published short is synthesised separately and is not in this repo.
- Most shorts get few views. On the largest channel we measured, the median was 34k and 3 of 144 passed 500k.

MIT licence. Made by Promptfjord: https://www.instagram.com/promptfjord/
