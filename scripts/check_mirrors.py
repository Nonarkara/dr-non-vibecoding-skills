#!/usr/bin/env python3
"""Check that the mirrored guides in this collection still match their canonical copy.

Two documents here are mirrors of the canonical copy in the Non-Slop package:

  * the spatial law (ANTI-SPATIAL-HALLUCINATION.md), packaged as the anti-slop-design
    skill's reference, and
  * the visual-slop field guide (skills/detect/references/visual-slop.md), packaged
    as part of the design-slop-field-guide skill.

The anti-slop-design skill says of the first: "This packaged reference mirrors the
root guide; update both together." That sentence was true on paper and false in fact:
the mirror had drifted thirty-five lines behind the root guide, and the drift was
invisible because nothing compared them. A promise in prose is not a gate, so the
comparison is a gate here.

The check is skipped, not failed, when the sibling Non-Slop checkout is not on disk —
this collection is meant to be forked and used on its own, and a fork must not fail
because it has no neighbours.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MIRRORS = {
    ROOT / "skills/anti-slop-design/references/spatial-hallucination.md":
        "ANTI-SPATIAL-HALLUCINATION.md",
    ROOT / "skills/design-slop-field-guide/visual-slop.md":
        "skills/detect/references/visual-slop.md",
}


def canonical_root() -> Path | None:
    """Where the Non-Slop package lives, if it does."""
    override = os.environ.get("NON_SLOP_REPO")
    if override:
        candidate = Path(override).expanduser()
        return candidate if candidate.is_dir() else None
    sibling = ROOT.parent / "Non-Slop"
    return sibling if sibling.is_dir() else None


def main() -> int:
    source = canonical_root()
    if source is None:
        print(
            "mirrors: skipped (no Non-Slop checkout beside this repo; set NON_SLOP_REPO "
            "to compare)"
        )
        return 0

    errors: list[str] = []
    checked = 0
    for mirror, relative in MIRRORS.items():
        canonical = source / relative
        if not canonical.is_file():
            errors.append(f"{canonical}: the canonical copy is missing")
            continue
        checked += 1
        want = canonical.read_text(encoding="utf-8")
        got = mirror.read_text(encoding="utf-8") if mirror.is_file() else ""
        if got == want:
            continue
        detail = []
        if not mirror.is_file():
            detail.append("the mirror is missing")
        else:
            want_lines, got_lines = want.splitlines(), got.splitlines()
            detail.append(f"{len(got_lines)} lines here, {len(want_lines)} in the canonical copy")
        errors.append(
            f"{mirror.relative_to(ROOT)}: out of sync with {relative} — " + "; ".join(detail)
        )

    if errors:
        print("Mirror check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        print(
            "Copy the canonical file over the mirror, then re-run.",
            file=sys.stderr,
        )
        return 1

    print(f"mirrors: {checked} guides in sync with {source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
