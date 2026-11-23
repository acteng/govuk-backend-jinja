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

### Migrating templates

Use the following rules when migrating templates from Nunjucks to Jinja:

* Migrate imports:
  * Path from relative to absolute
  * Path from `*.njk` to `*.html`
* Migrate boolean values: `param.bool` to `param.bool | lower`
* Migrate string literals:
  * Containing unsafe characters from `"&"` to `"&" | safe`
* Migrate operators:
  * `===` to `==`
  * `!==` to `!=`
  * `=== true` to `is true`
  * `!== true` to `is not true`
* Migrate dictionary keys: `key` to `"key"`
* Migrate mapping iteration: `for key, value in mapping` to `for key, value in mapping.items()`
* Migrate [scoped variable mutations](https://jinja.palletsprojects.com/en/stable/templates/#:~:text=Scoping%20Behavior):
  ```nunjucks
  {% set found = false %}
  {% for item in items %}
      {% if item.check_something() %}
          {% set found = true %}
      {% endif %}
  {% endfor %}
  Found item having something: {{ found }}
  ```
  to:
  ```jinja
  {% set ns = namespace() %}
  {% set ns.found = false %}
  {% for item in items %}
      {% if item.check_something() %}
          {% set ns.found = true %}
      {% endif %}
  {% endfor %}
  Found item having something: {{ ns.found }}
  ```
* Migrate reserved attributes `for item in params.items` to `for item in params["items"]`
* Migrate chained optional attributes `if item.summary.html` to `if item.summary and item.summary.html`
