# Installation

## Requirements

- Python 3.11 or higher
- pip or pipx

## Basic Installation

Install XsNeuralMemory from PyPI:

```bash
pip install xsneural-memory
```

This installs the core library with CLI support.

## Optional Dependencies

XsNeuralMemory has optional features you can install as needed:

### Server (FastAPI + Web UI)

```bash
pip install xsneural-memory[server]
```

Includes:

- FastAPI REST API
- Interactive Web UI for brain visualization
- WebSocket sync support

### Vietnamese NLP

```bash
pip install xsneural-memory[nlp-vi]
```

Includes:

- underthesea - Vietnamese NLP toolkit
- pyvi - Vietnamese word segmentation

### English NLP

```bash
pip install xsneural-memory[nlp-en]
```

Includes:

- spaCy - Industrial NLP
- en_core_web_sm model

### All Features

```bash
pip install xsneural-memory[all]
```

Installs everything above.

## Development Installation

For contributing or local development:

```bash
git clone https://github.com/Ngocrongvat/xsneural-memory
cd xsneural-memory
pip install -e ".[dev]"
pre-commit install
```

## Verify Installation

```bash
# Check CLI
xsnmem --version

# Check help
xsnmem --help

# Check brain status
xsnmem brain list
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NEURAL_MEMORY_DIR` | Data directory | `~/.xsneural-memory` |
| `NEURAL_MEMORY_BRAIN` | Default brain name | `default` |
| `NEURAL_MEMORY_JSON` | Always output JSON | `false` |

## Troubleshooting

### Command not found

If `xsnmem` is not found after installation:

```bash
# Check if scripts are in PATH
python -m xsneural_memory.cli --help

# Or use pipx for isolated install
pipx install xsneural-memory
```

### Permission errors on Windows

Run terminal as Administrator or install with `--user`:

```bash
pip install --user xsneural-memory
```

### Missing dependencies

If optional features fail:

```bash
# Reinstall with all dependencies
pip install --force-reinstall xsneural-memory[all]
```
