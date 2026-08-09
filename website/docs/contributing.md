---
id: contributing
title: Contributing
sidebar_position: 9
description: How to contribute to Darbit, coding conventions, the pull request workflow, and how to propose a new model family or task.
keywords: [darbit contributing, pull request workflow, coding conventions, open source]
---

# Contributing

Darbit is open source under AGPL-3.0, and contributions of every size are welcome, from typo fixes in the docs to new model families.

## Before you start

1. **Search first.** Check open issues and pull requests for related work before starting, and search the codebase for existing utilities before adding a new one. Darbit favors extending an existing owner over adding a parallel abstraction.
2. **Open an issue for anything non-trivial.** For bug fixes, a minimal reproducible example speeds up triage enormously. For features, a short design discussion before implementation avoids wasted work.
3. **Keep changes minimal and focused.** One logical change per pull request. Unrelated cleanup, speculative flags, and compatibility shims outside the scope of the change are discouraged.

## Development setup

```bash
git clone https://github.com/darbotlm/darbit.git
cd darbit
pip install -e ".[dev,export-base,solutions]"
```

## Running tests

```bash
# Full suite with coverage
pytest -n auto --dist=loadfile --cov=darbit/ --cov-report=xml tests/

# A single file or test
pytest tests/test_python.py
pytest tests/test_python.py::test_predict_img -v

# Include slow tests (excluded by default)
pytest --slow tests/
```

Tests exercise live network downloads for weights and sample assets, so a working internet connection is expected during test runs.

## Formatting and linting

```bash
ruff format .
ruff check --fix .
```

Ruff is the source of truth for formatting and linting, configured in `pyproject.toml` with a 120-character line length and Google-style docstrings. Automated formatting bots may also run on pull requests; pull their commits before pushing further changes rather than overwriting them.

## Pull request workflow

1. Create a feature branch from `main` and open a pull request early, even as a draft, to get visibility.
2. Address automated review feedback and any bot-applied formatting commits.
3. Rebase on `main` (`git pull --rebase`) rather than merging, and never force-push over commits you did not author.
4. Keep the pull request description accurate as the change evolves; reviewers rely on it to understand intent, not just the diff.
5. Once reviews are resolved and checks pass, a maintainer merges the pull request.

## Proposing a new model family or task

New model families and tasks follow the pattern described in [Architecture](./architecture.md#adding-a-task-or-model-family):

1. A Trainer/Validator/Predictor triplet under `darbit/models/<family>/<task>/`.
2. A wiring entry in that family's `task_map`.
3. A model class in `darbit/nn/tasks.py` if new head logic is required.
4. A model architecture YAML under `darbit/cfg/models/`.

Open an issue describing the target architecture and its expected accuracy/speed tradeoff before submitting a large model-family pull request, so maintainers can weigh in on design before significant implementation work begins.

## Documentation contributions

This website lives under `website/` in the repository and is built with Docusaurus. Every page includes an **Edit this page** link at the bottom that opens the corresponding Markdown file directly on GitHub for quick fixes.

## Code of conduct

All contributors are expected to follow the project's code of conduct: be respectful, assume good faith, and keep discussion focused on the technical merits of a change.

## Getting help

- **Bug reports and feature requests**: [GitHub Issues](https://github.com/darbotlm/darbit/issues)
- **Questions and discussion**: [GitHub Discussions](https://github.com/darbotlm/darbit/discussions)

Continue to [Roadmap](./roadmap.md) to see the direction the project is headed, or back to [Overview](./overview.md).
