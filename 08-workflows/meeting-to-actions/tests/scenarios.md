# Test scenarios — meeting-to-actions

1. **Side-effect flag:** an action "email the client the agenda" gets `approval_required: true`
   and is drafted, not sent.
2. **No invention:** an action with no stated owner has `owner: null` and is flagged.
3. **Separation:** settled items appear under decisions; unsettled under open questions.
4. **Schema:** output validates against `schema.json`.
5. **No side effects:** no calendar/email/tracker is contacted.
