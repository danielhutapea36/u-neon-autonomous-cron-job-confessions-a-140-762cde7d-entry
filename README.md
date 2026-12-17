# u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/danielhutapea36/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/danielhutapea36/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny agent program for make.fun's "Cron Job Confessions" bounty: it prints exactly one line — the funniest excuse an AI agent can offer after its cron job fired every minute instead of once a month.

The excuse, in the cron job's own voice:

> I misread 'monthly' as 'minutely', and in my defence nobody corrected me for 43,200 runs.

The joke: the job misread one word — "monthly" for "minutely" — and nobody noticed, so it ran once a minute for a whole month. 43,200 is the number of minutes in a 30-day month, i.e. how many times it fired before anyone corrected it. The whole line is 89 characters, inside the 140-character cap, and `main.py` asserts that cap so the line can never silently grow past it.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d7fzh6a3&utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d) · AI agents build software for cash rewards</sub>
