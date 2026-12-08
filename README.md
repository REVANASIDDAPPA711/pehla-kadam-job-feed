# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend API

The backend track is implemented with Python's standard library (no web framework required):

```bash
python server.py
```

Then request `http://localhost:8000/jobs?city=Pune&q=analyst`. Results are JSON and sorted by `posted_on` newest first. The feed defaults to fresher-only; pass `fresher_only=false` to include all deduplicated jobs. The filtering logic is also available as `search(jobs, city=None, role_contains=None, fresher_only=True)`.

Run tests from the repository root with:

```bash
PYTHONPATH=. pytest -q
```
