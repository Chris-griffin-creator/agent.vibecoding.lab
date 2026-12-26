"""Read-only helper for daily (22:00) and weekly (Sun 08:00) Agent study automations.

Counts today's real user turns (Asia/Shanghai) in the dedicated learning conversation,
lists Obsidian PARA review notes & atomic cards, and validates Agent知识图谱.canvas.
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

SHANGHAI_TZ = timezone(timedelta(hours=8))
WORKSPACE_DIR = Path(r"C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab")
TRANSCRIPT_PATH = Path(
    r"C:\Users\a\.gemini\antigravity\brain\5bd720b9-7cf9-4f40-a096-f8f53af1c454\.system_generated\logs\transcript.jsonl"
)
OBSIDIAN_PARA_DIR = Path(r"D:\DL-workplace\DL_note\To Agent")
INBOX_PATH = OBSIDIAN_PARA_DIR / "00_Inbox" / "Agent学习碎片收件箱.md"
DAILY_DIR = OBSIDIAN_PARA_DIR / "02_Areas" / "Agent学习复盘" / "每日复盘"
WEEKLY_DIR = OBSIDIAN_PARA_DIR / "02_Areas" / "Agent学习复盘" / "周报"
CARDS_DIR = OBSIDIAN_PARA_DIR / "03_resources" / "Agent知识卡片"
CANVAS_PATH = OBSIDIAN_PARA_DIR / "02_Areas" / "Agent学习复盘" / "Agent知识图谱.canvas"


def parse_iso_utc(ts: str) -> datetime | None:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None


def scan_transcript(now_cn: datetime, days: int) -> dict:
    today_str = now_cn.strftime("%Y-%m-%d")
    cutoff = now_cn - timedelta(days=days)
    today_turns: list[dict] = []
    window_turns: list[dict] = []

    if TRANSCRIPT_PATH.exists():
        try:
            lines = TRANSCRIPT_PATH.read_text(encoding="utf-8", errors="replace").splitlines()
        except PermissionError:
            return {
                "transcript_readable": False,
                "today_user_turns": 0,
                "today_turns_preview": [],
                "window_user_turns": 0,
            }
        for raw in lines:
            raw = raw.strip()
            if not raw:
                continue
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if obj.get("source") != "USER_EXPLICIT" or obj.get("type") != "USER_INPUT":
                continue
            # Exclude initial automated onboarding prompt (step_index 0)
            if obj.get("step_index", 0) == 0:
                continue
            dt_utc = parse_iso_utc(obj.get("created_at", ""))
            if not dt_utc:
                continue
            dt_cn = dt_utc.astimezone(SHANGHAI_TZ)
            content = str(obj.get("content", ""))
            # Extract inside <USER_REQUEST> if present
            if "<USER_REQUEST>" in content and "</USER_REQUEST>" in content:
                content = content.split("<USER_REQUEST>", 1)[1].split("</USER_REQUEST>", 1)[0].strip()
            entry = {
                "time_cn": dt_cn.strftime("%Y-%m-%d %H:%M"),
                "step_index": obj.get("step_index"),
                "preview": content[:160],
            }
            if dt_cn.strftime("%Y-%m-%d") == today_str:
                today_turns.append(entry)
            if dt_cn >= cutoff:
                window_turns.append(entry)

    return {
        "transcript_readable": TRANSCRIPT_PATH.exists(),
        "today_user_turns": len(today_turns),
        "today_turns_preview": today_turns,
        "window_user_turns": len(window_turns),
    }


def scan_inbox(today_str: str) -> dict:
    unchecked: list[str] = []
    today_unchecked: list[str] = []
    try:
        if INBOX_PATH.exists():
            for line in INBOX_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
                s = line.strip()
                if s.startswith("- [ ]"):
                    unchecked.append(s)
                    if f"[{today_str}" in s:
                        today_unchecked.append(s)
    except PermissionError:
        return {"inbox_readable": False, "total_unchecked_inbox": None, "today_unchecked_inbox": None}
    return {
        "inbox_readable": True,
        "total_unchecked_inbox": len(unchecked),
        "today_unchecked_inbox": len(today_unchecked),
    }


def list_md_files(folder: Path, days: int | None = None, now_cn: datetime | None = None) -> list[str]:
    try:
        if not folder.exists():
            return []
        results = []
        for p in sorted(folder.glob("*.md")):
            if p.name.startswith("_"):
                continue
            if days is not None and now_cn is not None:
                mtime = datetime.fromtimestamp(p.stat().st_mtime, tz=SHANGHAI_TZ)
                if mtime < now_cn - timedelta(days=days):
                    continue
            results.append(str(p))
        return results
    except PermissionError:
        return []


def validate_canvas() -> dict:
    try:
        if not CANVAS_PATH.exists():
            return {"exists": False, "valid": False}
        data = json.loads(CANVAS_PATH.read_text(encoding="utf-8"))
        nodes = data.get("nodes", [])
        edges = data.get("edges", [])
        ids = {n["id"] for n in nodes}
        edges_ok = all(e.get("fromNode") in ids and e.get("toNode") in ids for e in edges)
        return {
            "exists": True,
            "valid": edges_ok and len(ids) == len(nodes),
            "nodes": len(nodes),
            "edges": len(edges),
        }
    except PermissionError:
        return {"exists": True, "valid": None, "error": "permission_denied_in_sandbox"}
    except Exception as exc:
        return {"exists": True, "valid": False, "error": str(exc)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["daily", "weekly"], default="daily")
    args = parser.parse_args()

    now_cn = datetime.now(SHANGHAI_TZ)
    today_str = now_cn.strftime("%Y-%m-%d")
    iso_year, iso_week, _ = now_cn.isocalendar()
    days = 1 if args.mode == "daily" else 7

    t_info = scan_transcript(now_cn, days=days)
    inbox_info = scan_inbox(today_str)

    labs_dir = WORKSPACE_DIR / "labs"
    recent_labs = []
    if labs_dir.exists():
        cutoff = now_cn - timedelta(days=days)
        for p in sorted(labs_dir.rglob("*")):
            if p.is_file():
                mtime = datetime.fromtimestamp(p.stat().st_mtime, tz=SHANGHAI_TZ)
                if mtime >= cutoff:
                    recent_labs.append(str(p))

    out = {
        "mode": args.mode,
        "now_shanghai": now_cn.strftime("%Y-%m-%d %H:%M:%S"),
        "today_date": today_str,
        "iso_week": f"{iso_year}-W{iso_week:02d}",
        **t_info,
        **inbox_info,
        "daily_gate_passed": t_info["today_user_turns"] >= 2,
        "recent_7d_daily_notes": list_md_files(DAILY_DIR, days=7, now_cn=now_cn),
        "existing_weekly_notes": list_md_files(WEEKLY_DIR),
        "atomic_cards": list_md_files(CARDS_DIR),
        "recent_lab_files": recent_labs,
        "canvas_status": validate_canvas(),
    }
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
