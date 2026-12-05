# Ready2Send — 보내기 전에, 내 폰에서 딱 맞게

사진·서류를 서버에 올리지 않고 브라우저 안에서 처리하는 무료 도구 모음. 서버가 없어서 **호스팅비 0원**, 도메인값만 들어요.

## 도구
- `photo.html` 증명사진 규격 맞추기 — 3.5×4.5 / 3×4 / 2.5×3 / 5×7 / 미국 비자 / 직접 입력(cm·픽셀), DPI, 용량 제한, 얼굴 안내선, 기울기, **편의점 인화용 4×6 한 장**
- `shrink.html` 사진 용량 줄이기 — 여러 장, 목표 KB·최대 픽셀, JPG/WEBP, zip으로 한 번에 저장, EXIF(위치) 제거
- `hide.html` 개인정보 가리기 — 검정 칠·모자이크, "제출용" 워터마크 + 날짜
- `pdf.html` 사진 → PDF — 순서·회전, A4/사진 크기, 한 쪽에 2장(신분증 앞뒤)
- `guide/` 증명사진 규격 정리, 신분증 사본 안전하게 보내는 법, 4×6 인화하는 법
- 소개·개인정보처리방침·이용약관·문의, sitemap, robots, ads.txt, PWA(홈 화면 추가·오프라인)

## 올리는 순서
1. **처음엔 무료 주소로**: Cloudflare Pages에 이 폴더를 올리면 `ready2send.pages.dev`가 공짜로 생겨요 (`tools`, `data`, `README.md`는 빼도 됨)
2. 도메인을 사면 `data/site.json`의 `url`, `email`을 고치고 `python tools/build.py` → 다시 올리기
3. 구글 서치 콘솔 · 네이버 서치어드바이저에 등록하고 `sitemap.xml` 제출
4. 애드센스는 **내 도메인**이 있어야 신청 가능. 승인되면 `adsenseClient`, `adsenseSlots`를 넣고 build
5. 후원 링크(토스·카카오페이·Buy me a coffee)를 `donate`에 넣으면 모든 페이지 아래에 후원 상자가 나와요

## 파일
```
data/site.json   ← 주소·이메일·애드센스·후원 (여기만 고치면 됨)
tools/build.py   ← 페이지 생성 (본문 글도 여기)
js/common.js     공통(사진 읽기·용량 맞추기·DPI·zip)  js/photo.js  js/shrink.js  js/hide.js  js/pdf.js
```
