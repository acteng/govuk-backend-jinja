from typing import Any

import pytest
from jinja2 import Environment

from tests.frontend import load_frontend_component_fixtures, load_frontend_template_fixtures, migrate_html, to_macro


@pytest.mark.parametrize(
    "component,example,options,html",
    [
        pytest.param(
            fixture.component,
            fixture.example,
            fixture.options,
            migrate_html(fixture.html),
            id=f"{fixture.component}-{fixture.example}",
        )
        for fixture in load_frontend_component_fixtures()
    ],
)
def test_component(env: Environment, component: str, example: str, options: dict[str, Any], html: str) -> None:
    macro = to_macro(component)
    source = f"""
        {{%- from "govuk_backend_jinja/components/{component}/macro.html" import {macro} -%}}
        {{{{- {macro}(params) -}}}}
        """

    assert env.from_string(source).render(params=options).strip() == html


@pytest.mark.parametrize(
    "template,example,options,html",
    [
        pytest.param(
            fixture.template,
            fixture.example,
            fixture.options,
            migrate_html(fixture.html),
            id=f"{fixture.template}-{fixture.example}",
        )
        for fixture in load_frontend_template_fixtures()
    ],
)
def test_template(env: Environment, template: str, example: str, options: dict[str, Any], html: str) -> None:
    source = f'{{% extends "govuk_backend_jinja/{template}.html" %}}\n'

    if "variables" in options:
        for name, content in options["variables"].items():
            source += f'{{% set {name} = "{content}" %}}\n'

    if "blocks" in options:
        for name, content in options["blocks"].items():
            source += f"{{% block {name} -%}}{content}{{%- endblock %}}\n"

    assert env.from_string(source).render().strip() == html
