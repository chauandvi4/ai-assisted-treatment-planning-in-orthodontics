import json
import os
import random

DATASET_PATH = "./test_data"


def generate_tests():

    print(os.listdir(DATASET_PATH))
    dataset_names = os.listdir(DATASET_PATH)

    test_cases = []
    for name in dataset_names:
        test_case = {
            "vars": {
                "examples": "file://data/extractData.js",
                "actualInput": f"file://test_data/{name}/patientenvorstellung.txt",
                "expectedOutput": f"file://test_data/{name}/ground_truth.txt",
                "inputPath": f"test_data/{name}/ground_truth.txt"
            },
            "assert": [

                {
                    "type": "g-eval",
                    "value": [
                        "Bewerten Sie, ob die eingereichte Problemliste semantisch mit der erwarteten Referenz übereinstimmt.",
                        'Referenzliste:',
                        f'file://test_data/{name}/ground_truth.txt',
                        "Berücksichtigen Sie dabei inhaltliche Entsprechung, medizinische Bedeutung und Ausdrucksweise – nicht bloß Wortlaut oder Reihenfolge."
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Du bist ein erfahrener medizinischer Fachangestellter mit gutem Urteilsvermögen.',
                        'Bewerte die folgende Problemliste daraufhin, ob sie plausibel von einem Menschen mit medizinischem Hintergrund erstellt wurde. Achte dabei auf Verständlichkeit, medizinische Logik und sprachliche Natürlichkeit.'
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Bewerten Sie, ob die Problemliste ausschließlich medizinisch relevante Begriffe enthält.',
                        'Nicht-medizinische oder unspezifische Begriffe wie "Unwohlsein", "Probleme", "Krankheit" sind zu vermeiden.'
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Enthält die Problemliste inhaltlich redundante oder doppelt genannte Begriffe?',
                        'Beispiel: "Diabetes mellitus Typ 2" und "Zuckerkrankheit" gelten als Duplikat.'
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Ist die Problemliste für medizinisches Fachpersonal klar und verständlich formuliert?',
                        'Vermeiden Sie vage, mehrdeutige oder laienhafte Begriffe.'
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Vergleichen Sie die übergebene Problemliste mit der Referenz und beurteilen Sie die Vollständigkeit.',
                        'Referenz:',
                        f'file://test_data/{name}/ground_truth.txt',
                        'Sind alle wesentlichen medizinischen Probleme enthalten?'
                    ],
                    "threshold": 0.8
                },

                {
                    "type": "g-eval",
                    "value": [
                        'Bewerten Sie, ob die Problemliste ausschließlich medizinisch relevante Begriffe enthält.',
                        'Nicht-medizinische oder unspezifische Begriffe wie "Unwohlsein", "Probleme", "Krankheit" sind zu vermeiden.'

                    ],
                    "threshold": 0.8
                },
                # {
                #     "type": "icontains",
                #     "value": entry['name'],
                #     "metric": "contains"
                # },
                # {
                #     "type": "similar",
                #     "value": entry["A"],
                #     "provider": "huggingface:sentence-similarity:sentence-transformers/all-MiniLM-L6-v2",
                #     "threshold" : 0.8
                # }
            ]

        }
        test_cases.append(test_case)
    return test_cases


if __name__ == '__main__':
    generate_tests()