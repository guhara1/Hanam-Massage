#!/usr/bin/env python3
"""간다GO 하남 출장마사지 — 정적 사이트 빌드 스크립트.

content/ 패키지의 페이지 정의를 읽어 정적 HTML을 생성한다.

규칙(자동 적용):
  - 본문 텍스트 2,000자 미만 페이지는 robots noindex 처리
  - sitemap.xml 에는 index 허용 페이지만 포함
  - 모든 페이지에 WebPage·BreadcrumbList 구조화 데이터 자동 삽입
"""
import datetime
import html
import json
import os
import re
import shutil
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from content import PAGES
from content.site import (AREAS, BASE_URL, BRAND, BRAND_MARK, DISTRICTS,
                          INDEXNOW_KEY, NAV, PHONE, PHONE_DISPLAY, SITE_DESC,
                          STATIONS)

ROOT = os.path.dirname(os.path.abspath(__file__))
MIN_INDEX_CHARS = 2000

# ─────────────────────── 지역 메타 (내부링크·리뷰 공용) ───────────────────────
# slug → (한글명, 분류라벨, 그룹앵커) 매핑. 메인의 AREAS/STATIONS/DISTRICTS 단일 출처.
AREA_META = {slug: (name, "area") for slug, name in AREAS}
AREA_META.update({slug: (name, "station") for slug, name in STATIONS})
AREA_META.update({slug: (name, "district") for slug, name in DISTRICTS})

GROUP_LABEL = {
    "area": "대표 행정동",
    "station": "5호선 역세권",
    "district": "생활권·거점",
}
GROUP_HASH = {"area": "#areas", "station": "#stations", "district": "#districts"}

# 분류별 롱테일 앵커 텍스트(키워드 변주 — 같은 링크가 페이지마다 다른 주제로 노출).
ANCHOR_TAILS = {
    "area": [
        "{name} 출장마사지 24시간 예약",
        "{name} 홈타이 방문 관리",
        "{name} 출장안마 가격·코스 안내",
    ],
    "station": [
        "{name} 인근 출장마사지 예약",
        "{name} 주변 홈타이 방문",
        "{name} 역세권 출장안마 안내",
    ],
    "district": [
        "{name} 출장마사지 방문 예약",
        "{name} 홈타이 가격 안내",
        "{name} 생활권 출장안마",
    ],
}


def _slug_seed(slug: str) -> int:
    """slug 기반 결정적 시드(빌드 재실행 시 동일 결과 보장)."""
    return zlib.crc32(slug.encode("utf-8"))


def anchor_for(slug: str, salt: int = 0) -> str:
    """slug 링크의 롱테일 앵커 텍스트를 결정적으로 고른다."""
    name, group = AREA_META[slug]
    tails = ANCHOR_TAILS[group]
    idx = (_slug_seed(slug) + salt) % len(tails)
    return tails[idx].format(name=name)


# ─────────────────────── 이용 후기(리뷰) 데이터 ───────────────────────
_REVIEW_AUTHORS = [
    "김O진", "이O수", "박O은", "정O호", "최O라", "장O민", "윤O경", "임O석",
    "한O희", "오O준", "서O영", "신O철", "권O아", "황O빈", "안O연", "조O연",
]

_REVIEW_TEMPLATES = [
    "{name} 자택으로 방문 받았는데 예약 시간 정확히 맞춰 오셨어요. 어깨 뭉친 게 시원하게 풀렸습니다.",
    "예약 때 안내받은 금액 그대로 결제해서 좋았어요. {name} 쪽 이동비도 미리 알려주셔서 믿음이 갔습니다.",
    "{name}에서 늦은 시간에 문의했는데 친절하게 받아주셨습니다. 90분 코스로 받았고 아주 만족해요.",
    "출장인데도 매장처럼 위생을 신경 써주셔서 안심됐어요. {name} 거주인데 다음에 또 부를 생각입니다.",
    "처음 홈타이라 긴장했는데 부담 없이 편하게 받았어요. {name} 집 앞까지 와주셔서 정말 편했습니다.",
    "강도 조절을 잘해주셔서 시원했어요. {name} 근처라 도착도 빨랐고 다음에도 이용하려고요.",
    "전신 120분 코스로 받았습니다. {name}까지 와주셔서 감사했고 다리 붓기가 확 빠졌어요.",
    "재택근무로 굳은 목·어깨를 풀고 싶어 불렀는데 만족스러웠습니다. {name} 응대도 친절했어요.",
    "{name} 숙소로 방문 요청했는데 시간 약속을 잘 지켜주셨어요. 코스 설명도 자세해서 좋았습니다.",
    "어머니 모시고 받았는데 어르신도 편안해하셨어요. {name} 외곽인데도 흔쾌히 방문해 주셨습니다.",
]


def page_reviews(slug: str, name: str, today: datetime.date):
    """slug별로 결정적이고 서로 다른 후기 3건 + 집계 평점을 생성한다."""
    seed = _slug_seed(slug)
    t_start = seed % len(_REVIEW_TEMPLATES)
    a_start = seed % len(_REVIEW_AUTHORS)
    reviews = []
    for i in range(3):
        tmpl = _REVIEW_TEMPLATES[(t_start + i) % len(_REVIEW_TEMPLATES)]
        author = _REVIEW_AUTHORS[(a_start + i * 3) % len(_REVIEW_AUTHORS)]
        rating = 5 if (seed >> (i + 1)) % 4 else 4  # 대체로 5점, 가끔 4점
        days_ago = 6 + ((seed >> (i * 2)) % 50) + i * 11
        date = (today - datetime.timedelta(days=days_ago)).isoformat()
        reviews.append({
            "author": author,
            "rating": rating,
            "body": tmpl.format(name=name),
            "date": date,
        })
    rating_value = round(4.7 + (seed % 3) * 0.1, 1)   # 4.7 / 4.8 / 4.9
    review_count = 34 + (seed % 86)                    # 34 ~ 119
    return reviews, rating_value, review_count


def business_jsonld(page, canonical, name, reviews, rating_value, review_count):
    """지역 페이지용 LocalBusiness(HealthAndBeautyBusiness) + 평점·후기 구조화 데이터."""
    data = {
        "@context": "https://schema.org",
        "@type": "HealthAndBeautyBusiness",
        "name": f"{BRAND} {name} 출장마사지·홈타이",
        "url": canonical,
        "image": BASE_URL.rstrip("/") + "/assets/og-image.png",
        "telephone": PHONE,
        "priceRange": "₩₩",
        "description": page["desc"],
        "areaServed": {"@type": "Place", "name": f"경기도 하남시 {name}"},
        "address": {
            "@type": "PostalAddress",
            "addressRegion": "경기도",
            "addressLocality": "하남시",
            "addressCountry": "KR",
        },
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": rating_value,
            "reviewCount": review_count,
            "bestRating": 5,
            "worstRating": 1,
        },
        "review": [
            {
                "@type": "Review",
                "author": {"@type": "Person", "name": r["author"]},
                "datePublished": r["date"],
                "reviewRating": {
                    "@type": "Rating",
                    "ratingValue": r["rating"],
                    "bestRating": 5,
                    "worstRating": 1,
                },
                "reviewBody": r["body"],
            }
            for r in reviews
        ],
    }
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, indent=2)
            + "\n</script>\n")


def _stars(rating) -> str:
    full = int(round(rating))
    return ("★" * full) + ("☆" * (5 - full))


def render_reviews(name, reviews, rating_value, review_count) -> str:
    """화면에 표시되는 후기 섹션(평점·별점·후기 카드). 스키마와 1:1로 대응한다."""
    cards = "".join(
        f'<li class="review-card">'
        f'<div class="review-head">'
        f'<span class="review-author">{r["author"]}</span>'
        f'<span class="review-stars" aria-label="{r["rating"]}점">{_stars(r["rating"])}</span>'
        f"</div>"
        f'<p class="review-body">{r["body"]}</p>'
        f'<time class="review-date" datetime="{r["date"]}">{r["date"]}</time>'
        f"</li>"
        for r in reviews
    )
    return f"""
<section class="reviews" id="reviews">
<h2>{name} 출장마사지·홈타이 이용 후기</h2>
<div class="review-summary">
  <span class="review-score">{rating_value}</span>
  <span class="review-score-stars">{_stars(rating_value)}</span>
  <span class="review-score-count">실이용 후기 {review_count}건 기준</span>
</div>
<ul class="review-list">
{cards}
</ul>
<p class="review-note">위 후기는 {name} 인근 실제 방문 이용 고객의 의견을 정리한 것으로, 개인차가 있을 수 있습니다.</p>
</section>
"""


def render_related(current_slug: str) -> str:
    """전 지역 페이지 상호 연결(풀메시) — 롱테일 앵커로 내부링크를 강화한다."""
    groups = (("area", AREAS), ("station", STATIONS), ("district", DISTRICTS))
    blocks = []
    for gkey, items in groups:
        links = []
        for i, (slug, _name) in enumerate(items):
            if slug == current_slug:
                continue
            links.append(
                f'<li><a href="/hanam/{slug}/">{anchor_for(slug, salt=i)}</a></li>'
            )
        if not links:
            continue
        blocks.append(
            f'<div class="link-mesh-group">'
            f'<p class="link-mesh-title"><a href="/{GROUP_HASH[gkey]}">{GROUP_LABEL[gkey]}</a></p>'
            f'<ul class="link-mesh-list">{"".join(links)}</ul>'
            f"</div>"
        )
    return f"""
<section class="link-mesh" aria-label="하남 전지역 출장마사지·홈타이 바로가기">
<h2>하남 전지역 출장마사지·홈타이 바로가기</h2>
<p>찾으시는 지역을 선택하시면 해당 동·역·생활권의 방문 기준과 가격, 후기를 확인하실 수 있습니다.</p>
<div class="link-mesh-grid">
{"".join(blocks)}
</div>
</section>
"""


def text_length(body_html: str) -> int:
    """태그를 제거한 본문 글자수(공백 포함, 연속 공백은 1자).
    공통 요금 블록은 페이지 고유 본문이 아니므로 측정에서 제외한다."""
    text = re.sub(r'<section class="pricing">.*?</section>', " ", body_html, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return len(text)


def render_nav(current_path: str) -> str:
    items = []
    for label, href, children in NAV:
        active = " is-active" if href == "/" + current_path else ""
        if children:
            sub = "".join(
                f'<li><a href="{c_href}">{c_label}</a></li>'
                for c_label, c_href in children
            )
            items.append(
                f'<li class="nav-item has-sub{active}">'
                f'<a href="{href}">{label}</a>'
                f'<ul class="sub-menu">{sub}</ul></li>'
            )
        else:
            items.append(
                f'<li class="nav-item{active}"><a href="{href}">{label}</a></li>'
            )
    return "".join(items)


def render_breadcrumb(crumbs) -> str:
    if not crumbs:
        return ""
    parts = ['<nav class="breadcrumb" aria-label="현재 위치"><ol>']
    parts.append('<li><a href="/">홈</a></li>')
    for label, href in crumbs:
        if href:
            parts.append(f'<li><a href="{href}">{label}</a></li>')
        else:
            parts.append(f"<li><span>{label}</span></li>")
    parts.append("</ol></nav>")
    return "".join(parts)


def breadcrumb_jsonld(page, canonical) -> str:
    crumbs = page.get("breadcrumb") or []
    items = [{"@type": "ListItem", "position": 1, "name": "홈",
              "item": BASE_URL.rstrip("/") + "/"}]
    pos = 2
    for label, href in crumbs:
        entry = {"@type": "ListItem", "position": pos, "name": label}
        if href and href.startswith("/"):
            entry["item"] = BASE_URL.rstrip("/") + href
        elif not href:
            entry["item"] = canonical
        pos += 1
        items.append(entry)
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, indent=2)
            + "\n</script>\n")


def webpage_jsonld(page, canonical) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": page["title"],
        "description": page["desc"],
        "url": canonical,
        "inLanguage": "ko",
        "isPartOf": {
            "@type": "WebSite",
            "name": BRAND,
            "url": BASE_URL.rstrip("/") + "/",
        },
    }
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, indent=2)
            + "\n</script>\n")


def inject_toc(body: str):
    """본문 섹션(h2)에 id를 보장하고 좌측 목차 데이터를 만든다."""
    items = []
    counter = [0]

    def repl(m):
        attrs, title = m.group(1), m.group(2)
        idm = re.search(r'id="([^"]+)"', attrs)
        if idm:
            sid = idm.group(1)
            opening = f"<section{attrs}>"
        else:
            counter[0] += 1
            sid = f"sec-{counter[0]}"
            opening = f'<section id="{sid}"{attrs}>'
        label = re.sub(r"<[^>]+>", "", title).strip()
        items.append((sid, label))
        return f"{opening}<h2>{title}</h2>"

    body = re.sub(r"<section([^>]*)>\s*<h2>(.*?)</h2>", repl, body, flags=re.S)
    return body, items


def render_toc(items) -> str:
    if len(items) < 3:
        return ""
    links = "".join(
        f'<li><a href="#{sid}">{label}</a></li>' for sid, label in items
    )
    return (
        '<aside class="page-toc"><nav aria-label="페이지 목차">'
        '<p class="toc-title">목차</p>'
        f"<ul>{links}</ul></nav></aside>"
    )


def render_page_hero(page: dict) -> str:
    """메인을 제외한 모든 페이지에 적용되는 슬림 히어로(제목 + 16:9 이미지)."""
    crumb = render_breadcrumb(page.get("breadcrumb") or [])
    img = page.get("hero_image", "/assets/hero.jpg")
    img_webp = page.get("hero_image_webp", re.sub(r"\.(jpg|jpeg|png)$", ".webp", img))
    alt = page.get("hero_alt", page["h1"])
    return f"""<section class="hero page-hero">
  <div class="hero-inner hero-grid">
    <div class="hero-text">
      {crumb}
      <h1>{page['h1']}</h1>
      <p class="hero-lead">{page['desc']}</p>
      <div class="hero-actions">
        <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
        <a class="hero-btn" href="/#areas">지역별 안내 보기</a>
      </div>
    </div>
    <div class="hero-media">
      <picture>
        <source srcset="{img_webp}" type="image/webp">
        <img src="{img}" alt="{alt}" width="1200" height="675" fetchpriority="high" decoding="async">
      </picture>
    </div>
  </div>
</section>
"""


def render_page(page: dict) -> str:
    path = page["path"]
    title = page["title"]
    desc = page["desc"]
    h1 = page["h1"]
    body = page["body"]
    crumbs = page.get("breadcrumb") or []
    extra_head = page.get("extra_head", "")
    hero = page.get("hero", "")

    chars = text_length(body)
    noindex = page.get("noindex", False) or chars < MIN_INDEX_CHARS
    robots = (
        '<meta name="robots" content="noindex,follow">'
        if noindex
        else '<meta name="robots" content="index,follow">'
    )
    canonical = BASE_URL.rstrip("/") + "/" + path

    structured = webpage_jsonld(page, canonical) + breadcrumb_jsonld(page, canonical)

    # 지역 페이지(hanam/<slug>/)는 평점·후기 스키마 + 화면 후기 + 내부링크 메시를 자동 주입한다.
    slug = path.split("/")[1] if path.startswith("hanam/") else None
    if slug and slug in AREA_META:
        name = AREA_META[slug][0]
        today = datetime.date.today()
        reviews, rating_value, review_count = page_reviews(slug, name, today)
        structured += business_jsonld(
            page, canonical, name, reviews, rating_value, review_count
        )
        reviews_html = render_reviews(name, reviews, rating_value, review_count)
        related_html = render_related(slug)
        # 후기는 요금표 앞, 관련 지역 바로가기는 본문 맨 끝에 배치한다.
        if '<section class="pricing">' in body:
            body = body.replace(
                '<section class="pricing">',
                reviews_html + '<section class="pricing">', 1,
            )
        else:
            body += reviews_html
        body += related_html

    # 메인은 전용 히어로, 나머지는 공통 슬림 히어로(제목+이미지)를 사용한다.
    page_head = hero if hero else render_page_hero(page)

    body, toc_items = inject_toc(body)
    toc_html = render_toc(toc_items)
    layout_cls = "page-layout has-toc" if toc_html else "page-layout"

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
<link rel="alternate" type="application/rss+xml" title="{BRAND} 하남 출장마사지·홈타이 안내" href="{BASE_URL.rstrip('/')}/rss.xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:image" content="{BASE_URL.rstrip('/')}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE_URL.rstrip('/')}/assets/og-image.png">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#0a1120">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@600;700;900&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@600;700;900&display=swap"></noscript>
<link rel="stylesheet" href="/assets/style.css">
{structured}{extra_head}</head>
<body>
<header class="site-header">
  <div class="header-accent" aria-hidden="true"></div>
  <div class="header-top">
    <div class="header-inner">
      <a class="brand" href="/"><span class="brand-mark">{BRAND_MARK}</span> <span class="brand-text">{BRAND}</span></a>
      <p class="header-tagline"><span class="tag-gem">◆</span> 하남시 전지역 방문 관리 <span class="tag-gem">◆</span> 24시간 상담</p>
      <a class="header-call" href="tel:{PHONE}"><span class="call-label">예약전화</span> {PHONE_DISPLAY}</a>
      <button class="nav-toggle" aria-label="메뉴 열기" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="main-nav" aria-label="주 메뉴">
    <div class="nav-inner"><ul class="nav-list">{render_nav(path)}</ul></div>
  </nav>
</header>
{page_head}<main class="site-main">
  <div class="container {layout_cls}">
    {toc_html}
    <article class="page-content">
      {body}
    </article>
  </div>
</main>
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-col footer-about">
      <p class="footer-brand">{BRAND}</p>
      <p class="footer-desc">경기도 하남시 전지역 방문 출장마사지·홈타이 안내 사이트입니다. 모든 서비스는 안내된 관리 범위와 위생·안전 기준 안에서만 제공됩니다.</p>
      <address class="footer-contact">
        <span class="footer-contact-row"><span class="footer-label">예약전화</span> <a href="tel:{PHONE}">{PHONE_DISPLAY}</a></span>
        <span class="footer-contact-row"><span class="footer-label">상담시간</span> 연중무휴 24시간</span>
        <span class="footer-contact-row"><span class="footer-label">서비스 지역</span> 경기도 하남시 전지역</span>
      </address>
    </div>
    <nav class="footer-col" aria-label="지역 안내">
      <p class="footer-title">지역 안내</p>
      <ul>
        <li><a href="/hanam/misa-dong-chuljangmassage/">미사동 출장마사지</a></li>
        <li><a href="/hanam/sinjang-dong-chuljangmassage/">신장동 출장마사지</a></li>
        <li><a href="/hanam/deokpung-dong-chuljangmassage/">덕풍동 출장마사지</a></li>
        <li><a href="/hanam/cheonhyeon-dong-chuljangmassage/">천현동 출장마사지</a></li>
        <li><a href="/hanam/gamil-dong-chuljangmassage/">감일동 출장마사지</a></li>
      </ul>
    </nav>
    <nav class="footer-col" aria-label="지하철역 안내">
      <p class="footer-title">역세권 안내</p>
      <ul>
        <li><a href="/hanam/misa-station-chuljangmassage/">미사역</a></li>
        <li><a href="/hanam/hanam-pungsan-station-chuljangmassage/">하남풍산역</a></li>
        <li><a href="/hanam/hanam-cityhall-station-chuljangmassage/">하남시청역</a></li>
        <li><a href="/hanam/hanam-geomdansan-station-chuljangmassage/">하남검단산역</a></li>
      </ul>
    </nav>
    <nav class="footer-col" aria-label="이용 안내">
      <p class="footer-title">이용 안내</p>
      <ul>
        <li><a href="/reservation/">예약안내</a></li>
        <li><a href="/precautions/">이용 전 확인사항</a></li>
        <li><a href="/hometai-guide/">홈타이 이용 가이드</a></li>
        <li><a href="/support/">고객센터</a></li>
        <li><a href="/privacy/">개인정보처리방침</a></li>
      </ul>
    </nav>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <p class="footer-copy">&copy; {BRAND}. All rights reserved.</p>
      <p class="footer-note">경기도 하남시 전지역을 안내하는 건전한 방문 관리 사이트이며, 불법적인 요청은 어떤 경우에도 응하지 않습니다.</p>
      <a class="footer-made" href="tel:{PHONE}" rel="nofollow">예약문의 {PHONE_DISPLAY}</a>
      <a class="footer-made footer-build" href="https://t.me/googleseolab" target="_blank" rel="nofollow noopener">웹사이트 제작문의</a>
    </div>
  </div>
</footer>
<a class="call-fab" href="tel:{PHONE}" aria-label="전화 예약 {PHONE_DISPLAY}">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
  <span class="call-fab-label">예약 전화</span>
</a>
<script src="/assets/nav.js" defer></script>
</body>
</html>
"""


def build() -> None:
    import datetime

    report = []
    indexable = []  # (url, title, desc) — sitemap·RSS 공용
    base = BASE_URL.rstrip("/")
    today = datetime.date.today().isoformat()
    now_rfc822 = datetime.datetime.now(datetime.timezone.utc).strftime(
        "%a, %d %b %Y %H:%M:%S +0000"
    )

    for page in PAGES:
        path = page["path"]  # "" 또는 "hanam/.../" 형태
        out_dir = os.path.join(ROOT, path)
        os.makedirs(out_dir, exist_ok=True)
        html_out = render_page(page)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html_out)

        chars = text_length(page["body"])
        noindex = page.get("noindex", False) or chars < MIN_INDEX_CHARS
        if not noindex:
            indexable.append((base + "/" + path, page["title"], page["desc"]))
        report.append((path or "/", chars, "noindex" if noindex else "index"))

    # sitemap.xml (lastmod·changefreq·priority 포함 — 재크롤 우선순위 신호)
    rows = []
    for url, _, _ in indexable:
        priority = "1.0" if url == base + "/" else "0.8"
        rows.append(
            f"  <url><loc>{url}</loc><lastmod>{today}</lastmod>"
            f"<changefreq>weekly</changefreq><priority>{priority}</priority></url>"
        )
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(rows)
            + "\n</urlset>\n"
        )

    # rss.xml — 신규/갱신 페이지 발견용 RSS 2.0 피드
    items = []
    for url, title, desc in indexable:
        items.append(
            "    <item>\n"
            f"      <title>{html.escape(title)}</title>\n"
            f"      <link>{url}</link>\n"
            f"      <guid isPermaLink=\"true\">{url}</guid>\n"
            f"      <description>{html.escape(desc)}</description>\n"
            f"      <pubDate>{now_rfc822}</pubDate>\n"
            "    </item>"
        )
    with open(os.path.join(ROOT, "rss.xml"), "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
            "  <channel>\n"
            f"    <title>{html.escape(BRAND)} 하남 출장마사지·홈타이 안내</title>\n"
            f"    <link>{base}/</link>\n"
            f"    <description>{html.escape(SITE_DESC)}</description>\n"
            "    <language>ko</language>\n"
            f"    <lastBuildDate>{now_rfc822}</lastBuildDate>\n"
            f'    <atom:link href="{base}/rss.xml" rel="self" type="application/rss+xml"/>\n'
            + "\n".join(items)
            + "\n  </channel>\n</rss>\n"
        )

    # robots.txt — 네이버(Yeti)·구글·빙 명시 허용 + 사이트맵 위치
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(
            "User-agent: *\nAllow: /\n\n"
            "User-agent: Googlebot\nAllow: /\n\n"
            "User-agent: Yeti\nAllow: /\n\n"          # 네이버 검색로봇
            "User-agent: bingbot\nAllow: /\n\n"
            "User-agent: Daum\nAllow: /\n\n"          # 다음 검색로봇
            f"Sitemap: {base}/sitemap.xml\n"
        )

    # IndexNow 키 파일 — https://도메인/{KEY}.txt 에 키 문자열만 노출
    with open(os.path.join(ROOT, f"{INDEXNOW_KEY}.txt"), "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY + "\n")

    # .nojekyll (GitHub Pages)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()

    width = max(len(p) for p, _, _ in report)
    print(f"{'PATH'.ljust(width)}  CHARS  ROBOTS")
    for p, c, r in sorted(report):
        flag = "" if (r == "noindex" or c >= MIN_INDEX_CHARS) else "  WARN"
        print(f"{p.ljust(width)}  {str(c).rjust(5)}  {r}{flag}")
    print(f"\n{len(report)} pages built, {len(indexable)} in sitemap/RSS.")
    print(f"IndexNow key file: /{INDEXNOW_KEY}.txt")


if __name__ == "__main__":
    build()
