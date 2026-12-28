# 일본 핫딜

일본 특가 블로그 6곳의 RSS를 1시간마다 모아 보여주고(제목은 일본어 원문, 번역은 브라우저 기능 사용)(`site/index.html`), 매장에서 찍은 상품의 온라인 가격을 비교하는(`site/scan.html`) 개인용 사이트.

## 처음 한 번 설정
1. Settings > Pages > Source를 **GitHub Actions**로 변경
2. Settings > Secrets and variables > Actions에 등록

| 이름 | 용도 |
|---|---|
| `GEMINI_API_KEY` | (선택, 지금은 안 씀) 넣으면 제목 자동 번역과 사진 인식이 켜짐 |
| `APP_PASSWORD` | 찍어서 비교에 쓸 가족용 비밀번호 (길게) |
| `YAHOO_APP_ID` | 야후쇼핑 가격 (Client ID) |
| `RAKUTEN_APP_ID`, `RAKUTEN_ACCESS_KEY` | 라쿠텐 가격 |
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | 가격비교 서버 |

3. Actions에서 `핫딜 갱신`, `가격비교 서버 올리기` 실행. 키를 바꾸면 후자를 다시 실행.

야후나 라쿠텐 키가 하나 없어도 나머지는 동작한다.

## 구조
- `fetch.py`: RSS 수집과 번역. 사이트 추가는 `FEEDS`
- `site/brands.json`: 브랜드 이름 인식 규칙과 공식 링크. 추가하면 바로 반영되고 링크 점검이 자동으로 돎
- `worker/index.js`: 사진 인식과 가격 검색 (Cloudflare Worker). 키는 여기서만 쓰고 화면에는 안 나감
- `site/zxing/`: 바코드 인식기 zxing-wasm 3.1.9 (MIT)

핫딜 본문은 저장하지 않고 제목 번역, 가격, 원문 링크만 보여준다. 찍은 사진은 Gemini로 보내 상품을 알아낸 뒤 저장하지 않는다.
