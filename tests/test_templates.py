from typing import Any

from jinja2 import Template


def test_component(component_template: Template, example: str, options: dict[str, Any], html: str) -> None:
    assert component_template.render(params=options).strip() == html
