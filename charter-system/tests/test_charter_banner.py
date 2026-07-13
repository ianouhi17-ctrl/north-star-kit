import json
import os
import time

from conftest import run_hook


CHARTER_OK = """# CHARTER · parser-v2-demo · 建于 2026-07-01 · 更新于 {updated}

## 🎯 唯一主线（North Star）
验证解析器 v2 在全量样本上正确率 ≥99% → SHIP/KILL

## ✅ 完成的定义
裁决 ∈ {{SHIP / KILL / BLOCKED}} 已作出

## 🚧 护栏
- 只测全量样本，不许挑子集

## 🌿 支线台账

## 🧾 决策日志（append-only，只增不改）
- 第3轮 2026-07-02：样本量够 — n=412
- 第{log_turn}轮 2026-07-03：口径定为全量跑批 — 不抽样
"""


def _write_sidecar(state_dir, session_id, data):
    p = state_dir / (session_id + ".json")
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def _write_charter(tmp_path, updated="2026-07-05", log_turn=8):
    p = tmp_path / "CHARTER.md"
    p.write_text(CHARTER_OK.format(updated=updated, log_turn=log_turn),
                 encoding="utf-8")
    return p


def test_no_sidecar_outputs_nothing(state_dir):
    """无绑定的会话（闲聊/实验/作曲）零注入、零打扰。"""
    out, code = run_hook({"session_id": "sess-unbound"}, state_dir)
    assert out == ""
    assert code == 0


def test_missing_charter_is_loud(state_dir):
    """sidecar 在、charter 文件丢 → 响亮报错，绝不静默。"""
    _write_sidecar(state_dir, "sess-a", {
        "charter_path": "/nonexistent/CHARTER.md",
        "turn": 5, "last_align_turn": 2,
    })
    out, code = run_hook({"session_id": "sess-a"}, state_dir)
    assert "⚠️" in out and "锚点绑定失效" in out
    assert code == 0


def test_garbage_stdin_fails_open(state_dir):
    """stdin 不是 JSON → fail-open：空输出、退出 0，不炸会话。"""
    import subprocess, sys, os
    from conftest import HOOK
    env = dict(os.environ, CHARTER_STATE_DIR=str(state_dir))
    proc = subprocess.run([sys.executable, HOOK], input="not json",
                          capture_output=True, text=True, env=env, timeout=10)
    assert proc.stdout == ""
    assert proc.returncode == 0


def test_normal_banner(state_dir, tmp_path):
    charter = _write_charter(tmp_path)
    _write_sidecar(state_dir, "sess-b", {
        "charter_path": str(charter), "turn": 22, "last_align_turn": 14,
    })
    out, code = run_hook({"session_id": "sess-b"}, state_dir)
    # 认知框架：断言"第J轮确认"而非现在时真理
    assert "📍 主线(第14轮确认): 验证解析器 v2 在全量样本上正确率 ≥99% → SHIP/KILL" in out
    assert "第23轮" in out          # turn 22 → 自增为 23
    assert "上次对账 9 轮前" in out  # 23 - 14
    assert code == 0


def test_turn_increment_persisted(state_dir, tmp_path):
    charter = _write_charter(tmp_path)
    sc_path = _write_sidecar(state_dir, "sess-c", {
        "charter_path": str(charter), "turn": 0, "last_align_turn": 0,
    })
    run_hook({"session_id": "sess-c"}, state_dir)
    run_hook({"session_id": "sess-c"}, state_dir)
    saved = json.loads(sc_path.read_text(encoding="utf-8"))
    assert saved["turn"] == 2
    assert saved["last_align_turn"] == 0  # hook 绝不动对账轮


def test_charter_is_never_written(state_dir, tmp_path):
    """hook 对 CHARTER.md 只读——内容不许变。"""
    charter = _write_charter(tmp_path)
    before = charter.read_text(encoding="utf-8")
    _write_sidecar(state_dir, "sess-d", {
        "charter_path": str(charter), "turn": 1, "last_align_turn": 1,
    })
    run_hook({"session_id": "sess-d"}, state_dir)
    assert charter.read_text(encoding="utf-8") == before


def test_unparseable_north_star_is_loud(state_dir, tmp_path):
    p = tmp_path / "CHARTER.md"
    p.write_text("# 空壳文件，没有主线标题\n", encoding="utf-8")
    _write_sidecar(state_dir, "sess-e", {
        "charter_path": str(p), "turn": 1, "last_align_turn": 1,
    })
    out, _ = run_hook({"session_id": "sess-e"}, state_dir)
    assert "⚠️" in out and "解析不到 North Star" in out


def _banner(state_dir, tmp_path, sid, turn, last_align,
            updated="2026-07-05", log_turn=None):
    """组装 sidecar+charter 并跑 hook 的小工具。log_turn=None → 用近轮号(不陈旧)。"""
    lt = log_turn if log_turn is not None else max(turn - 1, 1)
    charter = _write_charter(tmp_path, updated=updated, log_turn=lt)
    _write_sidecar(state_dir, sid, {
        "charter_path": str(charter), "turn": turn, "last_align_turn": last_align,
    })
    out, _ = run_hook({"session_id": sid}, state_dir)
    return out


def test_align_due_warning(state_dir, tmp_path):
    # turn 14→15, last_align 5 → 15-5=10 ≥ ALIGN_DUE_TURNS
    out = _banner(state_dir, tmp_path, "s-due", turn=14, last_align=5)
    assert "已 10 轮未对账" in out and "/realign" in out


def test_no_warning_under_threshold(state_dir, tmp_path):
    out = _banner(state_dir, tmp_path, "s-ok", turn=14, last_align=6)  # 9 轮
    assert "⚠️" not in out
    assert out.strip().count("\n") == 0  # 常态单行


def test_log_stale_beats_align_due(state_dir, tmp_path):
    # turn→31, log_turn=10 → 21 轮未更新(>15)；同时 31-5=26≥10 也到期 → 只出陈旧行
    out = _banner(state_dir, tmp_path, "s-stale", turn=30, last_align=5, log_turn=10)
    assert "决策日志" in out and "陈旧" in out
    assert "轮未对账" not in out  # 最多一条 ⚠️
    assert out.count("⚠️") == 1


def test_old_charter_date_warning(state_dir, tmp_path):
    # 日志/对账都新鲜，但文件 15 天没更新（today=2026-07-20, updated=2026-07-05）
    charter = _write_charter(tmp_path, updated="2026-07-05", log_turn=4)
    _write_sidecar(state_dir, "s-old", {
        "charter_path": str(charter), "turn": 4, "last_align_turn": 4,
    })
    import charter_banner
    banner = charter_banner.build_banner(
        str(state_dir / "s-old.json"),
        today=__import__("datetime").date(2026, 7, 20))
    assert "天未更新" in banner and "North Star 存疑" in banner


def test_banner_token_budget(state_dir, tmp_path):
    out = _banner(state_dir, tmp_path, "s-budget", turn=30, last_align=5, log_turn=10)
    assert len(out.strip()) <= 240  # 常驻注入 ≤ ~60 token


def test_stale_sidecar_cleanup(state_dir, tmp_path):
    stale = _write_sidecar(state_dir, "s-dead", {"charter_path": "x", "turn": 1,
                                                 "last_align_turn": 1})
    fresh = _write_sidecar(state_dir, "s-live", {"charter_path": "x", "turn": 1,
                                                 "last_align_turn": 1})
    eight_days_ago = time.time() - 8 * 86400
    os.utime(stale, (eight_days_ago, eight_days_ago))
    run_hook({"session_id": "s-unrelated"}, state_dir)  # 任意一次调用触发清理
    assert not stale.exists()
    assert fresh.exists()


def test_no_tmp_leftover(state_dir, tmp_path):
    """原子写不留 .tmp 残骸。"""
    charter = _write_charter(tmp_path)
    _write_sidecar(state_dir, "s-atomic", {
        "charter_path": str(charter), "turn": 1, "last_align_turn": 1,
    })
    run_hook({"session_id": "s-atomic"}, state_dir)
    assert [p.name for p in state_dir.glob("*.tmp")] == []


def test_session_id_sanitized(state_dir):
    """路径穿越字符被清洗，不会读到目录外的文件。"""
    out, code = run_hook({"session_id": "../../etc/passwd"}, state_dir)
    assert out == ""
    assert code == 0


def test_cleanup_only_touches_sidecar_files(state_dir, tmp_path):
    """清理只删 .json/.tmp（sidecar 与崩溃残骸），不碰其他文件。"""
    other = state_dir / "NOTES.md"
    other.write_text("keep me", encoding="utf-8")
    crashed = state_dir / "old-crash.tmp"
    crashed.write_text("{", encoding="utf-8")
    eight_days_ago = time.time() - 8 * 86400
    os.utime(other, (eight_days_ago, eight_days_ago))
    os.utime(crashed, (eight_days_ago, eight_days_ago))
    run_hook({"session_id": "s-x"}, state_dir)
    assert other.exists()        # 非 sidecar 文件不许动
    assert not crashed.exists()  # 崩溃残骸 .tmp 该清


def test_updated_date_only_from_header(state_dir, tmp_path):
    """更新于 只认标题行——日志正文里的日期不许当作锚点更新时间。"""
    p = tmp_path / "CHARTER.md"
    p.write_text(
        "# CHARTER · lazy · 建于 <YYYY-MM-DD> · 更新于 <YYYY-MM-DD>\n\n"
        "## 🎯 唯一主线（North Star）\n两行合法的极简主线\n\n"
        "## 🧾 决策日志（append-only，只增不改）\n"
        "- 第1轮 2026-07-06：旧口径更新于 2026-01-01 — 备注\n",
        encoding="utf-8")
    import charter_banner
    ns, log_turn, updated = charter_banner.parse_charter(p.read_text(encoding="utf-8"))
    assert ns == "两行合法的极简主线"
    assert log_turn == 1
    assert updated is None  # 头部日期未填 → 不许从日志正文捡日期


def test_name_audit_no_banned_word(state_dir):
    """Global Constraint：hook 源码全文不含裸词 c-h-e-c-k-p-o-i-n-t（防触发词污染）。"""
    from conftest import HOOK
    src = open(HOOK, encoding="utf-8").read().lower()
    assert "check" + "point" not in src
