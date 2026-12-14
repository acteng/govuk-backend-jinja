import json
from collections.abc import Generator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
from jinja2 import Environment, PackageLoader, PrefixLoader, Template
from pytest import Metafunc


@dataclass(frozen=True)
class FrontendComponentFixture:
    component: str
    example: str
    options: dict[str, Any]
    html: str


@pytest.fixture(name="env", scope="session")
def env_fixture() -> Environment:
    loader = PrefixLoader({"govuk_backend_jinja": PackageLoader("govuk_backend_jinja")})
    return Environment(loader=loader, autoescape=True, trim_blocks=True, lstrip_blocks=True)


@pytest.fixture(name="component_template")
def component_template_fixture(env: Environment, component: str) -> Template:
    macro = _to_pascal_case(component)

    source = f"""
        {{%- from "govuk_backend_jinja/components/{component}/macro.html" import govuk{macro} -%}}
        {{{{- govuk{macro}(params) -}}}}
        """

    return env.from_string(source)


def pytest_generate_tests(metafunc: Metafunc) -> None:
    params = [
        pytest.param(
            fixture.component,
            fixture.example,
            fixture.options,
            _migrate_html(fixture.html),
            id=f"{fixture.component}-{fixture.example}",
        )
        for fixture in _load_frontend_component_fixtures()
    ]
    metafunc.parametrize("component,example,options,html", params)


def _load_frontend_component_fixtures() -> Generator[FrontendComponentFixture]:
    dist_path = Path("node_modules/govuk-frontend/dist")

    for fixture_path in sorted(dist_path.glob("govuk/components/*/fixtures.json")):
        with fixture_path.open("r") as fixture_file:
            fixtures = json.load(fixture_file)
            component = fixtures["component"]

            for fixture in fixtures["fixtures"]:
                yield FrontendComponentFixture(
                    component=component, example=fixture["name"], options=fixture["options"], html=fixture["html"]
                )


def _migrate_html(html: str) -> str:
    """
    Migrate fixture expected HTML for escaping differences between Nunjucks and Jinja.

    Nunjucks escapes double quotes as `&quot;`: https://github.com/mozilla/nunjucks/blob/v3.2.4/nunjucks/src/lib.js#L8
    Jinja escapes double quotes as `&#34;`: https://github.com/pallets/markupsafe/blob/3.0.4/src/markupsafe/_native.py#L7
    """
    return html.replace("&quot;", "&#34;")


def _to_pascal_case(string: str) -> str:
    return "".join(segment.title() for segment in string.split("-"))
