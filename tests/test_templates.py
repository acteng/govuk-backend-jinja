from typing import Any

import pytest
from jinja2 import Template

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
def test_component(component_template: Template, example: str, options: dict[str, Any], html: str) -> None:
    assert component_template.render(params=options).strip() == html
