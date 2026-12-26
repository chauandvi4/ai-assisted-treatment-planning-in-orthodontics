import re


def split_markdown_by_headings(file_path: str, heading_level=1):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Erstelle ein passendes Pattern für die Überschriften-Ebene
    heading_prefix = '#' * heading_level
    heading_pattern = re.compile(rf'^({re.escape(heading_prefix)})\s+(.*)')

    sections = []
    current_section = {"title": None, "content": []}

    for line in lines:
        match = heading_pattern.match(line)
        if match:
            # Falls schon ein Abschnitt gesammelt wurde, speichere ihn
            if current_section["title"] or current_section["content"]:
                sections.append(current_section)
            # Starte neuen Abschnitt
            current_section = {
                "title": match.group(2).strip(),
                "content": []
            }
        else:
            current_section["content"].append(line)

    # Füge den letzten Abschnitt hinzu
    if current_section["title"] or current_section["content"]:
        sections.append(current_section)

    return sections
