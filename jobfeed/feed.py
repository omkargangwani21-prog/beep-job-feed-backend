"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.casefold().split())
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums), default=None)

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            " ".join(j["company"].casefold().split()),
            " ".join(j["title"].casefold().split()),
            normalize_city(j["city"]),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Return matching listings with canonical cities, newest first."""
    target_city = normalize_city(city) if city else None
    query = (role_contains or "").strip().casefold()
    listings = fresher_feed(jobs) if fresher_only else (
        dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)
    )
    matches = [
        j for j in listings
        if (not target_city or j["city"] == target_city)
        and query in j["title"].casefold()
    ]
    return sorted(matches, key=lambda j: j["posted_on"], reverse=True)
