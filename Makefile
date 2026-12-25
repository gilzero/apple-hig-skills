# @file: Makefile
# @desc: project checks and HIG drift

.PHONY: qc check drift

qc:
	uvx ruff format .
	uvx ruff check . --fix
	uvx mypy
	python3 scripts/check.py

check:
	python3 scripts/check.py

drift:
	python3 scripts/hig_drift.py
