# 사이트 공통 설정
# 배포 도메인. 커스텀 도메인 연결 시 이 값만 바꾸고 python3 build.py 재실행하세요.
BASE_URL = "https://hanam-massage.netlify.app"

BRAND = "간다GO"
BRAND_MARK = "GO"
PHONE = "0508-202-4719"
PHONE_DISPLAY = "0508-202-4719"

# 사이트 설명(RSS·메타 공용)
SITE_DESC = "경기도 하남시 전지역 방문 출장마사지·홈타이 예약 안내"

# IndexNow 키 — 빌드 시 루트에 {INDEXNOW_KEY}.txt 키 파일을 생성한다.
# Bing·Naver·Yandex 등 IndexNow 참여 검색엔진에 즉시 색인 통보용.
INDEXNOW_KEY = "08d70de1d7b791d856171052806ff657"

# 대표 행정동 9곳 (slug, 한글명) — 내부링크·메뉴 공용
# 번호 행정동(신장1·2동, 덕풍1·2·3동, 미사1·2·3동)은 대표 동으로 통합한다.
AREAS = [
    ("cheonhyeon-dong-chuljangmassage", "천현동"),
    ("sinjang-dong-chuljangmassage", "신장동"),
    ("deokpung-dong-chuljangmassage", "덕풍동"),
    ("misa-dong-chuljangmassage", "미사동"),
    ("gambuk-dong-chuljangmassage", "감북동"),
    ("gamil-dong-chuljangmassage", "감일동"),
    ("wirye-dong-chuljangmassage", "위례동"),
    ("chungung-dong-chuljangmassage", "춘궁동"),
    ("choi-dong-chuljangmassage", "초이동"),
]

# 5호선 역세권 4곳 (slug, 한글명) — 하남 시내 구간 4개 역만 생성한다.
# 강일역(서울 강동구), 남위례역(성남·송파), 예정역은 단독 페이지를 만들지 않는다.
STATIONS = [
    ("misa-station-chuljangmassage", "미사역"),
    ("hanam-pungsan-station-chuljangmassage", "하남풍산역"),
    ("hanam-cityhall-station-chuljangmassage", "하남시청역"),
    ("hanam-geomdansan-station-chuljangmassage", "하남검단산역"),
]

# 생활권·주요 거점 9곳 (slug, 한글명)
DISTRICTS = [
    ("misa-riverside-city-chuljangmassage", "미사강변도시"),
    ("starfield-hanam-area-chuljangmassage", "스타필드 하남 인근"),
    ("hanam-cityhall-area-chuljangmassage", "하남시청 인근"),
    ("geomdansan-area-chuljangmassage", "검단산 인근"),
    ("hanam-unionpark-area-chuljangmassage", "하남유니온파크 인근"),
    ("gamil-area-chuljangmassage", "감일지구"),
    ("wirye-hanam-area-chuljangmassage", "위례 하남 생활권"),
    ("deokpung-market-area-chuljangmassage", "덕풍시장 생활권"),
    ("choi-gambuk-area-chuljangmassage", "초이·감북 생활권"),
]


def area_url(slug):
    return f"/hanam/{slug}/"


def station_url(slug):
    return f"/hanam/{slug}/"


def district_url(slug):
    return f"/hanam/{slug}/"


# 상단 메뉴 — 하위 메뉴에는 키워드를 반복하지 않고 지역명·역명만 표시한다.
NAV = [
    ("홈", "/", []),
    ("출장마사지 안내", "/#service", [
        ("서비스 안내", "/#service"),
        ("전지역 방문 가능", "/#coverage"),
        ("예약 전 확인 기준", "/#check"),
        ("홈타이 이용 가이드", "/hometai-guide/"),
    ]),
    ("대표 행정동별 안내", "/#areas", [
        (name, area_url(slug)) for slug, name in AREAS
    ]),
    ("5호선 역세권별 안내", "/#stations", [
        (name, station_url(slug)) for slug, name in STATIONS
    ]),
    ("생활권·거점별 안내", "/#districts", [
        (name, district_url(slug)) for slug, name in DISTRICTS
    ]),
    ("예약안내", "/reservation/", [
        ("예약 방법", "/reservation/#how"),
        ("예약 가능 시간", "/reservation/#hours"),
        ("방문 가능 지역", "/reservation/#place"),
        ("결제·이동비 안내", "/reservation/#payment"),
        ("변경·취소 안내", "/reservation/#change"),
    ]),
    ("이용 전 확인사항", "/precautions/", [
        ("방문 전 준비", "/precautions/#prepare"),
        ("외곽 지역 이동 기준", "/precautions/#outer"),
        ("위생·안전 기준", "/precautions/#hygiene"),
        ("자주 묻는 질문", "/precautions/#faq"),
    ]),
    ("고객센터", "/support/", [
        ("공지사항", "/support/#notice"),
        ("자주 묻는 질문", "/support/#faq"),
        ("1:1 문의", "/support/#contact"),
        ("개인정보처리방침", "/privacy/"),
    ]),
]
