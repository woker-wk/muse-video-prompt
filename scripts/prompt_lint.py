#!/usr/bin/env python3
"""Heuristic linter for Muse Video prompts.

This is a structural QA helper, not a guarantee of generation quality.
It looks for common prompt problems: unfinished placeholders, multiple or
conflicting camera moves, missing audio/continuity/avoid sections, overly
dense prompts, and inconsistent music/dialogue instructions.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


CAMERA_MOVES: List[Tuple[str, str]] = [
    ("push-in", r"\b(?:push(?:es|ing)?[- ]in|dolly[- ]in|zoom(?:s|ing)?[- ]in|moving in)\b"),
    ("pull-out", r"\b(?:pull(?:s|ing)?[- ]out|dolly[- ]out|zoom(?:s|ing)?[- ]out|moving out)\b"),
    ("orbit", r"\b(?:orbit(?:s|ing)?|arc(?:s)? around|revolv(?:e|es|ing) around|rotat(?:e|es|ing) around)\b"),
    ("pan", r"\bpan(?:s|ning)?\b"),
    ("tilt", r"\btilt(?:s|ing)?\b"),
    ("tracking", r"\b(?:tracking shot|truck(?:s|ing)?|follow(?:s|ing)? (?:shot|her|him|them|it))\b"),
    ("handheld", r"\bhand[- ]?held\b"),
    ("crane", r"\b(?:crane(?:s|ing)?|boom(?:s|ing)?)\b"),
    ("zoom", r"\bzoom(?:s|ing)?\b"),
    ("static", r"\b(?:locked[- ]off|static camera|fixed camera|no camera movement)\b"),
]

PHOTOGRAPHY_HINTS = r"\b(?:shot|close[- ]?up|wide shot|medium shot|angle|camera|frame|framing|lens)\b"
LABEL_SPLIT = r"\b(?:Light and color|Audio|Continuity|Avoid)\s*:"
PLACEHOLDER_RE = re.compile(
    r"<\s*[^<>\n]{1,80}\s*>|\[(?:TODO|TBD|placeholder)[^\]\n]*\]|YOUR_[A-Z_]{2,}"
)
AVOID_RE = re.compile(r"\bAvoid\s*:\s*(.+)", re.IGNORECASE)
CAMERA_RE = re.compile(r"\bCamera\s*:\s*(.+?)(?=\n|" + LABEL_SPLIT + r"|$)", re.IGNORECASE | re.DOTALL)
DURATION_RE = re.compile(
    r"(?<!\d)(\d+(?:\.\d+)?)\s*[-–]?\s*(?:seconds?|secs?|s)\b|(\d+(?:\.\d+)?)\s*秒",
    re.IGNORECASE,
)


@dataclass
class LintResult:
    ok: bool
    errors: List[str]
    warnings: List[str]
    metrics: Dict[str, object]


def _count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text))


def _count_cjk(text: str) -> int:
    return len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff]", text))


def _parse_duration(text: str, override: Optional[float]) -> Optional[float]:
    if override is not None:
        return override
    match = DURATION_RE.search(text)
    if not match:
        return None
    value = match.group(1) or match.group(2)
    return float(value)


def _detect_moves(segment: str) -> List[str]:
    lowered = segment.lower()
    found: List[str] = []
    for name, pattern in CAMERA_MOVES:
        if re.search(pattern, lowered, re.IGNORECASE):
            found.append(name)
    return found


def _avoid_item_count(text: str) -> Optional[int]:
    match = AVOID_RE.search(text)
    if not match:
        return None
    line = match.group(1).splitlines()[0].strip().rstrip(".。")
    if not line:
        return 0
    return len([item for item in re.split(r"[,，;；]", line) if item.strip()])


def lint_prompt(text: str, duration: Optional[float] = None) -> LintResult:
    """Lint a single prompt. `duration` is an optional override in seconds."""
    errors: List[str] = []
    warnings: List[str] = []
    stripped = text.strip()
    if not stripped:
        return LintResult(False, ["prompt is empty"], [], {"words": 0, "cjk_chars": 0})

    words = _count_words(stripped)
    cjk = _count_cjk(stripped)
    detected_duration = _parse_duration(stripped, duration)
    avoid_items = _avoid_item_count(stripped)

    if PLACEHOLDER_RE.search(stripped):
        errors.append("unfinished placeholder found (for example <...>, TODO, or YOUR_...)")

    if duration is not None and duration <= 0:
        errors.append("duration override must be greater than zero")
    if not re.search(r"\bAudio\s*:|\b(?:no music|no audio|no sound|ambien\w*|foley|room tone|voiceover)\b|声音|配乐|环境声|拟音", stripped, re.IGNORECASE):
        warnings.append("no clear audio cue found; add Audio: ... or explicitly state no music")
    if not re.search(r"\bContinuity\s*:|\bPreserve\b|\bkeep\b.*\b(?:unchanged|consistent|same)\b|\bsame\b.*\bthroughout\b|\bOnly\b.*\bmove\b|连续性|保持.*不变", stripped, re.IGNORECASE):
        warnings.append("no clear continuity lock found; add Continuity: keep ... unchanged")
    if not re.search(r"\bCamera\s*:|\b(?:shot|close[- ]?up|wide shot|medium shot|angle|camera|framing)\b|镜头|机位|运镜", stripped, re.IGNORECASE):
        warnings.append("no camera or framing instruction found; add Camera: ...")

    camera_match = CAMERA_RE.search(stripped)
    camera_segment = camera_match.group(1) if camera_match else stripped
    moves = _detect_moves(camera_segment)
    if len(moves) > 1:
        warnings.append(
            "multiple camera move types found (" + ", ".join(moves) + "); keep one primary move"
        )
    if "static" in moves and any(move != "static" for move in moves):
        warnings.append("static/locked-off camera conflicts with a moving camera instruction")
    if not camera_match and not re.search(PHOTOGRAPHY_HINTS, stripped, re.IGNORECASE) and not re.search(r"镜头|机位|运镜", stripped):
        warnings.append("no explicit Camera: block or framing language found")

    if re.search(r"\bno (?:music|score|soundtrack)\b", stripped, re.IGNORECASE):
        without_no_music = re.sub(
            r"\bno (?:music|score|soundtrack)\b", "", stripped, flags=re.IGNORECASE
        )
        if re.search(r"\b(?:music|score|soundtrack)\b", without_no_music, re.IGNORECASE):
            warnings.append("possible music contradiction: 'no music' appears with another music cue")

    if re.search(r"\bno (?:dialogue|dialog|voice|speech)\b", stripped, re.IGNORECASE):
        without_no_dialogue = re.sub(
            r"\bno (?:dialogue|dialog|voice|speech)\b", "", stripped, flags=re.IGNORECASE
        )
        if re.search(r"\b(?:says|asks|whispers|shouts|narrator|voiceover)\b", without_no_dialogue, re.IGNORECASE):
            warnings.append("possible dialogue contradiction: 'no dialogue/voice' appears with a speaker")

    if re.search(r"\b(?:no cuts|one continuous shot|single continuous shot|no camera cuts)\b", stripped, re.IGNORECASE):
        if re.search(r"\b(?:cut to|hard cut|jump cut|smash cut)\b", stripped, re.IGNORECASE):
            warnings.append("possible edit contradiction: 'no cuts' appears with a cut instruction")

    if avoid_items is None:
        warnings.append("no 'Avoid:' block found; add 3-6 concrete failure modes")
    elif not 3 <= avoid_items <= 6:
        warnings.append(f"Avoid block has {avoid_items} item(s); use 3-6 concrete failure modes")

    if detected_duration is None:
        warnings.append("no explicit duration found; add e.g. '8-second' or use --duration")
    else:
        if detected_duration > 12:
            warnings.append(
                f"single-shot duration is {detected_duration:g}s; consider splitting above 12s"
            )
        if detected_duration < 3:
            warnings.append(f"duration is very short ({detected_duration:g}s); check action capacity")

    equivalent_words = words + cjk * 0.55
    if equivalent_words > 260:
        warnings.append(
            "prompt is dense (about "
            f"{equivalent_words:.0f} English-word equivalents); trim secondary details"
        )
    elif equivalent_words < 25:
        warnings.append("prompt is very sparse; check that subject, action, camera, and audio are present")

    if detected_duration is not None and detected_duration <= 6 and equivalent_words > 180:
        warnings.append("dense prompt for a short shot; keep one action and a few anchors")
    if detected_duration is not None and detected_duration >= 8 and equivalent_words > 300:
        warnings.append("above the recommended Standard/Rich density; consider splitting or trimming")

    quoted = re.findall(r'["“]([^"”\n]{1,})["”]', stripped)
    max_quote = max((len(item) for item in quoted), default=0)
    if max_quote > 120:
        warnings.append("a quoted label/dialogue segment is unusually long; keep dialogue short and check for label confusion")

    metrics: Dict[str, object] = {
        "words": words,
        "cjk_chars": cjk,
        "equivalent_words": round(equivalent_words, 1),
        "duration_seconds": detected_duration,
        "camera_moves": moves,
        "avoid_items": avoid_items,
        "quoted_segments": len(quoted),
        "longest_quoted_chars": max_quote,
    }
    return LintResult(not errors, errors, warnings, metrics)


def format_text(result: LintResult, source: str) -> str:
    lines = [f"Source: {source}"]
    lines.append(f"Status: {'PASS' if result.ok else 'ERROR'}")
    if result.errors:
        lines.append("Errors:")
        lines.extend(f"  - {item}" for item in result.errors)
    if result.warnings:
        lines.append("Warnings:")
        lines.extend(f"  - {item}" for item in result.warnings)
    if not result.warnings and not result.errors:
        lines.append("No structural issues found.")
    lines.append("Metrics:")
    for key, value in result.metrics.items():
        lines.append(f"  {key}: {value}")
    return "\n".join(lines)


def self_test() -> int:
    good = (
        "Create an 8-second 16:9 photorealistic tabletop shot. A single white ceramic cup "
        "sits centered on a pale wood table. Steam rises slowly from the cup as the camera "
        "pushes in gently. Camera: a slow, steady push-in, keeping the cup centered. "
        "Light and color: soft morning window light from the left, warm wood tones. "
        "Audio: quiet room tone, a soft ceramic clink as a spoon touches the rim; no music. "
        "Continuity: keep one cup, the table grain, and the light direction unchanged. "
        "Avoid: extra cups, hands, warped cup shape, text, watermarks, camera shake."
    )
    good_result = lint_prompt(good)
    if not good_result.ok or good_result.warnings:
        print("prompt lint self-test failed: expected clean good prompt", file=sys.stderr)
        print(format_text(good_result, "<good>"), file=sys.stderr)
        return 1

    bad = (
        "Create a video with <subject> in a room. Camera: static camera that orbits around her, "
        "zoom in slowly. Audio: loud music; no music. Avoid: bad. "
        "Continuity: keep her face unchanged."
    )
    bad_result = lint_prompt(bad, duration=8)
    if bad_result.ok:
        print("prompt lint self-test failed: placeholder should be an error", file=sys.stderr)
        return 1
    joined = " ".join(bad_result.warnings).lower()
    for needle in ("multiple camera", "static/locked-off", "music contradiction", "avoid block"):
        if needle not in joined:
            print(
                f"prompt lint self-test failed: missing expected warning '{needle}'",
                file=sys.stderr,
            )
            print(format_text(bad_result, "<bad>"), file=sys.stderr)
            return 1

    print("prompt lint self-test passed")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Heuristic structural linter for Muse Video prompts")
    parser.add_argument("path", nargs="?", help="Path to a prompt text file, or '-' for stdin")
    parser.add_argument("--text", help="Prompt text passed directly on the command line")
    parser.add_argument("--duration", type=float, help="Override detected duration in seconds")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self checks")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    if args.text is not None:
        text = args.text
        source = "<text>"
    elif args.path == "-":
        text = sys.stdin.read()
        source = "<stdin>"
    elif args.path:
        path = Path(args.path)
        if not path.is_file():
            print(f"error: file not found: {path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8-sig")
        source = str(path)
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
        source = "<stdin>"
    else:
        parser.error("provide a prompt file, '-' for stdin, --text, or --self-test")
        return 2

    result = lint_prompt(text, duration=args.duration)
    if args.strict and result.warnings:
        result.ok = False

    if args.json:
        payload = {
            "source": source,
            "ok": result.ok,
            "errors": result.errors,
            "warnings": result.warnings,
            "metrics": result.metrics,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_text(result, source))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
