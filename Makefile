bin = .venv/bin
packages = src tests
templates_source = node_modules/govuk-frontend/dist/govuk
templates_target = src/govuk_backend_jinja/templates
patches = patches
patches_branch = patches
patches_base_branch = patches-base

.PHONY: patches

black-check:
	$(bin)/black --check $(packages)

isort-check:
	$(bin)/isort --check-only $(packages)

format-check: black-check isort-check

black:
	$(bin)/black $(packages)

isort:
	$(bin)/isort $(packages)

format: black isort

mypy:
	$(bin)/mypy $(packages)

ruff:
	$(bin)/ruff check $(packages)

lint: mypy ruff

ruff-fix:
	$(bin)/ruff check --fix $(packages)

fix: ruff-fix

test:
	$(bin)/pytest

verify: format-check lint test

clean-templates:
	rm -rf $(templates_target)

reset-templates:
	find $(templates_source) \
		-name *.njk \
		-printf 'mkdir -p $(templates_target)/$$(dirname %P); cp %p $(templates_target)/$$(dirname %P)/$$(basename %f .njk).html\n' \
		| sh

apply-patches:
	git apply $(patches)/*.patch

templates: clean-templates reset-templates apply-patches

branch: reset-templates
	git checkout -b $(patches_branch)
	git add $(templates_target)
	git commit -m "Reset templates"
	git branch $(patches_base_branch)
	git am $(patches)/*.patch

patches:
	git checkout -
	rm -f $(patches)/*.patch
	git format-patch \
		--zero-commit \
		--no-numbered \
		--output-directory $(patches) \
		$(patches_base_branch)..$(patches_branch)
	git add $(patches)
	git branch -D $(patches_branch) $(patches_base_branch)
