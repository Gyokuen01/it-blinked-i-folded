"""The Honest Excuse: one line a boss might actually accept.

Thirty-four candidate excuses compete in a deterministic pairwise
tournament. Each candidate carries a named or numbered specific
detail, a weird escalation, and a closing twist of at most six words.
Scoring weighs funny first, then honest, then relatable, mirroring
the judge brief, and the tournament winner is written to
/output/entry.txt. Pure standard library, no randomness, so two runs
produce byte-identical output. The winner also has to clear a
measured leap over a generic excuse before anything is written.
"""

import os
import re
from pathlib import Path

CANDIDATES = [
    "Sorry, I spent Monday to Wednesday making the deck about the report look board-ready, Thursday naming the file FINAL_v9, and Friday opening the report; the report is still shy.",
    "Honestly, I understood the brief at 9:04, panicked at 9:05, and spent three days researching fonts for a document that is still 214 words; fear has great typography.",
    "I missed it because every time I opened the spreadsheet, someone in #general asked a 'quick question' that took 47 minutes; I am now the helpdesk.",
    "Truthfully, I did the easy 80% on Tuesday, then avoided the 'Q3_adjustments' tab for two days because it looked at me first, and you will have the rest by 10 a.m.; it blinked, I folded.",
    "Sorry, I was in 11 meetings about this deadline, took 6 pages of notes, and somehow the only unscheduled hour was the one I used to nap; meetings ate the work.",
    "I kept saying 'almost done' since Thursday because the file existed, which felt legally close to finished; existence is not completion, apparently.",
    "Honestly, I opened the doc at 8:15, saw 312 comments, closed it to make tea, and the tea became a whole personality; Earl Grey won.",
    "I missed the deadline because I polished the introduction 14 times to avoid admitting I did not know what page two was; page two knows.",
    "Sorry, my calendar had back-to-back calls from 9 to 5, so I did the work in my head during the 3 p.m. sync and forgot to type it; telepathy failed QA.",
    "Truth is, I waited for a quieter day, and Tuesday, Wednesday and Thursday all filed complaints about each other; Friday just watched.",
    "I spent two hours automating a 10-minute task, broke it three ways, then did it manually at midnight and still missed; efficiency sends its regards.",
    "Honestly, I was scared to send a draft with one wrong number, so I sent nothing, which contained zero wrong numbers; perfectionism remains undefeated.",
    "Sorry, I read the brief, highlighted 19 lines, made a color-coded plan in Notion, and then rewarded myself with lunch for planning; planning was the peak.",
    "I missed it because Priya's 'one tiny change' at 4:40 p.m. had 38 tiny children, and I raised them all; I need child support.",
    "Honestly, I kept the tab open for three days like a gym membership, proof of intention and zero attendance; the tab is judging me.",
    "I did start on Monday, then spent Tuesday fixing Monday, Wednesday explaining Tuesday in standup, and Thursday apologizing to Friday; today is the apology tour.",
    "Sorry, the deadline was in my calendar as 'IMPORTANT!!!' with no other details, and past me refused to elaborate; past me is fired.",
    "Truthfully, I asked the AI for an outline, argued with it for 90 minutes, and lost to a machine with no deadline; it sends condolences.",
    "I missed it because I answered 63 emails about the work, attended 4 calls about the emails, and never touched the work; inbox zero, output zero.",
    "Honestly, I thought 'end of day' meant my end of day, which historically is 1:47 a.m. after panic and instant noodles; timezone: denial.",
    "Sorry, I found one error at 10 a.m., went down a rabbit hole, and emerged Thursday knowing everything about fonts in Excel; the error survived.",
    "I kept waiting to feel ready, and readiness sent a calendar invite for next week with 12 optional attendees; nobody accepted.",
    "Truth is, I did the work twice in my head, once in the shower, and zero times in the actual document; the shower version was excellent.",
    "Honestly, every 'quick sync' this week reproduced: Monday's 15 minutes became Thursday's 2-hour workshop with sticky notes; meetings have meetings now.",
    "Sorry, I was 90% done on Wednesday, then discovered the other 10% was the entire point of the task; the point was load-bearing.",
    "I missed it because I named the file 'final_FINAL_really_v12' on Tuesday and my brain clocked out in celebration; naming is not shipping.",
    "Truthfully, I hid from the deadline by helping everyone else hit theirs, 5 colleagues, 2 decks, 1 crisis; mine watched from the corner.",
    "Honestly, I opened Slack to ask one question at 9:12 and surfaced at noon knowing about everyone's lunch; the question drowned.",
    "Sorry, I budgeted 3 hours, spent 2 of them choosing a playlist to focus, and the playlist had opinions; lo-fi betrayed me.",
    "I thought I had until Friday because I read the date wrong, defended that reading in two meetings, and only checked today; confidence was my calendar.",
    "Honestly, I wrote 800 words, hated sentence one, deleted everything at 11 p.m., and called that starting fresh; fresh looks empty.",
    "Sorry, my brain treated 'urgent' as background music after the 17th urgent thing this week, and this one blended in; everything screamed, nothing landed.",
    "Truth is, I spent the week being 'responsive', 140 messages, 9 reactions, 0 finished tasks; availability ate productivity.",
    "I missed it because the brief said 'simple' and I have learned simple means 14 hidden steps and a stakeholder named Greg; Greg arrived Thursday.",
]

DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
WEIRD = (
    "blinked", "folded", "looked at me", "judging", "drowned",
    "betrayed", "watched", "survived", "fired", "shy", "undefeated",
    "load-bearing", "personality", "telepathy", "reproduced", "screamed",
)
CONFESS = (
    "avoided", "hid", "scared", "waited", "kept", "forgot",
    "panicked", "hated", "deleted", "blended",
)
BLAME = ("meetings", "calendar", "Slack", "emails", "calls")
NUMBER_WORDS = ("two", "three", "four", "five", "zero", "one")
GENERIC_BASELINE = (
    "Sorry, I missed the deadline because I was very busy with "
    "other work and ran out of time."
)


def twist_words(line):
    tail = line.rsplit(";", 1)[-1].strip().strip(".")
    return len(tail.split())


def score(line):
    """Funny, then honest, then relatable, in one deterministic sum."""
    points = 0.0
    # Specific and small enough to be true.
    points += 2.0 * len(re.findall(r"\d+", line))
    points += 4.0 * len(re.findall(r"'[^']+'", line))
    points += 1.5 * sum(day in line for day in DAYS)
    # A twist that lands without setup.
    twist = twist_words(line)
    if twist <= 6:
        points += 1.5 * (7 - twist)
    # Weird escalation and flat confession.
    points += 3.0 * sum(word in line for word in WEIRD)
    points += 2.0 * sum(word in line for word in CONFESS)
    if line.startswith(("Honestly", "Truthfully", "Sorry", "Truth is")):
        points += 2.0
    # One line that lands cold: neither a fragment nor a paragraph.
    if 120 <= len(line) <= 210:
        points += 4.0
    else:
        points -= abs(len(line) - 165) / 25.0
    # Blaming the calendar reads as a complaint, not an excuse.
    points -= 1.5 * sum(word in line for word in BLAME)
    return points


def tournament(candidates):
    """Two pairwise rounds, then a final among the round winners."""
    ranked = sorted(candidates, key=score, reverse=True)
    semifinalists = ranked[:6]
    finalists = []
    for i in range(0, 6, 2):
        a, b = semifinalists[i], semifinalists[i + 1]
        finalists.append(a if score(a) >= score(b) else b)
    winner = finalists[0]
    for challenger in finalists[1:]:
        if score(challenger) > score(winner):
            winner = challenger
    return winner


def devices(line):
    """Count the working parts a judge can actually reward.

    Specifics (digits, quoted names, days, number words), weird
    escalation, confession, an honest opener, and a short twist.
    A generic busy-and-ran-out-of-time excuse scores one, for the
    apology alone, so the ratio is a measured leap, not a vibe.
    """
    count = len(re.findall(r"\d+", line))
    count += len(re.findall(r"'[^']+'", line))
    count += sum(day in line for day in DAYS)
    count += sum(word in line.split() for word in NUMBER_WORDS)
    count += sum(word in line for word in WEIRD)
    count += sum(word in line for word in CONFESS)
    count += line.startswith(("Honestly", "Truthfully", "Sorry", "Truth is"))
    count += ";" in line and twist_words(line) <= 6
    return count


def leap(winner):
    return devices(winner) / devices(GENERIC_BASELINE)


def main():
    winner = tournament(CANDIDATES)
    assert 1 <= len(winner) <= 280, len(winner)
    assert twist_words(winner) <= 6, twist_words(winner)
    assert leap(winner) >= 10, leap(winner)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
