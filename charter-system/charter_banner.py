#!/usr/bin/env python3
"""UserPromptSubmit hook: inject the CHARTER north-star banner.

CHARTER.md is strictly read-only to this hook; all mutable state lives in a
sidecar file (default: ~/.claude/state/charter/<session_id>.json).
Fail-open: any exception exits 0 silently — the banner may be lost, but the
session must never break. stdout is injected into the session context.

Note: the parsed markers (第N轮 / 更新于 / section headers) and the banner
strings are protocol strings shared with the Chinese CHARTER template in
skills/realign/CHARTER_TEMPLATE.md — translate both together or neither.
"""
import json
import os
import re
import sys
import tempfile
import time
from datetime import date, datetime

ALIGN_DUE_TURNS = 10
LOG_STALE_TURNS = 15
CHARTER_OLD_DAYS = 14
SIDECAR_TTL_DAYS = 7


def state_dir():
    return os.environ.get(
        "CHARTER_STATE_DIR",
        os.path.expanduser("~/.claude/state/charter"),
    )


def atomic_write(path, data):
    """temp file + rename; even kill -9 never leaves a half-written file."""
    d = os.path.dirname(path)
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def cleanup_stale(now=None):
    """Delete sidecars older than SIDECAR_TTL_DAYS so the state dir never grows unbounded."""
    now = now or time.time()
    d = state_dir()
    if not os.path.isdir(d):
        return
    for name in os.listdir(d):
        if not name.endswith((".json", ".tmp")):
            continue
        p = os.path.join(d, name)
        try:
            if now - os.path.getmtime(p) > SIDECAR_TTL_DAYS * 86400:
                os.remove(p)
        except OSError:
            pass


def parse_charter(text):
    """Return (north_star, last_log_turn, updated_date); unparsed items are None."""
    ns = None
    m = re.search(r"^##\s*🎯[^\n]*\n+([^\n#<][^\n]*)", text, re.M)
    if m:
        ns = m.group(1).strip()
    log_turn = None
    parts = re.split(r"^##\s*🧾[^\n]*$", text, flags=re.M)
    if len(parts) > 1:
        turns = re.findall(r"^-\s*第(\d+)轮", parts[-1], re.M)
        if turns:
            log_turn = int(turns[-1])
    updated = None
    m = re.search(r"^#\s+CHARTER.*更新于\s*(\d{4}-\d{2}-\d{2})", text, re.M)
    if m:
        try:
            updated = datetime.strptime(m.group(1), "%Y-%m-%d").date()
        except ValueError:
            pass
    return ns, log_turn, updated


def build_banner(sidecar_path, today=None):
    """Read sidecar → read charter (read-only) → return banner text, or None if not applicable."""
    try:
        with open(sidecar_path, encoding="utf-8") as f:
            sc = json.load(f)
    except (OSError, ValueError):
        return None
    charter_path = sc.get("charter_path", "")
    if not os.path.isfile(charter_path):
        # Loud, never silent: a bound session whose anchor vanished is a broken state.
        return (
            "⚠️ 锚点绑定失效：{} 不存在或不可读。主线状态未知——"
            "请修复绑定或运行 /realign 重建。".format(charter_path)
        )
    with open(charter_path, encoding="utf-8") as f:
        text = f.read()
    turn = int(sc.get("turn", 0)) + 1
    last_align = int(sc.get("last_align_turn", 0))
    sc["turn"] = turn
    atomic_write(sidecar_path, sc)
    ns, log_turn, updated = parse_charter(text)
    if not ns:
        return ("⚠️ 锚点文件 {} 解析不到 North Star——"
                "格式可能损坏，建议 /realign。".format(charter_path))
    lines = ["📍 主线(第{}轮确认): {} · 第{}轮 · 上次对账 {} 轮前".format(
        last_align, ns, turn, turn - last_align)]
    today = today or date.today()
    log_ref = log_turn if log_turn is not None else last_align
    # At most one ⚠️ line; staleness of the decision log outranks everything
    # (a stale log means the headline itself can no longer be trusted).
    if turn - log_ref > LOG_STALE_TURNS:
        lines.append("⚠️ 决策日志 {}+ 轮未更新，锚点可能陈旧，"
                     "别信上面那行——建议 /realign".format(LOG_STALE_TURNS))
    elif turn - last_align >= ALIGN_DUE_TURNS:
        lines.append("⚠️ 已 {} 轮未对账——建议 /realign："
                     "现在做的还在主线上吗？".format(turn - last_align))
    elif updated is not None and (today - updated).days > CHARTER_OLD_DAYS:
        lines.append("⚠️ 锚点 {}+ 天未更新，North Star 存疑——"
                     "建议 /realign".format(CHARTER_OLD_DAYS))
    return "\n".join(lines)


def main():
    try:
        payload = json.load(sys.stdin)
        session_id = payload.get("session_id") or ""
        session_id = re.sub(r"[^A-Za-z0-9_-]", "_", session_id)
        if not session_id:
            return
        cleanup_stale()
        sidecar = os.path.join(state_dir(), session_id + ".json")
        if not os.path.exists(sidecar):
            return
        banner = build_banner(sidecar)
        if banner:
            print(banner)
    except Exception:
        pass  # fail-open: losing the banner is fine, breaking the session is not


if __name__ == "__main__":
    main()
