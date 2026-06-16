#!/usr/bin/env python3
"""IndexNow 즉시 색인 통보 스크립트.

IndexNow 한 곳에 제출하면 참여 검색엔진(빙·네이버·얀덱스 등)에 함께 전달됩니다.
구글은 IndexNow에 참여하지 않으므로 google_index.py(Indexing API)를 별도로 사용하세요.

사용법:
    python3 indexnow.py                 # sitemap.xml 의 모든 URL 통보
    python3 indexnow.py URL [URL ...]   # 특정 URL만 통보(글 1건 올렸을 때)

배포 후, 키 파일(https://도메인/{KEY}.txt)이 실제로 열려야 통보가 수락됩니다.
BASE_URL 이 예시 도메인이면 거부되므로 content/site.py 의 BASE_URL 을 먼저 실도메인으로 바꾸세요.
"""
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content.site import BASE_URL, INDEXNOW_KEY  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
# api.indexnow.org 는 모든 참여 엔진에 자동 전파한다.
ENDPOINTS = ["https://api.indexnow.org/indexnow"]


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>(.*?)</loc>", f.read())


def submit(urls):
    base = BASE_URL.rstrip("/")
    host = re.sub(r"^https?://", "", base)
    if "example" in host:
        sys.exit("BASE_URL 이 예시 도메인입니다. content/site.py 의 BASE_URL 을 실도메인으로 변경 후 다시 실행하세요.")
    payload = json.dumps({
        "host": host,
        "key": INDEXNOW_KEY,
        "keyLocation": f"{base}/{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }).encode("utf-8")

    for endpoint in ENDPOINTS:
        req = urllib.request.Request(
            endpoint, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                print(f"[{resp.status}] {endpoint} — {len(urls)}건 제출")
        except urllib.error.HTTPError as e:
            # 200/202 외 응답 본문도 그대로 보여준다(202=수락, 200=OK).
            print(f"[{e.code}] {endpoint} — {e.read().decode(errors='ignore')[:200]}")
        except Exception as e:  # noqa: BLE001
            print(f"[ERR] {endpoint} — {e}")


if __name__ == "__main__":
    urls = sys.argv[1:] or sitemap_urls()
    print(f"IndexNow 제출 대상 {len(urls)}건 (key {INDEXNOW_KEY[:8]}…)")
    submit(urls)
