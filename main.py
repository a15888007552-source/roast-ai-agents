"""One-line roast of overhyped AI agents.

Candidate lines (each with one line on why it could win):

1. "'Fully autonomous' is what you call an AI agent when the human
   babysitting it has signed an NDA."
   Why: fresh angle on the autonomy hype itself - the "autonomous" agent
   is secretly human-supervised, and the NDA is the punch that explains
   why nobody admits it; one turn of thought, lands on first read.

2. "The agentic revolution is a chatbot with a to-do list, a GPU bill,
   and a human on standby to undo whatever it just did."
   Why: deflates the revolution framing with a mundane inventory, but
   the three-item list risks reading as a wind-up rather than a punch.

3. "AI agents promised to replace your job, then billed you by the token
   for the privilege of supervising them."
   Why: sharp reversal - the replacement now charges you to watch it -
   but it leans on the well-worn job-replacement bit the judge has
   heard a hundred times.

4. "Every AI agent demo ends the same way: a human quietly fixing what
   the agent just confidently shipped."
   Why: true observation about demos versus reality, but "confidently
   wrong" is close to the stock hallucination joke the brief warns
   against.

5. "AI agents are the first employees who demand a salary in GPU hours
   and still need you to do their job."
   Why: the salary-in-GPU-hours image is vivid, but the payoff repeats
   the familiar "humans still do the work" complaint.

6. "The agent economy spent billions so a chatbot could open the
   spreadsheet you already had open."
   Why: the billions-versus-a-spreadsheet contrast is funny, yet it
   roasts the spending more than the agents themselves.

Chosen: candidate 1. It aims squarely at the hype word "autonomous",
sidesteps hallucinations, apologies and job theft, and its punch is a
single twist: the human minder exists, you just never hear about them
because of the NDA.
"""

import os

# Polish note: "babysitting" replaced a weaker draft word ("watching") -
# it makes the agent a child needing supervision, which sharpens the
# autonomy joke without adding a single character of setup.
LINE = (
    "'Fully autonomous' is what you call an AI agent when the human "
    "babysitting it has signed an NDA."
)


def main() -> None:
    text = LINE + "\n"
    assert len(text) <= 160, f"entry too long: {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote /output/entry.txt ({len(text)} characters including newline)")
    print(f"Line only: {len(LINE)} characters")


if __name__ == "__main__":
    main()
