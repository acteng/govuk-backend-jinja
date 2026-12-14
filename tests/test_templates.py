from typing import Any

import pytest
from jinja2 import Environment

from tests.frontend import load_frontend_component_fixtures, migrate_html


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
    macro = _to_pascal_case(component)
    source = f"""
        {{%- from "govuk_backend_jinja/components/{component}/macro.html" import govuk{macro} -%}}
        {{{{- govuk{macro}(params) -}}}}
        """

    assert env.from_string(source).render(params=options).strip() == html


def _to_pascal_case(string: str) -> str:
    return "".join(segment.title() for segment in string.split("-"))
