# Declaring phony targets (not real files)
# This prevents conflicts if files have same names
.PHONY: all run install ensure-pipreqs req req-safe clean reset setup help h

all: run

run:
	python -m src.main

install:
	pip install -r requirements.txt

ensure-pipreqs:
	@pip show pipreqs > /dev/null 2>&1 || pip install pipreqs

req:
	pipreqs . --force
#	pipreqs . --force --scan-notebooks

req-safe: ensure-pipreqs req

clean:
	python -c "import os, shutil; \
[shutil.rmtree(os.path.join(dp, d), ignore_errors=True) \
for dp, dn, _ in os.walk('.') for d in dn if d == '__pycache__']; \
print('Cleaned __pycache__ folders')"

reset: clean req-safe

setup: install run

tree:
	tree /F /A | findstr /V /I "__pycache__" | findstr /V /I ".pyc" > structure.txt

help:
	@echo "Available commands:"
	@echo "  make run        -> Run the project"
	@echo "  make install    -> Install dependencies"
	@echo "  make req        -> Generate requirements (pipreqs)"
	@echo "  make req-safe   -> Ensure pipreqs then generate"
	@echo "  make clean      -> Remove cache files"
	@echo "  make reset      -> Clean + regenerate requirements"
	@echo "  make setup      -> Install + run"

h: help

code:
	export_codebase.bat