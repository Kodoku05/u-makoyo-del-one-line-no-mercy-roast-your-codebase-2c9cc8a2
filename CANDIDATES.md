# Roast candidates

Scores are editorial judgments from 1 (weak) to 5 (strong), not model verdicts. Criteria are ordered by the judge's priorities: recognizable mess, first-read joke, specific flaw, economy, clean phrasing. A total does not override that priority order.

| # | Recognizable mess | Joke | Specific flaw | Economy | Clean phrasing |
|---|---|---|---|---|---|
| 1 | 5 | 4 | 5 | 3 | 4 |
| 2 | 4 | 4 | 3 | 5 | 4 |
| 3 | 5 | 4 | 4 | 4 | 5 |
| 4 | 5 | 3 | 5 | 4 | 4 |
| 5 | 5 | 4 | 5 | 5 | 4 |
| 6 | 4 | 4 | 4 | 5 | 5 |
| 7 | 5 | 4 | 4 | 5 | 5 |

1. Your codebase is a 4,000-line utils.js, a 'temporary' hack from 2020 with its own microservice, and a TODO saying 'fix before launch' — launch was in 2021.

   Three recognizable artifacts make the neglect tangible; the last four words deliver the deadpan reversal. The long list costs economy, but the details build one picture.

2. Your tests mock the database, the API and the clock, so the only code never tested in production is the app itself.

   A compact inversion, but mocking those dependencies is often appropriate; the production claim is logically slippery and weakens the criticism.

3. Your 'temporary' workaround from 2020 now has its own microservice, three dependents, and better job security than you do.

   Clear evidence of a permanent workaround, with a clean victim flip; job-security jokes are familiar and the close shifts away from the codebase.

4. Your main function is 900 lines named handleEverything, guarded by one comment — 'do not touch' — which is now the entire documentation.

   Exact and believable, but the documentation reveal mostly restates the initial mess rather than surprising the reader.

5. Your deploy script has seven sleep(30) calls because apparently the production database responds to a bedtime routine.

   Original draft: a precise reliability flaw and an unexpected comparison; "bedtime routine" is playful but less brutally honest than the missed deadline in candidate 1.

6. Your README still says 'coming soon' because even the documentation refuses to commit to this project.

   Original draft: clean double meaning, though one stale README says less about the underlying codebase than the leading candidate's artifacts.

7. Your error handler returns 200 for every exception because the only thing this app can reliably deliver is good news.

   Original draft: a recognizable HTTP flaw with a readable turn, but the cheerful-status punchline is fairly predictable.

Selected: **1**, unchanged. Candidate 5 is the closest challenger on specificity and economy, but does not clearly beat 1 on the first three criteria. The leading candidate's accumulating evidence and dated TODO give its closing turn more sting. None of these drafts uses house reference text.
