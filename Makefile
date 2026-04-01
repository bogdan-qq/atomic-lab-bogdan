.PHONY: install lint test run clean

VENV = venv
VENV_BIN = $(VENV)/Scripts
PY = py

install:
	$(PY) -m venv $(VENV)
	$(VENV_BIN)/pip install --upgrade pip
	$(VENV_BIN)/pip install -r requirements.lock.txt
	$(VENV_BIN)/pip install black flake8 pytest pre-commit

lint:
	$(VENV_BIN)/flake8 app.py test_app.py || true
	$(VENV_BIN)/black --check app.py test_app.py || true

test:
	$(VENV_BIN)/pytest test_app.py -v

run:
	$(VENV_BIN)/$(PY) app.py

clean:
	Remove-Item -Recurse -Force $(VENV) -ErrorAction SilentlyContinue
	Get-ChildItem -Recurse -Directory __pycache__ | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue