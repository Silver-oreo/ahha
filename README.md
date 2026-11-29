# 아하모먼트 · 생활꿀템 모음

유튜브 쇼츠 채널 [아하모먼트 (@AHHA_moment)](https://www.youtube.com/@AHHA_moment) 에서 소개한 쿠팡 상품을 모아 둔 모바일용 페이지입니다.

- 공개 주소: **https://silver-oreo.github.io/ahha/**
- 쿠팡파트너스 ID: `AF3686559`
- `3분 컷 심문실` 사이트(`Silver-oreo.github.io`)와 분리된 저장소입니다. 제휴 링크가 섞이지 않도록 이 저장소만 사용합니다.

## 파일 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 모바일 퍼스트 카드형 페이지 (검색·카테고리 필터·정렬) |
| `products.json` | 상품 데이터. **매일 추가되는 상품은 여기에만 넣으면 됩니다.** |
| `tools/add_product.py` | 상품 1개를 JSON에 안전하게 추가하는 도우미 스크립트 |

## 상품 추가 방법 (매일 2개)

`products.json`의 `products` 배열 맨 뒤에 아래 형식으로 추가합니다.

```json
{
  "no": 8,
  "name": "상품명 (모델명·색상 포함)",
  "category": "겨울 방한",
  "pitch": "카드에 보일 핵심 한 줄",
  "price": 15900,
  "listPrice": null,
  "reviews": null,
  "rating": null,
  "shipping": "로켓배송 · 무료배송",
  "url": "https://link.coupang.com/a/XXXXXXXX",
  "video": "https://youtube.com/shorts/XXXXXXXXXXX",
  "addedAt": "2026-11-30"
}
```

- **번호 규칙**: `no`는 소개한 순서대로 1씩 늘어나는 **고정 번호**입니다. 한 번 붙은 번호는 절대 바꾸지 않습니다(쇼츠에서 "8번"이라고 말한 번호가 계속 유효해야 하므로).
- `addedAt`이 최신인 상품이 페이지 맨 위에 옵니다.
- `price` 등은 등록 시점 가격입니다. 페이지에 "등록 시점 기준" 안내가 함께 나갑니다.
- 스크립트로 추가할 때:

```bash
python3 tools/add_product.py \
  --name "상품명" --category "수납 정리" --price 12900 \
  --pitch "핵심 한 줄" --url "https://link.coupang.com/a/XXXXXXXX" \
  --video "https://youtube.com/shorts/XXXXXXXXXXX" --shipping "로켓배송 · 무료배송" \
  --list-price 19900 --reviews 1200 --rating 4.5
```

스크립트는 마지막 번호 + 1로 `no`를 붙이고, 오늘 날짜를 `addedAt`에 넣고, JSON 문법 검사를 마친 뒤 저장합니다.

## 배포

`main` 브랜치에 push하면 GitHub Pages가 자동 반영됩니다(반영까지 수십 초~1분).

```bash
git add -A && git commit -m "상품 추가: #8, #9" && git push
```

## 표기 규칙

- 공정위 대가성 문구를 페이지 상단·하단에 고정 표기합니다:
  "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
- 모든 상품 링크는 `target="_blank" rel="noopener noreferrer sponsored"`.
