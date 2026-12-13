---
name: code-shorts
description: Make a 40-70 second vertical animated story short entirely in code (three.js in headless Chrome, local Kokoro voice, ffmpeg). No video generator, no paid API. Use when asked for an animated short, a story short, or a "how it was made" reel.
---

# Code shorts

A short is built in this order. Do not skip ahead: every later step is timed to the one before.

## 1. Research (15 minutes, once per niche)
- Read 40-60 current shorts in the niche: title, views, age, length.
- Write down what the top ten share and what the bottom ten share.
- What we measured for "In This Town" story shorts (Dec 2026): titles that state a concrete rule ("In This Town, Sleeping Inside Is Deadly") had 4-17M views; poetic titles ("Old Flowers") had 10-160k. Zero to three hashtags. Length did not decide it (38 s and 173 s both hit).

## 2. Story
- One strange rule, said in the first sentence. A physical danger or a ban beats a quiet status rule.
- One child narrator, first person, "...except me" by second 4.
- Plant two details that only make sense on a rewatch.
- 120-160 words. One sentence per shot. No sentence over 14 words.

## 3. Voice first
- Generate narration with Kokoro (`example/tts.py`), one line at a time, speed about 1.1.
- Save each line's start and duration to `lines.json`. Target 3.5-4.2 words per second.
- Nothing is animated until this file exists.

## 4. Build
- One HTML page with a three.js scene and a pure function `draw(t)` (`example/index.html`).
- A shot table: `[lineIndex, offsetInLine, (t,u)=>{pose, camera}]`. Every shot starts on a word.
- Character readable and large by 1.5 s. Few places, revisited.
- Captions: 1-2 words, lower third, stressed word in yellow. Never over a face.

## 5. Check
- Render one still at the middle of every shot and LOOK at the sheet (`example/shot.py mids`).
- Fix framing, lighting and anything covering a face. Repeat until a full sheet is clean.

## 6. Render and mix
- Step the clock, screenshot JPEG frames, pipe to ffmpeg (`example/shot.py full`).
- Mix voice with music at about -16 dB under it; normalise to -15 LUFS.
- Export 1080x1920, 30 fps.

## Rules
- Story, characters and voice are your own. Study other shorts for structure only.
- Each short gets a new rule, hero, place and ending. Channels that repeat one template lose monetisation.
- Label AI content where the platform asks. Make no income claims.
