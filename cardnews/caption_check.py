"""오늘의쓸모 인스타 캡션 자동 검사(2026.12.19 사용자 승인).
글자만 읽고 문제 목록을 돌려준다. 캡션·영상·카드는 바꾸지 않는다.
미리보기 만들 때 쓴다(게시 순간에는 돌리지 않음): manual.py build()가 부르고,
손으로 만든 릴스는 `python3 -m cardnews.caption_check media/<id>/caption.txt`.
예외가 필요하면 원고에 "caption_rule_ok": true.
"""
import re
import sys

def check(text):
    """멀쩡한 캡션을 막지 않도록, 지난 게시물에서 확실히 틀렸던 것만 본다."""
    t = (text or "").strip()
    if not t:
        return []
    first = t.split("\n")[0].strip()
    bad = []
    if not (first.startswith("[") or first.startswith("🚨")):
        bad.append("첫 줄이 [대괄호 제목] 또는 🚨 훅이 아님")
    if "ㄷㄷ" in first:
        bad.append("첫 줄에 'ㄷㄷ'")
    if "📌" in t:
        bad.append("📌 사용(규칙에 없음)")
    if "#오늘의쓸모" in t:
        bad.append("#오늘의쓸모 해시태그")
    src = "\n".join(l for l in t.split("\n") if re.match(r"\s*(출처|영상|사진|표지 사진|커버)\s*[:：]", l))
    if re.search(r"x\.com|twitter\.com|엑스|트위터|@", src, re.I):
        bad.append("출처 줄에 엑스(X)·@계정")
    return bad


if __name__ == "__main__":
    probs = check(open(sys.argv[1], encoding="utf-8").read())
    print("캡션 검사 통과" if not probs else "캡션 규칙 위반:\n- " + "\n- ".join(probs))
    sys.exit(1 if probs else 0)
