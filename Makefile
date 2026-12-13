.PHONY: test lint typecheck security

test:
	pytest --cov=androidpincrack --cov-report=term-missing
lint:
	ruff check .
typecheck:
	mypy src/androidpincrack
security:
	bandit -r src/androidpincrack
	pip-audit
