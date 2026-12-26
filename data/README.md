# data/

The real patient data used in this project is **not included** in this repository, for privacy reasons.
Everything in this folder except this file is git-ignored, so data placed here stays local.

To run the evaluation, provide your own cases in this layout:

```text
data/
├── test_cases/                         # one folder per case; promptfoo creates one test per folder
│   └── <case_id>/
│       ├── patientenvorstellung.txt    # anamnesis text: the model input
│       └── ground_truth.txt            # expert problem list the output is compared with;
│                                       # optional "## " headings split it into topics
└── few_shot/                           # example pairs shown to the model in every prompt
    ├── anamnesis/<name>.md             # example anamnesis
    └── problem_lists/<name>.md         # its problem list (same file name as the anamnesis)
```

Case presentations in Word format (`.docx`) can be converted to text with
`scripts/extract_anamnesis_markdown.py` or `scripts/extract_anamnesis_plaintext.py`.
