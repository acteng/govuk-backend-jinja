# Migrating templates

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
