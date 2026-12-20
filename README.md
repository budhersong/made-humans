# SF 특별기획전 EP.2 「만들어진 인간 : SF가 묻는 인간의 조건」

갤러리 쿠아(QUA) 전시 소개 홈페이지입니다. 빌드 과정 없이 바로 열리는 정적 사이트입니다.

- 기간: 2026. 11. 14 (토) – 2027. 1. 10 (일)
- 장소: 갤러리 쿠아(QUA) · 대전 유성구 신성로61번안길 53
- 주최·주관: 서울SF아카이브 · 과학카페 쿠아

## 구성

| 파일 | 내용 |
|---|---|
| `index.html` | 전시 소개: 기획의도, 원류 · A~D 섹션 설명, 로봇 배틀 드로잉 월, 참여 작가, 체험지, 관람 안내 |
| `guide.html` | 체험 가이드: 어린이용(10개 미션) / 어른용(8개 질문). `guide.html?mode=kid`, `?mode=adult`로 바로 열 수 있음 |
| `assets/style.css` | 공통 스타일 |
| `assets/guide.js` | 체험지 미션 데이터와 동작. 문제를 바꾸려면 이 파일의 `SETS`를 고치면 됨 |
| `robot_sheet.pdf` | 로봇 배틀 종이 설계도 (A4) |
| `img/` | 전시품 이미지(`x/`), 드로잉 월 화면 캡처(`wall/`), 공유용 썸네일(`og.jpg`) |
| `build.py` | `index.html`·`guide.html`을 다시 만드는 스크립트. 섹션 글을 고칠 때 `python3 build.py` 실행 |

## GitHub Pages로 공개하기

1. GitHub에서 새 저장소를 만들고 이 폴더의 파일을 모두 올립니다. (`.nojekyll` 파일 포함)
2. 저장소 **Settings → Pages**에서 Source를 `Deploy from a branch`, Branch를 `main` / `(root)`로 고르고 저장합니다.
3. 1~2분 뒤 `https://<계정>.github.io/<저장소>/` 주소로 열립니다.

명령어로 올릴 때:

```bash
git init && git add . && git commit -m "만들어진 인간 전시 홈페이지"
git branch -M main
git remote add origin https://github.com/<계정>/<저장소>.git
git push -u origin main
```

## 참고

- 체험지 답은 방문자 휴대폰(브라우저)에만 저장되며 서버로 보내지 않습니다.
- 전시품 이미지는 전시 소개를 위한 참고 이미지이며, 각 저작권은 원저작자에게 있습니다.
