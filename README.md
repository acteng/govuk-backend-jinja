# Jinja backend for GOV.UK Frontend

Port of GOV.UK Frontend Nunjucks templates to Jinja templates for Python.

## Building

1. Install GOV.UK Frontend:

   ```bash
   npm install
   ```

1. Generate the Jinja templates from upstream:

   ```bash
   ./build.sh
   ```

## Running tests

1. Create a virtual environment:

   ```bash
   python3.13 -m venv --prompt . --upgrade-deps .venv
   ```

1. Activate the virtual environment:

   ```bash
   source .venv/bin/activate
   ```

1. Install packages:

   ```bash
   pip install -e .[dev]
   ```

1. Run tests:

   ```bash
   pytest
   ```

## Formatting code

To format the code:

```bash
black .
```
