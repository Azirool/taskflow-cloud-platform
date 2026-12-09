#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$PROJECT_ROOT"

echo "===================================="
echo "TaskFlow Environment Bootstrap"
echo "===================================="

echo "[1/5] Checking prerequisites..."

if ! command -v python3 >/dev/null 2>&1; then
	echo "ERROR: Python 3 is not installed." >&2
	exit 1
fi

python3 --version

echo "[2/5] Preparing virtual environment..."

if [[ ! -d ".venv" ]]; then
	python3 -m venv .venv
	echo "Virtual environment created."
else
	echo "Existing virtual environment found."
fi

echo "[3/5] Installing dependencies..."

.venv/bin/python -m pip install -r requirement-dev.txt

echo "[4/5] Preparing configuration files..."

umask 077

if [[ ! -f ".env" ]]; then
	cp .env.example .env
	echo "Created .env. Configure database credentials."
else
	echo "Existing .env preserved"
fi

if [[ ! -f ".env.test" ]]; then
	cp .env.test.example .env.test
	echo "Created .env.test Configure test credentials"
else
	echo "Existing .env.test preserved"
fi

chmod 600 .env .env.test

echo "[5/5] Validating dependencies..."

.venv/bin/python -m pip check

echo "===================================="
echo "Environment preparation completed"
echo "===================================="

echo "Activate environment: source .venv/bin/activate"
echo "Verifydatabase credentials before running the application"
echo "PostgreSQL databases and schemas must already exist"
