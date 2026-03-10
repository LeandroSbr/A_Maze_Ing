PYTHON      = venv/bin/python
PIP         = venv/bin/pip
MAIN        = Src/a_maze_ing.py
CONFIG      = Data/config.txt
TEST        = Data/test/test.txt
MAZEGEN_SRC = ./mazegen-1.0/
MAZEGEN_WHL = ./mazegen-1.0.0-py3-none-any.whl
MLX_WHL     = ./Attachments/mlx-2.2-py3-none-any.whl
REQUIREMENTS = requirements.txt
FLAKE8      = venv/bin/flake8
MYPY        = venv/bin/mypy

run: build_lib
	$(PYTHON) $(MAIN) $(CONFIG)
test: build_lib
	$(PYTHON) $(MAIN) --test $(TEST)
env:
	test -d venv || python3 -m venv venv

build_lib: install
	$(PIP) wheel $(MAZEGEN_SRC) --no-deps --no-build-isolation -w .
	rm -rf $(MAZEGEN_SRC)build
	$(PIP) install $(MAZEGEN_WHL) --force-reinstall

install: env
	$(PIP) install -r $(REQUIREMENTS)
	$(PIP) install $(MLX_WHL) --force-reinstall
	
debug: install
	$(PYTHON) -m pdb $(MAIN)

clean:
	rm -rf Src/__pycache__
	rm -rf ./.mypy_cache
	rm -rf $(MAZEGEN_SRC)mazegen.egg-info
	rm -rf $(MAZEGEN_WHL)

lint: install
	$(FLAKE8) Src
	$(FLAKE8) mazegen-1.0
	$(MYPY) Src --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	$(MYPY) mazegen-1.0 --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: install
	$(FLAKE8) Src
	$(FLAKE8) mazegen-1.0
	$(MYPY) Src --strict
	$(MYPY) mazegen-1.0 --strict