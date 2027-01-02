"""Convert GitHub Document Matters (GDM) alerts to MkDocs Material admonitions.

Example:
    > [!NOTE]
    > Baris satu
    > Baris dua

    becomes:

    !!! note "Catatan"
        Baris satu
        Baris dua

Line structure inside the body is preserved verbatim: a single newline stays a
single newline, and a blank line (including the `> ` separator right after the
header) stays a blank line. By default blank lines are indented with 4 spaces;
pass `--empty-blank-lines` to emit truly empty lines instead.
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

# Mapping terms
MAPPING = {
    "NOTE": ("note", "Catatan"),
    "TIP": ("tip", "Tips"),
    "IMPORTANT": ("important", "Penting"),
    "WARNING": ("warning", "Peringatan"),
    "CAUTION": ("caution", "Waspada"),
    "DANGER": ("danger", "Bahaya"),
    "INFO": ("info", "Informasi"),
    "SUCCESS": ("success", "Berhasil"),
    "QUESTION": ("question", "Pertanyaan"),
    "FAILURE": ("failure", "_Failure_"),
    "ERROR": ("failure", "_Error_"),
    "BUG": ("bug", "_Bug_"),
    "EXAMPLE": ("example", "Contoh"),
    "ABSTRACT": ("abstract", "Ringkasan"),
    "SUMMARY": ("abstract", "Ringkasan"),
    "QUOTE": ("quote", "Kutipan"),
    # Custom
    "FORMAT": ("format", "Format"),
    "SYNTAX": ("syntax", "Sintaks"),
    "DEFAULT-SETTINGS": ("default-settings", "Pengaturan Bawaan"),
    "REQUIREMENTS": ("requirements", "Persyaratan"),
    "WRITERS-OPINION": ("writers-opinion", "Opini Penulis"),
    "OPINION": ("writers-opinion", "Opini Penulis"),
}


INDENT = "    "
HEADER_RE = re.compile(
    r"^(?P<indent> {0,3})> \[!(?P<type>[A-Za-z0-9_-]+)\](?P<title>[^\n]*)$"
)
QUOTE_RE = re.compile(r"^ {0,3}> ?")
FENCE_RE = re.compile(r"^(?P<indent> {0,3})(?P<fence>`{3,}|~{3,})")
HEADING_RE = re.compile(r"^ {0,3}#{1,6}(?: |\t|$)")
DETAILS_OPEN_RE = re.compile(
    r"^(?P<indent>[ \t]*)<details\b(?P<attrs>[^>]*)>[ \t]*(?P<rest>.*)$", re.IGNORECASE
)
DETAILS_TAG_RE = re.compile(r"</?details\b[^>]*>", re.IGNORECASE)
SUMMARY_RE = re.compile(
    r"^<summary\b[^>]*>(?P<title>.*?)</summary>[ \t]*(?P<rest>.*)$", re.IGNORECASE
)


def normalize_type(raw_type: str) -> tuple[str, str]:
    key = raw_type.upper().replace("_", "-")
    if key in MAPPING:
        return MAPPING[key]
    return key.lower(), raw_type.replace("_", " ").title()


def sanitize_title(title: str) -> str:
    """Python-Markdown's admonition title regex has no escape for double quotes.

    Replace `"` with `'` so the title cannot break `!!! type "Title"`.
    """
    return title.strip().replace('"', "'")


def strip_quote_prefix(line: str) -> str:
    m = QUOTE_RE.match(line)
    return line[m.end():] if m else line


def is_blank(line: str) -> bool:
    return not line.strip()


def is_fence_delimiter(line: str) -> re.Match[str] | None:
    return FENCE_RE.match(line)


def fence_closes(open_match: re.Match[str], line: str) -> bool:
    m = FENCE_RE.match(line)
    if not m:
        return False
    opening = open_match.group("fence")
    closing = m.group("fence")
    if m.group("indent") != open_match.group("indent"):
        return False
    if closing[0] != opening[0] or len(closing) < len(opening):
        return False
    # Backtick fences cannot have an info string on the closing line.
    if opening[0] == "`" and line[m.end():].strip():
        return False
    return True


def transform_details_blocks(lines: list[str]) -> list[str]:
    """Rewrite raw <details> blocks in an alert body as nested ??? admonitions.

    `<details markdown="1"><summary>Title</summary> ... </details>` becomes
    `??? note "Title"` followed by the inner lines indented by 4 spaces
    (`???+` when the source tag has an `open` attribute). Nested <details>
    blocks are handled recursively; a `</details>` inside a fenced code
    block does not close the block. Unterminated or unusually shaped blocks
    are left untouched.
    """
    out: list[str] = []
    i, n = 0, len(lines)
    while i < n:
        opening = DETAILS_OPEN_RE.match(lines[i])
        if not opening:
            out.append(lines[i])
            i += 1
            continue

        indent = opening.group("indent")
        attrs = opening.group("attrs")
        rest = opening.group("rest").strip()
        title: str | None = None
        content_start = i + 1

        if rest:
            summary = SUMMARY_RE.match(rest)
            if not summary or summary.group("rest").strip():
                out.append(lines[i])
                i += 1
                continue
            title = summary.group("title")
        else:
            # Summary may be on the next non-blank line.
            j = i + 1
            while j < n and is_blank(lines[j]):
                j += 1
            if j < n:
                summary = SUMMARY_RE.match(lines[j].strip())
                if summary and not summary.group("rest").strip():
                    title = summary.group("title")
                    content_start = j + 1

        # Find the matching </details>, tracking nesting depth and fences.
        depth = 1
        fence: re.Match[str] | None = None
        close_line = close_start = close_end = -1
        k = content_start
        while k < n:
            line_k = lines[k]
            if fence is not None:
                if fence_closes(fence, line_k):
                    fence = None
                k += 1
                continue
            opened_fence = is_fence_delimiter(line_k)
            if opened_fence:
                fence = opened_fence
                k += 1
                continue
            for tag in DETAILS_TAG_RE.finditer(line_k):
                if tag.group(0).startswith("</"):
                    depth -= 1
                    if depth == 0:
                        close_line, close_start, close_end = k, tag.start(), tag.end()
                        break
                else:
                    depth += 1
            if depth == 0:
                break
            k += 1

        if depth != 0:  # unterminated: leave the source untouched
            out.append(lines[i])
            i += 1
            continue

        inner = list(lines[content_start:close_line])
        prefix = lines[close_line][:close_start]
        if prefix.strip():
            inner.append(prefix)
        suffix = lines[close_line][close_end:].strip()

        marker = "???+" if re.search(r"\bopen\b", attrs, re.IGNORECASE) else "???"
        title_text = sanitize_title(title) if title and title.strip() else "Detail"
        inner = transform_details_blocks(inner)
        # Blank lines right after <summary> / before </details> are just
        # separators: the single blank emitted below replaces them. Blank
        # lines between content paragraphs keep the content indentation.
        while inner and is_blank(inner[0]):
            inner.pop(0)
        while inner and is_blank(inner[-1]):
            inner.pop()
        out.append(f'{indent}{marker} note "{title_text}"')
        out.append("")
        for inner_line in inner:
            out.append(indent + INDENT + inner_line if inner_line.strip() else indent + INDENT)
        if suffix:
            out.append(indent + suffix)
        i = close_line + 1

    return out


def parse_alert(
    lines: list[str], start: int, header: re.Match[str], *, indent_blanks: bool = True
) -> tuple[str, int]:
    """Consume one GDM alert starting at `start`; return (markdown, next_index)."""
    prefix = header.group("indent")  # keep indentation when alert is inside a list
    mkdocs_type, default_title = normalize_type(header.group("type"))
    inline_title = sanitize_title(header.group("title"))
    title = inline_title or default_title

    i = start + 1
    n = len(lines)
    body: list[str] = []
    in_quote = False

    while i < n:
        line = lines[i]

        if QUOTE_RE.match(line):
            body.append(strip_quote_prefix(line))
            in_quote = True
            i += 1
            continue

        if is_blank(line):
            # Keep blank lines (including a bare blank separator between the
            # header and body) ONLY when more alert content follows; trailing
            # blank lines belong to the surrounding document.
            j = i
            while j < n and is_blank(lines[j]):
                j += 1
            if j < n and QUOTE_RE.match(lines[j]) and not HEADER_RE.match(lines[j]):
                body.append("")
                i += 1
                continue
            break

        # CommonMark lazy continuation: a non-`>` line right after a `>` line,
        # provided it isn't a new block that cannot be lazily continued.
        if (
            in_quote
            and body
            and not is_blank(body[-1])
            and not HEADER_RE.match(line)
            and not HEADING_RE.match(line)
            and not is_fence_delimiter(line)
            and not re.match(r"^(?: {0,3})(?:[-*_] *){3,}$", line)
        ):
            body.append(line)
            i += 1
            continue

        break

    # Trailing blank lines belong to the outside document, not the admonition.
    while body and is_blank(body[-1]):
        body.pop()

    result = f'{prefix}!!! {mkdocs_type} "{title}"'
    if body:
        # Raw <details> blocks leak in MkDocs (see DETAILS_OPEN_RE note);
        # rewrite them as nested collapsible admonitions. Nested GDM alerts
        # (e.g. `> > [!TIP]`) are handled by the recursive convert_content.
        converted_body = convert_content("\n".join(transform_details_blocks(body)))
        indented = [
            "" if (is_blank(line) and not indent_blanks) else prefix + INDENT + line
            for line in converted_body.split("\n")
        ]
        result += "\n" + "\n".join(indented)
    return result, i


def convert_content(content: str, *, indent_blanks: bool = True) -> str:
    """Convert all GDM alerts in a Markdown string, preserving line spacing."""
    lines = content.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        fence = is_fence_delimiter(line)
        if fence:
            # Copy fenced code blocks verbatim: documentation often contains
            # literal `> [!NOTE]` examples that must NOT be rewritten.
            out.append(line)
            i += 1
            while i < n:
                out.append(lines[i])
                closed = fence_closes(fence, lines[i])
                i += 1
                if closed:
                    break
            continue

        # An empty `>` line just before a new alert is a GDM separator, not text.
        if QUOTE_RE.fullmatch(line.rstrip()):
            j = i + 1
            while j < n and is_blank(lines[j]):
                j += 1
            if j < n and HEADER_RE.match(lines[j]):
                i += 1
                continue

        header = HEADER_RE.match(line)
        if header:
            block, i = parse_alert(lines, i, header, indent_blanks=indent_blanks)
            out.append(block)
        else:
            out.append(line)
            i += 1

    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=Path("docs"), help="Folder berisi file .md")
    parser.add_argument("--dry-run", action="store_true", help="Tampilkan diff tanpa menulis file")
    parser.add_argument("--check", action="store_true", help="Exit 1 bila ada perubahan (untuk CI)")
    parser.add_argument(
        "--empty-blank-lines",
        action="store_true",
        help="Baris kosong tanpa spasi indentation (default: 4 spasi)",
    )
    args = parser.parse_args(argv)

    if not args.docs.is_dir():
        parser.error(f"Folder tidak ditemukan: {args.docs}")

    indent_blanks = not args.empty_blank_lines
    changed_files = 0
    for md_file in sorted(args.docs.rglob("*.md")):
        original = md_file.read_text(encoding="utf-8")
        converted = convert_content(original, indent_blanks=indent_blanks)
        if converted == original:
            continue
        changed_files += 1
        diff = "".join(
            difflib.unified_diff(
                original.splitlines(keepends=True),
                converted.splitlines(keepends=True),
                fromfile=f"a/{md_file}",
                tofile=f"b/{md_file}",
            )
        )
        if args.dry_run or args.check:
            print(diff, end="")
        else:
            md_file.write_text(converted, encoding="utf-8")
            print(f"Converted: {md_file}")

    if args.check and changed_files:
        print(f"{changed_files} file(s) belum dikonversi", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
