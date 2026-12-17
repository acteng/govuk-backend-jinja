# Jinja backend for GOV.UK Frontend

Port of GOV.UK Frontend Nunjucks templates to Jinja templates for Python.

## Building

1. Install GOV.UK Frontend:

   ```bash
   npm install
   ```

1. Generate the Jinja templates from upstream:

   ```bash
   make templates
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
   make test
   ```

## Formatting code

To format the code:

```bash
make format
```

## Linting code

To lint the code:

```bash
make lint
```

To fix lint issues:

```bash
make fix
```

## Verifying code

To check formatting, lint the code, and run the tests:

```bash
make verify
```

## Recreate the patches

To recreate the patches:

1. Apply the patches as commits to a new local branch `patches`:

   ```bash
   make branch
   ```

1. Rebase as necessary

1. Serialise the commits as patches on `main`:

   ```bash
   make patches
   ```

## Migrating templates

How to [migrate templates](docs/migrating.md) from Nunjucks to Jinja.

## Licence

[MIT License](LICENCE)
