#!/bin/bash

PATCHES=patches

# Delete existing patches

rm -f ${PATCHES}/*.patch

# Create patches

git format-patch \
	--zero-commit \
	--no-numbered \
	--output-directory ${PATCHES} \
	origin/main..origin/patches
