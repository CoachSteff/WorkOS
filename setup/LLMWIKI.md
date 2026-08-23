# SETUP — Build an Obsidian-compatible LLM Wiki (OKF)

**Audience:** an AI coding agent (e.g. Claude Code) with file-write and shell access.
**Goal:** scaffold a knowledge folder as a Karpathy-style **LLM Wiki** whose pages follow the
**Open Knowledge Format (OKF)**, ready to open in **Obsidian**.

Read this whole file first, then execute the steps in order. Copy the files in
[`templates/`](templates/) verbatim, substituting the two placeholders as you write each file.

---

## 0. Parameters

Ask the user for these (or use the defaults):

| Placeholder | Meaning | Default |
|---|---|---|
| `{{KNOWLEDGE_DIR}}` | The knowledge-root folder to build into (relative to the repo root). | `04-knowledge` |
| `{{VAULT}}` | The wiki/vault folder name. **This becomes the Obsidian vault's name**, so pick something distinctive — not the generic `wiki`. | `wiki` |
| `<TODAY>` | Today's date, `YYYY-MM-DD`. | — |
| topics | 3–6 topic-bundle names (kebab-case), e.g. `ai`, `systems-thinking`, `strategy`. | ask the user |

Throughout: when you copy a template, replace every `{{KNOWLEDGE_DIR}}`, `{{VAULT}}`, and
`<YYYY-MM-DD>`/`<TODAY>` with the real values. **No `{{…}}` tokens may remain** in the built files
(the verifier checks this).

> **Why the vault name matters:** in Obsidian the vault's name *is* the folder name — there is no
> separate display-name setting, and renaming later means renaming the folder and every path
> reference. Choose the final name now.

---

## 1. Create the folder tree

From the repo root (adjust `raw/` subfolders and topic bundles to taste):

```bash
KDIR="{{KNOWLEDGE_DIR}}"; VAULT="{{VAULT}}"
mkdir -p "$KDIR/raw"/{articles,papers,web,files,data}
mkdir -p "$KDIR/$VAULT/sources"
mkdir -p "$KDIR/schema" "$KDIR/_lint"
# one folder per topic bundle:
for t in ai systems-thinking strategy; do mkdir -p "$KDIR/$VAULT/$t"; done
# keep empty dirs tracked:
for d in "$KDIR"/raw/*/ "$KDIR/$VAULT"/*/; do touch "$d/.gitkeep"; done
```

## 2. Write the `raw/` layer (immutable, private)

- `templates/raw-gitignore`  → `{{KNOWLEDGE_DIR}}/raw/.gitignore`
- `templates/raw-README.md`  → `{{KNOWLEDGE_DIR}}/raw/README.md`

`raw/` is git-ignored on purpose: it may hold personal or copyrighted material. It is **not** part
of the Obsidian vault.

## 3. Write the `schema/` layer (governance)

- `templates/schema-SCHEMA.md`          → `{{KNOWLEDGE_DIR}}/schema/SCHEMA.md`
- `templates/schema-frontmatter.md`     → `{{KNOWLEDGE_DIR}}/schema/frontmatter.md`
- `templates/schema-page-template.md`   → `{{KNOWLEDGE_DIR}}/schema/page-template.md`
- `templates/schema-bundle-template.md` → `{{KNOWLEDGE_DIR}}/schema/bundle-template.md`

## 4. Write the `{{VAULT}}/` layer (the wiki = the Obsidian vault)

- `templates/vault-gitignore`   → `{{KNOWLEDGE_DIR}}/{{VAULT}}/.gitignore`
- `templates/vault-index.md`    → `{{KNOWLEDGE_DIR}}/{{VAULT}}/index.md`  (fill the bundle table with your topics)
- `templates/vault-log.md`      → `{{KNOWLEDGE_DIR}}/{{VAULT}}/log.md`
- `templates/vault-overview.md` → `{{KNOWLEDGE_DIR}}/{{VAULT}}/overview.md`
- `templates/sources-README.md` → `{{KNOWLEDGE_DIR}}/{{VAULT}}/sources/README.md`

## 5. Write the `_lint/` layer

- `templates/lint-README.md` → `{{KNOWLEDGE_DIR}}/_lint/README.md`

## 6. Write the knowledge-root entry points

- `templates/knowledge-CLAUDE.md` → `{{KNOWLEDGE_DIR}}/CLAUDE.md`  (auto-loaded; points agents to the schema)
- `templates/knowledge-README.md` → `{{KNOWLEDGE_DIR}}/README.md`

## 7. Seed the base with your first Ingest (recommended)

Rather than hand-writing seed pages, **run the Ingest operation** from `schema/SCHEMA.md` — this
seeds the base *and* demonstrates the loop. Good first sources (public, safe to ingest):

- the OKF spec — https://okf.md/
- Karpathy's LLM Wiki concept (his `llm-wiki` gist / any reputable explainer)

For each: save a clipping under `raw/web/`, write a dated provenance page in `{{VAULT}}/sources/`
(with `aliases: [<id>]`), create one or more `concept`/`reference` pages in a topic bundle, create
that bundle's `index.md` (from `schema/bundle-template.md`, **including its
`aliases: [<bundle-slug>]`**), update `{{VAULT}}/index.md`, and append to `{{VAULT}}/log.md`.

## 8. Open it in Obsidian

Open **`{{KNOWLEDGE_DIR}}/{{VAULT}}/`** as the vault (Obsidian → *Open folder as vault*), **not**
`{{KNOWLEDGE_DIR}}/`. That keeps the private `raw/` layer out of Obsidian's index. Obsidian will
create `.obsidian/` inside the vault; it is already git-ignored by `{{VAULT}}/.gitignore`.

## 9. Verify

```bash
python3 setup/verify.py {{KNOWLEDGE_DIR}} {{VAULT}}
```

It checks: the folder tree exists; no `{{…}}` placeholders remain; every `[[wikilink]]` resolves
(by filename **or** alias, the way Obsidian resolves them); bundle `entries:` match files on disk;
dated pages carry `aliases:`; every bundle `index.md` carries `aliases: [<bundle-slug>]`; and `raw/`
material is git-ignored. Fix anything it flags.

The link check is strict on purpose — an unresolvable `[[link]]` is a dead end in Obsidian, so the
fix is always the page, never a looser check.

---

## Key rules & gotchas (the lessons baked into this setup)

- **Open the vault subfolder, not the knowledge root.** Opening `{{KNOWLEDGE_DIR}}/` would make
  Obsidian index the private `raw/` layer (Obsidian ignores `.gitignore`).
- **Obsidian resolves `[[id]]` by filename, not the `id` field.** Living pages use
  `filename == id` (stable kebab-case, no date). Dated snapshot pages (`sources/`, `_lint/`) have
  `filename != id`, so they **must** include `aliases: [<id>]`, or their links break.
- **Bundle indexes need `aliases:` as well — this bites on the very first ingest.** Every bundle
  index is named `index.md`, so `[[<bundle-slug>]]` can never resolve by filename; and
  `{{VAULT}}/index.md` is the master catalog *over the bundles*, so it links to every one of them.
  Give each bundle `index.md` `aliases: [<bundle-slug>]` (its folder name) as you create it —
  `schema/bundle-template.md` ships the field. Skip it and every catalog link breaks at once. Note
  the rule "aliases are for pages whose filename ≠ `id`" does not cover this case: a bundle index
  has no `id` at all.
- **Vault name = folder name.** No display-name setting; pick the final name up front.
- **`raw/` is private, `{{VAULT}}/` is the anonymous shareable layer.** Wiki pages summarise and
  cite `raw/…` by path — never paste raw text verbatim.
- **Bundles are OKF bundles:** each topic folder has a versioned `index.md` with an `entries:` list;
  `{{VAULT}}/index.md` is the master catalog over them.
- **Anonymity:** never put real names/companies/clients/emails/locations in `{{VAULT}}/`,
  `schema/`, or templates — those belong in a private context folder (e.g. a Work OS `01-context/`).
  `{{VAULT}}/` is the layer you would actually share, so give it an automated gate rather than
  trusting review: point your repo's privacy scanner at `{{KNOWLEDGE_DIR}}/{{VAULT}}/` and
  `{{KNOWLEDGE_DIR}}/schema/` (keep `raw/` out — it is non-anonymous by design).
