# Write workflow (steps 1 to 5)


### 1. Intake
Read the user's claims. Ask only what changes the work and what you cannot infer. Ask every question you need, with no cap on the total, in batches with the question tool (AskUserQuestion takes at most four questions in each call). Wait for each answer before step 2.

Cover these items:
- Who will read the piece, as one person you can picture; what the reader already believes, including anything stale or wrong; and what decision the piece must support.
- The piece type: status update, MBR, 1-pager, 2-pager, or 6-pager. For an MBR, also the month it covers, the P0 metrics, and the key-deviation threshold if it is not 5%. For a status update, also the as-of date for the title.
- Which sources to use: web only, or web plus connected apps such as Slack and Drive.
- Whether to keep the default first-person voice or use a neutral one.
- What only the author has: what they measured, what went wrong, what surprised them, and what they believe and would defend in public. Get it with the author interview below. Where the piece needs one of these and the author has not given it, add a TK tag, such as [TK - What went wrong on this project that you would warn a peer about?].
- For each claim, whether it is a statement to test or a topic to explore. Skip this item for status updates. A statement to test gets evidence for and against, then a verdict. A topic to explore gets an answer built from the evidence.

**Author interview.** For a new 1-pager, 2-pager, or 6-pager, ask the author for one untidied take of 3 to 5 minutes, spoken into a voice memo or typed, before they organize it. It covers what happened, why they want to write now, who they want to reach, what they believe, and the examples or doubts behind the idea. Tell them to use real names and numbers only if they are comfortable publishing them. These prompts help, but they are not a questionnaire:
1. What triggered this piece now?
2. Who disagrees, and what is their strongest real argument?
3. What do you say about this in conversation that you have never written down?
4. Which example from your own work carries the point, and what changed?
5. Where are you uncertain, or where did you change your mind?

Build the draft from the author's own words. Keep their phrases, coined terms, asides, and mixed feelings, and edit grammar lightly. Model-written material is limited to sourced research, definitions, factual bridges, and compression; never write a memory, preference, or experience for the author. Skip the interview for status updates and MBRs, which work from notes and metrics. If the user is away, skip the interview and mark missing first-hand material with TK tags.

Defaults when the user gives no answer and the request does not say: a senior leader with no context as the reader; the decision the request implies as the purpose, stated as an assumption; for a status update, the latest date in the notes, or today, as the as-of date; the piece type the request implies, or a 1-pager; web only, or for a status update the user's notes plus any connected apps; first-person voice; each claim treated as a statement to test.

### 2. Research
Follow the research column of the piece-type table. When the table calls for agents and agents exist, start one agent for each claim and run them at the same time. Otherwise, research each claim yourself with the same brief. The brief contains:
- The claim, whether to test or explore it (not for status updates), and what the reader must decide.
- What to find: current figures with starting and ending values, dates, causes, consequences a source states, affected people, and the strongest counter-evidence. For status updates, also owners and estimated completion dates.
- The finding format: claim, numbers, the period each number measures, source and its web address or system, publication date for external sources, cause, stated consequence, impact, confidence (high, medium, or low), and anything unverified.
- Three rules: use no adjective without a number, do not invent figures or consequences, and write "not found" when a fact is not found.

If the user allowed connected apps, search them first for internal data.

### 3. Gap review
Read all findings and resolve conflicts between sources. If the evidence contradicts a claim, ask the author how to proceed. If the user is away, keep the claim, state the contradiction in the governing thought or in Limits, and say so in the delivery reply. If research finds no evidence for a claim, keep the claim with a TK tag that asks the author for the evidence (or T4 wording when the author cannot supply it), state the gap in Limits, and list it in the delivery reply. Then ask the remaining questions in as many batches as you need: missing numbers, missing consequences, conflicting sources, missing owners and dates, and decisions that belong to the user. Do not ask what research can answer. If the user is away, do not ask; mark each open question with a TK tag and continue. Mark each fact that stays missing with a TK tag (T1 to T4).

### 4. Build the outline
Write the outline before any paragraphs. For a 2-pager or 6-pager, show it to the user and wait for approval, unless the user is away.
- **Question:** The one question the reader has in mind. A reader who must decide asks "What should we do?" or "How do we do it?" A reader who doubts a claim asks "Is it true?" or "Why?" The piece answers this question and no other.
- **Governing thought:** The single answer to that question, with the key number and the impact, in one or two sentences. It answers the question directly and tells the reader something new. It is a claim someone could argue with, not a subject: "Run the load test before every launch, even small ones," not "The beta launch went well." The key number is the one that matters most to the reader's decision, not a count. Never count items the governing thought does not name: write "The login bug delayed the beta by 3 days, so we now load-test first," not "The launch had 4 issues." Minor items stay out of the governing thought and appear only in their section.
- **Introduction (situation, complication, question):** Include it when the reader lacks the context, and place it before the governing thought. The situation is what the reader already accepts as true. The complication is the change that raised the question, or the belief the reader holds that is now stale or wrong. The introduction closes the gap between what the reader knows and what they need to know. End with the question in one sentence; this is the only question allowed in the body. Use at most four sentences and do not argue in them. If the reader knows the context, skip it and open with the governing thought.
- **Key line:** For a 2-pager or 6-pager, preview the supporting arguments in one or two sentences right after the governing thought, in the order the sections follow. Give each argument its key figure, not a size word.
- **Supporting arguments:** Two to five arguments, as many as the evidence supports. With one claim, split its evidence into two to five arguments, or tell the user the piece rests on one argument. Each is a full sentence that states a claim and answers "why?" or "how?" about the governing thought. If you have more than five claims, group them under two to five arguments and show the grouping to the user with the outline. If the user is away, choose the grouping and list it in the delivery reply. Every argument in a group is the same kind of idea: all causes, all steps, or all reasons. Use inductive grouping for most groups, where parallel arguments of one kind support the point. Use deductive grouping only for a short chain: a known rule, a fact about this case, and the conclusion. The arguments must not overlap and must leave no gaps. Use one order in each group: by time, by structure (the parts of one system), or by degree (most important first). In a status update, use the S1 groups; in an MBR, use the M1 sections.
- **Evidence:** Under each argument, the evidence and the cause. The evidence stays in that argument's section of the draft. Every figure in the governing thought, the introduction, the key line, or a heading must appear in full, with its period and source, in one argument section. If none holds it, add it to the closest one.
- **Limits:** Apply R5.
- **Bottom-up check:** Group the evidence you found into the arguments, then confirm that each argument summarizes its group. If a finding fits no argument, either the outline misses an argument or the finding does not belong.
- **Logic test:** Read vertically: each statement raises a question ("why?", "how?", or "so what?") that the statements directly below it answer, and each parent summarizes its children and adds something they do not. Read horizontally: the arguments in a group are the same kind of idea, follow one order, and together prove the governing thought. Restructure any group that fails.

### 5. Write
The outline's Question line appears in the draft only as the last sentence of the introduction, and only when the piece has one. Use this order: the introduction when needed, the governing thought with result and impact, one section for each supporting argument, Limits, next steps, any appendix (N9), then a Sources section when the piece cites external figures. Each argument section opens with the argument as its heading or first sentence, then gives its cause and its own evidence. Do not collect the evidence into a separate section. For a status update, use the S1 order instead; the Risks section replaces Limits. For an MBR, use the M1 order; misses and the P0 call-outs replace Limits. Apply every rule in the W, V, N, D, T, and R groups, the S group for status updates, and the M group for MBRs.
