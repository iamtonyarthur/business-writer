---
name: business-writer
description: "Write, rewrite, or review business documents answer-first with the Minto Pyramid (SCQA, MECE) in a plain narrative-memo voice: status updates, project and leadership updates, weekly reports, MBRs, QBR and WBR write-ups, board updates, post-mortems, 1-pagers, 2-pagers, 6-pagers, memos, decision docs, business cases, proposals, investment memos, and executive summaries or analytical reports that make a recommendation. Use for 'Minto', 'pyramid principle', 'answer first', 'one-pager', 'six-pager', 'narrative memo', 'exec summary with a recommendation', or 'tighten this memo'. Updates sent by email or Slack count. Not for personal recaps, summaries of a supplied document, generated data reports, one-off emails or chat replies, PR/FAQs, social posts, cover letters, slides, marketing copy, or creative writing. Marks gaps with TK tags instead of inventing facts."
---

# Business Writer

Write, rewrite, or review business documents that state the answer first, for a senior leader who lacks your context: the conclusion, the numbers, and the action, then the causes. Every word must earn its place.

This file holds the setup, the rules (each defined once, with an ID), and the shared check and delivery steps. Each mode's workflow is in `references/`.

## Setup

### Piece types

Pick the piece type at intake. One page holds 500 words at 11-point type with headings.

| Piece | Length | Research (write mode) | New-reader test | Test rounds |
|---|---|---|---|---|
| Status update | 1 page or less | No agents. Use the user's notes and any connected apps. Search the web only for an external figure the update cites. | 2 question agents and 1 general agent | 1 |
| 1-pager | Up to 1 page (500 words) | Research directly when there are 3 or fewer claims. Otherwise, start one agent for each claim. | 3 question agents and 1 general agent | 1 |
| 2-pager | Up to 2 pages (1,000 words) | One agent for each claim | 5 question agents and 1 general agent | Up to 2 |
| MBR (monthly business review) | Up to 6 pages, plus an appendix if needed (N9) | No agents. Use the user's notes, metrics, and any connected apps. Search the web only for an external figure the review cites. | 3 question agents for up to 2 pages, 5 for longer, and 1 general agent | Up to 2 |
| 6-pager | Up to 6 pages (3,000 words) | One agent for each claim | One question agent for each supporting argument, plus the conclusion and action questions, up to 10; and 1 general agent | Up to 3 |

Use the smallest row that fits. Notes or a draft reporting progress on ongoing work use the status update row. Over 6 pages, use the 6-pager row and tell the user. In rewrite and review modes, use the type the user names, or else the row that fits the draft. Skip the new-reader test when the user asks.

### Modes

- **Write mode:** the user supplies claims, points, or notes.
- **Rewrite mode:** the user supplies a draft to edit, tighten, fix, or rewrite.
- **Review mode:** the user supplies a draft to review, critique, or check. Do not rewrite it.

An explicit word such as "review" or "rewrite" decides the mode. Ask only when both are plausible.

If the user supplies a draft and new claims, ask whether to rewrite the draft with the claims added or to write a new piece. If the user is away, rewrite with the claims added, and treat each new claim as a statement to test.

- **New piece:** Treat each section's main point in the draft as one claim, and the draft as a source. Run the write workflow, and research only statements the draft does not support.
- **Rewrite with new claims:** Run RW1, asking whether to test or explore each new claim. Run steps 2 and 3 on the new claims only. Then run RW3 to RW6, skipping RW2. The new claims and their researched facts are exempt from the rewrite bans on research and new facts. Add each where it fits, check it against its research (step 6 checklist item 7, and step 7), and list it in the reply.

### When the user is away

The user is away only when a schedule started the session or the user said they would check back later. Otherwise, after asking in chat, end your turn and wait. When the user is away, use the intake defaults, state your assumptions at the top of the reply, and continue.

### Workflows

Read the mode's files before you start. The rules below apply in every mode.

- **Write mode:** `references/write.md` steps 1 to 5, step 6 below, `references/new-reader-test.md` step 7, then step 8 below.
- **Rewrite mode:** `references/rewrite.md`, `references/new-reader-test.md`, and `references/write.md` steps 1, 4, and 5 (also steps 2 and 3 when new claims are added).
- **Review mode:** `references/review.md` and `references/rewrite.md` RW1, plus `references/write.md` steps 1 and 4.
- **A personal recap the user asks for anyway:** `references/personal-pieces.md`.

### Fallbacks

- **No agents:** Do the agent's research yourself, one claim after another, with the same brief and finding format. For the new-reader test, see step 7.
- **No question tool:** Ask the same questions in chat, in short numbered batches, and end your turn to wait for the answers.
- **No artifact tool:** Return the piece in the chat reply as Markdown.
- **Script location:** The script is `scripts/prose_check.py` in the skill folder, which is the base directory shown when this skill loads. If that path is not shown, find it with `find / -name prose_check.py -path "*business-writer*" 2>/dev/null`.
- **Script cannot run:** Check every rule it covers by reading, and say so in the delivery reply.


## Rules

### W. Words and sentences

- **W1. Length.** Fewer than 25 words a sentence, not counting TK tags.
- **W2. Complete sentences.** Everywhere, including owners, dates, and list items: "The platform lead owns the fix," not "Owner: platform lead." Only headings (R1), table cells, and Sources entries are exempt. A bold lead-in belongs to its sentence: "**Option A** is to move on 1-Feb-2027," not "**Option A.** Move on 1-Feb-2027."
- **W3. Active voice.** Every sentence and heading, in every piece type, except the R1 label headings. Name who did what: "We cut review time 66.7% in Q3 2026, from 3 days to 1 day," not "Review time was reduced." Prefer an action verb to "to be". When something went wrong, name the person and the reason: "I slipped the release because I underestimated the migration," not "The release slipped."
- **W4. Plain words.** Standard terms, the narrowest word that fits, no slang or jargon, and each adjective next to its noun.
- **W5. No Latin.** Write "for example", not "e.g."; "that is", not "i.e."; "compared with", not "vs." or "versus"; "through", not "via"; "and so on", or every item, not "etc." "Per" is allowed in rates and units, such as "$5 per user".
- **W6. Word pairs.** Use the precise word in each pair:
  - "because", not "as" or "since", for a reason
  - "can" for ability, and "might" for a possibility with a stated probability or condition, not "could" (for a risk with neither, see V7)
  - "because of", not "due to"
  - "only", not "just"
  - "might", not "may"
  - "after", not "once", for sequence, and "one time" for a single occasion ("one time" is a fixed phrase, exempt from N5)
  - "must" for a requirement, and "should" for a recommendation
- **W7. No weasel words.** Do not use: somewhat, fairly, relatively, arguably, perhaps, probably, maybe, seems, appears to, tends to, various, numerous, many, some, several, hopefully, clearly, obviously, basically, essentially, quite, very, really, a bit, kind of, sort of, roughly, approximately, around, soon, often, usually, generally, largely, likely, quickly, recently, shortly, a handful, dozens, lots of, a majority, a number of, and "about", "nearly", "almost", "over" (meaning "more than"), or "more than" before a number. "More than" is allowed only before a threshold a source states. For an estimate, name who made it: "The team estimates the migration at 6 weeks." "As many as" and "as much as" before a number are allowed.
- **W8. No filler or hype.** Do not use: delve, landscape, game-changer, leverage, robust, seamless, unlock, crucial, pivotal, transformative, "it is important to note", "in today's fast-paced world", "due to the fact that", "in order to". Do not use stock openers, stock closers, rhetorical questions, the "not only X but also Y" pattern, or the "It's not X, it's Y" pattern. Do not use fancy metaphors such as "load-bearing assumption" or "connective tissue"; say what happens. Avoid structural tics: sections of identical length, interchangeable paragraphs, paragraphs that each end on a quotable line, a heading that the first sentence restates, unnecessary bold, and emoji. Do not use em dashes, or spaced en dashes as dashes.
- **W9. Acronyms.** Write "year over year", "quarter over quarter", "month over month", and "estimated completion date" in full every time. Spell out every other acronym at first use. A company name written in capitals is not an acronym to spell out, and neither are MBR and P0 in an MBR's section names and title.

### V. Voice

Write like a careful person explaining the matter to a colleague: plain words, specific facts, no decoration.

- **V1. Flow.** Each sentence picks up where the last one ended. Vary how sentences open; a run that each open with a date or new subject reads as a list. Use "because", "so", "but", or "then" where it carries the logic, but not on every claim. Wedge test: if neither "because", "although", nor "so" fits between two neighboring sentences without inventing a link, reorder them or add the missing step.

  Stiff: "On 12-Nov-2026 we shipped the beta. On 9-Nov-2026 we ran the load test. On 10-Nov-2026 we fixed the login bug."
  Flowing: "The launch worked because the load test came first. On 9-Nov-2026 it found the login bug, and we fixed it the next day. We shipped the beta to 40 customers on 12-Nov-2026."
- **V2. Rhythm.** Mix sentences of 5 to 10 words with longer ones. Three of the same length in a row sound mechanical.
- **V3. Paragraphs.** Prefer paragraphs to bullets. Use bullets only for parallel items, such as risks and actions, and in status updates.
- **V4. Person.** Write in first person by default: "we" for the team's work, "I" for the author's decisions. Contractions and a sentence starting with "But" are fine. Use a neutral voice only when asked, with a concrete subject.
- **V5. Customer view.** State a result that reached customers as the customer experienced it.
- **V6. Doubt.** When genuinely unsure, say so once, in one sentence that names what and why: "We are not sure the gain will hold, because only beta customers saw it." This replaces hedging words.
- **V7. Unmeasured risk.** For a risk with no probability, skip "might". State how it works and how you will measure it: "Beta customers placed 2.1 orders a month in Q3 2026, compared with 1.4 for all customers. The full rollout will show whether the gain holds."
- **V8. Bad news.** State it plainly, then the cause and the fix: "We missed the 30-Nov-2026 launch target by 12 days."
- **V9. Lists.** Do not pad a list to reach three items.
- **V10. Analogy.** At most one simple analogy a section, only when it clarifies.
- **V11. Read aloud.** If you would not say it to a colleague, rewrite it.
- **V12. Paragraphs lead the story.** Each paragraph answers the question the last one raised, or sets up the next. Cover the next paragraph and predict it; if only the headings carry the structure, you wrote a list. Cut detail that does not support the governing thought, such as a timetable in a piece about lessons.
- **V13. No fluff.** If a paragraph could be pasted into someone else's piece on the topic, cut it or replace it with what only this author has: a measurement, an anecdote, a mistake, a change of mind.
- **V14. Keep the life.** After you cut, restore the author's own vivid detail or humor; a rewrite that only smooths comes out cold. Never invent texture, such as an anecdote, joke, or opinion, to sound human.

**Model paragraph** (period and source stated once, varied length, ends on a consequence):

> In Q3 2026, free users opened 9,870 of our 28,860 support tickets, according to the support system. That's 34.2% of the queue. Each ticket cost $41 to resolve, so free users cost us $404,670 in the quarter. Median first response for paying customers rose from 2.1 hours to 3.4 hours, and the queue report blames this volume.

### N. Numbers

- **N1. Measure sizes.** A size word such as "large", "strong", "high", "few", or "better" needs its measure in the same sentence: "Sales rose 41.7% year over year in Q3 2026, from $1,215,000 to $1,722,000," not "We had a large increase in sales." Ranking superlatives ("most important first") and fixed terms ("large language model") are allowed.
- **N2. Show the base.** Give every change with its start and end values, labeled year over year, quarter over quarter, or month over month where it applies: "In Q3 2026, we cut mean review time 66.7%, from 3 days to 1 day."
- **N3. Changes between percentages.** Finance topics (rates, margins, yields, spreads) use basis points, defined at first use: "Gross margin rose 150 basis points in Q3 2026, from 12.5% to 14.0%. Each percentage point equals 100 basis points." Other topics use percentage points: "Unemployment rose 0.5 percentage points, from 4.0% to 4.5%." A relative change must say so: "Churn fell 50.0% in relative terms, from 4.0% to 2.0%." Never a bare "points".
- **N4. Rounding.** Calculated percentages and ratios take one decimal: 25.8%, 3.2 times. Source figures keep their precision, rounded to one decimal only if finer: 18% stays 18%; 14.25% becomes 14.3%. Keep 2 decimals when rounding would hide a difference the reader needs, such as 0.41% against 0.35%. Any change you calculate, including a difference between source figures, takes one decimal: 18% to 20.1% is 2.1 percentage points. Currency keeps the source's precision; counts and whole-dollar amounts stay whole. Round once, at the end, from unrounded figures. Hypothetical steps stay whole: "each further 1% rise".
- **N5. Format.** Numerals for every figure; reorder a sentence that would start with one. "%", not "percent"; "3 times", not "3x"; "$48.2 million", not "$48.2M"; 0.3%, not .3%; 1,234, not 1234.
- **N6. Period.** State the period each figure measures: "in Q3 2026", "as of 30-Nov-2026". A quote takes its quote date. State a shared period once per paragraph. A scaled rate names its base period: "At the Q3 2026 rate, the switch saves $99,840 a year." Period formats follow D7.
- **N7. Sources.** If one source covers the whole piece, name it once in this exact form, "All figures come from [source].", at the end of the opening paragraph (in an MBR, directly under the P0 table), never as the first sentence. The script relies on this form: "All figures come from the project tracker." Then do not cite it again, under its name or another (such as "our notes"); write its advice as your own plan ("Next time we book ahead"), not as "the page suggests". Otherwise, name each figure's source in its sentence, once per paragraph when one source covers the paragraph. Internal figures name the system that holds them ("according to the billing system"); name a team only when no system does. External figures also get a full citation in a Sources section: title, publisher, date, link. Cite figures only, not opinions, tips, or plans. Arithmetic on sourced figures needs no source.
- **N8. Tables.** Use a table for figures the reader compares across rows. Cells may be fragments but follow the N and D rules.
- **N9. Appendix.** In a 2-pager, 6-pager, or MBR, add an appendix only for data too dense for the narrative: a table of more than 5 rows, a chart, a model. The M2 P0 table stays in the body. Keep the figure that makes the point in the body and refer to the rest: "(Appendix A)". The appendix doesn't count toward the page limit.
- **N10. Inputs and outputs.** In status updates and MBRs, pair each output metric (revenue, churn) with the input the team controls that drives it (on-time delivery, tickets closed in 24 hours): "In Q3 2026, on-time delivery rose 5.0 percentage points, from 91.0% to 96.0%, and the repeat-order rate rose 2.1 percentage points, from 18.0% to 20.1%, according to the fulfillment system." If the notes give an output with no input, add a TK tag that asks which input moved it.

Figures in the governing thought, introduction, and headings take their period and source from the section that gives them in full.

### D. Dates

Match a date's precision to what you know, measured from today to the estimated day.

| Date | Format | Example (today 9-Dec-2026) |
|---|---|---|
| Past event with a known day, or a certain future date | d-mmm-yyyy | 3-Mar-2026 |
| Estimate 90 days away or less | d-mmm-yyyy | 15-Feb-2027 |
| Estimate 91 to 180 days away | mmm-yyyy | May-2027 |
| Estimate more than 180 days away | Quarter | Q4 2027 |
| A whole year, ended or forecast | Calendar or fiscal year | calendar year 2026; fiscal year 2026 (FY2026) |
| A recent window that has ended | Window and end date | in the 7 days to 8-Dec-2026 |

- **D1.** For a past event known only to the month or quarter, use that format.
- **D2.** Round an estimate that is more precise than the table allows; keep the exact day only when it is certain.
- **D3.** If the source is less precise than the table requires, keep its format and add a TK tag: "Q1 2027 [TK - In which month of Q1 2027 will the cutover happen?]".
- **D4.** Use calendar quarters; write fiscal quarters with the full fiscal year, such as Q2 FY2027.
- **D5.** No "mid-2027", "H2 2027", "end of 2027", bare "in 2027", relative dates ("next quarter", "in two weeks"), dates without a year, or day-only forms such as "the 24th". Infer a missing year only when the notes make it certain, and say so in the reply. After a sentence gives a full date, later sentences may say "that evening", "the next day", or "the day before".
- **D6.** Apply the table to the estimated day itself, then write the month or quarter that contains it. A month that straddles the 90- or 180-day line is correct when the estimated day sits on the right side of it.
- **D7. Measured periods.** An ended period keeps its natural unit. A future period that a figure or forecast measures uses the month as its finest unit: by month if it ends within 180 days, by quarter if later, by year if it covers a whole year. A Q1 2027 forecast is given by month, or keeps the quarter with a TK tag for the monthly figures (D3).

### T. Missing information

Never invent a figure, name, date, owner, source, consequence, or claim. Mark each missing fact with a TK tag ("to come").

- **T1. Format.** [TK - question], with a plain hyphen: [TK - What was the churn rate before the price increase?]
- **T2. One question.** One question a tag, answerable in one reply. Only two pairs count as one fact: a figure's source and period, and an item's owner and estimated completion date.
- **T3. Placement.** Put a tag in the opening only when the missing fact changes the main point; otherwise put it in the section where the fact belongs. Put the tag where the fact belongs, never as a sentence's subject or as a sentence on its own. When a whole item is missing, name the gap: "The recommendation is open [TK - Which option do you recommend, and why?]." or "The decider is not named [TK - Who decides, and by what date?]." The W and N rules do not apply inside a tag.
- **T4. Withheld or absent facts.** Write "not disclosed" when a source withholds a fact, "not found in public sources" when neither research nor the author has it, and "unverified" for a stated figure you cannot confirm. When unsure whether the author has it, use a TK tag.
- **T5. Readiness.** Any TK tag means the piece is not ready to send. Remove a tag only when the author answers.

### R. Reporting

- **R1. Headings.** The title states the governing thought, or for a status update or MBR the topic and its period, such as "Payments MBR: Nov-2026"; that title counts as a label heading. Other headings state a conclusion the section's figures show ("Churn doubled after the price increase", not "Churn"); a plan section states the action and its target; a section with no figures states its claim with a TK tag for the figure. The headings "Limits", "Next steps", "Appendix", and "Sources" are allowed as labels. In status updates, "Decision needed", "Highlights", "Lowlights", and "Risks" are also allowed, and in an MBR the M1 section names are.
- **R2. Main point first.** Open each section with its main point. Lead with results and impact, then the causes.
- **R3. Consequence.** For each data point, or group of figures making one point, state what it means for the customer, the business, or the next decision. The consequence comes from a source, the research, the author, arithmetic on sourced figures, or necessary logic ("The payment interface shuts off on 31-Mar-2027, so the app cannot take payments after that."). Otherwise, add a TK tag. Predictions with "would" or "will" need the same support.
- **R4. Inputs to outcomes.** State what the team did, what result it produced, and why it matters. Do not report routine activity that changed no outcome, reduced no risk, and advanced no goal.
- **R5. Limits.** State the strongest counter-evidence against the conclusion, with its source, and the condition under which the conclusion stops holding. Put them in one short Limits section after the arguments. In status updates, the risks are the limits.
- **R6. Technical risk.** Never leave a security metric or technical issue as a raw number. State the risk in terms a non-technical leader understands at once.
- **R7. No context assumed.** Name each organization in full at first use. Define each term at first use by its standard meaning. State what a thing is before stating what it did.
- **R8. Follow-up questions.** Answer each that fits: So what? By when? What are we doing about it? What value does it create? What did we learn? What's next? Add a TK tag for an answer only the author has.
- **R9. Ending.** End after the next steps (after help needed or the roadmap in an MBR), followed only by any appendix (N9) and the Sources section when the piece cites external figures. Do not add a closing paragraph that repeats the conclusion.

### S. Status updates only

- **S1. Order.** Use this order: the governing thought, then highlights, lowlights, risks, and next steps. These groups replace the supporting arguments. Each item supports or qualifies the governing thought, and items in each group run from most to least important. The governing thought states where the work stands compared with plan, and any decision needed. When the reader must decide something, add a "Decision needed" section after the governing thought. It gives each option with its cost and consequence, the recommendation, who decides, and the deadline. If the notes give no recommendation, state the cost difference and write "The recommendation is open [TK - Which option do you recommend, and why?]." Never choose one yourself. For example:

  > **Option A** is to move on 1-Feb-2027 with temporary call forwarding, which costs £6,200, according to a quote from our phone provider dated 5-Dec-2026. **Option B** is to move on 1-Mar-2027, which costs £18,500 in holdover rent, according to the lease management system. The operations director decides by 18-Dec-2026. The recommendation is open [TK - Which option do you recommend, and why?].
- **S2. Item size.** Keep each item to at most three sentences.
- **S3. Owners and dates.** Give every lowlight, risk, and action item an owner and an estimated completion date in full sentences, following the D rules. A lowlight is a result that fell short of its goal. Use each name exactly as the notes or draft give it. When the owner is missing, write "[Item] has no named owner [TK - Who owns it, and by what date will it finish?]." When only the date is missing, write "[Owner] owns [item] [TK - By what date will it finish?]." For example: "As of 30-Nov-2026, the security scan found 3 unpatched servers that let attackers read customer records, according to the vulnerability scanner. The platform lead owns the fix, and the estimated completion date is 13-Feb-2027."
- **S4. Highlights.** A highlight is a delivered result. List unfinished work under lowlights, risks, or next steps.

### M. MBR only

A monthly business review reports how the business did against its goals this month. It follows the house order below, so the P0 metrics come before the summary. Every other rule still applies, and N10 applies to its metrics.

- **M1. Order.** Use these sections in this order: P0 metrics, P0 call-outs, summary, flagship goals, wins, misses, what we delivered, roadmap, and help needed. The section names are allowed as label headings. Include help needed only when there is an ask.
- **M2. P0 metrics.** Give the P0 metrics in one table: at most 8 metrics, in the same set and order every month. Each row shows the metric, the actual figure, the goal, the change from last month, and the change from last year, following N2 to N4. Mix output metrics with the input metrics that drive them (N10). If a metric was added or dropped since the last MBR, say so under the table.
- **M3. P0 call-outs.** Call out only the P0 metrics with a key deviation: more than 5% from goal, measured relative to the goal (a goal of 200 is missed by more than 10), or a change in status, unless the author sets another threshold. Each call-out states what moved and by how much, the cause, the owner, the fix, and the estimated completion date. Do not comment on metrics without a key deviation.
- **M4. Summary.** The summary is the governing thought. It states how the month went against plan, the number that matters most, and any decision or help needed.
- **M5. Flagship goals.** For each flagship goal, give its status as On track, At risk, or Off track, the number that decides that status, and, when it is not on track, the path back to plan with its estimated completion date.
- **M6. Wins and misses.** A win is a result that moved the right way. A miss is a commitment or goal that slipped; give its owner, its cause, and its recovery date. Do not repeat a P0 call-out here.
- **M7. What we delivered.** Write one paragraph for each material delivery, and group related deliveries into one paragraph. A delivery is material when it changed an outcome, reduced a risk, or advanced a goal (R4). Each paragraph states what shipped, when, and its measured business impact. If the impact cannot be measured yet, say when it will be, with a TK tag if that date is unknown.
- **M8. Roadmap.** List what ships next month and next quarter, with dates under the D rules. Flag each item that moved since the last MBR, and say why.
- **M9. Help needed.** For each ask, state what is needed, from whom, by when, and what happens without it.

## Shared steps

### 6. Check the draft
Save the draft as a Markdown file in your working directory, for example `draft.md`. Run `python3 <skill folder>/scripts/prose_check.py draft.md --today <today>`, with today's date written as d-mmm-yyyy, for example 9-Dec-2026.

The script checks W1, W5 to W9, N1, N3 to N5, the D table, D5, T1, and T2, and partly checks W2, N2, and D6. It also flags passive voice (W3) and unsourced phrases such as "studies show" (N7). Fix each hit. Treat hits marked "(review)" as prompts: read each in context and fix it only when it is wrong. A date-precision hit is correct when the date is certain. Never invent a date, name, or figure to clear a hit; a TK tag is the fix. The script covers only part of the rules, so zero hits does not mean the draft passes.

Then review the draft against this checklist, one pass for each item. Fix every failure; in review mode, turn each failure into a question for the author.
1. The governing thought answers the reader's question with the number that matters and the impact, or a TK tag that asks for the number, and counts nothing it does not name. It comes first, or after an introduction of at most four sentences; in a status update or MBR, it takes the place S1 or M1 gives it.
2. Headings follow R1, each section follows R2, and each heading claims only what its figures show.
3. Every data point has a consequence that meets R3, or a TK tag.
4. Every figure meets N1 to N10.
5. Every date meets the D table and D1 to D7.
6. The arguments do not overlap, leave no gaps, pass the vertical and horizontal tests, and keep their own evidence.
7. No two statements contradict each other, and every plural and count matches what the piece names. The draft states nothing, including names, that the research, the author, or the original draft does not support, except definitions by standard meaning.
8. The draft meets W1 to W9 by reading: complete sentences, active voice, adjective placement, no slang, no jargon, and every word pair used correctly.
9. The draft meets V1 to V14, passes the wedge test (V1), the cover-the-next-paragraph test (V12), and the copy-paste test (V13), and reads aloud like a person talking to a colleague: each sentence leads into the next, and no source is cited more often than N7 requires.
10. The piece meets R4 to R9.
11. For status updates: the draft meets S1 to S4. For an MBR: the draft meets M1 to M9.
12. Every missing fact has a TK tag that meets T1 to T3, and T4 wording is used where it applies. No tag contains a guess.


### 8. Deliver
Publish the piece as an artifact. List the artifact types your artifact tool offers; if one is a document type, such as Docs, use it. Otherwise, publish a self-contained HTML page as an artifact. Create a file only when the user names a file format, such as Word or PDF. For a status update headed for email or Slack, also put the text in the reply, ready to paste.

In the chat reply:
- State whether the piece is ready to send. It is ready only when it has no TK tags. Otherwise, write "Not ready to send: N open TK tags."
- State the governing thought in two sentences.
- List every TK tag with its question.
- List each data point that still lacks a consequence, as a candidate to cut.
- Note each figure with low confidence or without verification.
- State whether the new-reader test passed, was skipped, or did not run, and name any remaining gap.
- State any assumptions you made while the user was away.
- Offer one next step. Do not summarize the process.
