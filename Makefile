HUGO ?= $(or $(shell command -v hugo 2>/dev/null),$(wildcard .build/hugo),hugo)
PYTHON ?= python3
.PHONY: build serve check
build:
	$(HUGO) --cleanDestinationDir --minify $(FLAGS)
serve:
	$(HUGO) server --renderToMemory --bind 127.0.0.1 --port 1313 $(FLAGS)
check: build
	$(PYTHON) scripts/check.py
	HUGO="$(HUGO)" $(PYTHON) scripts/test_library.py
