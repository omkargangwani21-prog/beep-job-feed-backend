from pathlib import Path

from fastapi import FastAPI

from .feed import load, search

app = FastAPI()
jobs = load(Path(__file__).resolve().parents[1] / "data" / "jobs.json")


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    return search(jobs, city=city, role_contains=q)
