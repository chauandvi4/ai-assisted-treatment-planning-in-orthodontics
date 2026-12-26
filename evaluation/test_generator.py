import os

# Paths are relative to the project root, where promptfoo is run (see promptfooconfig.yaml).
DATASET_PATH = "data/test_cases"


def generate_tests():
    # One folder per case; skip stray files such as macOS .DS_Store.
    dataset_names = [name for name in os.listdir(DATASET_PATH)
                     if os.path.isdir(os.path.join(DATASET_PATH, name))]

    test_cases = []
    for name in dataset_names:
        test_case = {
            "vars": {
                "examples": "file://evaluation/few_shot_examples.js",
                "actualInput": f"file://{DATASET_PATH}/{name}/patientenvorstellung.txt",
                "expectedOutput": f"file://{DATASET_PATH}/{name}/ground_truth.txt",
                "inputPath": f"{DATASET_PATH}/{name}/ground_truth.txt"
            },
            "assert": [

                {
                    "type": "g-eval",
                    "value": [
                        "Bewerten Sie, ob die eingereichte Problemliste semantisch mit der erwarteten Referenz übereinstimmt.",
                        'Referenzliste:',
                        f'file://{DATASET_PATH}/{name}/ground_truth.txt',
                        "Berücksichtigen Sie dabei inhaltliche Entsprechung, medizinische Bedeutung und Ausdrucksweise – nicht bloß Wortlaut oder Reihenfolge."
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "g-eval",
                    "value": [
                        'Sie sind ein erfahrener medizinischer Fachangestellter mit gutem Urteilsvermögen.',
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
                        f'file://{DATASET_PATH}/{name}/ground_truth.txt',
                        'Sind alle wesentlichen medizinischen Probleme enthalten?'
                    ],
                    "threshold": 0.8
                },
                {
                    "type": "python",
                    "value": f"file://evaluation/similarity_assertions.py:calc_cosine_to_expected_output",
                    "threshold": 0.9
                },
                {
                    "type": "python",
                    "value": f"file://evaluation/similarity_assertions.py:similarity_per_topic",
                    "threshold": 0,  # using threshold per top
                    "config": {
                        "threshold_per_topic": 0.7
                    }
                }

            ]

        }
        test_cases.append(test_case)
    return test_cases


if __name__ == '__main__':
    generate_tests()
