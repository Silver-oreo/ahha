#!/usr/bin/env python3
"""아하모먼트 꿀템 모음 페이지 - 상품 추가 도우미.

사용 예)
  python3 tools/add_product.py \
    --name "코멧 국내산 고무장갑 5켤레" --category "주방용품" --price 7900 \
    --pitch "찢어지던 장갑, 이건 한 달 써도 멀쩡해요." \
    --url "https://link.coupang.com/a/XXXXXXXX" \
    --video "https://youtube.com/shorts/XXXXXXXXXXX" \
    --shipping "로켓배송 · 무료배송" --list-price 12000 --reviews 3200 --rating 4.5

규칙:
- no 는 기존 최대 번호 + 1 로 붙는 고정 번호(바뀌지 않음).
- addedAt 은 오늘 날짜(KST) 기본값, --date 로 지정 가능.
- JSON 문법 검사 후 저장하며, 같은 URL이 이미 있으면 중복으로 보고 건너뜁니다.
"""
import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "products.json"
KST = timezone(timedelta(hours=9))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--category", required=True)
    ap.add_argument("--price", required=True, type=int)
    ap.add_argument("--pitch", default="")
    ap.add_argument("--url", required=True)
    ap.add_argument("--video", default=None)
    ap.add_argument("--shipping", default="")
    ap.add_argument("--list-price", dest="list_price", type=int, default=None)
    ap.add_argument("--reviews", type=int, default=None)
    ap.add_argument("--rating", type=float, default=None)
    ap.add_argument("--date", default=datetime.now(KST).strftime("%Y-%m-%d"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    data = json.loads(DATA.read_text(encoding="utf-8"))
    products = data.setdefault("products", [])

    if any(p.get("url") == args.url for p in products):
        print("이미 등록된 링크입니다. 건너뜁니다:", args.url)
        return 0

    next_no = max([int(p.get("no", 0)) for p in products] or [0]) + 1
    product = {
        "no": next_no,
        "name": args.name,
        "category": args.category,
        "pitch": args.pitch,
        "price": args.price,
        "listPrice": args.list_price,
        "reviews": args.reviews,
        "rating": args.rating,
        "shipping": args.shipping,
        "url": args.url,
        "video": args.video,
        "addedAt": args.date,
    }
    products.append(product)
    data["updatedAt"] = max(str(p.get("addedAt", "")) for p in products) or args.date

    if args.dry_run:
        print(json.dumps(product, ensure_ascii=False, indent=2))
        return 0

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # 저장 후 재검증
    json.loads(DATA.read_text(encoding="utf-8"))
    print(f"추가 완료: #{next_no} {args.name} ({args.price:,}원)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
