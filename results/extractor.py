import csv
import os


def clean_content(content):
    for prefix in ('[PASS]', '[FAIL]'):
        content = content.removeprefix(prefix)
    if '---' in content:
        content = content.split('---')[1]
    return content.strip()


# Ergebnis wird hier gesammelt
output_rows = []

# Alle CSV-Dateien im aktuellen Verzeichnis durchgehen
for filename in os.listdir('.'):
    if filename.endswith('.csv'):
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=',')
            included_cols = [
                col for col in reader.fieldnames
                if 'gemma' in col.lower() or 'mistral' in col.lower()
            ]

            for row in reader:
                for col in included_cols:
                    raw = row.get(col, '')
                    cleaned = clean_content(raw)
                    output_rows.append({
                        'fileId': filename.removesuffix('-table.csv'),
                        'generationInformation': col.removesuffix('.js').replace('prompts\\', ''),
                        'status': '[FAIL]' if '[FAIL]' in raw else '[PASS]',
                        'problemlist': cleaned
                    })

# Ergebnis in output.csv schreiben
with open('output.csv', 'w', newline='', encoding='utf-8') as outfile:
    fieldnames = ['fileId', 'generationInformation', 'status', 'problemlist']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)

print("Fertig! Bereinigte Inhalte wurden in 'output.csv' gespeichert.")
