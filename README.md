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

Start evaluation process:

```bash
promptfoo eval
```