PY ?= $(HOME)/.venvs/build123d/bin/python

.PHONY: test export release

test:
	$(PY) -m pytest -q

export:
	$(PY) lampenring.py

# Tests first, then regenerate STL/STEP from the source.
release: test export
