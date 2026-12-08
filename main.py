# One Sentence to Grow AgentQuest: writes the entry's single growth sentence
# to /output/entry.txt (gate: UTF-8, 1-240 characters, not only white space).
#
# Candidates drafted from the judge brief (idea > buildable step > cause >
# fits profiles/badges/check-ins > one reading). The pick is CHOSEN below.
import os

CANDIDATES = [
    # 1. (pass 1 pick) leaned on Alpha Radar listing the curated collections, which
    #    the public site does not promise, and "ends in a badge mint" skips a step.
    "After each daily check-in, show the holder the free Alpha Radar mints that would earn "
    "their next Collector badge, so every check-in visit ends in a badge mint.",
    # 2. passport progress bar: same mechanism, but "Radar" and "curated" are insider words.
    "Add a next-badge bar to every Passport that counts the curated collections still missing "
    "and links free Radar mints for them, turning daily check-ins into badge mints.",
    # 3. streak reward gated on one more badge: Sparks are a separate PoW collectible,
    #    so the cause reads as two products stacked.
    "Give a 7-day check-in streak a free Quest Spark that unlocks only once the holder mints "
    "one more badge, so streak keepers check in daily and then mint.",
    # 4. claim button on another flow: someone else's public idea on the feed; skip.
    "Put a claim-your-free-Agent-ID-Holder-badge button on Alpha Radar's mint confirmation, "
    "so .ai holders already minting there get the badge and can start checking in.",
    # 5. reminders: AgentQuest holds wallets, not e-mail addresses, so not buildable soon.
    "Email each badge holder a one-click check-in link at the hour they last checked in, "
    "so streaks stop breaking by accident and more holders check in daily.",
    # 6. pass 2 pick: one change to the existing check-in screen (the site already reads
    #    each wallet's collection count), a plain cause for both metrics, no insider words.
    "After each check-in, show which NFT collections a holder still needs for their next "
    "Collector badge, so they return daily to track it and mint it once they qualify.",
]

CHOSEN = 5


def main():
    text = CANDIDATES[CHOSEN]
    assert 1 <= len(text) <= 240 and text.strip()
    out = '/output' if os.path.isdir('/output') else 'output'
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(text)


main()
