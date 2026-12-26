import os

import csv
import json

# promptfoo exports live in <project root>/results/{csv,json}; output.csv is written to results/.
RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
CSV_DIR = os.path.join(RESULTS_DIR, 'csv')
JSON_DIR = os.path.join(RESULTS_DIR, 'json')
OUTPUT_CSV = os.path.join(RESULTS_DIR, 'output.csv')


def clean_content(content):
    for prefix in ('[PASS]', '[FAIL]'):
        content = content.removeprefix(prefix)
    if '---' in content:
        content = content.split('---')[1]
    return content.strip()


def extract_from_csv():
    # Ergebnis wird hier gesammelt
    output_rows = []
    # Alle CSV-Dateien im aktuellen Verzeichnis durchgehen
    for filename in os.listdir(CSV_DIR):
        if filename.endswith('.csv'):
            with open(os.path.join(CSV_DIR, filename), 'r', newline='', encoding='utf-8') as csvfile:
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
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as outfile:
        fieldnames = ['fileId', 'generationInformation', 'status', 'problemlist']
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)


def extract_from_json():
    output_rows = []

    for filename in os.listdir(JSON_DIR):
        if filename.endswith('.json'):
            filepath = os.path.join(JSON_DIR, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                try:
                    json_file = json.load(f)

                    # Prüfen ob das Ganze eine Liste ist
                    entries = json_file if isinstance(json_file, list) else [json_file]

                    head = json_file.get('head')
                    meta_data = dict()

                    for prompt in head.get('prompts'):
                        meta_data[prompt.get('id')] = (prompt.get('provider'),
                                                       prompt.get('label').replace('prompts/', '').replace('.js',
                                                                                                           '').replace(
                                                           'prompts\\', ''))

                    for entry in entries:
                        body = entry.get('body', [])

                        # Falls body eine Liste ist, iterieren
                        if isinstance(body, list):
                            for b in body:
                                outputs = b.get('outputs', [])
                                for out in outputs:
                                    problem_list = out.get('response', {}).get('output', '')
                                    score = out.get('score')
                                    provider = meta_data.get(out.get('promptId'))

                                    expected_problem_list = out.get('testCase', {}).get('vars', {}).get('expectedOutput', 'No expected problem list found.')

                                    if problem_list == '':
                                        continue

                                    output_rows.append({
                                        'provider': str(provider[0]).removeprefix('HHN - ').removeprefix(
                                            'litellm:').strip(),
                                        'type': provider[1],
                                        'score': score,
                                        'problemList': problem_list,
                                        'expectedProblemlist': expected_problem_list,
                                    })


                except json.JSONDecodeError as e:
                    print(f"Fehler beim Parsen von {filename}: {e}")
                except Exception as e:
                    print(f"Anderer Fehler bei {filename}: {e}")

    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as outfile:
        fieldnames = ['provider', 'type', 'score', 'problemList', 'expectedProblemlist']
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)


if __name__ == '__main__':
    extract_from_json()
    # extract_from_csv() do not use, there is not that much information in the csv files
