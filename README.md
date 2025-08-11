# SQL Analytics Starter

A clean starter for SQL analytics with **DuckDB** and **jupysql** (src/ layout, tests, pre-commit, CI).

![CI](https://github.com/<USER>/sql-analytics-starter/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚀 Quickstart (Windows / macOS / Linux)
```bash
pip install -U pip
pip install -e .
pip install black ruff pytest pre-commit
pre-commit install
pytest -q