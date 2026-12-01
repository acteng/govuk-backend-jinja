# Migrating templates

Use the following rules when migrating templates from Nunjucks to Jinja.

## Imports

Nunjucks imports can be relative to a template file but Jinja imports must be relative to the loader root. The file
extension also changes from `*.njk` to `*.html`:

```diff
-{%- include "./template.njk" -%}
+{%- include "govuk_backend_jinja/components/button/template.html" -%}
```

## Null types

Nunjucks uses `null` for defined variables without a value, whereas Jinja uses `none`:

```diff
-{% set value = null %}
+{% set value = none %}
```

## Boolean values

Nunjucks outputs boolean values as `true` and `false` whereas Jinja outputs them as `True` and `False`. Boolean
expressions should be lower-cased to match:

```diff
-spellcheck="{{ params.spellcheck }}"
+spellcheck="{{ params.spellcheck | lower }}"
```

## String literals

Nunjucks doesn't escape string literals but Jinja does. Mark string literals containing unsafe characters as safe:

```diff
-{% set attributesHtml = attributesHtml + " " + name | escape + '="' + valueEscaped + '"' %}
+{% set attributesHtml = attributesHtml + " " + name | escape + '="' | safe + valueEscaped + '"' | safe %}
```

## Operators

Operators differ between Nunjucks and Jinja:

| Nunjucks         | Jinja          |
|------------------|----------------|
| `===`            | `==`           |
| `=== true`       | `is true`      |
| `=== false`      | `is false`     |
| `is null`        | `is none`      |
| `!==`            | `!=`           |
| `!== true`       | `is not true`  |
| `!== false`      | `is not false` |
| `is not null`    | `is not none`  |
| `[].includes(x)` | `x in []`      |

Be careful when the `in` operator is used in conjunction with integers and booleans, since in Python `0 == False` and
`1 == True`:

```diff
-{% if value in [undefined, none, false] %}
+{% if value in [undefined, none] or value is false %}
```

## String concatenation

Nunjucks allows strings to be concatenated with other types when using the `+` operator, whereas Jinja only allows
strings to be concatenated with other strings. To concatenate a string with other types in Jinja, use the `~` operator:

```diff
-{%- set hintId = idPrefix + "-" + index + "-hint" %}
+{%- set hintId = idPrefix + "-" ~ index + "-hint" %}
```

This is also required for optional values as they may evaluate to `none`.

## Control flows

Nunjucks considers the empty dictionary `{}` to be truthy as it is an object, whereas Jinja considers it to be falsey
because it is empty. Narrow the condition when used in an `if` statement: 

```diff
-{% if params.meta %}
+{% if params.meta is defined %}
```

Nunjucks supports `elseif` as an alias for `elif`, whereas Jinja does not:

```diff
-{% elseif params.message %}
+{% elif params.message %}
```

## Dictionary keys

Dictionaries in Nunjucks can use unquoted keys whereas in Jinja they must be string literals:

```diff
 {{ govukButton({
-  text: params.text,
+  "text": params.text,
 }) }}
```

## Mapping iteration

Iterating over a mapping differs between Nunjucks and Jinja:

```diff
-{% for key, value in mapping %}
+{% for key, value in mapping.items() %}
```

## Scoped variable mutations

Nunjucks allows variables to be mutated within blocks but
[Jinja does not](https://jinja.palletsprojects.com/en/stable/templates/#:~:text=Scoping%20Behavior). Use
[namespaces](https://jinja.palletsprojects.com/en/stable/templates/#jinja-globals.namespace) to propagate changes to an
outer scope.

```diff
-{% set found = false %}
+{% set ns = namespace() %}
+{% set ns.found = false %}
 {% for item in items %}
     {% if item.check_something() %}
-        {% set found = true %}
+        {% set ns.found = true %}
     {% endif %}
 {% endfor %}
-Found item having something: {{ found }}
+Found item having something: {{ ns.found }}
```

## Reserved attributes

Some attributes that can be used in Nunjucks are reserved in Jinja. For example, a dictionary in Jinja has the method
[`items()`](https://docs.python.org/3/builtins/stdtypes.html#dict.items), so the value of a key named `items` must be
accessed using a subscript rather than as an attribute, otherwise that would yield the method itself:

```diff
-{% for item in params.items %}
+{% for item in params["items"] %}
```

Checking for the presence of a reserved attribute must also avoid resolving to the method too:

```diff
-{% if params.items %}
+{% if "values" in items %}
```

See [how attributes and subscriptions behave in Jinja](https://jinja.palletsprojects.com/en/stable/templates/#notes-on-subscriptions).

## Chained optional attributes

Nunjucks allows attribute access on `undefined` or `null` objects, whereas Jinja does not. Accessing an attribute on a
possibly `undefined` or `none` object in Jinja must be guarded with a test:

```diff
-{% if item.summary.html %}
+{% if item.summary and item.summary.html %}
```

## Filters

### length

The length of an array in Nunjucks can be obtained with `arr.length` but this fails in Jinja. Use the `length` filter in
both Nunjucks and Jinja instead:

```diff
-{% if params.actions["items"].length == 1 %}
+{% if params.actions["items"] | length == 1 %}
```

### select

The `select` filter with no test specified defaults to evaluating each object as boolean in both Nunjucks and Jinja. If
an explicit test of `truthy` is specified then remove it to use the default, as Jinja does not support this test:

```diff
-{% set navigationItems = params.navigation | select("truthy") %}
+{% set navigationItems = params.navigation | select %}
```

In Nunjucks the `select` filter returns an array, whereas in Jinja it returns an iterator. This means that a subsequent
`length` filter will fail in Jinja since iterators do not define a length. Insert a `list` filter instead:

```diff
-{% set navigationItemsCount = params.navigation | select | length %}
+{% set navigationItemsCount = params.navigation | select | list | length %}
```
