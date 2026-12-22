"""Daily YouTube report from the public YouTube Data API (views, likes, comments; no passwords needed).

    python3 yt_report.py --channel @YourHandle           # our videos + what's winning in fun-facts Shorts

The API key is never stored here: in cloud sessions the network proxy adds it to requests to
www.googleapis.com. Locally, set YT_API_KEY. Writes tracking/youtube-report-<date>.md.
Note: "stayed to watch" / retention is private and only visible in YouTube Studio, not this API.
"""
import argparse, datetime as dt, json, os, re, urllib.parse, urllib.request
from pathlib import Path

API = "https://www.googleapis.com/youtube/v3/"
KEY = os.environ.get("YT_API_KEY", "PLACEHOLDER")         # placeholder: the proxy swaps in the real key
SEARCHES = ["fun facts shorts", "animal facts shorts", "space facts shorts", "facts that sound fake",
            "human body facts shorts", "what would happen if shorts"]

def get(path, **params):
    req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(params), headers={"x-goog-api-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def secs(iso):
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return sum(int(v or 0) * k for v, k in zip(m.groups(), (3600, 60, 1))) if m else 0

def details(ids):
    out = []
    for i in range(0, len(ids), 50):
        out += get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))["items"]
    now = dt.datetime.now(dt.timezone.utc)
    rows = []
    for v in out:
        s, st = v["snippet"], v.get("statistics", {})
        age_days = max((now - dt.datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 86400, 0.04)
        views, likes, comments = (int(st.get(k, 0)) for k in ("viewCount", "likeCount", "commentCount"))
        rows.append(dict(id=v["id"], title=s["title"], channel=s["channelTitle"], published=s["publishedAt"][:10],
                         secs=secs(v["contentDetails"]["duration"]), views=views, likes=likes, comments=comments,
                         per_day=views / age_days, like_rate=100 * likes / views if views else 0))
    return rows

def ours(handle):
    ch = get("channels", part="contentDetails,statistics,snippet", forHandle=handle.lstrip("@"))["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [it["contentDetails"]["videoId"] for it in get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50)["items"]]
    return ch, details(ids)

def winners(days=30):
    after = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    ids = []
    for q in SEARCHES:
        ids += [it["id"]["videoId"] for it in get("search", part="id", q=q, type="video", videoDuration="short",
                                                    order="viewCount", publishedAfter=after, maxResults=15)["items"]]
    rows = [r for r in details(list(dict.fromkeys(ids))) if r["secs"] <= 180]
    return sorted(rows, key=lambda r: -r["views"])

def table(rows, who=True):
    h = "| Video | " + ("Channel | " if who else "") + "Posted | Length | Views | Views/day | Likes | Like % | Comments |\n"
    h += "|---" * (8 + who) + "|\n"
    for r in rows:
        t = r["title"].replace("|", "/")[:70]
        h += f"| [{t}](https://youtube.com/shorts/{r['id']}) | " + (f"{r['channel'].replace('|', '/')} | " if who else "")
        h += f"{r['published']} | {r['secs']}s | {r['views']:,} | {r['per_day']:,.0f} | {r['likes']:,} | {r['like_rate']:.1f}% | {r['comments']:,} |\n"
    return h

def median(xs): xs = sorted(xs); return xs[len(xs) // 2] if xs else 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--channel", required=True); ap.add_argument("--days", type=int, default=30)
    a = ap.parse_args()
    ch, mine = ours(a.channel); top = winners(a.days)
    today = dt.date.today().isoformat(); st = ch["statistics"]
    md = [f"# YouTube report {today}: {ch['snippet']['title']}\n",
          f"Subscribers: {int(st.get('subscriberCount', 0)):,} · total views: {int(st.get('viewCount', 0)):,} · videos: {st.get('videoCount')}\n",
          "## Our videos (newest first)\n", table(mine, who=False),
          f"\n## Top fun-facts Shorts from the last {a.days} days (by views)\n", table(top[:25]),
          "\n## Benchmarks\n",
          f"- Top 25 median: {median([r['views'] for r in top[:25]]):,} views, {median([r['like_rate'] for r in top[:25]]):.1f}% likes, "
          f"{median([r['secs'] for r in top[:25]])}s long.\n",
          f"- Ours median: {median([r['views'] for r in mine]):,} views, {median([r['like_rate'] for r in mine]):.1f}% likes, "
          f"{median([r['secs'] for r in mine])}s long.\n",
          "- Retention (\"stayed to watch\") is only in YouTube Studio: ask the owner for a screenshot.\n"]
    out = Path(__file__).resolve().parents[2] / "tracking" / f"youtube-report-{today}.md"
    out.write_text("".join(md)); print(out)
