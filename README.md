# Faceless Story Pipeline

Turn a one-line story idea into a ready-to-post vertical video: script beats, voiceover timing, animated scenes, bold captions and a sponsorship-ready description. Built for faceless creators posting daily AI/cartoon stories on Shorts, Reels and TikTok.

## Pipeline

1. **story_beats.py** — split a story into hook / conflict / twist / payoff beats with target seconds per beat.
2. **timing.py** — map narration text to caption timings (words-per-second model).
3. **description_maker.py** — generate platform descriptions with hooks, hashtags and sponsor CTA.

## Quick start

```bash
python story_beats.py "A poor boy gives his lunch to a stranger. 10 years later the stranger is his boss."
python description_maker.py --title "He gave his lunch away" --niche emotional
```

## Why

Faceless story channels win on volume + consistency, but scripting and packaging each video by hand is slow. This pipeline standardizes the repeatable parts so creators spend time on the story, not the formatting. Free and MIT-licensed for creators everywhere.

MIT License.
