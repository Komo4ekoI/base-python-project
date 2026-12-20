POETRY := poetry
POE := $(POETRY) run poe

.PHONY: install fmt check watch typecheck test cov clean help

install:
	$(POETRY) install
	$(POETRY) run pre-commit install

fmt:
	$(POE) fmt

check:
	$(POE) check

watch:
	$(POE) watch

typecheck:
	$(POETRY) run mypy .

test:
	$(POETRY) run pytest

cov:
	$(POETRY) run pytest --cov

clean:
	rm -rf .pytest_cache .ruff_cache .mypy_cache .coverage htmlcov dist build

help:
	@echo "Available targets:"
	@echo "  install     - Install project dependencies"
	@echo "  fmt         - Format code using black"
	@echo "  check       - Run code checks (ruff, mypy, isort)"
	@echo "  watch       - Watch for file changes and report issues (no auto-fix)"
	@echo "  typecheck   - Run type checking with mypy"
	@echo "  test        - Run tests with pytest"
	@echo "  cov         - Run tests with coverage reporting"
	@echo "  clean       - Clean up temporary files and caches"
