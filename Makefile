PYTHON := .venv/bin/python
PIP := .venv/bin/pip

.PHONY: install train estimate plot shell clean


install: .venv/.requirements

.venv/.requirements: requirements.txt | .venv/pyvenv.cfg
	$(PIP) install -r requirements.txt
	touch $@

.venv/pyvenv.cfg:
	python3 -m venv .venv

train: install
	$(PYTHON) linear_regression.py

estimate: install
	$(PYTHON) estimate.py

plot: install
	$(PYTHON) plot.py

shell:
	. .venv/bin/activate && exec $${SHELL:-/bin/bash}

clean:
	rm -rf .venv theta.csv
