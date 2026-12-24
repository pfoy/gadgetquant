"""CPSC discovery board. The lower bound is an archive boundary, not the current year."""
import hashlib
import json
import re
from datetime import date
from pathlib import Path

START = "2026-01-01"
URL = f"https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart={START}"
TECH = re.compile(
    r"\b(power bank|battery|batteries|lithium|charger|charging|usb|laptop|phone|smartphone|tablet|"
    r"e-bike|ebike|scooter|hoverboard|smart|speaker|headphone|earbud|led|light|lamp|heater|"
    r"electronic|adapter|cord|surge|power strip|router|camera|watch|drone|vacuum|espresso|air fryer|"
    r"microwave|appliance|generator|solar|inverter|button cell|coin battery)\b",
    re.I,
)
BATTERY = re.compile(r"lithium|battery|batteries|power bank|button cell|coin battery", re.I)
PARTIES = ("Manufacturers", "Importers", "Distributors", "Retailers")
REVIEWS = Path(__file__).with_name("recall_reviews.json")


def fingerprint(item):
    return hashlib.sha256(json.dumps(item, sort_keys=True).encode()).hexdigest()


def names(rows):
    return [row["Name"] for row in rows if row.get("Name")]


def snapshot(raw, timestamp):
    reviews = json.loads(REVIEWS.read_text())
    if not isinstance(raw, list) or not raw:
        raise ValueError("Empty or invalid CPSC response")
    ids, numbers, records = set(), set(), []
    for item in raw:
        rid, number = item["RecallID"], item["RecallNumber"]
        day = date.fromisoformat(item["RecallDate"][:10]).isoformat()
        if not rid or not number or rid in ids or number in numbers or not START <= day <= timestamp[:10]:
            raise ValueError(f"Check CPSC identity or date for {number}")
        ids.add(rid)
        numbers.add(number)
        title = item["Title"].strip()
        description = item["Description"] or ""
        hazard = "\n".join(names(item["Hazards"] or []))
        fields = {"title": title, "description": description, "hazard": hazard}
        reasons = {k: sorted(set(TECH.findall(v.lower()))) for k, v in fields.items()}
        if not any(reasons.values()):
            continue
        url = item["URL"].replace("https:/www.cpsc.gov/", "https://www.cpsc.gov/")
        if not title or not re.fullmatch(r"https://(?:www\.)?cpsc\.gov/Recalls/\S+", url):
            raise ValueError(f"Check CPSC link or title for {number}")
        products = item["Products"] or []
        parties = {key: names(item.get(key) or []) for key in PARTIES}
        review = reviews.get(number, {})
        records.append({
            "recallNumber": number, "date": day, "url": url, **fields,
            "batteryRelated": any(BATTERY.search(v) for v in fields.values()),
            "matches": {k: v for k, v in reasons.items() if v},
            "categories": review["categories"] if review.get("sha256") == fingerprint(item) else [],
            "product": " / ".join(names(products)),
            "units": " / ".join(p["NumberOfUnits"] for p in products if p.get("NumberOfUnits")),
            "company": " / ".join(n for role in PARTIES for n in parties[role]),
            "parties": parties, "official": item,
        })
    records.sort(key=lambda r: r["date"], reverse=True)
    return dict(fetchedAt=timestamp, source=URL, start=START, totalCpsc=len(raw),
                electronicsCount=len(records), batteryRecallCount=sum(r["batteryRelated"] for r in records),
                recalls=records)


def validate_refresh(old, data):
    previous = {r["recallNumber"] for r in old["recalls"]}
    if (old["fetchedAt"] > data["fetchedAt"] or len(data["recalls"]) < old["electronicsCount"]
            or data["totalCpsc"] < old.get("totalCpsc", old.get("totalCpsc2026", 0))
            or previous.difference(r["recallNumber"] for r in data["recalls"])):
        raise ValueError("Review missing or older CPSC records before replacing the archive")


def install(path, data):
    if __package__:
        from .recall_snapshots import replace
    else:
        from recall_snapshots import replace
    replace(path, json.dumps(data, ensure_ascii=False, indent=2).replace('—',r'\u2014').encode(), validate=validate_refresh)
