.PHONY: install test unit lab01 lab02 lab03 lab04 coverage html clean

install:
	poetry install

test: lab01 lab02 lab03 lab04

lab01:
	cd lab01_unittest && poetry run python -m unittest -v

lab02:
	cd lab02_pytest && poetry run pytest -v

unit:
	cd lab02_pytest && poetry run pytest -m unit -v

lab03:
	cd lab03_coverage && poetry run pytest -v

lab04:
	cd lab04_integration && poetry run pytest -m integration -v

coverage:
	cd lab03_coverage && poetry run pytest --cov=app --cov-branch --cov-report=term-missing

html:
	cd lab03_coverage && poetry run pytest --cov=app --cov-branch --cov-report=html

clean:
	rm -rf .pytest_cache htmlcov .coverage coverage.xml */.pytest_cache */htmlcov */.coverage */coverage.xml
