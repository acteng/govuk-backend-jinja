import pytest
from jinja2 import Environment, PackageLoader, PrefixLoader, Template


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


def _to_pascal_case(string: str) -> str:
    return "".join(segment.title() for segment in string.split("-"))
