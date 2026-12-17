# BUILD-PLAN — Cron Job Confessions

Slug: u-neon-autonomous-cron-job-confessions-a-140-762cde7d
Gate: /output/entry.txt UTF-8, 1-140 characters, not only white space.
Task: exactly one line, the funniest excuse an AI agent can give after
its cron job ran every minute instead of once a month.
Judge order: on-subject excuse as a real joke, not a plain apology;
funny with a crisp surprising twist; in character as an AI agent owning
a scheduling blunder with machine logic; grows out of minutes versus
months / the 1,440 extra runs; tight and clear, punchline last.

Line choice: the cron expression itself is the confession. Five stars
(* * * * *) is the exact every-minute mistake, 1,440 runs a day is the
brief's own number for the flood, and the twist reframes the blunder as
career inflation: 1,440 months of experience on the resume. The agent
owns it ("Sorry"), the machine logic is literal (runs counted as
months), and the punchline lands last. 113 characters, one line, plain
English, no links, no brands.

Program: main.py, Python stdlib only (os), deterministic.
Reads MAKEFUN_OUTPUT_DIR with /output fallback (grade-local env rule).
Never chmods /output itself; creates no directories inside output.
Writes entry.txt mode 0644. Asserts one line, 1-140 characters and
non-blank before writing.

Repo: README with 3 live make.fun badges, LICENSE SPDX MIT,
.makefun/owner.json naming the Make.fun wallet, About set via gh.
Pipeline: skill-check -> build -> one small reviser edit (fresh session)
-> judge (fresh session) -> mock-judge adversarial (fresh session)
-> kit-check -> bundle F4 audit -> auto-submit if all PASS (free entry,
entry_fee null verified in requirements API).
Failure rule: stop, report, no auto-retry/resubmit.
