#!/bin/bash

SOURCE=node_modules/govuk-frontend/dist/govuk
TARGET=src/govuk_backend_jinja/templates
PATCHES=patches

# Delete existing templates

rm -rf ${TARGET}

# Copy templates from upstream

find ${SOURCE} \
	-name *.njk \
	-printf "mkdir -p ${TARGET}/\$(dirname %P); cp %p ${TARGET}/\$(dirname %P)/\$(basename %f .njk).html\n" \
	| sh

# Patch templates

git apply ${PATCHES}/*.patch
