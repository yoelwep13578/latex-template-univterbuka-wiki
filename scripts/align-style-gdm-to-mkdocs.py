import re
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
}

def convert_content(content: str) -> str:
    # Pattern to know blockquote alert
    pattern = re.compile(
        r'^> \[!([A-Z0-9-]+)\]\s*(.*?)\n((?:^>.*(?:\n|$))+)',
        re.MULTILINE
    )

    def replacer(match):
        raw_type = match.group(1).upper()
        inline_title = match.group(2).strip()
        body = match.group(3)

        # Take mapping
        if raw_type in MAPPING:
            mkdocs_type, default_title = MAPPING[raw_type]
        else:
            # Fallback for unknown types
            mkdocs_type = raw_type.lower().replace("_", "-")
            default_title = raw_type.title()

        title = inline_title if inline_title else default_title

        # Delete begining ">"
        cleaned_body = "\n".join(
            line[2:] if line.startswith("> ") else line[1:] if line.startswith(">") else line
            for line in body.splitlines()
        ).strip()

        # Format it to Material syntax
        return f'!!! {mkdocs_type} "{title}"\n    ' + cleaned_body.replace("\n", "\n    ") + "\n"

    return pattern.sub(replacer, content)

# Procced to all markdown files
docs_path = Path("docs")
for md_file in docs_path.rglob("*.md"):
    original = md_file.read_text(encoding="utf-8")
    converted = convert_content(original)
    if converted != original:
        md_file.write_text(converted, encoding="utf-8")
        print(f"Converted: {md_file}")
