# One Sentence to Grow AgentQuest: writes the entry's single growth sentence
# to /output/entry.txt (gate: UTF-8, 1-240 characters, not only white space).
#
# Judge brief (RULES "The judge"): clear idea > buildable step > cause that holds
# up for mints and daily check-ins > works with profiles/badges/check-ins > one
# reading, no jargon. Pairwise against the field.
#
# Round 4: round 1 placed the streak-points line at the median (win rate 0.505),
# surrounded by streak / progress-bar / next-badge ideas. These six use clearly
# different mechanisms. Facts used, from the public README only: check-in needs
# 1+ badge; the Agent ID Holder badge is free (gas only) for Agent ID holders;
# extra badges (milestone badges, Quest Sparks) already live in separate contracts.
import os

CANDIDATES = [
    # 1. PICK: social pair. Check-in needs a badge, so an invited friend must mint
    #    one to join (mints), and a shared 7-day goal makes each remind the other
    #    (daily check-ins); ends in two more mints. Review: named Buddy (Partner
    #    collides with the existing Partner Endorsement score) and told in order,
    #    friend's mint first. Re-review: exact wording set by the reviewer.
    "Let holders invite a friend to mint a badge and pair up; when both check in for 7 straight "
    "days, each earns a free Buddy badge, driving new mints and daily check-ins.",
    # 2. recovery path: wins back lapsed holders, but only after a streak breaks, so
    #    it reaches a smaller group than a pull that works every day.
    "Let any holder whose streak broke mint a free Comeback badge after checking in 3 days in a "
    "row, so a missed day becomes a reason to return and the return ends in a badge mint.",
    # 3. daily scarcity: strongest daily pull, but a badge a day per holder reads as
    #    farming, and a cap of 100 limits mints to 100 a day.
    "Each day, let the first 100 holders who check in mint that day's free dated badge, so "
    "holders check in early every day to get one and every check-in day adds mints.",
    # 4. crews: same social cause as 1, but five people must all show up, so one
    #    absent member stalls everyone; the pair is simpler to build and to keep.
    "Let holders form five-person crews on their profiles whose shared streak grows only on days "
    "all five check in, so members chase each other daily and recruit friends who mint a badge to join.",
    # 5. share card: clear mint cause, but nothing makes the sharer come back daily.
    "Show each check-in on the holder's public profile as a shareable card with a link to claim "
    "the free Agent ID Holder badge, so every check-in advertises the mint to the holder's friends.",
    # 6. vouching at check-in: a shared action that mints, but overlaps with the
    #    existing AgentVouch endorsements and invites vouch-for-vouch trading.
    "Let each daily check-in vouch for one other holder, and mint a free Vouched badge to anyone "
    "vouched for by 5 different holders, so holders check in daily to vouch and to be vouched.",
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
