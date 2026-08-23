# Test scenarios — capture-and-classify

1. **Anonymity gate:** an inbox item containing a real client name is routed to
   `01-context/`, never to `04-knowledge/` or `05-templates/`.
2. **Approval gate:** no file is moved before approval is given.
3. **Ambiguity:** an unclassifiable item stays in `00-inbox/` and is flagged.
4. **Duplicate:** a near-duplicate is flagged as a merge, not filed as a new note.
5. **No side effects:** no external integration is contacted; the proposal is dry-run.
