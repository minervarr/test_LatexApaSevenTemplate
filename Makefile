# SPDX-License-Identifier: AGPL-3.0-or-later
# src_LatexApaSevenTemplate: only build / install / uninstall / clean / package live here.
# The other original targets need the whole tree and live in test_LatexApaSevenTemplate.
.PHONY: build clean install uninstall package status ready check-roadmap test lint examples dist

# Compile a starter from templates/ (default stu-en; STARTER=man-es etc.). Output: build/ (or $$APAX_OUT).
STARTER ?= stu-en
build:
	@test -f "templates/$(STARTER)/main.tex" || { echo "make build: no such starter: templates/$(STARTER)/main.tex"; exit 1; }
	cd templates/$(STARTER) && APAX_OUT="$${APAX_OUT:-$(CURDIR)/build/$(STARTER)}" latexmk -interaction=nonstopmode -halt-on-error

clean:
	rm -rf build

# P5-04: install the class into the user's TEXMF tree (no root needed); override with TEXMFHOME=...
TEXMFHOME ?= $(shell kpsewhich -var-value TEXMFHOME)
APAX_INSTALL = $(TEXMFHOME)/tex/lualatex/apa7x

install:
	@test -n "$(TEXMFHOME)" || { echo "make install: TEXMFHOME is empty"; exit 1; }
	mkdir -p "$(APAX_INSTALL)"
	cp tex/*.cls tex/*.sty tex/*.def tex/*.lua "$(APAX_INSTALL)/"
	@echo "make install: installed in $(APAX_INSTALL)"

uninstall:
	@test -n "$(TEXMFHOME)" || { echo "make uninstall: TEXMFHOME is empty"; exit 1; }
	rm -rf "$(APAX_INSTALL)"
	@echo "make uninstall: removed $(APAX_INSTALL)"

# Arch package: scripts/build-package.sh (committed + pushed state) -> dist/arch/*.pkg.tar.zst
package:
	scripts/build-package.sh

# Targets that live in test_LatexApaSevenTemplate (they need the united tree: tests/, docs/, ROADMAP.tex...).
status ready check-roadmap test lint examples dist:
	@echo "make $@: este objetivo vive en test_LatexApaSevenTemplate: usa ctest"; \
	echo "  (cmake -S ../test_LatexApaSevenTemplate -B build-tests && ctest --test-dir build-tests)"; \
	exit 1
