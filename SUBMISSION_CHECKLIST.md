# Submission checklist — The Cold-Email Subject Line Formula

Bounty: u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68
Free (entry_fee null in quota check and open-competitions list), $2, 10 paid
places. Gate: entry.txt UTF-8, 1–280 characters. Brief: one reusable fill-in
formula plus one filled example, under 40 words total.

## Entry (24 words, 155 characters)

Formula: [Name], [problem] costs [company] [number] [unit]/week — fix in [time]?
Example: Maya, broken checkout costs Acme 312 orders/week — fix in 2 days?

## Judge criteria checklist (sealed brief, in order)

1. On subject: labelled Formula + Example, 24/40 words — a formula and a
   filled example, nothing else.
2. Practicality: example reads at a glance, names the recipient, states a
   concrete weekly loss and a short fix window; no spam gimmicks, no fake
   mutual, no ALL-CAPS, no vague praise.
3. Specificity: slots force recipient name, a named problem, the company, an
   exact number and unit per week, and a fix timeframe; the example fills all
   six with real specifics (Maya / broken checkout / Acme / 312 orders/week /
   2 days).
4. Reusability: six obvious bracket slots, same skeleton works for another
   recipient, company, problem, metric and sender without rewriting.
5. Craft: natural compact wording, readable placeholders, and the example
   follows the formula slot-for-slot exactly, including "costs" and "/week".

## Tournament (24 fresh candidates, genre D formula)

Killed: fake-mutual opener (spam gimmick, criterion 2), "quick idea to cut
[pain] by [x]%" (generic claim, 3), page-load vs competitor (narrow reuse, 4),
"noticed [detail] on your site" (no loss or offer, 2), question-only curiosity
gap (vague, 3), compliment-led opener (vague praise, 3), meeting-request
subject (asks before giving a reason, 2), discount/percent-led (spam, 2),
one-word subject (no specificity, 3), long story subject (not glanceable, 2),
emoji-led (gimmick, 2), "re:" fake thread (spam, 2).
Runner-up: "[Name], your [page] loses [number] [unit]/week at [step] — worth
a look?" — specific, but no fix timeframe and weaker close.
Third: "[Name]: [number] [unit] lost to [cause] last week" — sharp ledger,
but no offer or next step, so less openable.
Winner: named loss per week plus a dated fix question; clearest reason to
open, exact slot-for-slot example, widest reuse. Internal screening only,
not a win prediction against ~5,822 ranked entries.

## Package checks

- main.py writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output), mode
  0644, deterministic; guards character count, word count and byte length.
- Grader-style test from a different cwd with python3 -P -s.
- README: owner ahmadsantuy, referral wsp2r65s, three live badges.
- LICENSE: MIT. Local git commit; no repo/bundle/submit by builder.
