"""Refresh the public workbench. No credentials or non-public APIs."""
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

import build

OWNER = "ZaneRamseyGP"
ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ("omarchy-settings", "omarchy-control-center", "omarchy-health")
UPSTREAM = ("joshuaswarren/omarchy-mlx", "omacom/omarchy", "Alexays/Waybar", "yaml/go-yaml")



def get(endpoint, **params):
    url = "https://api.github.com/" + endpoint + "?" + urlencode(params)
    req = Request(url, headers={"User-Agent": "ZaneRamseyGP-public-workbench"})
    with urlopen(req, timeout=25) as response:
        return json.load(response)


def collect():
    entries = []
    for repo in PROJECTS:
        name = f"{OWNER}/{repo}"
        meta = get(f"repos/{name}")
        if meta["private"] or meta["fork"] or meta["full_name"] != name:
            raise ValueError("Project identity changed")
        history = get(f"repos/{name}/commits", per_page=1)
        h = history[0]
        if not re.fullmatch("[a-f0-9]{40}", h["sha"]):
            raise ValueError("Bad revision")
        entries.append((h["commit"]["committer"]["date"], "Project", repo,
                        name+"/commit/"+h["sha"], h["commit"]["message"]))
        for r in get(f"repos/{name}/releases", per_page=5):
            if not r["draft"] and not r["prerelease"] and r["published_at"]:
                tag = quote(r["tag_name"],safe="")
                entries.append((r["published_at"],"Release",repo,
                                name+"/releases/tag/"+tag,r["tag_name"]))
                break
    scope = " ".join("repo:"+repo for repo in UPSTREAM)
    for condition in ("is:merged", "is:open"):
        data = get("search/issues", q=f"{scope} is:pr is:public author:{OWNER} {condition}",
                   sort="updated" if condition=="is:merged" else "created",order="desc",per_page=50)
        if data["incomplete_results"]:
            raise ValueError("Incomplete search")
        for item in data["items"]:
            repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
            if repo not in UPSTREAM or item["user"]["login"] != OWNER:
                continue
            number = str(int(item["number"]))
            merged = item["pull_request"].get("merged_at")
            if not merged and item["state"]!="open":
                continue
            entries.append(((merged or item["created_at"]), "Merged" if merged else "Opened",
                            repo.split("/")[1]+" #"+number,repo+"/pull/"+number,item["title"]))
    return sorted(entries, reverse=True)


def select(entries):
    result = []
    for lane,count in (("Merged",2), ("Opened",1), ("Project",2), ("Release",1)):
        result.extend([row for row in entries if row[1]==lane][:count])
    if not result:
        raise ValueError("No public work")
    return [(stamp[:10], *rest) for stamp,*rest in sorted(result,reverse=True)]



def write(rows):
    records=[]
    for stamp,kind,name,target,title in rows:
        date.fromisoformat(stamp)
        if not re.fullmatch(r"[a-zA-Z0-9_./%-]+",target):
            raise ValueError("Unexpected public path")
        records.append(dict(date=stamp,kind=kind,name=name,path=target,
                            title=" ".join(title.splitlines()[0].split())[:120]))
    (ROOT/"activity.json").write_text(json.dumps(records,indent=2)+"\n")
    build.main()


if __name__=="__main__":
    write(select(collect()))
