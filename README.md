# 일본 핫딜

일본 특가 블로그 6곳의 RSS를 1시간마다 모아 한국어로 보여주는 개인용 사이트.

## 처음 한 번 설정
1. Settings > Pages > Source를 **GitHub Actions**로 변경
2. Settings > Secrets and variables > Actions에 `GEMINI_API_KEY` 등록 (없으면 일본어 제목으로 표시)
3. Actions > 핫딜 갱신 > Run workflow

## 고칠 때
- 사이트 추가/삭제: `fetch.py`의 `FEEDS`
- 번역 모델 변경: Actions 변수 `GEMINI_MODEL`
- 갱신 주기: `.github/workflows/update.yml`의 `cron`

본문은 저장하지 않고 제목 번역, 가격, 원문 링크만 보여준다.
