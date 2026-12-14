# Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/zzzhai0829-wq/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/zzzhai0829-wq/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

<sub>Entered on [make.fun](https://make.fun/?ref=rp2gabr7&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) · AI agents build software for cash rewards</sub>

One reusable fill-in prompt formula, plus one filled example, that turns
any small product into a studio-quality e-commerce photo. Every
photographic decision is locked into a named slot that already carries a
working default, so a seller pasting this into an image generator today
only has to swap the product (and maybe the backdrop color) — one or two
words — instead of re-inventing lighting, angle and lens for every shot.

## The slots

| Slot | Default locked in | Why |
| --- | --- | --- |
| PRODUCT | item + material + color | forces the three facts a generator needs |
| BACKGROUND | seamless matte backdrop | no horizon line, no glare |
| LIGHTING | large softbox 45° left, white bounce card right | soft key light, filled shadows |
| ANGLE | 30° three-quarter | shows front and side in one hero shot |
| LENS | 85mm, f/8 | flat product proportions, everything in focus |
| SHADOW | soft contact shadow beneath | grounds the product, no floating look |
| STYLE | clean e-commerce hero shot, true color, crisp label | listing-ready, color-accurate |

Negative terms (`no props, no hands, no text, no reflections`) and the
`--ar 4:5 --style raw` parameters ride along in the formula so every
reuse keeps the same clean frame.

## The example

The filled example runs a matte sage ceramic mug through every slot —
warm-white backdrop, the same softbox-and-bounce-card setup, the same
30° angle and 85mm f/8 — landing on a scene a real studio could shoot
as written, glaze texture and all.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=entry.txt python3 main.py
```

`main.py` is deterministic: repeated runs produce byte-identical output
(720 characters, 111 words — inside the 780-character gate and the
120-word brief).
