#----- Comands -----
VENV = venv
PYTHON = $(VENV)/bin/python3
MYPY = $(VENV)/bin/mypy
FLAKE8 = $(VENV)/bin/flake8
PIP = $(VENV)/bin/pip
CONFIG_FILE=config.txt
#----- Targets -----
.PHONY: help, install, lint, run, debug, clean, build, clean_build

help:
	@echo "***Wellcome to our project!***"
	@echo "Comands available:"
	@echo "  help    - show this help message"
	@echo "  run     - run the main program"
	@echo "  lint    - analyze the code with flake8 and mypy"
	@echo "  debug   - run the main program with the debugger"
	@echo "  clean   - remove temporary files and cache"
	@echo "  install  - install the dependencies from requirements.txt"

install: requirements.txt
	@echo "Creating env"
	python3 -m venv $(VENV) 
	@echo "Install requirements"
	$(PIP) install -r requirements.txt

lint:
	@echo "Executing Mypy"
	$(MYPY) . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	
	@echo "Executing flake8"
	$(FLAKE8) . --exclude=$(VENV)

run: install
	@echo "Executing program"
	$(PYTHON) fly-in.py $(CONFIG_FILE)

debug:
	@echo "Debug"
	$(PYTHON) -m pdb fly-in.py $(CONFIG_FILE)

clean:
	rm -rf __pycache__
	rm -rf $(VENV)

clean_build:
	rm -r maze_generator.egg-info
	rm -r dist

build:
	@echo "Creating package"
	python3 -m build