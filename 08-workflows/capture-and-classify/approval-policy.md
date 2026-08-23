# Approval policy — capture-and-classify

- **No approval:** producing the triage proposal (read-only).
- **Approval required:** moving files, merging duplicates, and any deletion or overwrite.
- **Scoped exception — clearing a filed inbox item.** Removing an item from `00-inbox/` is
  authorised once its content is verifiably filed elsewhere **and** that destination is named in
  the approved triage table. Approving the triage table approves the clear for the items it names.

  This is not a general licence to delete. It covers only the `00-inbox/` copy, only for items with
  a confirmed destination copy, and only within the run that approved them. An item whose
  destination is unclear stays in the inbox and is flagged, as before.
- **Never:** placing user-specific data outside `01-context/`; removing an inbox item before its
  destination copy has been confirmed to exist.
