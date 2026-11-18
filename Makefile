templates_source = node_modules/govuk-frontend/dist/govuk
templates_target = src/govuk_backend_jinja/templates
patches = patches
patches_branch = patches
patches_base_branch = patches-base

clean-templates:
	rm -rf $(templates_target)

reset-templates:
	find $(templates_source) \
		-name *.njk \
		-printf 'mkdir -p $(templates_target)/$$(dirname %P); cp %p $(templates_target)/$$(dirname %P)/$$(basename %f .njk).html\n' \
		| sh

apply-patches:
	git apply $(patches)/*.patch

build-templates: clean-templates reset-templates apply-patches

create-patches-branch: reset-templates
	git checkout -b $(patches_branch)
	git add $(templates_target)
	git commit -m "[create-patches-branch] Reset templates"
	git branch $(patches_base_branch)
	git am $(patches)/*.patch

create-patches:
	git checkout -
	rm -f $(patches)/*.patch
	git format-patch \
		--zero-commit \
		--no-numbered \
		--output-directory $(patches) \
		$(patches_base_branch)..$(patches_branch)
	git add $(patches)
	git branch -D $(patches_branch) $(patches_base_branch)
