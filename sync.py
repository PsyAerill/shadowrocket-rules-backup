"""Back up the public rule files only. No access to local Shadowrocket data."""
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SERVICES = """AI YouTube Netflix Disney HBO Spotify Telegram PayPal Twitter
Facebook Amazon Sony Nintendo Epic SteamCN Steam Game GitHub Microsoft Google
Apple BiliBili NetEaseMusic Baidu DouBan WeChat Sina Zhihu XiaoHongShu DouYin
TikTok Global China Lan""".split()
ADS = "Johnshall/Shadowrocket-ADBlock-Rules-Forever"
ROUTES = "SynlenceLab/SynlenceRule"
DEST = Path(__file__).resolve().parent / "rules"


def api(repo, endpoint):
    headers = "Accept: application/vnd.github.raw+json\n"
    if token := os.getenv("GH_TOKEN"):
        headers += f"Authorization: Bearer {token}\n"
    return subprocess.check_output(
        ["curl", "-fsS", "--max-time", "30", "--retry", "2", "-H", "@-",
         f"https://api.github.com/repos/{repo}/{endpoint}"],
        input=headers.encode(),
    )


def validate(name, data):
    lines = data.decode("utf-8-sig").splitlines()
    rows = [s.strip() for s in lines if s.strip() and not s.startswith("#")]
    if name == "sr_ad_only.conf":
        if rows[:1] != ["[Rule]"] or len(rows) < 2 or not all(
            re.fullmatch(r"(DOMAIN-SUFFIX|IP-CIDR),[^,\s]+,REJECT", s, re.I)
            for s in rows[1:]
        ):
            raise ValueError(f"{name}: expected reject-only rules")
    else:
        if not rows or f"# NAME: {Path(name).stem}" not in lines or f"# TOTAL: {len(rows)}" not in lines:
            raise ValueError(f"{name}: unexpected name or rule count")
        rule = r"^(DOMAIN(-SUFFIX|-KEYWORD|-WILDCARD)?|IP-CIDR|IP-ASN|USER-AGENT|URL-REGEX),.+"
        if not all(re.match(rule, s) for s in rows):
            raise ValueError(f"{name}: unexpected rule format")
    previous = DEST / name
    if previous.exists() and len(data) < previous.stat().st_size * 0.7:
        raise ValueError(f"{name}: size fell by more than 30%, review before replacing")


def fetch(item):
    repo, sha, path = item
    data = api(repo, f"contents/{path}?ref={sha}")
    name = path.split("/")[-1]
    validate(name, data)
    return name, data


def main():
    ad = json.loads(api(ADS, "commits/release"))["sha"]
    routes = json.loads(api(ROUTES, "commits/main"))["sha"]
    print(f"Johnshall {ad}\nSynlenceLab {routes}", flush=True)
    files = [(ADS, ad, "sr_ad_only.conf")]
    files += [(ROUTES, routes, f"Rules/Shadowrocket/{s}/{s}.list") for s in SERVICES]
    with ThreadPoolExecutor(max_workers=3) as pool:
        snapshot = dict(pool.map(fetch, files))
    # Do not write any file until both sources pass validation.
    DEST.mkdir(exist_ok=True)
    for name, data in snapshot.items():
        (DEST / name).write_bytes(data)
    print(f"Validated {len(snapshot)} files, {sum(map(len, snapshot.values()))} bytes")


if __name__ == "__main__":
    main()
