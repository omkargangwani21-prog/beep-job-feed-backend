# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
From the project root, use Python 3.10+ to install dependencies, run the tests and start the API.

```sh
python -m pip install -r requirements.txt pytest
python -m pytest -q
python -m uvicorn jobfeed.api:app
```

Open <http://127.0.0.1:8000/jobs?city=Pune&q=analyst> for matching fresher listings, newest first.
