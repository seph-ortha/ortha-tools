#!/usr/bin/env python3
"""
Generate extensive PDF manuals for Seph Ortha's v2 shell tools:
  texta | styla | folda | reada | numba

Output: ~/.local/bin/manuals/<tool>-manual.pdf
"""
from __future__ import annotations

import os
from datetime import date
from pathlib import Path

from fpdf import FPDF

OUT_DIR = Path(__file__).resolve().parent
AUTHOR = "Seph Ortha"
SERIES = "Seph Ortha | Local Bin Tools | v2"
DATE = date(2026, 7, 12).isoformat()


class ManualPDF(FPDF):
    def __init__(self, tool: str, version: str, tagline: str):
        super().__init__(format="A4", unit="mm")
        self.tool = tool
        self.version = version
        self.tagline = tagline
        self.set_auto_page_break(auto=True, margin=18)
        self.set_margins(18, 18, 18)
        # Unicode-capable core fonts via built-in Helvetica is latin-1 only;
        # use free fonts shipped with fpdf2 when available.
        self._setup_fonts()

    def _setup_fonts(self) -> None:
        # Core PDF fonts (latin-1). Content is ASCII-safe.
        self.font_r = "Helvetica"
        self.font_mono = "Courier"

    def header(self) -> None:
        if self.page_no() == 1:
            return
        self.set_font(self.font_r, "I", 8)
        self.set_text_color(100, 100, 110)
        left = f"{self.tool}  |  User Manual  |  {self.version}"
        self.cell(100, 6, left, align="L")
        self.cell(0, 6, "v2 local bin", align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(180, 180, 190)
        self.line(18, self.get_y(), 210 - 18, self.get_y())
        self.ln(4)

    def footer(self) -> None:
        self.set_y(-14)
        self.set_font(self.font_r, "I", 8)
        self.set_text_color(120, 120, 130)
        self.cell(0, 8, f"Page {self.page_no()}/{{nb}}  |  {DATE}  |  {AUTHOR}", align="C")

    def cover(self) -> None:
        self.add_page()
        self.ln(40)
        self.set_font(self.font_r, "B", 36)
        self.set_text_color(30, 40, 80)
        self.multi_cell(0, 14, self.tool, align="C")
        self.ln(4)
        self.set_font(self.font_r, "", 14)
        self.set_text_color(80, 90, 120)
        self.multi_cell(0, 8, self.tagline, align="C")
        self.ln(10)
        self.set_draw_color(80, 120, 200)
        self.set_line_width(0.6)
        y = self.get_y()
        self.line(60, y, 150, y)
        self.ln(12)
        self.set_font(self.font_r, "", 11)
        self.set_text_color(50, 50, 60)
        for line in (
            f"Version  {self.version}",
            f"Author   {AUTHOR}",
            f"Series   {SERIES}",
            f"Date     {DATE}",
            "",
            "Extensive reference manual for the bulletproof v2 rewrite.",
            "Covers purpose, installation, command syntax, options,",
            "examples, environment variables, integration, and troubleshooting.",
            "",
            "Location: ~/.local/bin   |   Legacy backups: *.legacy",
        ):
            self.set_x(18)
            self.multi_cell(174, 6, line, align="C")
        self.ln(8)

    def h1(self, text: str) -> None:
        self.ln(4)
        self.set_font(self.font_r, "B", 16)
        self.set_text_color(30, 50, 100)
        self.set_x(18)
        self.multi_cell(174, 9, text)
        self.set_draw_color(80, 120, 200)
        self.set_line_width(0.4)
        self.line(18, self.get_y(), 100, self.get_y())
        self.ln(4)

    def h2(self, text: str) -> None:
        self.ln(3)
        self.set_font(self.font_r, "B", 12)
        self.set_text_color(40, 70, 120)
        self.set_x(18)
        self.multi_cell(174, 7, text)
        self.ln(1)

    def h3(self, text: str) -> None:
        self.ln(2)
        self.set_font(self.font_r, "B", 11)
        self.set_text_color(50, 80, 100)
        self.set_x(18)
        self.multi_cell(174, 6, text)
        self.ln(1)

    def p(self, text: str) -> None:
        self.set_font(self.font_r, "", 10)
        self.set_text_color(30, 30, 35)
        self.set_x(18)
        self.multi_cell(174, 5.2, text)
        self.ln(1.5)

    def bullet(self, text: str) -> None:
        self.set_font(self.font_r, "", 10)
        self.set_text_color(30, 30, 35)
        self.set_x(18)
        # ASCII bullet for core fonts
        self.multi_cell(174, 5.2, f"  -  {text}")
        self.ln(0.3)

    def code_block(self, text: str) -> None:
        self.ln(1)
        self.set_fill_color(245, 246, 250)
        self.set_draw_color(200, 205, 220)
        self.set_font(self.font_mono, "", 8)
        self.set_text_color(20, 30, 50)
        lines = text.rstrip("\n").split("\n")
        # strip non-latin1 for Courier
        safe = []
        for ln in lines:
            safe.append(ln.encode("latin-1", "replace").decode("latin-1"))
        body = "\n".join(safe)
        h = 4.2 * max(1, len(safe)) + 4
        if self.get_y() + h > self.h - 20:
            self.add_page()
        self.set_x(18)
        self.multi_cell(174, 4.2, body, border=1, fill=True)
        self.ln(3)

    def note(self, text: str) -> None:
        self.ln(1)
        self.set_fill_color(255, 250, 235)
        self.set_draw_color(220, 180, 80)
        self.set_font(self.font_r, "I", 9)
        self.set_text_color(80, 60, 20)
        self.set_x(18)
        safe = text.encode("latin-1", "replace").decode("latin-1")
        self.multi_cell(174, 5, f"Note: {safe}", border=1, fill=True)
        self.ln(2)

    def table(self, headers: list[str], rows: list[list[str]], col_w: list[float] | None = None) -> None:
        self.ln(1)
        if col_w is None:
            w = 174 / len(headers)
            col_w = [w] * len(headers)
        # clamp widths to page content width
        total = sum(col_w)
        if abs(total - 174) > 0.5:
            scale = 174 / total
            col_w = [w * scale for w in col_w]

        def _safe(s: str) -> str:
            return s.encode("latin-1", "replace").decode("latin-1")[:90]

        self.set_x(18)
        self.set_font(self.font_r, "B", 8)
        self.set_fill_color(40, 60, 100)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_w[i], 7, _safe(h), border=1, fill=True, align="C")
        self.ln()
        self.set_font(self.font_r, "", 8)
        self.set_text_color(25, 25, 30)
        fill = False
        for row in rows:
            if self.get_y() > self.h - 25:
                self.add_page()
                self.set_x(18)
                self.set_font(self.font_r, "B", 8)
                self.set_fill_color(40, 60, 100)
                self.set_text_color(255, 255, 255)
                for i, h in enumerate(headers):
                    self.cell(col_w[i], 7, _safe(h), border=1, fill=True, align="C")
                self.ln()
                self.set_font(self.font_r, "", 8)
                self.set_text_color(25, 25, 30)
            if fill:
                self.set_fill_color(240, 242, 248)
            else:
                self.set_fill_color(255, 255, 255)
            self.set_x(18)
            for i, cell in enumerate(row):
                self.cell(col_w[i], 6, _safe(cell), border=1, fill=True)
            self.ln()
            fill = not fill
        self.ln(2)


def build_common_front(pdf: ManualPDF, overview: str, deps: list[str], audience: str) -> None:
    pdf.cover()
    pdf.add_page()
    pdf.h1("1. Overview")
    pdf.p(overview)
    pdf.h2("1.1 Audience")
    pdf.p(audience)
    pdf.h2("1.2 Dependencies")
    for d in deps:
        pdf.bullet(d)
    pdf.h2("1.3 Installation location")
    pdf.p(
        "These tools live in ~/.local/bin and are intended to be on your PATH. "
        "Each v2 tool keeps a *.legacy sibling for the previous implementation."
    )
    pdf.code_block(
        "export PATH=\"$HOME/.local/bin:$PATH\"\n"
        "which texta styla folda reada numba\n"
        "texta -v && styla -v && folda -v && reada -v && numba -v"
    )


def build_texta() -> None:
    pdf = ManualPDF("texta", "2.0.0", "Terminal text layout | justify | pad | colour | figlet titles")
    build_common_front(
        pdf,
        "texta is a low-level terminal text formatting utility. It writes strings "
        "(plain, coloured, or Unicode) with left/right/centre justification, "
        "character repetition, edge framing, and optional figlet titles. "
        "Higher-level tools (styla, folda, reada, numba) call texta for layout.",
        [
            "bash (macOS / Unix)",
            "figlet - optional; required only for title mode",
            "tput - optional; used when colour sequences are tput-style",
        ],
        "Shell scripters and authors of other bin tools who need reliable, "
        "width-aware terminal output without hard-coding column math.",
    )

    pdf.h1("2. Quick start")
    pdf.code_block(
        "texta center full \"Hello\"\n"
        "texta left 4 \"indented line\"\n"
        "texta right 2 \"..footer\"\n"
        "texta repeat full \"─\" $'\\033[38;5;51m'\n"
        "texta edges \"│\" \"│\" \" middle content \"\n"
        "texta title slant \"numba\" -centre full $'\\033[38;5;213m'"
    )

    pdf.h1("3. Command-line interface")
    pdf.h2("3.1 Synopsis")
    pdf.code_block("texta <mode> [args...] [options...]")
    pdf.h2("3.2 Modes (current API)")
    pdf.table(
        ["Mode", "Arguments", "Purpose"],
        [
            ["left", "padding  string|file", "Left pad by N columns"],
            ["right", "padding  string|file", "Right-align with pad"],
            ["center", "width|full  string|file", "Centre in width or terminal"],
            ["repeat", "count|full  char  [color]", "Repeat a character/string"],
            ["edges", "left  right  middle", "Left + right rails, middle filled"],
            ["title", "font  text  align  pad  [color]", "Figlet block title"],
        ],
        [28, 55, 91],
    )

    pdf.h2("3.3 Legacy API (still supported)")
    pdf.p(
        "Older callers (musicWizard, albumDir, styla) use argument order "
        "string-first for center/left/right/repeat. texta auto-detects both orders."
    )
    pdf.code_block(
        "# legacy\n"
        "texta center \"title\" 80\n"
        "texta left \"label\" 4\n"
        "texta repeat \"-\" full\n"
        "# current\n"
        "texta center full \"title\"\n"
        "texta left 4 \"label\"\n"
        "texta repeat full \"-\""
    )

    pdf.h2("3.4 Global options")
    pdf.table(
        ["Option", "Effect"],
        [
            ["-n, -nn, ...", "Extra trailing newlines (each -n adds one; default is 1)"],
            ["-inline", "No trailing newline (for embedding in other output)"],
            ["-debug", "Width/clamp diagnostics on stderr"],
            ["-h, --help", "Show help"],
            ["-v, --version", "Show version"],
        ],
        [40, 134],
    )

    pdf.h1("4. Behaviour details")
    pdf.h2("4.1 Terminal width")
    pdf.p(
        "Width defaults to $COLUMNS, then tput cols when stdout is a TTY, "
        "else 80. The full keyword uses this width. Off-TTY, tput is not called "
        "to avoid hangs."
    )
    pdf.h2("4.2 ANSI and display width")
    pdf.p(
        "ANSI CSI/OSC sequences are stripped for width measurement so coloured "
        "strings still centre correctly. Visible width is code-point based under UTF-8."
    )
    pdf.h2("4.3 Colour arguments")
    pdf.bullet("Raw ANSI: $'\\033[31m' or $'\\033[38;5;213m'")
    pdf.bullet("tput-style tokens: setaf 1, bold, smul, sgr0")
    pdf.h2("4.4 File vs string sources")
    pdf.p(
        "Arguments that look like paths (contain / or ./ or ../) and exist as "
        "readable files are slurped as content. Bare words like track01.mp3 in "
        "the CWD are treated as literal text, not files."
    )
    pdf.h2("4.5 Title mode")
    pdf.p(
        "Requires figlet. Alignment is -left, -right, or -centre/-center with "
        "padding number or full. Font must exist on the system (figlet -I2)."
    )

    pdf.h1("5. Examples")
    pdf.h3("Banner rule")
    pdf.code_block("texta repeat full \"═\" $'\\033[38;5;213m'")
    pdf.h3("Key / value panel row")
    pdf.code_block(
        "C=$'\\033[38;5;45m'; N=$'\\033[0m'\n"
        "texta edges \"${C}│${N}\" \"${C}│${N}\" \" input  hello \""
    )
    pdf.h3("Figlet program name")
    pdf.code_block("texta title slant \"numba\" -centre full $'\\033[1m\\033[38;5;213m'")
    pdf.h3("Scripting with -inline")
    pdf.code_block(
        "texta left 2 $'\\033[38;5;219mchoice:\\033[0m ' -inline\n"
        "read -r choice"
    )

    pdf.h1("6. Integration")
    pdf.p(
        "styla wraps texta for titles, borders, and spacing. folda, reada, and "
        "numba call texta directly for left/right/center/edges/repeat. Prefer "
        "texta for atomic layout primitives; prefer styla for semantic headings."
    )

    pdf.h1("7. Troubleshooting")
    pdf.bullet("tr: Illegal byte sequence - texta forces safe locale handling; callers should still use LC_ALL=C for raw tr on binary.")
    pdf.bullet("Title mode dies - install figlet or avoid title mode.")
    pdf.bullet("Colours missing off-TTY - pass raw ANSI; tput may no-op when not a terminal.")
    pdf.bullet("String truncated visually - content longer than width clamps padding to 0; use -debug.")


    pdf.h1("9. Cookbook recipes")
    pdf.h3("Coloured full-width rule")
    pdf.code_block("texta repeat full \"-\" $'\\033[38;5;51m'")
    pdf.h3("Footer right brand")
    pdf.code_block("texta right 2 $'\\033[38;5;245m..mytool 1.0\\033[0m'")
    pdf.h3("Two-column feel with edges")
    pdf.code_block(
        "L=$'\\033[38;5;45m|\\033[0m'\n"
        "texta edges \"$L\" \"$L\" \" left label     right value \""
    )
    pdf.h3("Read file content as source")
    pdf.code_block("texta center full ./banner.txt")
    pdf.h1("10. API notes for embedders")
    pdf.p(
        "When calling texta from scripts, prefer the current mode-first API. "
        "Pass -inline when the next token is a prompt or when composing a single "
        "physical line. Always quote colour sequences. Exit status is non-zero on "
        "usage errors; successful layout returns 0 even if content is empty."
    )
    pdf.p(
        "Width measurement strips ANSI so multi-colour strings remain centred. "
        "If you pre-pad strings yourself, disable double padding by using left 0."
    )

    pdf.h1("11. Version history")
    pdf.bullet("2.0.0 - Bulletproof rewrite: dual API, safe width, ANSI-aware width, path-like file detection, title via figlet.")
    pdf.bullet("Legacy - texta.legacy retained for rollback.")

    out = OUT_DIR / "texta-manual.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def build_styla() -> None:
    pdf = ManualPDF("styla", "2.0.0", "Semantic terminal styling | titles | borders | spacing on texta")
    build_common_front(
        pdf,
        "styla is a higher-level styling layer built on texta. It provides "
        "figlet title levels (program through h5), full-width and centred "
        "inner borders, and spacing helpers so scripts share a consistent look.",
        [
            "texta (required - same directory or PATH)",
            "figlet (optional - block titles; plain centred text if missing)",
        ],
        "Authors of interactive CLIs who want shared visual language without "
        "re-implementing figlet font selection and border rules.",
    )

    pdf.h1("2. Quick start")
    pdf.code_block(
        "styla title program \"numba\" $'\\033[38;5;213m'\n"
        "styla title main \"Analysis\" $'\\033[38;5;51m'\n"
        "styla title h3 \"Ordinal\" $'\\033[38;5;46m'\n"
        "styla title line \"letter | number | root\" $'\\033[38;5;245m'\n"
        "styla border full \"═\" $'\\033[38;5;208m'\n"
        "styla border inner 40 \"─\" $'\\033[38;5;110m'\n"
        "styla space 4"
    )

    pdf.h1("3. Commands")
    pdf.h2("3.1 title")
    pdf.code_block(
        "styla title <level> <text> [color] [newline_marker]\n"
        "styla title line <text> [color] [newline_marker]"
    )
    pdf.table(
        ["Level", "Role", "Figlet font preference"],
        [
            ["program", "App banner", "larry3d -> slant -> big -> standard"],
            ["main", "Section banner", "slant / big"],
            ["main_found", "Success state", "as main (green default)"],
            ["main_missing", "Missing state", "as main (red default)"],
            ["h1 ... h5", "Descending heads", "smslant / cyber* / small"],
            ["line", "Single centred line", "no figlet"],
        ],
        [32, 40, 102],
    )
    pdf.p(
        "If figlet is absent, text is centred in colour with a soft hint to "
        "install figlet. Font pick tries each candidate until figlet accepts it."
    )

    pdf.h2("3.2 border")
    pdf.code_block(
        "styla border full <char> [color] [nl]\n"
        "styla border inner <length> <char> [color] [nl]"
    )
    pdf.bullet("full - repeat character across terminal width via texta repeat full")
    pdf.bullet("inner - fixed length segment, centred on the line")

    pdf.h2("3.3 space")
    pdf.code_block("styla space <count>")
    pdf.p("Emits count spaces with -inline semantics (for embedding).")

    pdf.h1("4. Colour & environment")
    pdf.bullet("Colour may be raw ANSI from tput setaf N or explicit CSI.")
    pdf.bullet("STYLA_FORCE_COLOR=1 forces colour sequences even when stdout is not a TTY.")
    pdf.bullet("Semantic defaults: found -> green, missing -> red, else cyan-ish default.")
    pdf.note(
        "Callers such as numba set STYLA_FORCE_COLOR in lockstep with their own "
        "colour gate so styla does not paint default blue while the parent is monochrome."
    )

    pdf.h1("5. Integration patterns")
    pdf.h3("Program frame")
    pdf.code_block(
        "styla border full \"═\" \"$C_TITLE\"\n"
        "styla title program \"myapp\" \"$C_TITLE\"\n"
        "styla title line \"subtitle\" \"$C_MUTE\"\n"
        "styla border full \"═\" \"$C_ACCENT\""
    )
    pdf.h3("Section + body")
    pdf.code_block(
        "styla title h2 \"Menu\" \"$C_ACCENT\"\n"
        "styla border inner 32 \"|\" \"$C_MUTE\"\n"
        "texta left 2 \"[1] run\""
    )

    pdf.h1("6. Troubleshooting")
    pdf.bullet("Empty figlet for digits - some decorative fonts omit numerals; use slant/big/standard via texta title.")
    pdf.bullet("Missing texta - styla exits with error; install texta beside styla or on PATH.")
    pdf.bullet("Double colour resets - styla resets attributes at exit when TTY; fine for one-shot calls.")


    pdf.h1("8. Title level decision guide")
    pdf.bullet("program - once per invocation, app identity")
    pdf.bullet("main / h1 - major modes (Root, Alphabets, Menu)")
    pdf.bullet("h2/h3 - subsections and cipher names")
    pdf.bullet("h4/h5 - dense lists (many items)")
    pdf.bullet("line - labels that must not dominate vertically")
    pdf.h1("9. Colour recipes")
    pdf.code_block(
        "PINK=$'\\033[38;5;213m'\n"
        "ORANGE=$'\\033[38;5;208m'\n"
        "GREEN=$'\\033[38;5;46m'\n"
        "styla border full \"=\" \"$PINK\"\n"
        "styla title program \"app\" \"$PINK\"\n"
        "styla border full \"=\" \"$ORANGE\"\n"
        "styla title h3 \"OK\" \"$GREEN\""
    )
    pdf.h1("10. FAQ")
    pdf.h3("Why does styla need texta?")
    pdf.p("All geometry (centre, repeat, edges) is delegated to texta for one implementation of width math.")
    pdf.h3("Can I use styla in CI logs?")
    pdf.p("Yes, but figlet banners are tall. Prefer title line or set RAW-like calling patterns in parents.")

    pdf.h1("11. Version history")
    pdf.bullet("2.0.0 - Rewrite paired with texta 2.x: levels program-h5, border full/inner, space.")
    pdf.bullet("Legacy - styla.legacy retained.")

    out = OUT_DIR / "styla-manual.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def build_folda() -> None:
    pdf = ManualPDF("folda", "2.0.0", "Media folder inspector & fixer | audio library conventions")
    build_common_front(
        pdf,
        "folda inspects the current working directory as a media (especially audio) "
        "release folder. It reports metadata, cover art, folder icon, and naming "
        "status, and can apply fixes: build _metadata.txt from ffprobe, normalise "
        "cover filenames, set Finder icons, and rename folders from metadata.",
        [
            "texta (required)",
            "styla (optional - titles)",
            "fileicon (optional - macOS folder icons)",
            "ffprobe (optional - metadata extraction)",
        ],
        "Users maintaining a local audio/image/text/video library with consistent "
        "folder naming and cover conventions on macOS.",
    )

    pdf.h1("2. Quick start")
    pdf.code_block(
        "cd \"/Volumes/audio/audio_library/Artist _ 2020 _ Album _ Album\"\n"
        "folda            # status report\n"
        "folda fix        # apply safe fixes for this folder"
    )

    pdf.h1("3. Commands")
    pdf.table(
        ["Command", "Description"],
        [
            ["folda", "Status report for $PWD (level detection, checks)"],
            ["folda fix", "Create/update metadata, cover name, icon, folder name"],
            ["folda -h", "Help"],
            ["folda -v", "Version and dependency paths"],
        ],
        [40, 134],
    )

    pdf.h1("4. Library conventions")
    pdf.h2("4.1 Release folder name")
    pdf.code_block("Artist _ Year _ Work _ Type")
    pdf.p(
        "Example:  Radiohead _ 1997 _ OK Computer _ Album\n"
        "Separators are space-underscore-space. Type is a release class "
        "(Album, EP, Single, Compilation, ...)."
    )
    pdf.h2("4.2 Cover art")
    pdf.bullet("Preferred: _cover.jpg (also .jpeg / .png)")
    pdf.bullet("Accepted for rename: cover.jpg -> _cover.jpg during folda fix")
    pdf.h2("4.3 Metadata")
    pdf.bullet("_metadata.txt - key/value lines produced or refreshed from ffprobe")
    pdf.bullet("Used to validate and rebuild the folder name")
    pdf.h2("4.4 Library roots (environment)")
    pdf.table(
        ["Variable", "Default role"],
        [
            ["FOLDA_AUDIO_LIBRARY", "Audio library root path"],
            ["FOLDA_IMAGE_LIBRARY", "Image library root"],
            ["FOLDA_TEXT_LIBRARY", "Text library root"],
            ["FOLDA_VIDEO_LIBRARY", "Video library root"],
            ["FOLDA_FORCE_COLOR", "Force colour off-TTY when set to 1"],
        ],
        [50, 124],
    )
    pdf.p(
        "folda detects which library tree you are in and sets the UI level "
        "(library / artist / type / release) accordingly."
    )

    pdf.h1("5. Status report fields")
    pdf.bullet("Environment label - library kind and depth")
    pdf.bullet("metadata file - presence of _metadata.txt")
    pdf.bullet("cover file - YES / RENAME / NO")
    pdf.bullet("folder icon - whether a custom icon is applied")
    pdf.bullet("folder name - matches metadata-derived target or not")

    pdf.h1("6. folda fix behaviour")
    pdf.p("When you run folda fix, the tool applies non-interactive fixes appropriate to the folder:")
    pdf.bullet("Generate or refresh _metadata.txt from audio tags via ffprobe when available")
    pdf.bullet("Rename cover.jpg -> _cover.jpg when needed")
    pdf.bullet("Apply folder icon from cover using fileicon when installed")
    pdf.bullet("Rename the folder to the canonical Artist _ Year _ Work _ Type form when metadata is sufficient")
    pdf.note(
        "Always review status with bare folda before fix in shared libraries. "
        "Renames affect the current directory name; run from inside the release folder."
    )

    pdf.h1("7. Examples")
    pdf.code_block(
        "# Inspect a release\n"
        "cd \"$FOLDA_AUDIO_LIBRARY/Artist _ 2018 _ Title _ Album\"\n"
        "folda\n\n"
        "# Fix cover + metadata + icon\n"
        "folda fix\n\n"
        "# Override library roots\n"
        "export FOLDA_AUDIO_LIBRARY=\"/Volumes/Media/Music\"\n"
        "folda"
    )

    pdf.h1("8. Integration")
    pdf.p(
        "Uses texta/styla for presentation. Complements albumDir / musicWizard "
        "workflows. Does not replace videoFolder (video library organiser)."
    )

    pdf.h1("9. Troubleshooting")
    pdf.bullet("ffprobe missing - metadata generation is skipped or limited")
    pdf.bullet("fileicon missing - icon step skipped")
    pdf.bullet("Wrong level label - confirm PWD is under a configured library root")
    pdf.bullet("Name not fixed - ensure tags contain artist, year, title, type")


    pdf.h1("11. Operational checklist")
    pdf.bullet("1. cd into the release folder (not the library root)")
    pdf.bullet("2. Run folda and read YES/NO/RENAME lines")
    pdf.bullet("3. Ensure audio files are present if you need ffprobe metadata")
    pdf.bullet("4. Place or confirm cover art")
    pdf.bullet("5. Run folda fix")
    pdf.bullet("6. Run folda again to confirm green/YES status")
    pdf.h1("12. Naming edge cases")
    pdf.bullet("Artists with underscores in the name - prefer avoiding extra _ separators")
    pdf.bullet("Missing year tag - folder rename may be skipped")
    pdf.bullet("Various Type strings - keep a small controlled vocabulary (Album, EP, Single)")
    pdf.h1("13. FAQ")
    pdf.h3("Does folda touch files outside PWD?")
    pdf.p("No. Status and fixes apply to the current directory only.")
    pdf.h3("Can I use folda on Linux?")
    pdf.p("Core checks work; fileicon is macOS-specific and will be skipped if absent.")

    pdf.h1("14. Version history")
    pdf.bullet("2.0.0 - Bulletproof rewrite on texta/styla 2.x; legacy as folda.legacy")

    out = OUT_DIR / "folda-manual.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def build_reada() -> None:
    pdf = ManualPDF("reada", "2.1.0", "Pretty file reader | grep | ranges | info")
    build_common_front(
        pdf,
        "reada reads text files with optional colour framing via texta/styla. "
        "It supports head/tail/grep/line ranges/info for everyday files, plus "
        "a literature mode for field- or line-oriented search.",
        [
            "texta / styla (optional - pretty layout)",
            "bash; standard Unix filters (grep, file, stat)",
        ],
        "Anyone reading logs, notes, or configs in the terminal who wants a "
        "light pretty-printer integrated with the ortha-tools suite.",
    )

    pdf.h1("2. Quick start")
    pdf.code_block(
        "reada notes.txt\n"
        "reada head app.log 50\n"
        "reada tail app.log 100\n"
        "reada grep app.log ERROR\n"
        "reada lines app.log 200 250\n"
        "reada info app.log\n"
        "reada file longfile.md -N -w"
    )

    pdf.h1("3. Commands")
    pdf.table(
        ["Command", "Arguments", "Purpose"],
        [
            ["reada <file>", "[options]", "Pretty-read entire file"],
            ["reada file", "path [options]", "Explicit file mode"],
            ["reada head", "path [n]", "First n lines (default 20)"],
            ["reada tail", "path [n]", "Last n lines"],
            ["reada grep", "path pattern", "Show matching lines (coloured)"],
            ["reada lines", "path start [end]", "1-based inclusive range"],
            ["reada info", "path", "Size, lines, type, mtime"],
            ["reada literature", "path [field] [val]", "Field-oriented or full-line search"],
        ],
        [36, 48, 90],
    )

    pdf.h1("4. File options")
    pdf.table(
        ["Option", "Meaning"],
        [
            ["-n N", "Max lines to show in file mode"],
            ["-N, --numbers", "Prefix line numbers"],
            ["-w, --wrap", "Wrap long lines to terminal width"],
            ["-r, --raw", "No colour / framing"],
            ["--title STR", "Custom header title"],
        ],
        [40, 134],
    )

    pdf.h1("5. Environment")
    pdf.bullet("READA_FORCE_COLOR=1 - force colour off-TTY")

    pdf.h1("6. Output model")
    pdf.p(
        "Pretty mode draws a header (styla title line or texta center), body "
        "lines via texta left, and a small footer. Binary/non-text files are "
        "detected and refused for full read with a short explanation."
    )

    pdf.h1("7. Examples")
    pdf.h3("Numbered wrap of a markdown file")
    pdf.code_block("reada file README.md -N -w -n 100")
    pdf.h3("Hunt errors in a log")
    pdf.code_block("reada grep /var/log/system.log \"error|fail\"")
    pdf.h3("Slice a region")
    pdf.code_block("reada lines data.csv 1 20 --title \"CSV head\"")

    pdf.h1("8. Integration")
    pdf.p(
        "Works with texta/styla. For gematria rewrite of file words, use numba "
        "--cipher (not reada). reada focuses on viewing and searching text files."
    )

    pdf.h1("9. Troubleshooting")
    pdf.bullet("Unknown command or file - path must exist, or use a known subcommand")
    pdf.bullet("Binary file - reada refuses full dump; use a hex tool")

    pdf.h1("10. Performance tips")
    pdf.bullet("Use -n N when sampling huge logs")
    pdf.bullet("Prefer grep mode over full file read for sparse matches")
    pdf.bullet("Raw mode (-r) is faster and cleaner for piping to other tools")
    pdf.h1("11. Scripting patterns")
    pdf.code_block(
        "# Count grepped hits (body only, raw)\n"
        "reada grep app.log ERROR -r | wc -l\n\n"
        "# Extract a slice to a file\n"
        "reada lines data.csv 2 100 -r > sample.csv"
    )
    pdf.h1("12. FAQ")
    pdf.h3("How is reada different from less/bat?")
    pdf.p(
        "reada is a small, dependency-light pretty printer integrated with the "
        "ortha-tools suite (texta/styla), not a full pager."
    )
    pdf.h3("Can I page output?")
    pdf.p("Pipe to less -R to preserve colours: reada file.txt | less -R")

    pdf.h1("13. Version history")
    pdf.bullet("2.1.0 - Public clean-up: general file reader only")
    pdf.bullet("2.0.0 - General file reader rewrite")

    out = OUT_DIR / "reada-manual.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def build_numba() -> None:
    pdf = ManualPDF(
        "numba",
        "2.4.0",
        "English gematria | public-standard ciphers | figlet UI | file rewrite",
    )
    build_common_front(
        pdf,
        "numba computes letter-number cipher values (English gematria) and digital "
        "roots for words and phrases. v2.4 includes a rainbow figlet UI on texta/styla, "
        "thirteen public-standard ciphers, and a rewrite mode that replaces every word "
        "in a text file with its cipher digital root while preserving formatting.",
        [
            "texta / styla (optional - layout & figlet titles)",
            "figlet (optional - block letters for titles, words, roots)",
            "bash 4+ associative arrays",
        ],
        "Writers exploring gematria, scripters mapping text to numbers, and anyone "
        "who wants a beautiful terminal numerology tool aligned with public calculators "
        "(Gematrinator / Omni / Gematrix style maps).",
    )

    pdf.h1("2. Methodology (public standards)")
    pdf.bullet("Letters a-z only after clean; case-insensitive; punctuation ignored for scoring")
    pdf.bullet("Phrase/word value = additive sum of letter values")
    pdf.bullet("Digital root = repeated digit sum until 1-9 (or 0)")
    pdf.bullet("Transliteration via iconv ASCII//TRANSLIT when available")
    pdf.p(
        "Maps match common English calculators: Ordinal, Full Reduction (Pythagorean), "
        "Reverse, Reverse Reduction, English Sumerian (x6), Reverse Sumerian, "
        "Latin/Jewish (Agrippa), English Extended/Standard, Chaldean, Satanic, "
        "Primes, Trigonal, Squares."
    )

    pdf.h1("3. Quick start")
    pdf.code_block(
        "numba \"Seph Ortha\"              # classic four ciphers, figlet UI\n"
        "numba --all \"Seph Ortha\"         # all 13 ciphers\n"
        "numba word hello ordinal\n"
        "numba word hi jewish\n"
        "numba alphabets\n"
        "numba root 999\n"
        "numba --cipher ordinal poem.txt  # rewrite words -> digital roots\n"
        "numba -q word hello ordinal      # print 52 only"
    )

    pdf.h1("4. Interactive & analysis commands")
    pdf.table(
        ["Command", "Description"],
        [
            ["numba", "Interactive menu (classic / full / alphabets / root)"],
            ["numba \"phrase\"", "Analyse with classic four"],
            ["numba --all \"phrase\"", "Analyse with full suite"],
            ["numba word TEXT [cipher]", "One phrase; optional single cipher"],
            ["numba file path [cipher]", "Each non-comment line analysed"],
            ["numba alphabets", "Print all cipher letter tables"],
            ["numba root N", "Digital root chain for a number"],
            ["numba digital_root english ...", "Legacy-compatible API"],
        ],
        [55, 119],
    )

    pdf.h1("5. Cipher catalogue")
    pdf.h2("5.1 Classic four (default display)")
    pdf.table(
        ["Name", "Mapping"],
        [
            ["ordinal", "A=1 ... Z=26 (Simple / English Ordinal)"],
            ["reduction", "Pythagorean 1-9 cycles (full reduction)"],
            ["reverse", "Z=1 ... A=26"],
            ["reverse_reduction", "Reverse map folded to 1-9"],
        ],
        [40, 134],
    )
    pdf.h2("5.2 Extended suite (--all / full)")
    pdf.table(
        ["Name", "Mapping"],
        [
            ["sumerian", "Ordinal x 6 (A=6 ... Z=156)"],
            ["reverse_sumerian", "Reverse x 6"],
            ["jewish", "Latin/Agrippa ones/tens/hundreds; J=600 V=700 W=900"],
            ["standard", "Extended: 1-9, 10-90, 100-800"],
            ["chaldean", "Classic 1-8 vibration chart (no letter is 9)"],
            ["satanic", "A=36 ... Z=61 (ordinal+35)"],
            ["primes", "nth prime (A=2 ... Z=101)"],
            ["trigonal", "n(n+1)/2"],
            ["squares", "n²"],
        ],
        [40, 134],
    )
    pdf.p(
        "Aliases include: simple->ordinal, pythagorean->reduction, latin->jewish, "
        "extended->standard, full->all ciphers, classic->classic four."
    )
    pdf.h2("5.3 Known verification values")
    pdf.table(
        ["Input", "Cipher", "Value"],
        [
            ["hello", "ordinal", "52"],
            ["Internet", "jewish", "379"],
            ["strawberries", "sumerian", "942"],
            ["satanic gematria", "satanic", "666"],
            ["gematria", "ordinal", "74"],
        ],
        [45, 40, 40],
    )

    pdf.h1("6. Presentation (v2 UI)")
    pdf.bullet("Program banner - styla title program (hot pink figlet)")
    pdf.bullet("Input phrase & each word - figlet (gold/yellow)")
    pdf.bullet("Cipher titles - figlet with per-cipher rainbow accent")
    pdf.bullet("Cipher descriptions - centred muted text")
    pdf.bullet("Letter/value grids - alternating bold yellow / green cells")
    pdf.bullet("Digital root answer - large figlet digit (green)")
    pdf.bullet("Panel rails via texta edges; borders via styla border full/inner")
    pdf.h2("6.1 Colour policy")
    pdf.p(
        "Colour is ON when stdout is a TTY by default. NUMBA_FORCE_COLOR=1 forces "
        "on (even with ambient NO_COLOR from IDEs). NUMBA_FORCE_COLOR=0 or -r "
        "disables. Palette is cached once so command substitution does not clear colours."
    )

    pdf.h1("7. Rewrite mode (words -> numbers)")
    pdf.h2("7.1 Purpose")
    pdf.p(
        "Transform a text file (or stdin) by replacing every alphabetic word with "
        "its cipher value while keeping whitespace, punctuation, quotes, and digits."
    )
    pdf.h2("7.2 Synopsis")
    pdf.code_block(
        "numba --cipher <SPEC> <file>\n"
        "numba -c <SPEC> <file>\n"
        "numba --cipher <file>              # default SPEC=ordinal\n"
        "numba rewrite -c jewish story.txt\n"
        "printf 'hello world\\n' | numba --cipher ordinal -"
    )
    pdf.h2("7.3 SPEC")
    pdf.bullet("Single: ordinal, jewish, satanic, ...")
    pdf.bullet("classic - four classic ciphers; values joined with |")
    pdf.bullet("full - all thirteen ciphers")
    pdf.bullet("Comma list: ordinal,reduction,jewish")
    pdf.h2("7.4 --value")
    pdf.table(
        ["Mode", "Example for hello / ordinal"],
        [
            ["root (default)", "7  (digital root of 52)"],
            ["total", "52"],
            ["both", "52(7)"],
        ],
        [40, 134],
    )
    pdf.h2("7.5 Formatting rules")
    pdf.bullet("Word tokens: letters with optional internal apostrophes (don't)")
    pdf.bullet("Non-words copied verbatim (spaces, em dashes, numbers like 1927)")
    pdf.bullet("Meta line on stderr: numba rewrite | cipher=... | value=...")
    pdf.bullet("Stdout is pure transformed text - safe to redirect to a new file")
    pdf.h3("Example")
    pdf.code_block(
        "# input\n"
        "Hello, world!\n"
        "  don't stop: \"YES\" / no.\n\n"
        "# numba --cipher ordinal file.txt\n"
        "7, 9!\n"
        "  8 7: \"4\" / 2."
    )
    pdf.code_block(
        "numba --cipher classic poem.txt > poem.roots.txt\n"
        "numba --cipher ordinal --value total chapter.txt"
    )

    pdf.h1("8. Quiet & raw modes")
    pdf.bullet("-q / --quiet - print only the total (requires a single cipher); implies raw")
    pdf.bullet("-r / --raw - no colour, no figlet chrome; structured plain text")
    pdf.code_block(
        "numba -q word metropolis ordinal\n"
        "numba -q root 999\n"
        "numba -r word hi ordinal"
    )

    pdf.h1("9. Options reference")
    pdf.table(
        ["Option", "Meaning"],
        [
            ["-a, --all", "Full cipher suite in analysis mode"],
            ["-c, --cipher SPEC", "Enable rewrite mode with cipher SPEC"],
            ["--value root|total|both", "Rewrite numeric form (default root)"],
            ["-r, --raw", "Plain framing"],
            ["-q, --quiet", "Single number only"],
            ["-h, --help", "Help"],
            ["-v, --version", "Version + dependency paths + colour status"],
        ],
        [50, 124],
    )

    pdf.h1("10. Environment")
    pdf.table(
        ["Variable", "Effect"],
        [
            ["NUMBA_FORCE_COLOR=1", "Force full colour even off-TTY / with NO_COLOR"],
            ["NUMBA_FORCE_COLOR=0", "Force monochrome"],
            ["STYLA_FORCE_COLOR", "Set by numba in lockstep with colour gate"],
            ["NO_COLOR / FORCE_COLOR", "Ignored on interactive TTY (IDE-friendly)"],
        ],
        [50, 124],
    )

    pdf.h1("11. Integration")
    pdf.p(
        "numba depends on texta and styla for presentation but remains usable "
        "without them (plain fallbacks). Rewrite mode is filter-friendly for "
        "pipelines and does not require reada."
    )
    pdf.code_block(
        "numba --cipher ordinal draft.txt | tee draft.roots.txt\n"
        "for c in ordinal jewish satanic; do\n"
        "  numba --cipher \"$c\" myth.txt > \"myth.$c.txt\"\n"
        "done"
    )

    pdf.h1("12. Troubleshooting")
    pdf.bullet("Only blue UI - fixed in 2.2.x+; update numba; avoid empty colour init in $()")
    pdf.bullet("Need NUMBA_FORCE_COLOR for colours - fixed for TTY in 2.2.4; still use FORCE in pipes")
    pdf.bullet("Empty figlet digit - roots use slant/big fonts that include numerals")
    pdf.bullet("Unknown cipher - run numba alphabets; check aliases")
    pdf.bullet("Rewrite Unknown option: - - use numba 2.4+ which accepts - as stdin path")
    pdf.bullet("don't split into two numbers - 2.4+ keeps internal apostrophes in tokens")

    pdf.h1("13. Version history")
    pdf.bullet("2.0.0 - Bulletproof rewrite; classic four; texta/styla UI")
    pdf.bullet("2.1.x - Extended public-standard ciphers; --all suite")
    pdf.bullet("2.2.x - Full texta/styla beauty; multi-hue palette; colour init fixes")
    pdf.bullet("2.3.0 - Figlet for cipher titles, input words, digital roots; centred descriptions")
    pdf.bullet("2.4.0 - Rewrite mode: --cipher file -> words to roots/totals")
    pdf.bullet("Legacy - numba.legacy retained")

    pdf.h1("14. Quick reference card")
    pdf.code_block(
        "numba \"phrase\"                 classic analysis\n"
        "numba --all \"phrase\"            full analysis\n"
        "numba word X cipher             one cipher\n"
        "numba alphabets                 tables\n"
        "numba root N                    digital root\n"
        "numba -c ordinal file.txt       rewrite roots\n"
        "numba -c classic --value both f rewrite multi\n"
        "numba -q word X ordinal         scripting total"
    )


    pdf.h1("15. Cipher math appendix")
    pdf.h3("Ordinal total for a word")
    pdf.p(
        "For each letter, take its position in the alphabet (A=1). Sum all positions. "
        "Example: hi => H=8, I=9 => 17 => digital root 8."
    )
    pdf.h3("Reduction")
    pdf.p(
        "Equivalent to the digital root of the ordinal value of each letter "
        "(with 9 remaining 9). Implemented as three 1-9 cycles across A-Z."
    )
    pdf.h3("Sumerian")
    pdf.p("Multiply each ordinal by 6 before summing (A=6 ... Z=156).")
    pdf.h3("Jewish / Latin (Agrippa-style)")
    pdf.p(
        "A-I = 1-9; J=600; K-S = 10..90; T=100; U=200; V=700; W=900; X=300; Y=400; Z=500. "
        "Verified: Internet = 379."
    )
    pdf.h3("Satanic")
    pdf.p("A=36 ... Z=61. The phrase satanic gematria totals 666 in this cipher.")
    pdf.h1("16. Rewrite pipeline design")
    pdf.bullet("Tokeniser: [A-Za-z]+(?:'[A-Za-z]+)* for words; everything else is filler")
    pdf.bullet("Per cipher: build_cipher -> score_word -> digital_root or total")
    pdf.bullet("Multi-cipher join character: middle-dot style separator (ASCII in output as · when terminal allows; implementation uses the tool's REWRITE_SEP)")
    pdf.bullet("Stderr meta never mixes into redirected files")
    pdf.h1("17. FAQ")
    pdf.h3("Why does analysis open with a large pink banner?")
    pdf.p("styla title program is the shared brand frame for interactive tools in this bin.")
    pdf.h3("Can I analyse one cipher without the UI?")
    pdf.p("Yes: numba -q word hello ordinal prints only 52.")
    pdf.h3("How do I map a whole book?")
    pdf.p("numba --cipher ordinal book.txt > book.roots.txt  (may take a moment on large files).")
    pdf.h3("Is rewrite destructive?")
    pdf.p("No. It only writes to stdout. Overwrite only if you redirect onto the same path intentionally.")

    out = OUT_DIR / "numba-manual.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def build_index() -> None:
    """Short index PDF listing all manuals."""
    pdf = ManualPDF("v2-tools", "2.x", "Index of extensive manuals for local bin v2 commands")
    pdf.cover()
    pdf.add_page()
    pdf.h1("Manual set")
    pdf.p(
        "This directory contains extensive PDF user manuals for the bulletproof "
        "v2 rewrites of Seph Ortha's local bin tools."
    )
    pdf.table(
        ["Manual file", "Tool", "Version", "Focus"],
        [
            ["texta-manual.pdf", "texta", "2.0.0", "Layout primitives"],
            ["styla-manual.pdf", "styla", "2.0.0", "Titles & borders"],
            ["folda-manual.pdf", "folda", "2.0.0", "Media folders"],
            ["reada-manual.pdf", "reada", "2.0.0", "File reading"],
            ["numba-manual.pdf", "numba", "2.4.0", "Gematria & rewrite"],
        ],
        [48, 28, 28, 70],
    )
    pdf.h2("Open on macOS")
    pdf.code_block(
        "cd ~/.local/bin/manuals\n"
        "open texta-manual.pdf\n"
        "open styla-manual.pdf\n"
        "open folda-manual.pdf\n"
        "open reada-manual.pdf\n"
        "open numba-manual.pdf\n"
        "open v2-tools-index.pdf"
    )
    pdf.h2("Regenerate")
    pdf.code_block("python3 ~/.local/bin/manuals/generate_manuals.py")
    pdf.p(f"Generated {DATE} by generate_manuals.py | Author {AUTHOR}")

    out = OUT_DIR / "v2-tools-index.pdf"
    pdf.alias_nb_pages()
    pdf.output(str(out))
    print("wrote", out)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_texta()
    build_styla()
    build_folda()
    build_reada()
    build_numba()
    build_index()
    print("\nAll manuals in", OUT_DIR)


if __name__ == "__main__":
    main()
