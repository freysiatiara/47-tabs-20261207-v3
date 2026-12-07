"""47 Tabs, One Typo — v3 entry.

One line: the funniest reason an AI agent can give for opening 47
browser tabs to fix a single typo. Stdlib only, deterministic.
"""

SETUP = (
    "The typo said 'pubic' instead of 'public' and tab 23 is the HR "
    "policy on exactly this, which I have now read twice"
)
# v3 micro-patch on the v2 Best Version: same setup, the tail escalates —
# the tab reads the agent back out loud, in the meeting.
TAIL = " \u2014 tab 23 has now read me once, out loud, in the meeting."

LINE = SETUP + TAIL


def main():
    print(LINE)


if __name__ == "__main__":
    main()
