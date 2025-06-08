# AI-Assisted Treatment Planning in Orthodontics

## Project proposal

The project proposal can be found [here](./project_proposal.md).

## Python setup

### Setup venv

This steps depends on your operation system. For guidance take a look at the official
docs: [Here](https://docs.python.org/3/tutorial/venv.html#creating-virtual-environments)

When your venv is set up and active you can run:

```bash
pip install -r requirements.txt
```

for installing the python dependencies.

## .env

### Using the HHN API for LLMs an authentification token is required:

1. Goto the [inference page](https://inference.it.hs-heilbronn.de) of HHN. For this step you have to be in the HHN
   network or connected via [eduVPN](https://www.eduvpn.org/client-apps/).
2. Open the developer options in the browser. This is usually done by pressing the F12 key.
3. Goto the network tab.
4. Start a chat and write a test message.
5. Click on a request which appeared in the list.
6. Copy the authorization token. The authorization token looks like this:

```txt
authoriziation: Bearer {TOKEN_HERE}
```

### Creating a .env file

1. Create a file with the name ".env".
2. Copy the content of the .env.example file into the .env file.
3. Copy the auth token required in the previous step into the .env file.

## HuggingFace / Embedding Model

### Install HuggingFace CLI

```bash
pip install -U "huggingface_hub[cli]"
```

### Downloading the model

```bash
huggingface-cli download jinaai/jina-embeddings-v3
```

### Start local embedding API

```bash
python -m uvicorn local_embedding_server:app 
```

### Trouble shoot

If you downloaded the model with the command above and get errors that a python file is missing (like rotary.py) it is
most likely that the CLI-tool did not download the complete repository from HuggingFace.

To fix this:

1. Find your local xlm-roberta-flash-implementation storage directory. On Windows OS its most likely somewhere in this
   path:

   ``
   C:\Users\{{YOUR_USER}}\.cache\huggingface\modules\transformers_modules\jinaai\xlm-roberta-flash-implementation\{{HASH}}
   ``

2. Goto this [repository](https://huggingface.co/jinaai/xlm-roberta-flash-implementation/tree/main) and find the missing
   python files and add them to directory manually.

## Promptfoo

### Install

The easiest way to install promptfoo is via npm:

```bash
npm install -g promptfoo
```

If Node is not available on the system, it is recommended to install it via the Node Version
Manager: [Github](https://github.com/nvm-sh/nvm)

The installation can be verified via:

```bash
promptfoo --version
```

### Use

Start WebUI:

```bash
promptfoo view
```

Before eval start local Embedding-API:

```bash
python -m uvicorn local_embedding_server:app 
```

Start evaluation process:

```bash
promptfoo eval
```