.DEFAULT_GOAL := help
SHELL = bash


.PHONY: help
help: ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: install
install: ## install dependencies
	@uv sync --all-extras --dev
	@prek install

.PHONY: lint
lint: ## lint code
	@uv run ruff check --fix src tests
	@uv run ruff format src tests

.PHONY: test
test: ## run all tests
	@uv run pytest -vv -s

.PHONY: readme
readme: ## regenerate README.md
	@uv run aoc readme
