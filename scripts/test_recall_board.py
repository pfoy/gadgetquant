"""Run from the root with python3 -B scripts/test_recall_board.py. Builds only in a temporary directory."""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from unittest.mock import patch

import fetch_data
from recall_board import install, snapshot

ROOT = Path(__file__).resolve().parents[1]


def fixture(i):
    # First 80 have 40 battery hits. Remaining 90 have 52.
    term = "Battery" if i < 40 or 80 <= i < 132 else "Heater"
    return dict(RecallID=i+1, RecallNumber=str(30000+i), RecallDate="2026-12-10",
                Title=f"{term} fixture {i}", Description="", Hazards=[], Products=[],
                URL=f"https://www.cpsc.gov/Recalls/2026/fixture-{i}")


def run():
    raw = [fixture(i) for i in range(170)]
    raw[-1].update(Products=[dict(Name="First"), dict(Name="Second", Model="SuffixB", NumberOfUnits="About 12 in Canada")],
                   Manufacturers=[dict(Name="Maker")], Importers=[dict(Name="Importer")],
                   Hazards=[dict(Name="Long " * 80), dict(Name="Second hazard")],
                   Remedies=[dict(Name="First remedy"), dict(Name="Second remedy")])
    december = snapshot(raw, "2026-12-14T00:00:00Z")
    assert december["batteryRecallCount"] == 92
    assert december["recalls"][-1]["official"] == raw[-1]
    assert not december["recalls"][0]["hazard"]
    partial = dict(december, recalls=december["recalls"][:80])
    partial["recalls"][0].update(company="Consumer Electronics Brand", hazard="Fire, burn, or electrical hazard")
    january = snapshot(raw + [dict(fixture(170), RecallDate="2027-01-02")], "2027-01-03T00:00:00Z")
    for bad in [[], raw * 2, [dict(raw[0], URL="javascript:bad")], [dict(raw[0], RecallDate="2028-01-01")]]:
        try:
            snapshot(bad, january["fetchedAt"])
        except ValueError:
            continue
        raise AssertionError("Invalid snapshot accepted")
    with tempfile.TemporaryDirectory() as directory:
        site = Path(directory)
        for folder in ["src", "public"]:
            shutil.copytree(ROOT / folder, site / folder)
        for name in ["package.json", "astro.config.mjs", "tsconfig.json"]:
            shutil.copy(ROOT / name, site / name)
        (site / "node_modules").symlink_to(ROOT / "node_modules")
        path = site / "src/data/cpsc_recalls.json"
        current = json.loads(path.read_text())
        for mode, data in [("current", current), ("partial", partial), ("january", january)]:
            path.write_text(json.dumps(data))
            subprocess.run(["npm", "run", "build"], cwd=site, check=True, stdout=subprocess.DEVNULL)
            subprocess.run(["node", ROOT / "scripts/test_recall_render.mjs", mode], cwd=site, check=True)
        before = path.read_bytes()
        with patch.object(fetch_data, "DATA_DIR", str(path.parent)), patch.object(fetch_data, "fetch_json", side_effect=TimeoutError("fixture")):
            assert fetch_data.pull_cpsc_electronics() == january
        try:
            install(path, dict(december, fetchedAt="2027-01-04T00:00:00Z"))
        except ValueError:
            pass
        else:
            raise AssertionError("Missing record accepted")
        assert path.read_bytes() == before


if __name__ == "__main__":
    run()
