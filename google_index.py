#!/usr/bin/env python3
"""구글 Indexing API 색인 통보 스크립트.

구글은 IndexNow에 참여하지 않으므로, 즉시 색인 통보가 필요하면 이 스크립트를 사용합니다.
(참고: 구글의 sitemap ping 엔드포인트는 2023년 폐지되어 더 이상 동작하지 않습니다.
 따라서 sitemap ping 대신 이 Indexing API 또는 Search Console 사이트맵 제출을 사용합니다.)

사전 준비(최초 1회):
  1. Google Cloud 프로젝트에서 "Indexing API" 활성화
  2. 서비스 계정 생성 → JSON 키 발급
  3. Google Search Console 속성에 그 서비스 계정 이메일을 '소유자'로 추가
  4. pip install google-auth
  5. 환경변수로 키 경로 지정: export GOOGLE_APPLICATION_CREDENTIALS=/path/key.json

사용법:
    python3 google_index.py                 # sitemap.xml 의 모든 URL 통보(URL_UPDATED)
    python3 google_index.py URL [URL ...]   # 특정 URL만 통보
    python3 google_index.py --remove URL    # 삭제 통보(URL_DELETED)

주의: Indexing API 일일 쿼터(기본 200건)가 있으며, 공식 지원 대상은 JobPosting/
BroadcastEvent 구조화 데이터 페이지입니다. 일반 페이지에도 흔히 쓰이나 색인을 보장하지는 않습니다.
"""
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content.site import BASE_URL  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"
SCOPES = ["https://www.googleapis.com/auth/indexing"]


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>(.*?)</loc>", f.read())


def get_token():
    cred_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not cred_path or not os.path.exists(cred_path):
        sys.exit("GOOGLE_APPLICATION_CREDENTIALS 환경변수에 서비스 계정 JSON 경로를 지정하세요.")
    try:
        from google.oauth2 import service_account
        import google.auth.transport.requests
    except ImportError:
        sys.exit("google-auth 가 필요합니다:  pip install google-auth")
    creds = service_account.Credentials.from_service_account_file(cred_path, scopes=SCOPES)
    creds.refresh(google.auth.transport.requests.Request())
    return creds.token


def notify(urls, removed=False):
    token = get_token()
    kind = "URL_DELETED" if removed else "URL_UPDATED"
    ok = 0
    for url in urls:
        body = json.dumps({"url": url, "type": kind}).encode("utf-8")
        req = urllib.request.Request(
            ENDPOINT, data=body, method="POST",
            headers={"Authorization": f"Bearer {token}",
                     "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status == 200:
                    ok += 1
                print(f"[{resp.status}] {kind} {url}")
        except urllib.error.HTTPError as e:
            print(f"[{e.code}] {url} — {e.read().decode(errors='ignore')[:200]}")
        except Exception as e:  # noqa: BLE001
            print(f"[ERR] {url} — {e}")
    print(f"\n완료: {ok}/{len(urls)} 통보 성공")


if __name__ == "__main__":
    args = sys.argv[1:]
    removed = "--remove" in args
    args = [a for a in args if a != "--remove"]
    urls = args or sitemap_urls()
    print(f"구글 Indexing API 통보 대상 {len(urls)}건")
    notify(urls, removed=removed)
