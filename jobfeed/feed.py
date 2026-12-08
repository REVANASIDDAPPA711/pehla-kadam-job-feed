"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}
_TRACKING_KEYS = {"fbclid", "gclid"}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize whitespace, casing and known city aliases."""
    c = " ".join(str(city or "").split())
    if not c:
        return ""
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience or "").casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    if not nums:
        return None
    value = min(float(n) for n in nums)
    return int(value) if value.is_integer() else value


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts, ignoring case and URL tracking parameters."""
    seen, out = set(), []
    for j in jobs:
        k = (str(j.get("company", "")).strip().casefold(),
             str(j.get("title", "")).strip().casefold(),
             normalize_city(j.get("city", "")).casefold())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city", "")))
            for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title substring; sort newest posts first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [j for j in results if normalize_city(j.get("city", "")).casefold() == wanted_city]
    if role_contains:
        needle = str(role_contains).strip().casefold()
        results = [j for j in results if needle in str(j.get("title", "")).casefold()]
    return sorted(results, key=lambda j: str(j.get("posted_on", "")), reverse=True)
