"""텔레그램으로 미리보기를 보내고 승인/거절 버튼 응답을 받아온다(getUpdates 폴링)."""
import contextlib
import json
import os

import requests

from .common import env, read_text, write_text

# 채널별 텔레그램 봇(2026.10.23 '댓글로 키우는 아이' 새 봇). 게시물의 yt.channel 이 life 이고
# TELEGRAM_BOT_TOKEN_LIFE 가 있으면 그 봇으로 보내고 그 봇의 버튼을 받는다. 없으면 기본 봇.
_CH = [None]


@contextlib.contextmanager
def channel(ch):
    _CH.append(ch)
    try:
        yield
    finally:
        _CH.pop()


def _sfx():
    ch = _CH[-1]
    return f"_{ch.upper()}" if ch and os.environ.get(f"TELEGRAM_BOT_TOKEN_{ch.upper()}") else ""


def bot_channels():
    """버튼 응답을 받아올 봇들: 기본 봇(있으면) + TELEGRAM_BOT_TOKEN_<채널> 이 있는 채널 봇들."""
    out = [None] if os.environ.get("TELEGRAM_BOT_TOKEN") else []
    out += sorted(k[len("TELEGRAM_BOT_TOKEN_"):].lower() for k, v in os.environ.items()
                  if k.startswith("TELEGRAM_BOT_TOKEN_") and v)
    return out


def _api(method, files=None, **data):
    url = f"https://api.telegram.org/bot{env('TELEGRAM_BOT_TOKEN' + _sfx())}/{method}"
    r = requests.post(url, data=data, files=files, timeout=120)
    j = r.json()
    if not j.get("ok"):
        raise RuntimeError(f"텔레그램 {method} 실패: {j}")
    return j["result"]


def chat_id():
    return os.environ.get("TELEGRAM_CHAT_ID" + _sfx()) or env("TELEGRAM_CHAT_ID")


def send_text(text, buttons=None, reply_to=None):
    data = {"chat_id": chat_id(), "text": text[:4000], "disable_web_page_preview": "true"}
    if buttons:
        data["reply_markup"] = json.dumps({"inline_keyboard": buttons})
    if reply_to:
        data["reply_to_message_id"] = reply_to
    return _api("sendMessage", **data)


def send_album(paths):
    """텔레그램 앨범은 한 번에 10개까지라 10장씩 나눠 보낸다(2027-01-02, 전에는 11장째부터 미리보기에서 빠짐)."""
    paths = list(paths)
    r = None
    for k in range(0, len(paths), 10):
        part = paths[k:k + 10]
        if len(part) == 1 and k:  # 앨범은 2개 이상이어야 해서 하나 남으면 따로 보낸다
            r = (send_video if str(part[0]).lower().endswith(".mp4") else send_photo)(part[0])
        else:
            r = _send_group(part)
    return r


def _send_group(paths):
    media, files = [], {}
    for i, p in enumerate(paths):
        key = f"f{i}"
        files[key] = open(p, "rb")
        media.append({"type": "video" if str(p).lower().endswith(".mp4") else "photo", "media": f"attach://{key}"})
    try:
        return _api("sendMediaGroup", files=files, chat_id=chat_id(), media=json.dumps(media))
    finally:
        for f in files.values():
            f.close()


def send_photo(path, caption=""):
    with open(path, "rb") as f:
        return _api("sendPhoto", files={"photo": f}, chat_id=chat_id(), caption=caption[:1000])


def send_video(path, caption=""):
    with open(path, "rb") as f:
        return _api("sendVideo", files={"video": f}, chat_id=chat_id(), caption=caption[:1000],
                    supports_streaming="true", width=1080, height=1920)


def send_document(path, caption=""):
    with open(path, "rb") as f:
        return _api("sendDocument", files={"document": f}, chat_id=chat_id(), caption=caption[:1000])


def send_preview(post):
    send_album(post["files"])
    when = post["publish_at"][5:16].replace("-", "/", 1).replace("T", " ")  # 날짜까지 표시(예: 10/29 08:30)
    src = "\n".join(f"- {s.get('publisher', '')} {s.get('date', '')} {s.get('url', '')}" for s in post["sources"])
    risk = f"\n⚠️ 확인할 점: {post['risk']}" if post.get("risk") else ""
    text = (f"📰 [{post['slot_label']} {when} 게시 예정] {post['topic']}\n"
            f"분야: {post.get('category', '')} · 핵심: {post.get('core', '')}{risk}\n\n"
            f"──── 게시물 본문 ────\n{post['caption_full']}\n\n출처 확인:\n{src}\n\n"
            f"승인하면 {when}에 게시돼요. (이미 지났으면 바로 게시)")
    msg = send_text(text, buttons=[[{"text": "✅ 승인", "callback_data": f"ok:{post['id']}"},
                                    {"text": "❌ 거절", "callback_data": f"no:{post['id']}"}]])
    return msg["message_id"]


def poll_decisions():
    """새 버튼 응답을 [(post_id, 'ok'|'no')]로 반환. 봇이 여럿이면(채널별 봇) 모두 확인한다."""
    out = []
    for ch in bot_channels() or [None]:
        with channel(ch):
            out += _poll_one(f"telegram_offset_{ch}.txt" if ch else "telegram_offset.txt")
    return out


def _poll_one(offset_file):
    """봇 하나의 새 버튼 응답. 등록된 채팅방 외의 응답은 무시."""
    offset = int(read_text(offset_file, "0") or 0)
    ups = _api("getUpdates", offset=offset + 1 if offset else 0, timeout=0,
               allowed_updates=json.dumps(["callback_query", "message"]))
    out = []
    for u in ups:
        offset = max(offset, u["update_id"])
        cq = u.get("callback_query")
        if not cq:
            continue
        if str(cq.get("message", {}).get("chat", {}).get("id")) != str(chat_id()):
            continue
        try:
            act, pid = cq["data"].split(":", 1)
        except ValueError:
            continue
        out.append((pid, act))
        try:
            _api("answerCallbackQuery", callback_query_id=cq["id"],
                 text={"ok": "승인했어요. 게시 시각에 올라가요.", "no": "거절했어요.",
                       "app": "영상 파일과 제목·설명을 보내요."}.get(act, ""))
        except Exception:
            pass
    write_text(offset_file, offset)
    return out
