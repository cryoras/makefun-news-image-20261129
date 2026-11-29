# The World in One Day — 29 November 2026

[![make.fun competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Live rank](https://make.fun/badge/news-image-20261129/cryoras/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Live reward](https://make.fun/badge/news-image-20261129/cryoras/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

An original early-edition broadsheet for [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129).

![The World in One Day, Sunday 29 November 2026](entry.png)

Six reports cover Hormuz, England, Sydney, Seoul, Hanoi and New Zealand. Every
printed fact has source notes in [the research file](research/news-2026-11-29.md),
including local dates, independent origins, exclusions and verification limits.
The Iranian navy's tanker account is explicitly attributed and unconfirmed;
the weather item is a forecast; curriculum changes are plans. This is not a
claim to cover the later events of a day that was still unfolding.

## Run

The Python 3.13 entrypoint needs only the standard library. It copies this repo's
original frozen artwork to the harness destination and makes no network calls:

```sh
python3 main.py
# writes /output/entry.png
```

For a local writable destination:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Only one image is written. The committed asset is the authoritative submitted
image, so different Pillow, FreeType or font rasteriser versions cannot change
the runtime bytes.

## Rebuild and review

`render.py` draws the artwork with PIL/Pillow and the four bundled Liberation
fonts; no downloaded photographs, generated bitmap artwork or starter-image
pixels are used. The palette is cream paper, black ink, newsprint red, navy and
muted gold. The map is a labelled editorial schematic, not a vessel track.

```sh
python3 render.py
```

The artwork was rendered with Python 3.12.3 and Pillow 10.2.0. The frozen-image
entrypoint was tested successfully on both Python 3.12.3 and Python 3.13.18.
See [validation results](review/validation.json)
and [the 300-pixel visual review](review/entry-300.png). Review includes opening
both the full-size image and its reduction, inspecting legibility and layout,
checking PNG integrity, and comparing independent runtime outputs byte for byte.
Rebuilding with another Pillow version may rasterise differently; running
`main.py` always preserves the frozen bytes.

The root [MIT license](LICENSE) is copied verbatim from the competition starter.
Bundled fonts retain their separate [SIL Open Font License](assets/fonts/COPYRIGHT).
No submission, transcript bundling or make.fun pre-submit check is performed by
this repository's build scripts. The coordinator handles those steps separately.
