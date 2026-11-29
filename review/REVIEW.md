# Visual and runtime review

The final original `entry.png` was opened for visual inspection at 1024 × 1024;
`review/entry-300.png` was separately opened at 300 × 300. Both show the final
two-line source footer. A previous iteration had a shorter footer and small
hatch strokes extending beyond the map panel; both were corrected and reopened.

- The named Sunday date is prominent under the black masthead.
- Six distinct headlines and explanatory decks occupy the frame to the footer.
- The three bottom stories have full factual decks; there is no large empty
  lower third, unlike the prep template.
- Headline type and date remain readable in the 300-pixel preview. Body decks
  are small at that scale; the full-resolution version is easier to read.
- No text is cut off, garbled or visibly overlapping; layout code additionally
  asserts canvas bounds and panel-bottom limits.
- Hormuz is a labelled schematic. It does not show an identified burning vessel
  or present a claimed mine strike as independently verified.
- England's changes are plans; the New Zealand weather is a Monday forecast
  issued in Sunday's alerts; the Bondi attack is explicitly dated 2025.
- All six stories' source organisations appear in the footer. Full URLs,
  publication-time caveats and independence notes are in the research file.

`validate.py` ran the entrypoint twice into separate temporary directories from
outside the repository. Each directory held exactly `entry.png`; both outputs
matched each other and the frozen asset byte for byte. The check passed on Python
3.12.3 and, separately, on portable CPython 3.13.18. The latter result is recorded
in `validation.json`.

PNG signature, every chunk CRC, the terminal IEND, decompressed full scanline
length, RGB dimensions and one-MiB limit were checked. The renderer was also
rerun and its output compared byte for byte with the preceding final render.
The root LICENSE was compared byte for byte with the kit starter LICENSE.

No make.fun bundle, check, submit, authentication or payment command was run.
These are deliberately left to the coordinator. This is a v1 early edition;
the verification limitations in the research file should inform the later v2.
