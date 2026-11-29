# AI Engineer Journey

My practice repo for learning to become an AI engineer. Each folder holds small exercises and projects, added as I learn.

## Contents

| Folder | What it covers |
|---|---|
| [`python/library-management`](python/library-management) | A library system practicing classes, properties, inheritance, dunder methods, and dataclasses |
| [`python/files`](python/files) | File handling practice: reading in chunks, writing, binary copy |
| [`python/JSON`](python/JSON) | JSON practice: `load`, `dump`, `loads`, `dumps`, and error handling |
| [`python/contact-book`](python/contact-book) | A contact book CLI with JSON storage, logging, custom exceptions, and `.env` config |
| [`python/type-hinting`](python/type-hinting) | Type hints, `mypy`, and Pydantic validation practice |
| [`data-analysis`](data-analysis) | NumPy and Pandas practice (loading, filtering, `groupby`, `merge`, cleaning), Matplotlib charts, and a short Titanic analysis notebook |
| [`api-practice`](api-practice) | The `requests` library: GET and POST, query parameters, status codes, headers, timeouts, and a reusable `fetch_json` helper with error handling and logging |

## Roadmap

- [x] Python OOP (classes, inheritance, dunder methods, dataclasses)
- [x] Files, JSON, exceptions, logging
- [x] Virtual environments, `requirements.txt`, `.env` files
- [x] Type hints and Pydantic
- [x] NumPy and Pandas
- [x] Matplotlib and a Titanic analysis notebook
- [x] HTTP requests with `requests`
- [ ] `async`/`await`, `asyncio` and `httpx`
- [ ] Mini projects: CLI expense tracker, API-to-Pandas report
- [ ] FastAPI
- [ ] PostgreSQL
- [ ] LLMs and vector databases
- [ ] Deployment

## Data

Data files are not committed to this repo. The Titanic notebooks in `data-analysis` expect `titanic3.csv` in a `data/` folder next to them. Download it with:

```powershell
cd data-analysis
mkdir data
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/rolandmueller/titanic/main/titanic3.csv" -OutFile "data\titanic3.csv"
```

## How to run a project

Each project folder has its own setup. For projects with a `requirements.txt`:

```powershell
cd <project-folder>
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

(These are PowerShell commands for Windows. Some projects also need a `.env` file: copy `.env.example` to `.env` first.)