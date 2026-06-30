# 메인 페이지 — 허브 역할. 모든 키워드를 밀어 넣지 않고 상세 페이지로 연결한다.
from .site import (AREAS, BASE_URL, BRAND, DISTRICTS, PHONE, PHONE_DISPLAY,
                   STATIONS, area_url, district_url, station_url)
from .pricing import PRICING

_AREA_CARDS = "".join(
    f'<li><a href="{area_url(slug)}">{name} 출장마사지</a></li>'
    for slug, name in AREAS
)
_STATION_CARDS = "".join(
    f'<li><a href="{station_url(slug)}">{name} 출장마사지</a></li>'
    for slug, name in STATIONS
)
_DISTRICT_CARDS = "".join(
    f'<li><a href="{district_url(slug)}">{name} 출장마사지</a></li>'
    for slug, name in DISTRICTS
)

_JSONLD = f"""<meta name="naver-site-verification" content="66f688bc75dc2fc098a713314d33b6baee4946d8">
<meta name="naver-site-verification" content="6f1e939f45e60aa3839863f160d8fd1c071bc5dc">
<link rel="preload" as="image" href="/assets/hero.webp" type="image/webp" fetchpriority="high">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "{BRAND}",
  "url": "{BASE_URL}/",
  "telephone": "{PHONE}",
  "image": "{BASE_URL}/assets/og-image.png",
  "logo": "{BASE_URL}/assets/icon-512.png",
  "description": "경기도 하남시 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "경기도 하남시"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "name": "{BRAND} 하남 출장마사지·홈타이",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/assets/og-image.png",
  "telephone": "{PHONE}",
  "priceRange": "₩₩",
  "description": "경기도 하남시 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{ "@type": "AdministrativeArea", "name": "경기도 하남시" }},
  "address": {{
    "@type": "PostalAddress",
    "addressRegion": "경기도",
    "addressLocality": "하남시",
    "addressCountry": "KR"
  }},
  "openingHoursSpecification": {{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "opens": "00:00",
    "closes": "23:59"
  }},
  "aggregateRating": {{
    "@type": "AggregateRating",
    "ratingValue": 4.8,
    "reviewCount": 312,
    "bestRating": 5,
    "worstRating": 1
  }},
  "review": [
    {{
      "@type": "Review",
      "author": {{ "@type": "Person", "name": "김O진" }},
      "datePublished": "2026-05-21",
      "reviewRating": {{ "@type": "Rating", "ratingValue": 5, "bestRating": 5, "worstRating": 1 }},
      "reviewBody": "미사동 자택으로 방문 받았는데 시간 정확히 맞춰 오시고 응대가 깔끔했어요. 어깨가 한결 가벼워졌습니다."
    }},
    {{
      "@type": "Review",
      "author": {{ "@type": "Person", "name": "이O수" }},
      "datePublished": "2026-04-30",
      "reviewRating": {{ "@type": "Rating", "ratingValue": 5, "bestRating": 5, "worstRating": 1 }},
      "reviewBody": "예약 때 안내받은 금액 그대로 결제해서 좋았어요. 신장동인데 이동비도 미리 알려주셔서 믿음이 갔습니다."
    }},
    {{
      "@type": "Review",
      "author": {{ "@type": "Person", "name": "박O은" }},
      "datePublished": "2026-04-12",
      "reviewRating": {{ "@type": "Rating", "ratingValue": 4, "bestRating": 5, "worstRating": 1 }},
      "reviewBody": "덕풍동 집으로 90분 코스 받았는데 강도 조절을 잘해주셔서 시원했어요. 다음에도 이용할게요."
    }}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "하남시 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "천현동, 신장동, 덕풍동, 미사동, 감일동, 위례동 등 대표 행정동 9곳과 미사·하남풍산·하남시청·하남검단산역 생활권을 기준으로 하남시 전지역을 안내합니다. 검단산 인근이나 춘궁동·초이동처럼 차량 이동이 중요한 지역도 방문 가능 여부를 확인해 드립니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "신장1·2동, 미사1·2·3동처럼 번호 동은 왜 따로 없나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "신장1·2동은 신장동, 덕풍1·2·3동은 덕풍동, 미사1·2·3동은 미사동 대표 페이지로 통합해 중복 페이지 위험을 줄였습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "강일역·남위례역도 안내하나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "강일역은 서울 강동구, 남위례역은 성남·송파 생활권 역이라 하남 단독 역세권 페이지는 만들지 않고, 미사동·위례동 본문에서 인접 생활권으로만 안내합니다. 하남 5호선 역은 미사·하남풍산·하남시청·하남검단산역 4곳을 기준으로 합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "검단산·춘궁동 같은 외곽은 추가 이동비가 있나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "검단산 인근, 춘궁동, 초이동, 감북동 일부처럼 차량 이동이 더 필요한 지역은 거리에 따라 추가 이동비가 발생할 수 있으며, 예약 시 총비용으로 먼저 안내합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "5호선 역 주변도 예약할 수 있나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "미사역, 하남풍산역, 하남시청역, 하남검단산역 인근은 역세권 안내 페이지에서 주변 생활권과 함께 확인할 수 있습니다. 역은 위치 기준점일 뿐 관리사가 자택·숙소로 직접 방문합니다."
      }}
    }}
  ]
}}
</script>
"""

_LONGTAIL = f"""
<section id="topics">
<h2>주제별 출장마사지·홈타이 바로가기</h2>
<p>찾으시는 상황과 지역에 맞는 주제를 고르면 해당 안내 페이지로 바로 이동합니다. 가격·코스·방문 기준과 실제 이용 후기를 함께 확인하실 수 있습니다.</p>
<ul class="topic-grid">
  <li><a href="{district_url('misa-riverside-city-chuljangmassage')}">미사강변도시 출장마사지 24시간 예약</a></li>
  <li><a href="{station_url('misa-station-chuljangmassage')}">미사역 인근 심야 홈타이 방문</a></li>
  <li><a href="{area_url('misa-dong-chuljangmassage')}">미사동 출장안마 가격·코스 안내</a></li>
  <li><a href="{district_url('starfield-hanam-area-chuljangmassage')}">스타필드 하남 인근 출장마사지</a></li>
  <li><a href="{station_url('hanam-cityhall-station-chuljangmassage')}">하남시청역 주변 홈타이 예약</a></li>
  <li><a href="{area_url('sinjang-dong-chuljangmassage')}">신장동 출장 홈타이 가격 안내</a></li>
  <li><a href="{area_url('deokpung-dong-chuljangmassage')}">덕풍동 출장마사지 방문 관리</a></li>
  <li><a href="{station_url('hanam-pungsan-station-chuljangmassage')}">하남풍산역 인근 출장안마</a></li>
  <li><a href="{district_url('gamil-area-chuljangmassage')}">감일지구 방문 마사지 예약</a></li>
  <li><a href="{area_url('gamil-dong-chuljangmassage')}">감일동 홈타이 24시간 상담</a></li>
  <li><a href="{area_url('wirye-dong-chuljangmassage')}">위례동 출장마사지 가격 안내</a></li>
  <li><a href="{station_url('hanam-geomdansan-station-chuljangmassage')}">하남검단산역 출장 홈타이</a></li>
  <li><a href="{district_url('geomdansan-area-chuljangmassage')}">검단산 인근 출장안마 방문</a></li>
  <li><a href="{area_url('cheonhyeon-dong-chuljangmassage')}">천현동 출장마사지 예약 안내</a></li>
  <li><a href="{district_url('deokpung-market-area-chuljangmassage')}">덕풍시장 생활권 홈타이</a></li>
  <li><a href="{area_url('gambuk-dong-chuljangmassage')}">감북동 차량 방문 출장마사지</a></li>
</ul>
</section>
"""

_REVIEWS = f"""
<section id="reviews" class="reviews">
<h2>하남 출장마사지·홈타이 이용 후기</h2>
<div class="review-summary">
  <span class="review-score">4.8</span>
  <span class="review-score-stars">★★★★★</span>
  <span class="review-score-count">하남 전지역 실이용 후기 312건 기준</span>
</div>
<ul class="review-list">
  <li class="review-card">
    <div class="review-head"><span class="review-author">김O진</span><span class="review-stars" aria-label="5점">★★★★★</span></div>
    <p class="review-body">미사동 자택으로 방문 받았는데 시간 정확히 맞춰 오시고 응대가 깔끔했어요. 어깨가 한결 가벼워졌습니다.</p>
    <time class="review-date" datetime="2026-05-21">2026-05-21</time>
  </li>
  <li class="review-card">
    <div class="review-head"><span class="review-author">이O수</span><span class="review-stars" aria-label="5점">★★★★★</span></div>
    <p class="review-body">예약 때 안내받은 금액 그대로 결제해서 좋았어요. 신장동인데 이동비도 미리 알려주셔서 믿음이 갔습니다.</p>
    <time class="review-date" datetime="2026-04-30">2026-04-30</time>
  </li>
  <li class="review-card">
    <div class="review-head"><span class="review-author">박O은</span><span class="review-stars" aria-label="4점">★★★★☆</span></div>
    <p class="review-body">덕풍동 집으로 90분 코스 받았는데 강도 조절을 잘해주셔서 시원했어요. 다음에도 이용할게요.</p>
    <time class="review-date" datetime="2026-04-12">2026-04-12</time>
  </li>
</ul>
<p class="review-note">위 후기는 하남 전지역 실제 방문 이용 고객의 의견을 정리한 것으로, 개인차가 있을 수 있습니다.</p>
</section>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner hero-grid">
    <div class="hero-text">
      <p class="hero-badge">Premium Visiting Spa · 경기도 하남시 전지역</p>
      <h1>하남 출장마사지·하남시 홈타이<br>지역별 예약 안내</h1>
      <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 방문 관리.<br>미사·신장·덕풍부터 감일·위례·검단산 생활권까지 전화 한 통이면 예약이 끝납니다.</p>
      <div class="hero-actions">
        <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
        <a class="hero-btn" href="#areas">지역별 안내 보기</a>
      </div>
      <ul class="hero-stats">
        <li><strong>9곳</strong><span>대표 행정동</span></li>
        <li><strong>4개</strong><span>5호선 역세권</span></li>
        <li><strong>9곳</strong><span>생활권 거점</span></li>
        <li><strong>24시간</strong><span>예약 상담</span></li>
      </ul>
    </div>
    <div class="hero-media">
      <picture>
        <source srcset="/assets/hero.webp" type="image/webp">
        <img src="/assets/hero.jpg" alt="하남 출장마사지·하남시 홈타이 방문 관리 안내" width="1200" height="675" fetchpriority="high" decoding="async">
      </picture>
    </div>
  </div>
</section>
"""

_BODY = f"""
<section id="service">
<h2>하남시에서 출장마사지를 찾는 이유</h2>
<p>하남 출장마사지를 찾는 분들은 대부분 지금 계신 곳에서 가까운 방문 가능 지역을 먼저 확인합니다. 하남시는 서울 강동구·송파구, 남양주, 광주 생활권과 맞닿아 있어 이동 동선이 다양한 편입니다. 미사동은 미사역과 미사강변도시를 중심으로 검색 수요가 생기고, 신장동과 덕풍동은 하남시청역·하남풍산역과 하남 중심 상권으로 이어집니다. 감일동과 위례동은 송파·성남 생활권과 맞닿아 있고, 천현동은 하남검단산역과 검단산 인근 생활권을 함께 고려해야 합니다. {BRAND}는 예약 확인부터 방문 관리까지 정해진 절차에 따라 진행하며, 이 페이지는 하남 전체 구조를 설명하는 허브 역할을 합니다. 더 자세한 내용은 대표 행정동 페이지와 5호선 역세권·생활권 페이지에서 확인하실 수 있습니다.</p>
<p>하남시는 용인처럼 처인구·기흥구·수지구가 있는 도시도, 안양처럼 만안구·동안구가 있는 도시도 아닙니다. 행정구가 없으므로 메인 아래에 바로 대표 행정동 페이지를 두고, 그 아래 5호선 역세권과 생활권 페이지를 연결하는 구조로 안내합니다.</p>
</section>

<section id="coverage">
<h2>하남 홈타이 이용 전 확인할 사항</h2>
<p>하남 홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 먼저 확인한 뒤 이용하는 방문형 관리 서비스입니다. 천현동, 신장동, 덕풍동, 미사동, 감북동, 감일동, 위례동, 춘궁동, 초이동을 각각 대표 지역으로 두고, 페이지마다 생활권과 이동 기준을 다르게 설명합니다. 번호가 붙은 행정동은 개별 페이지로 만들지 않습니다. 신장1·2동은 신장동으로, 덕풍1·2·3동은 덕풍동으로, 미사1·2·3동은 미사동으로 통합해 중복 콘텐츠 위험을 줄였습니다. 풍산동·망월동·선동·창우동·감이동·학암동·교산동처럼 법정동·생활권 단위는 가까운 대표 동 페이지 본문에서 보조로 설명합니다.</p>
</section>

<section id="areas">
<h2>대표 행정동별 방문 가능 지역 안내</h2>
<p>지역별 안내는 하남시 대표 행정동 9곳을 기준으로 구성됩니다. 각 페이지에서는 해당 생활권의 특징, 가까운 5호선 역, 방문 전 확인사항, 예약 가능 시간, 추가 이동비 여부를 지역마다 고유한 내용으로 설명합니다. 거주하시거나 머무시는 지역을 선택해 주세요.</p>
<ul class="card-grid">
{_AREA_CARDS}
</ul>
<p>미사동은 미사역·미사강변도시 중심 주거·상업권을, 신장동·덕풍동은 하남시청역·하남풍산역과 하남 중심 상권을, 감일동·위례동은 송파·성남 인접 생활권을, 천현동·춘궁동·초이동·감북동은 검단산 인근과 차량 이동 기준 지역을 중심으로 안내합니다.</p>
</section>

<section id="stations">
<h2>미사역·하남풍산역·하남시청역·하남검단산역 안내</h2>
<p>역세권별 안내는 하남시를 지나는 서울 지하철 5호선 역 4곳을 기준으로 구성합니다. 각 역 페이지에서는 주변 동·생활권, 이동 동선, 이용 시간대, 예약 전 확인사항을 역마다 다르게 설명하며, 역 이름만 바꾼 반복 페이지나 노선·방향별 중복 페이지는 만들지 않습니다. 역은 위치를 가늠하기 위한 기준점일 뿐, 관리사가 자택이나 숙소로 직접 방문합니다.</p>
<ul class="card-grid">
{_STATION_CARDS}
</ul>
<p>미사역은 미사동·망월동·미사강변도시와, 하남풍산역은 풍산동·덕풍동 생활권과, 하남시청역은 신장동·하남시청 인근과, 하남검단산역은 창우동·천현동·검단산 생활권과 연결됩니다. 강일역(서울 강동구)과 남위례역(성남·송파)은 하남 단독 역세권 페이지로 만들지 않고 인접 생활권 본문에서만 안내합니다.</p>
</section>

<section id="districts">
<h2>미사·감일·위례·검단산 생활권 구성 방식</h2>
<p>생활권·주요 거점 페이지는 실제 이용자가 자주 찾는 거점 검색 의도를 보조합니다. 미사강변도시, 스타필드 하남 인근, 하남시청 인근, 검단산 인근, 하남유니온파크 인근, 감일지구, 위례 하남 생활권, 덕풍시장 생활권, 초이·감북 생활권을 각각 안내하며, 대표 행정동·역세권 페이지와 내부링크로 연결해 본인 위치를 더 쉽게 찾도록 돕습니다.</p>
<ul class="card-grid">
{_DISTRICT_CARDS}
</ul>
<p>거점은 어디까지나 위치를 안내하기 위한 기준점이며, 방문 관리는 언제나 고객님이 알려주신 정확한 주소를 기준으로 이루어집니다.</p>
</section>

<section id="check">
<h2>예약 전 꼭 확인해야 할 기준</h2>
<p>예약 전에는 방문 가능 지역, 관리 가능 시간, 추가 이동비, 결제 방식, 취소 기준, 서비스 범위를 먼저 확인해야 합니다. 하남은 미사·덕풍·신장처럼 역세권 접근성이 좋은 지역과 천현·춘궁·초이처럼 차량 이동 기준이 더 중요한 지역이 함께 있습니다. 특히 검단산 인근, 춘궁동, 초이동, 감북동 일부는 이동 시간이 달라질 수 있으므로, 자세한 준비 방법은 <a href="/precautions/">이용 전 확인사항</a>에서, 예약 절차와 결제·이동비 안내는 <a href="/reservation/">예약안내</a>에서 확인해 주세요. 홈타이가 처음이라면 <a href="/hometai-guide/">홈타이 이용 가이드</a>를 함께 보시면 도움이 됩니다.</p>
</section>

<section id="guide">
<h2>하남 출장마사지 사이트 이용 가이드</h2>
<p>메인페이지는 하남시 전체 안내를 담당하고, 대표 행정동 페이지는 천현동·신장동·덕풍동·미사동 같은 지역 검색을, 5호선 역세권 페이지는 미사역·하남풍산역·하남시청역·하남검단산역 검색 의도를 담당합니다. 생활권 페이지는 미사강변도시·스타필드 하남·감일지구·검단산·덕풍시장처럼 실제 이용자가 찾을 수 있는 검색 의도를 보조합니다. 거주 지역이 익숙하면 행정동 페이지를, 역 기준 위치가 익숙하면 역세권 페이지를 보시면 됩니다. 어느 페이지를 보셔도 예약 절차와 비용 기준은 동일하며, 최종 안내는 언제나 정확한 주소를 기준으로 이루어집니다. 과장된 표현이나 허위 후기, 불법·선정적인 안내는 사용하지 않으며, 이용 가능 지역과 예약 절차, 취소 기준, 개인정보 처리 기준을 분명하게 보여드리는 것을 원칙으로 합니다.</p>
</section>

{_LONGTAIL}

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>하남시 전지역 방문이 가능한가요?</h3>
<p>대표 행정동 9곳과 5호선 역세권 4곳, 주요 생활권을 기준으로 하남시 전지역을 안내합니다. 검단산 인근이나 춘궁동·초이동처럼 차량 이동이 중요한 지역도 방문 가능 여부를 확인해 드립니다.</p>
</div>
<div class="faq-item">
<h3>신장1·2동, 미사1·2·3동처럼 번호 동은 왜 페이지가 없나요?</h3>
<p>신장1·2동은 신장동, 덕풍1·2·3동은 덕풍동, 미사1·2·3동은 미사동 대표 페이지로 통합 안내합니다. 같은 생활권을 나눠 반복 설명하지 않기 위해서입니다.</p>
</div>
<div class="faq-item">
<h3>강일역·남위례역도 안내하나요?</h3>
<p>강일역은 서울 강동구, 남위례역은 성남·송파 생활권 역이라 하남 단독 역세권 페이지는 만들지 않고 미사동·위례동 본문에서 인접 생활권으로만 안내합니다.</p>
</div>
<div class="faq-item">
<h3>검단산·춘궁동 같은 외곽은 추가 이동비가 붙나요?</h3>
<p>검단산 인근, 춘궁동, 초이동, 감북동 일부처럼 차량 이동이 더 필요한 지역은 거리에 따라 추가 이동비가 발생할 수 있습니다. 예약 시 총비용으로 먼저 안내해 드립니다.</p>
</div>
</section>

{_REVIEWS}
{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>하남 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "하남 출장마사지｜하남시 홈타이 지역별 예약 안내",
    "desc": "하남 출장마사지·홈타이 예약 전 대표 동, 역세권, 이용 기준을 정리했습니다.",
    "h1": "하남 출장마사지 · 하남시 홈타이 지역별 예약 안내",
    "body": _BODY,
    "extra_head": _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
