from typing import Any

from jinja2 import Template


def test_component(template: Template, example: str, options: dict[str, Any], html: str) -> None:
    assert template.render(params=options).strip() == html
