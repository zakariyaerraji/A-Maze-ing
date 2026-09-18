r = rm -rf
config = Configuration.txt
PYTHON = python3
script = a_maze_ing.py

install:
	pip install -r requirements.txt

run:
	@$(PYTHON) $(script) $(config)

build:
	@python3.13 -m build
	@echo "Package built. Files are in dist/:"

debug:
	@$(PYTHON) -m pdb $(script) $(config)

lint:
	@flake8 && mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

clean:
	@$(r) __pycache__ && $(r) .mypy_cache && cd mazegen && $(r) __pycache__
