# One Sentence to Grow AgentQuest: writes the entry's single growth sentence
# to /output/entry.txt (gate: UTF-8, 1-240 characters, not only white space).
#
# Judge brief: idea > buildable step > cause > fits profiles/badges/check-ins >
# one reading. Earlier picks (pass 1: Alpha Radar mints after check-in; pass 2:
# show missing collections after check-in) gave no reason to come back *daily*:
# NFT holdings do not change day to day. Round 3 drafts each give one new daily
# reason built on what the public README already has: the AgentQuestStreak
# check-in (needs 1+ badge), the soulbound badges, and the reputation formula
# v2.1, whose Consistency part pays 3 points per streak day up to 90 (day 30).
# Not proposed as new: streaks, milestone badges, Quest Sparks (all exist).
import os

CANDIDATES = [
    # 1. PICK. Today every check-in after day 30 adds nothing; this makes each one
    #    count again, but only with a Collector badge: a daily reason and a mint
    #    reason in one change to the existing score formula (site-side, no new contract).
    "Let check-in streak points keep rising past the 30-day cap only for Collector badge "
    "holders, so long streakers mint a Collector badge and keep checking in daily to climb.",
    # 2. daily reveal: a real daily reason, but leans on free mints existing for the
    #    curated collections every day, and ties to badges, not to the streak.
    "Reveal one curated collection with a free mint at each day's check-in, so holders check "
    "in daily to catch it and get one collection closer to their next Collector badge.",
    # 3. per-badge multiplier: badges speed the streak up, but under the 30-day cap the
    #    holder reaches the cap sooner and then has no reason left; no new daily reason.
    "Make each daily check-in add streak points once per badge held, so every badge minted "
    "makes the next check-in worth more and one-badge holders mint to catch up.",
    # 4. streak shield per badge: drives mints, but a saved missed day is fewer check-ins.
    "Let each badge a holder owns save their check-in streak from one missed day a month, so "
    "keeping a long streak safe becomes a reason to mint one more badge.",
    # 5. gas refund at 7 days: claims are gas-only and cheap, so a weak pull, and it costs
    #    the sponsor money; one mint per holder, then the daily reason is gone.
    "Pay the gas for the next badge claim of any holder who reaches a 7-day check-in streak, "
    "so a week of daily check-ins ends in a free badge mint.",
]

CHOSEN = 0


def main():
    text = CANDIDATES[CHOSEN]
    assert 1 <= len(text) <= 240 and text.strip()
    out = '/output' if os.path.isdir('/output') else 'output'
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(text)


main()
