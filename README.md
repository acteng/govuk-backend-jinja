# Jinja backend for GOV.UK Frontend

Port of GOV.UK Frontend Nunjucks templates to Jinja templates for Python.

> [!WARNING]
> This project is experimental and not recommended for production.

[GOV.UK Frontend](https://frontend.design-system.service.gov.uk/) provides Nunjucks templates to generate the HTML for
pages and components that use the [GOV.UK Design System](https://design-system.service.gov.uk/).
[Nunjucks](https://mozilla.github.io/nunjucks/) is a templating language for JavaScript that is based on the Python
templating language [Jinja](https://jinja.palletsprojects.com/). The two have many similarities but they also differ due
to differences in their underlying programming languages. Unfortunately this means that GOV.UK Frontend cannot be used
directly with Python.

[GOV.UK Frontend Jinja Macros](https://github.com/LandRegistry/govuk-frontend-jinja) has kindly provided a port of
GOV.UK Frontend to Jinja for many years. It achieves this by manually incorporating upstream changes when new versions
are released, migrating any template changes from Nunjucks to Jinja as part of this process. The resulting Jinja
templates are then tested against the [GOV.UK Frontend test fixtures](https://frontend.design-system.service.gov.uk/testing-your-html/#test-if-your-html-matches-gov-uk-frontend)
to ensure consistency. 

This project takes a different approach to achieve a similar aim. Instead of incorporating upstream changes on every
release, a set of patches are maintained that automate migrating the Nunjucks templates to Jinja. This means that the
Jinja templates can be rebuilt from scratch whenever upstream changes, which minimises any chance of discrepancy between
the two. A useful side effect of this approach is that the differences between the two templating languages are laid
bare, allowing these to be rationalised over time to reduce the maintenance burden.

## Using

To use the Jinja templates in your project:

1. Install this package in your project (there is [no published package](https://github.com/acteng/govuk-backend-jinja/issues/3)
   yet)

1. Configure the Jinja environment:

   ```python
   loader = PrefixLoader({"govuk_backend_jinja": PackageLoader("govuk_backend_jinja")})
   env = Environment(loader=loader, autoescape=True, trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True)
   ```

1. Use the page template:

   ```jinja
   {% extends "govuk_backend_jinja/template.html" %}
   ```

1. Add a component, for example:

   ```jinja
   {% from "govuk_backend_jinja/components/button/macro.html" import govukButton %}
   
   {{ govukButton({
     text: "Example button text"
   }) }}
   ```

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

## Recreating the patches

To recreate the patches:

1. Apply the patches as commits to a new local branch `patches`:

   ```bash
   make branch
   ```

1. Rebase as necessary:

   ```bash
   git rebase -i patches-base
   ```

1. Serialise the commits as patches on `main`:

   ```bash
   make patches
   ```

## Migrating templates

How to [migrate templates](docs/migrating.md) from Nunjucks to Jinja.

## Licence

[MIT License](LICENCE)
