# 대표 행정동 9개 페이지 집계.
# 번호 행정동(신장1·2동, 덕풍1·2·3동, 미사1·2·3동)은 개별 페이지를 만들지 않고 대표 동으로 통합한다.
from .areas_g1 import PAGES as _G1
from .areas_g2 import PAGES as _G2

PAGES = _G1 + _G2
