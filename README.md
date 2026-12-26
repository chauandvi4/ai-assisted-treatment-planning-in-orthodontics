# AI-Assisted Treatment Planning in Orthodontics

Course project at Hochschule Heilbronn. It evaluates how well large language models generate a structured
**problem list** (diagnoses, anomalies and clinically relevant findings) from German orthodontic anamneses.

Using [promptfoo](https://www.promptfoo.dev/), each model is tested with five prompting techniques: few-shot,
instruction, role, role + instruction, and chain-of-thought. Each output is scored against an expert problem list
with G-Eval (an LLM judge) and with embedding cosine similarity.

- Report (PDF): [docs/report/project_documentation.pdf](docs/report/project_documentation.pdf)
- Project proposal: [docs/proposal/project_proposal.md](docs/proposal/project_proposal.md)

> **Patient data is not included.** The real anamneses used in the project are private. To run the evaluation,
> supply your own cases as described in [data/README.md](data/README.md).

## Folder structure

```text
.
├── promptfooconfig.yaml          # Entry point of the evaluation: models, prompts and test cases
├── prompts/                      # The five prompting techniques, as promptfoo JavaScript prompt templates
├── evaluation/                   # Code that promptfoo loads during an evaluation
│   ├── hhn_provider.py           #   custom provider for the HHN inference API (Mistral, Llama 3)
│   ├── test_generator.py         #   builds one test case, with all assertions, per folder in data/test_cases/
│   ├── few_shot_examples.js      #   loads the few-shot example pairs from data/few_shot/
│   ├── similarity_assertions.py  #   cosine-similarity assertions (whole list and per topic)
│   ├── markdown_reader.py        #   splits a ground-truth file into topics by its headings
│   ├── logger_service.py         #   console logging setup
│   └── llm_types/                #   typed models of the API requests and responses
├── scripts/                      # Helpers you run by hand
│   ├── extract_anamnesis_markdown.py   # case presentation (.docx) → Markdown
│   ├── extract_anamnesis_plaintext.py  # case presentation (.docx) → plain text
│   └── extract_results.py              # promptfoo result exports → results/output.csv
├── data/                         # Patient data: git-ignored and not included (layout in data/README.md)
├── results/                      # promptfoo exports and output.csv: git-ignored, created locally
├── docs/
│   ├── report/                   # Project report: LaTeX sources, figures and the compiled PDF
│   └── proposal/                 # Project proposal: LaTeX and Markdown versions
├── Makefile                      # `make clean-eval`: clears the promptfoo cache and runs the evaluation
├── requirements.txt              # Python dependencies
└── .env.example                  # Template for the API settings in .env
```

promptfoo imports each Python file with only that file's own folder on the import path, so the modules it loads
are kept together in `evaluation/`. Run all commands from the project root: the paths in the configuration are
relative to it.

## Setup

### Python

Python 3.12 or newer is required. Create and activate a virtual environment (see the
[official guide](https://docs.python.org/3/tutorial/venv.html#creating-virtual-environments)), then install the
dependencies:

```bash
pip install -r requirements.txt
```

### promptfoo

promptfoo needs Node.js. If Node is not installed, the [Node Version Manager](https://github.com/nvm-sh/nvm) is the
easiest way to get it. Then install promptfoo:

```bash
npm install -g promptfoo
promptfoo --version
```

### API settings (.env)

Copy `.env.example` to `.env` and fill in the values:

| Variable           | Used for                                                                         |
|--------------------|----------------------------------------------------------------------------------|
| `HHN_API_KEY`      | Token for the HHN inference API, which serves the evaluated Mistral and Llama 3 models |
| `LITELLM_API_KEY`  | Key for the LiteLLM server, which runs the G-Eval judge (Gemma 3) and the embeddings |
| `LITELLM_BASE_URL` | Address of the LiteLLM server                                                    |
| `EMBEDDING_MODEL`  | Name of the embedding model on the LiteLLM server, used by the similarity assertions |

To get the HHN token:

1. Open the [HHN inference page](https://inference.it.hs-heilbronn.de). You must be in the HHN network or connected
   via [eduVPN](https://www.eduvpn.org/client-apps/).
2. Open the browser's developer tools (usually F12) and switch to the **Network** tab.
3. Start a chat and send a test message.
4. Click one of the requests that appear and copy the token from its `authorization: Bearer {TOKEN}` header.

## Running the evaluation

1. Put your cases and few-shot examples in `data/` (see [data/README.md](data/README.md)).
   `scripts/extract_anamnesis_markdown.py` converts case presentations from `.docx`.
2. Run the evaluation:

   ```bash
   promptfoo eval      # or: make clean-eval  (clears the cache first)
   ```

3. Browse the results in the web UI:

   ```bash
   promptfoo view
   ```

4. Optional: download the results table as JSON from the web UI into `results/json/`, then collect every
   generated problem list with its score and expected list in one CSV:

   ```bash
   python scripts/extract_results.py   # writes results/output.csv
   ```

The German-language benchmark of the candidate models (`xquad_de`, described in the report) was run separately with
EleutherAI's [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) and is not part of this
repository.

## Building the report

The report uses pdfLaTeX and Biber:

```bash
cd docs/report
latexmk -pdf project_documentation.tex
```
