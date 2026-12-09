"""GitHub 커밋 기록으로 시간대/요일별 커밋 통계를 만들어 README에 넣는 스크립트.

WakaTime 없이 GitHub 검색 API(공개 커밋)만 사용합니다.
README.md 안의 <!--START_SECTION:commits--> ~ <!--END_SECTION:commits--> 사이를 교체합니다.
"""
import collections
import datetime
import json
import os
import re
import unicodedata
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

USER = os.environ.get("GH_USER", "welikeWatermelon")
TOKEN = os.environ.get("GH_TOKEN", "")
TZ = ZoneInfo("Asia/Seoul")
README = os.environ.get("README_PATH", "README.md")
BAR = 25


def get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "commit-stats"}
    if TOKEN:
        try:
            req = urllib.request.Request(url, headers={**headers, "Authorization": f"Bearer {TOKEN}"})
            with urllib.request.urlopen(req) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            # Actions 기본 토큰은 일부 API(커밋 검색 등)에서 403 → 토큰 없이 다시 요청
            if e.code not in (401, 403):
                raise
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as r:
        return json.load(r)


def own_repos():
    repos, page = [], 1
    while True:
        batch = get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner")
        repos += [r for r in batch if not r["fork"]]
        if len(batch) < 100:
            return repos
        page += 1


def commit_times():
    # 검색 API는 Actions 토큰으로 결과가 비는 경우가 있어, 저장소별 커밋 목록을 직접 읽음
    times = []
    for repo in own_repos():
        if repo.get("size", 0) == 0:
            continue
        for page in range(1, 6):  # 저장소당 최대 500건
            try:
                batch = get(f"https://api.github.com/repos/{repo['full_name']}/commits"
                            f"?author={USER}&per_page=100&page={page}")
            except urllib.error.HTTPError:
                break
            for c in batch:
                d = c["commit"]["author"]["date"]
                times.append(datetime.datetime.fromisoformat(d.replace("Z", "+00:00")).astimezone(TZ))
            if len(batch) < 100:
                break
    return times


def languages():
    return collections.Counter(r["language"] for r in own_repos() if r["language"])


def bar(pct):
    filled = round(pct / 100 * BAR)
    return "█" * filled + "░" * (BAR - filled)


def width(text):
    # 한글·이모지는 코드 블록에서 두 칸을 차지하므로 표시 폭으로 계산
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 0 if unicodedata.combining(ch) else 1
               for ch in text)


def pad(text, size):
    return text + " " * max(0, size - width(text))


def rows(pairs, unit):
    total = sum(v for _, v in pairs) or 1
    out = []
    for name, v in pairs:
        pct = v / total * 100
        out.append(f"{pad(name, 16)}{f'{v} {unit}':>12}   {bar(pct)}   {pct:5.2f} %")
    return "\n".join(out)


def build():
    times = commit_times()
    if not times:
        raise RuntimeError("no commits found")
    slots = collections.Counter()
    for t in times:
        h = t.hour
        slots["morning" if 6 <= h < 12 else "day" if 12 <= h < 18 else "evening" if 18 <= h < 24 else "night"] += 1
    slot_def = [("morning", "🌞 아침", "06-12시"), ("day", "🌆 낮", "12-18시"),
                ("evening", "🌃 저녁", "18-24시"), ("night", "🌙 새벽", "00-06시")]
    top_slot = max(slot_def, key=lambda s: slots[s[0]])

    days = collections.Counter(t.weekday() for t in times)
    day_names = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
    top_day = day_names[max(range(7), key=lambda i: days[i])]

    langs = languages().most_common(5)

    now = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
    return f"""**{top_slot[1]}({top_slot[2]})에 커밋을 가장 많이 해요**

```text
{rows([(f"{s[1]} {s[2]}", slots[s[0]]) for s in slot_def], "commits")}
```

📅 **{top_day}에 가장 많이 작업해요**

```text
{rows([(day_names[i], days[i]) for i in range(7)], "commits")}
```

💻 **저장소 주 언어**

```text
{rows(langs, "repos")}
```

<sub>공개 커밋 {len(times)}건 기준 · {now} KST 자동 갱신</sub>
"""


def main():
    text = open(README, encoding="utf-8").read()
    try:
        section = build()
    except Exception as e:  # API 오류 시 기존 내용을 유지
        body = e.read().decode(errors="ignore")[:300] if hasattr(e, "read") else ""
        print(f"commit stats skipped: {e} {getattr(e, 'url', '')} {body}")
        return
    new = re.sub(r"(<!--START_SECTION:commits-->).*?(<!--END_SECTION:commits-->)",
                 lambda m: f"{m.group(1)}\n{section}\n{m.group(2)}", text, flags=re.S)
    open(README, "w", encoding="utf-8").write(new)


if __name__ == "__main__":
    main()
