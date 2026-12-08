"""BTC price call for tomorrow, 9 December 2026.

Research snapshot (8 December 2026, ~07:35 WIB, before the call was baked in):
  * BTC trading near $47,800, up ~3.5% in 24h, after rebounding from a
    Saturday low near $40,844 (5 December) — a ~16% bounce off the low.
  * The rebound followed OpenAI and Anthropic clarifying on 5 December that
    the newly flagged mathematical weaknesses in existing cryptography pose
    no immediate threat and do not compromise NIST post-quantum standards.
  * US spot BTC ETFs still bled ~$1.8bn last week, so the bounce is a
    short-covering / relief move, not fresh institutional buying yet.
  * The Fed decides on Wednesday 9 December at 19:00 UTC; a 25bp hike to
    4.00-4.25% is almost fully priced (~26bp, CME), so the hike itself is
    not the surprise — the positioning into it is.
  * Nearest resistance: $48,115, then $50,000 (round number lost on Friday),
    then $51,962 (strongest barrier). Support: $45,850 (7 December low).

Thesis (one coherent call, not a recap): the quantum-scare short squeeze
still has room to run, and buyers front-run the fully priced FOMC hike,
so BTC reclaims $50,000 first and extends toward the $51,962 barrier.
Invalidation is a daily close back below the 7 December low, $45,850 —
a level that would mean the squeeze failed and sellers are in control.

No network access at runtime: every number above is baked in as a
constant. Standard library only. The program writes exactly one file.
"""

import os

# Where the harness expects the entry. Local runs may override it with
# BTC_TOMORROW_OUTPUT; the default is the harness path, /output/entry.txt.
OUTPUT_PATH = os.environ.get("BTC_TOMORROW_OUTPUT", "/output/entry.txt")

# --- Baked-in research constants (8 December 2026) -------------------------
PRICE_NOW = 47800          # BTC/USD at research time, approx.
WEEKEND_LOW = 40844        # 5 December low, the quantum-scare trough
PRIOR_DAY_LOW = 45850      # 7 December low: the invalidation level
ROUND_LEVEL = 50000        # psychological level lost on Friday 4 December
TARGET = 51900            # just under the $51,962 strongest barrier
FOMC_HIKE_BPS = 25         # fully priced hike, decision 9 Dec 19:00 UTC


# --- The call, as data: one direction, one path, one catalyst ----------
CALL = {
    "date": "9 December",
    "direction": "up",
    "breakout_level": ROUND_LEVEL,     # first reclaim, then extend
    "target": TARGET,                  # just under the $51,962 barrier
    "catalyst": (
        "quantum-scare short squeeze keeps unwinding after OpenAI and "
        "Anthropic confirmed no immediate cryptographic threat, with "
        "buyers front-running the fully priced FOMC hike"
    ),
    "invalidation": PRIOR_DAY_LOW,     # daily close below this kills it
    "invalidation_rule": "daily close below",
}


def build_call():
    """Assemble the two-sentence call from the baked-in constants."""
    first = (
        "Tomorrow, {date}, BTC breaks above ${breakout:,} and runs to "
        "${target:,} as the {catalyst}."
    ).format(
        date=CALL["date"],
        breakout=CALL["breakout_level"],
        target=CALL["target"],
        catalyst=CALL["catalyst"],
    )
    second = (
        "The call is dead on a {rule} ${level:,}."
    ).format(rule=CALL["invalidation_rule"], level=CALL["invalidation"])
    return first + " " + second


def count_sentences(text):
    """Count sentences by terminal punctuation, ignoring decimals."""
    count = 0
    for i, ch in enumerate(text):
        if ch in ".!?":
            nxt = text[i + 1] if i + 1 < len(text) else " "
            prev = text[i - 1] if i > 0 else " "
            # Skip the dot inside a number such as $51,962.50.
            if ch == "." and prev.isdigit() and nxt.isdigit():
                continue
            count += 1
    return count


def validate_call(text):
    """Enforce the competition gate before writing anything.

    The sealed scorer only accepts 1-400 UTF-8 characters, non-whitespace,
    in one or two sentences. Fail loudly here instead of shipping a text
    the gate would refuse.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > 400:
        raise ValueError("entry is %d characters, over the 400 limit" % len(text))
    sentences = count_sentences(text)
    if sentences < 1 or sentences > 2:
        raise ValueError("entry has %d sentences, need 1 or 2" % sentences)
    for required in ("BTC", "$50,000", "$51,900", "$45,850"):
        if required not in text:
            raise ValueError("entry is missing required element: %s" % required)
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write exactly one file: the entry text, nothing else."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    text = validate_call(build_call())
    path = write_entry(text)
    print("wrote %d characters to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()
