# Build and test every project folder that has its own Makefile.
PY ?= $(HOME)/.venvs/build123d/bin/python
PROJECTS := $(patsubst %/Makefile,%,$(wildcard */Makefile))

.PHONY: all test export release $(PROJECTS)

all: release

test export release:
	@for p in $(PROJECTS); do echo "== $$p: $@"; $(MAKE) -C $$p $@ PY=$(PY) || exit 1; done
