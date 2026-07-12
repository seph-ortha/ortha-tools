# Tool manuals

PDF user manuals for the ortha-tools suite.

| Manual | Tool | Topics |
|--------|------|--------|
| `texta-manual.pdf` | texta 2.0 | Layout modes, colour, figlet titles, embedding |
| `styla-manual.pdf` | styla 2.0 | Title levels, borders, spacing, recipes |
| `folda-manual.pdf` | folda 2.0 | Media folder status/fix, conventions |
| `reada-manual.pdf` | reada 2.1 | File read/grep/lines/info |
| `numba-manual.pdf` | numba 2.4 | Gematria ciphers, figlet UI, file rewrite |
| `v2-tools-index.pdf` | index | Catalogue of this set |

## Open

```bash
cd manuals
open v2-tools-index.pdf
open numba-manual.pdf
```

## Regenerate

```bash
python3 manuals/generate_manuals.py
```

Requires: `pip3 install --user fpdf2`
