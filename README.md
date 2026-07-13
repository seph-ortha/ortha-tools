# ortha-tools

Terminal CLI suite by **Seph Ortha** — layout, styling, media folders, file reading, and letter/number ciphers.

| Tool | Version | What it does |
|------|---------|--------------|
| **texta** | 2.1.0 | Terminal text layout: left / right / center / edges / repeat / figlet titles (bare `texta` = demo) |
| **styla** | 2.0.0 | Higher-level styling on top of texta: titles, borders, spacing |
| **folda** | 2.0.0 | Media folder status & fix (covers, metadata, naming conventions) |
| **reada** | 2.1.0 | Pretty file reader, grep, line ranges, info |
| **numba** | 2.4.0 | Gematria ciphers, digital roots, interactive UI, file rewrite |

## Quick install

```bash
git clone https://github.com/seph-ortha/ortha-tools.git
cd ortha-tools
./install.sh
```

This copies the tools into `~/.local/bin` (creates it if needed) and reminds you to put that directory on your `PATH`.

### One-liner (after the repo is public)

```bash
curl -fsSL https://raw.githubusercontent.com/seph-ortha/ortha-tools/main/install.sh | bash
```

(`install.sh` clones or downloads into a temp dir when run that way — or clone first as above.)

## Requirements

| Dependency | Required by | Notes |
|------------|-------------|--------|
| **bash** 4+ | all | macOS ships bash 3.x in `/bin/bash`; scripts use `#!/usr/bin/env bash` — Homebrew bash is fine |
| **texta** | styla, folda; optional for reada/numba | Core dependency |
| **figlet** | optional | Block titles in texta / styla / numba |
| **fileicon** | optional (folda) | macOS folder icons |
| **ffprobe** (ffmpeg) | optional (folda) | Audio metadata when fixing releases |

Install optional extras on macOS:

```bash
brew install figlet ffmpeg
# fileicon: https://github.com/mklement0/fileicon
```

## Usage snapshots

```bash
# Layout
texta center full "Hello"
texta title slant "title" -centre full cyan

# Styling
styla title program "My App"
styla border full ─
styla space 2

# Media folders (run inside a release directory)
folda
folda fix

# Read files
reada notes.txt -N -w
reada grep log.txt ERROR
reada head README.md 30

# Ciphers & digital roots
numba "hello world"
numba --all "hello world"
numba alphabets
numba --cipher ordinal poem.txt
```

Each tool supports `-h` / `--help` and `-v` / `--version`.

## Dependency graph

```
texta  (foundation)
  └── styla
        └── folda   (also uses texta directly)
  └── reada         (optional texta/styla)
  └── numba         (optional texta/styla)
```

Install **texta** first (or use `install.sh`, which installs all five together).

## Manuals

PDF manuals live in [`manuals/`](manuals/):

| File | Tool |
|------|------|
| `texta-manual.pdf` | texta |
| `styla-manual.pdf` | styla |
| `folda-manual.pdf` | folda |
| `reada-manual.pdf` | reada |
| `numba-manual.pdf` | numba |
| `v2-tools-index.pdf` | suite index |

Regenerate (needs `pip3 install --user fpdf2`):

```bash
python3 manuals/generate_manuals.py
```

## Project layout

```
ortha-tools/
├── bin/           # texta styla folda reada numba
├── manuals/       # PDF docs + generator
├── install.sh
├── LICENSE
└── README.md
```

## License

MIT — see [LICENSE](LICENSE).

## Author

**Seph Ortha**
