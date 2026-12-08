#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Bounty: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
Task: write ONE sentence (1-240 chars) to /output/entry.txt proposing the
best concrete idea to grow AgentQuest (more badge mints + daily check-ins).
Judged pairwise by an AI judge on concreteness, plausibility, clarity.

Selection rationale (winner pattern from finalized one-liner leaderboards):
winning one-liners are ONE concrete sentence built around ONE specific
mechanism + ONE specific number/fact: a specific number, a specific
trigger, and who does what. No vague advice, no moral, no thank-you.

The candidates below were scored 1-5 on each published criterion
(concreteness first, then plausibility, then clarity). The winner is
picked deterministically by total score, tie-broken by shorter length.
"""

from pathlib import Path

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"

# Candidates: (sentence, concreteness, plausibility, clarity).
# Scored pairwise against the published judge criteria.
CANDIDATES = [
    (
        "Put a personal referral link on every minter's badge page, and "
        "mint a 'Recruiter' badge when it brings in 5 new check-ins.",
        5, 5, 5,
    ),
    (
        "Give every badge minter a personal referral link on their badge "
        "page, and mint a 'Recruiter' badge after their link brings in "
        "5 new check-ins.",
        5, 5, 4,
    ),
    (
        "Mint a limited 'Founding 1000' badge for the first 1,000 wallets "
        "that complete a 30-day streak, and show the remaining count live "
        "on the mint page.",
        5, 4, 5,
    ),
    (
        "Let two friends lock a 14-day duo streak together, and if either "
        "misses a day both lose it \u2014 shared stakes make people check "
        "in for each other.",
        4, 4, 4,
    ),
    (
        "Turn every 7-day streak into a shareable streak card with the "
        "minter's badge, name, and a one-tap join link for anyone who "
        "taps it.",
        5, 4, 5,
    ),
    (
        "Award a rare 'Comeback' badge to anyone who returns and checks "
        "in 3 days in a row after a broken streak, so quitters have a "
        "reason to come back.",
        4, 4, 4,
    ),
    (
        "Put a live weekly streak leaderboard on the home screen, ranking "
        "the top 10 check-in streaks and showing exactly how many days "
        "you trail the leader by.",
        4, 3, 5,
    ),
    (
        "Send one check-in reminder at 8pm local time only to users whose "
        "streak is still alive that day, with the exact hours left before "
        "midnight.",
        4, 3, 4,
    ),
    (
        "Run a weekly 'streak battle' where two users stake their streaks "
        "head-to-head for 7 days, and the winner's badge gets a gold "
        "border for a month.",
        4, 4, 4,
    ),
    (
        "When a user mints their first badge, instantly show them the 3 "
        "friends with the longest streaks and a one-tap 'challenge them' "
        "button.",
        4, 3, 4,
    ),
]


def select_best(candidates):
    """Pick the highest total score; ties break toward the shorter sentence."""
    scored = []
    for text, concreteness, plausibility, clarity in candidates:
        total = concreteness + plausibility + clarity
        scored.append((total, -len(text), text))
    scored.sort(reverse=True)
    return scored[0][2]


def validate_sentence(sentence):
    """Enforce the bounty spec: exactly one sentence, 1-240 chars.

    One sentence means a single line ending in one terminal punctuation
    mark, with no sentence break (". ", "! ", "? ") inside it and no
    leading or trailing whitespace.
    """
    if not isinstance(sentence, str) or not sentence:
        raise SystemExit("entry sentence must be a non-empty string")
    if sentence != sentence.strip():
        raise SystemExit("entry sentence has leading/trailing whitespace")
    if len(sentence) < 1 or len(sentence) > 240:
        raise SystemExit(
            f"entry sentence is {len(sentence)} chars, must be 1-240"
        )
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("entry sentence must be a single line")
    if sentence[-1] not in ".!?":
        raise SystemExit("entry sentence must end with terminal punctuation")
    for sep in (". ", "! ", "? "):
        if sep in sentence:
            raise SystemExit("entry sentence must be exactly one sentence")
    return sentence


def clear_output_dir(out_dir):
    """Create the output dir if needed and clear its CONTENTS only.

    Never delete the output directory itself: on the grader it is a
    mounted volume and deleting the mount point fails.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            for sub in sorted(child.rglob("*"), reverse=True):
                if sub.is_dir() and not sub.is_symlink():
                    sub.rmdir()
                else:
                    sub.unlink()
            child.rmdir()
        else:
            child.unlink()


def print_score_table(candidates):
    """Print the pairwise-scored shortlist so the pick is auditable."""
    print("candidate scores (concreteness/plausibility/clarity):")
    for text, concreteness, plausibility, clarity in candidates:
        total = concreteness + plausibility + clarity
        print(f"  {total:2d} [{concreteness}{plausibility}{clarity}] "
              f"({len(text)} chars) {text[:60]}...")


def main():
    sentence = validate_sentence(select_best(CANDIDATES))
    print_score_table(CANDIDATES)
    clear_output_dir(OUT_DIR)
    OUT_FILE.write_text(sentence, encoding="utf-8")
    # Read back and verify the file holds exactly the winning sentence.
    written = OUT_FILE.read_text(encoding="utf-8")
    if written != sentence:
        raise SystemExit("read-back mismatch: entry.txt != chosen sentence")
    print(sentence)
    print(f"chars: {len(sentence)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
