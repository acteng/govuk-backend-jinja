import pytest
from jinja2 import Environment, PackageLoader, PrefixLoader


@pytest.fixture(name="env", scope="session")
def env_fixture() -> Environment:
    loader = PrefixLoader({"govuk_backend_jinja": PackageLoader("govuk_backend_jinja")})
    return Environment(loader=loader, autoescape=True, trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True)
