# References: https://isshub.readthedocs.io/en/develop/git/content/Makefile.html
include colours.mk

CWD := $(shell pwd)
BASENAME := $(shell basename "$(PWD)")
SRC_DIR := src/
TESTS_DIR := $(addsuffix /tests,$(CWD))

PYTHON_VERSION_FULL := $(wordlist 2,4,$(subst ., ,$(shell python --version 2>&1)))
PYTHON_VERSION := $(addsuffix $(word 2,${PYTHON_VERSION_FULL}),$(word 1,${PYTHON_VERSION_FULL}))

MAX_LINE_LENGTH = 80

.DEFAULT: help

.PHONY: help
help:
	@echo "Please use 'make <target>' where <target> is one of the following:"
	@echo "    black"
	@echo "        Format code using black, the Python code formatter"
	@echo "    black-check"
	@echo "        Check if source code complies with black"
	@echo "    isort"
	@echo "        Sort the imported libraries"
	@echo "    isort-check"
	@echo "        Check if imported libraries comply with isort"
	@echo "    flake8"
	@echo "        Check source code with flake8"
	@echo "    mypy"
	@echo "        Check static typing with mypy"
	@echo "    pretty"
	@echo "        Run all code formatters (black, isort)"
	@echo "    lint"
	@echo "        Run all code linters (check-black, check-isort, flake8, mypy)"
	@echo "    unittest"
	@echo "        Run unit tests"
	@echo "    generate-docs"
	@echo "        generate documentation"
	@echo "    open-docs"
	@echo "        generate documentation"
	@echo "    full-clean"
	@echo "        Remove unnecessary generated files and directories such as '__pycache__', '.coverage, etc."

.PHONY: black
black: ## Run the black tool and update files that need to
	@echo "$(BGreen)Running black$(Color_Off)"
	black --line-length $(MAX_LINE_LENGTH) $(SRC_DIR)

.PHONY: black-check
black-check:
	@echo "$(BGreen)Checking black$(Color_Off)"
	black --line-length $(MAX_LINE_LENGTH) --check $(SRC_DIR)

.PHONY: isort
isort:
	@echo "$(BGreen)Running isort$(Color_Off)"
	isort --profile black --line-length $(MAX_LINE_LENGTH) $(SRC_DIR)

.PHONY: isort-check
isort-check:
	@echo "$(BGreen)Checking isort$(Color_Off)"
	isort --line-length $(MAX_LINE_LENGTH) $(SRC_DIR) --check-only

.PHONY: mypy
mypy:  ## Run the mypy tool
	@echo "$(BGreen)Running mypy$(Color_Off)"
	mypy --config-file ./mypy.ini $(SRC_DIR)

.PHONY: flake8
flake8: ## Run the flake8 tool
	@echo "$(BGreen)Running flake8$(Color_Off)"
	@echo $(CWD)
	flake8 --max-line-length $(MAX_LINE_LENGTH) --ignore W503,E203,E402 $(SRC_DIR)

.PHONY: pretty
pretty:
pretty: isort black

.PHONY: lint
lint:
lint: black-check flake8 mypy

.PHONY: unittest
unittest:
	# test using the pytest package with the coverage plugin
	# the coverage configuration file is the .coveragerc
	pytest --cov-report term-missing --cov=src/  --cov-config=.coveragerc tests/

	# pytest produces .coverage* files and .pytest_cache
	# pause for 5 seconds until all pytest output files are written to
	# disk (some take a while)
	sleep 5

	# delete all the generated files
	rm -rf .pytest_cache/
	rm -f .coverage
	rm -f .coverage.*

.PHONY: generate-docs
generate-docs:
	# remove all .rst files except from the index
	find docs/source/ -name "*.rst" | grep -v index.rst | xargs rm
	# generate the api docs
	sphinx-apidoc -f -o docs/source/ $(SRC_DIR)
	cd docs/ && make clean && make html

.PHONY: open-docs
# Build and open in browser
open-docs: docs
	@xdg-open docs/build/html/index.html 2>/dev/null || open docs/build/html/index.html || start docs/build/html/index.html

.PHONY: full-clean
full-clean:
	@echo "$(BGreen)Full Cleaning$(Color_Off)"
	@echo "$(BGreen)Remove necessary directories$(Color_Off)"
	find $(CWD) -type d  \( -name '__pycache__' -or -name '.pytest_cache' -or -name '.mypy_cache'  \) | xargs rm -fr
	find $(CWD) -type f  \( -name '.coverage' -or -name '.coverage.*'  \) | xargs rm -fr

# For debugging
show-config:
	@echo "Current WorkDir  : $(CWD)"
	@echo "Project Base Name: $(BASENAME)"
	@echo "Source Directory : $(SRC_DIR)"
	@echo "Tests Directory  : $(TESTS_DIR)"
	@echo "Python Version   : $(PYTHON_VERSION)"