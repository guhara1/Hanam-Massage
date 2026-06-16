# 간다GO — 하남 출장마사지·홈타이 지역 SEO 사이트

경기도 하남시에서 방문형 마사지(출장마사지)·홈타이를 찾는 사용자가
본인 위치(대표 행정동·5호선 역세권·생활권 거점)에 맞는 지역 정보를 쉽게
확인할 수 있도록 만든 정적 지역 SEO 사이트입니다. 하남시는 행정구가 없으므로
메인 아래에 대표 행정동 → 역세권 → 생활권 순으로 구조를 둡니다.

- **상호:** 간다GO
- **예약전화:** 0508-202-4719
- **핵심 키워드:** 출장마사지 / **보조:** 홈타이
- **지역 키워드:** 하남 출장마사지, 하남시 출장마사지, 하남 홈타이

## 구조 (총 28페이지)

```
메인 1
대표 행정동 9      (천현동·신장동·덕풍동·미사동·감북동·
                    감일동·위례동·춘궁동·초이동)
5호선 역세권 4      (미사역·하남풍산역·하남시청역·하남검단산역)
생활권·거점 9      (미사강변도시·스타필드 하남 인근·하남시청 인근·
                    검단산 인근·하남유니온파크 인근·감일지구·
                    위례 하남 생활권·덕풍시장 생활권·초이·감북 생활권)
안내 페이지 5      (예약안내·이용 전 확인사항·홈타이 이용 가이드·
                    개인정보처리방침·고객센터)
```

번호 행정동(신장1·2동, 덕풍1·2·3동, 미사1·2·3동)은 개별 페이지를 만들지 않고
대표 동으로 통합합니다. 강일역(서울 강동구)·남위례역(성남·송파)과 예정 노선·
예정역은 단독 색인 페이지를 만들지 않고 인접 생활권 본문에서만 보조 설명합니다.

## URL 규칙

| 구분 | 경로 |
|------|------|
| 메인 | `/` |
| 대표 행정동 | `/hanam/<slug>-chuljangmassage/` |
| 역세권 | `/hanam/<station>-station-chuljangmassage/` |
| 생활권·거점 | `/hanam/<area>-area-chuljangmassage/` 등 |

> 메인페이지는 배포 도메인 루트(`/`)에 위치합니다. 워드프레스 슬러그
> `/hanam-chuljangmassage/`로 운영하려면 해당 경로로 리다이렉트하세요.

## 빌드

```bash
python3 build.py
```

`content/` 패키지의 페이지 정의를 읽어 각 경로에 `index.html`을 생성하고
`sitemap.xml`, `robots.txt`, `.nojekyll`을 갱신합니다.

- 본문 텍스트 2,000자 미만 페이지는 자동으로 `noindex` 처리됩니다.
- 모든 페이지에 `WebPage`·`BreadcrumbList` 구조화 데이터가 자동 삽입되고,
  메인에는 `Organization`·`FAQPage`가 추가됩니다.
- 오프라인 매장 주소가 없으므로 `LocalBusiness` 스키마는 사용하지 않습니다.

빌드 시 함께 생성되는 색인 관련 파일:

- `sitemap.xml` — `lastmod`·`changefreq`·`priority` 포함(색인 페이지만)
- `rss.xml` — 신규/갱신 페이지 발견용 RSS 2.0 피드(모든 페이지 head 에 자동 링크)
- `robots.txt` — 네이버(Yeti)·구글·빙·다음 명시 허용 + 사이트맵 위치
- `{INDEXNOW_KEY}.txt` — IndexNow 키 파일(루트에 노출)

## 빠른 색인(인덱싱) 설정

검색엔진별 즉시 색인 통보 방법입니다. **사이트맵 ping 은 구글(2023)·빙이 폐지**했으므로
아래 IndexNow / Indexing API 방식을 사용합니다.

### 1) IndexNow — 빙·네이버·얀덱스 (무료, 인증 불필요)

네이버·빙은 IndexNow 참여사라 한 번의 제출로 함께 통보됩니다.

```bash
python3 indexnow.py                 # sitemap.xml 전체 통보
python3 indexnow.py <URL> [URL ...] # 글 1건 올렸을 때 해당 URL만 통보
```

- 키 파일 `https://<도메인>/{INDEXNOW_KEY}.txt` 가 실제로 열려야 통보가 수락됩니다.
- `content/site.py` 의 `BASE_URL` 이 예시 도메인이면 거부되므로 실도메인으로 먼저 변경하세요.
- 키는 `content/site.py` 의 `INDEXNOW_KEY` 에 보관(빌드 시 키 파일 자동 생성).

### 2) Google Indexing API — 구글 (서비스 계정 필요)

구글은 IndexNow 미참여이므로 별도로 통보합니다.

```bash
# 최초 1회: Cloud 콘솔에서 Indexing API 활성화 → 서비스 계정 JSON 발급
#           → Search Console 속성에 서비스 계정 이메일을 '소유자'로 추가
pip install google-auth
export GOOGLE_APPLICATION_CREDENTIALS=/path/key.json
python3 google_index.py                 # sitemap 전체
python3 google_index.py <URL>           # 특정 URL
python3 google_index.py --remove <URL>  # 삭제 통보
```

추가로 Google Search Console·네이버 서치어드바이저에 `sitemap.xml` 을 한 번 등록해 두면
좋습니다. (네이버 사이트 인증 메타태그는 메인페이지 head 에 이미 삽입돼 있습니다.)

### 3) 자동화(GitHub Actions)

`.github/workflows/index-notify.yml` 가 `main` 에 콘텐츠 push 시 빌드 후
IndexNow 통보를 자동 수행합니다. 저장소 시크릿 `GOOGLE_INDEXING_SA`(서비스 계정 JSON 전체)를
등록하면 Google Indexing API 통보도 함께 수행합니다.

## 배포 전 설정

- `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경한 뒤 `python3 build.py` 재실행.
- 위 변경 후 `sitemap.xml`·`rss.xml`·IndexNow 키파일 URL 이 실도메인으로 갱신됩니다.

## 디렉터리

```
build.py            빌드 스크립트
content/            페이지 정의 (site, main, areas, stations, districts, info, pricing)
assets/             style.css, nav.js, 파비콘/OG 이미지
```
