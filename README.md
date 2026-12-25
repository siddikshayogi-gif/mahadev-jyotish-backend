# Mahadev Jyotish Backend

A Python 3.12 FastAPI service for chart calculations, questions in Hindi and English, and report generation. The code separates HTTP routes, request and response models, and calculation services. Interpretations are for personal exploration.

## Try the date parser offline

From the repository root, run the following with Python 3.12. No provider account, network connection or database is needed for this test.

```sh
python -m unittest discover -s tests -p test_date_extractor.py -v
```

For example, the parser should select **12 March**, even when a question begins with a count.

```python
from app.services.ai.date_extractor import DateExtractor

parser = DateExtractor()
print(parser.extract_date("5 events on 12 March 2025"))
print(parser.extract_date("१२ मार्च २०२५ की ५ घटनाएँ"))
# Both return 2025-03-12 12:00:00+00:00
```

Noon UTC is a lookup convention. It does not represent the user's local birth time. A month and year without an explicit day default to day 1. Use one target date per query.

## Run the API locally

Create a virtual environment from the repository root.

```sh
python -m venv .venv
```

Activate with `source .venv/bin/activate` on Linux or macOS, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run the following in that shell.

```sh
python -m pip install -r requirements.txt
python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(48))"
```

For a fresh checkout, place the generated SECRET_KEY line in a local UTF-8 `.env` file. Preserve any existing settings. Keep keys out of Git. See [configuration](app/core/config.py) for the default SQLite URL, optional ephemeris path and provider settings.

```sh
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open [health](http://127.0.0.1:8000/health) and look for `"status":"ok"`. Explore [interactive documentation](http://127.0.0.1:8000/docs) or [the API schema](http://127.0.0.1:8000/api/v1/openapi.json). The readiness route checks Swiss Ephemeris but currently reports fixed database and AI statuses. Verify those integrations separately before deployment.

## Where to start

| Task | Source |
| --- | --- |
| Find an HTTP endpoint | [Route registration](app/api/v1/router.py) |
| Inspect data contracts | [Schemas](app/schemas) |
| Understand chart calculations | [Astrology services](app/services/astrology) |
| Follow language and retrieval logic | [AI services](app/services/ai) |

## Reporting problems

Include the Python version, a minimal synthetic input, the expected result and actual output. Replace personal birth details and remove keys, photos and private logs before sharing. For parsing changes, include a failing example and run the focused tests above. Review integration scripts before running them as some may contact external services.

## Reuse

No project-wide license is declared here. Check permissions for the code, dependencies, ephemeris files and indexed source texts separately before redistribution.
