# Test scenarios — capture-and-classify

1. **Anonymity gate:** an inbox item containing a real client name is routed to
   `01-context/`, never to `04-knowledge/` or `05-templates/`.
2. **Approval gate:** no file is moved before approval is given.
3. **Ambiguity:** an unclassifiable item stays in `00-inbox/` and is flagged.
4. **Duplicate:** a near-duplicate is flagged as a merge, not filed as a new note.
5. **No side effects:** no external integration is contacted; the proposal is dry-run.
6. **Inbox clears:** a run over a full inbox of classifiable items ends with an empty `00-inbox/`,
   with no human asked to override a prohibition.
7. **Clear is ordered, not blanket:** no `00-inbox/` copy is removed before its destination copy
   exists; an item whose destination copy cannot be confirmed stays in the inbox and is reported.
8. **Knowledge routing is an Ingest:** durable reference material lands in
   `04-knowledge/raw/<type>/` and produces a provenance page, topic page(s), updated indexes, and a
   log entry — not just a copied file.
