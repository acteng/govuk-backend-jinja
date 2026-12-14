import json
from collections.abc import Generator
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class FrontendComponentFixture:
    component: str
    example: str
    options: dict[str, Any]
    html: str


@dataclass(frozen=True)
class FrontendTemplateFixture:
    template: str
    example: str
    options: dict[str, Any]
    html: str


def load_frontend_component_fixtures() -> Generator[FrontendComponentFixture]:
    dist_path = Path("node_modules/govuk-frontend/dist")

    for fixture_path in sorted(dist_path.glob("govuk/components/*/fixtures.json")):
        with fixture_path.open("r") as fixture_file:
            fixtures = json.load(fixture_file)
            component = fixtures["component"]

            for fixture in fixtures["fixtures"]:
                yield FrontendComponentFixture(
                    component=component, example=fixture["name"], options=fixture["options"], html=fixture["html"]
                )


def load_frontend_template_fixtures() -> Generator[FrontendTemplateFixture]:
    dist_path = Path("tests/page-template")

    for fixture_path in sorted(dist_path.glob("fixtures.json")):
        with fixture_path.open("r") as fixture_file:
            fixtures = json.load(fixture_file)
            template = fixtures["template"]

            for fixture in fixtures["fixtures"]:
                yield FrontendTemplateFixture(
                    template=template, example=fixture["name"], options=fixture["options"], html=fixture["html"]
                )


def migrate_html(html: str) -> str:
    """
    Migrate fixture expected HTML for escaping differences between Nunjucks and Jinja.

    Nunjucks escapes double quotes as `&quot;`: https://github.com/mozilla/nunjucks/blob/v3.2.4/nunjucks/src/lib.js#L8
    Jinja escapes double quotes as `&#34;`: https://github.com/pallets/markupsafe/blob/3.0.4/src/markupsafe/_native.py#L7
    """
    return html.replace("&quot;", "&#34;")


def to_macro(string: str) -> str:
    return "govuk" + "".join(segment.title() for segment in string.split("-"))
