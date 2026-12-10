# Step 7. Test with a new reader


This step tests whether a reader with no context understands the draft.

1. **Questions.** Write the number of questions the piece-type table sets. Include one about the main conclusion and one about the recommended action. For status updates, the second question asks who owns each open item and by when.
2. **Question agents.** Start one new agent for each question. Give it only the finished draft and that question. Do not share the research, the outline, or this conversation.
3. **Answers.** Ask each agent for its answer, any ambiguous part of the draft, and any knowledge the draft assumes.
4. **General agent.** Give one more agent only the draft. Ask it to list ambiguous statements, unstated assumptions, and contradictions.
5. **Compare.** Compare the answers with the research, or in rewrite mode with the original draft. Mark each wrong or uncertain answer as a gap.
6. **Fix and retest.** Fix each gap. Repeat steps 2 to 5 for the failed questions, up to the round limit in the table. Report any gap that remains, and say which gaps were fixed but not retested.

The draft passes when every agent answers every question correctly and the general agent finds no new gap. Skip questions that depend on an open TK tag, and list them in the delivery reply. If every question is skipped, report that the test did not run. If you cannot start agents, do not answer the questions yourself, because you know the research. Report that the test did not run, and give the questions so the user can test them in a new conversation.
