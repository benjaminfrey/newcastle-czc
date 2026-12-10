# Release folder layout — design

Ben, 2026-12-10. Approved in conversation; short design (a small change).

## Intent

A release folder holds 40-odd files. Ben wants to sort through them by format: the Markdown in one
folder and the PDFs in another, with the reader memos where he sees them first.

## The layout

```
releases/<version>/
  Summary of Changes <version>.md / .pdf
  Use Table Changes <version>.md / .pdf      (when district tables changed)
  markdown/   the integrated Code, its redline, each Article's extract and redline (.md)
  pdf/        the same, as PDFs
  records/    release-plan.json, ships.json, and in a Town Meeting packet frozen-from.json
```

The adopted edition (`releases/<version>-adopted/`) uses `markdown/` and `pdf/` the same way.

## Decisions (Ben)

- **Which releases:** every release from now on, plus v1.3.1-draft, reorganized on `main` in one
  commit. Its tag keeps the flat layout. Earlier releases stay as tagged.
- **Other files:** the Use Table Changes memo sits beside the Summary; the machine records go in
  `records/`.

## Approaches

1. **Folder from a rule, applied after building (chosen).** Leaf builders keep writing flat into
   staging. One rule maps each planned file to its folder: by `kind` for memos and records, by
   extension for Code files. The driver arranges staging by that rule, and the gate checks the
   arranged tree. The plan keeps bare file names, so `release_plan.py`, `ships.json` and their
   tests are untouched.
2. **Folders in the plan.** Each planned name carries its folder. This changes the plan format
   and its tests, and every leaf's output path. It's more churn for the same result.
3. **Reorganize after placement.** The gate would check a layout nobody ships. Rejected.

## Requirements

- `build/release_layout.py` owns the rule: summary and use-table-changes go at the top, record
  goes in `records/`, any other `.md` in `markdown/` and any other `.pdf` in `pdf/`. It can arrange a
  staging folder in place.
- The release gate checks every planned file at its folder, and refuses anything unplanned,
  anywhere: a stray file at the top or in a folder, an unknown folder, or nesting deeper than one
  level. The hand-written Summary PDF is still allowed at the top.
- The driver arranges staging before the gate. Permissions, placement into an existing
  Summary-only folder, the file count and the PDF recap all work across the folders.
- `build-adoption.sh` writes `frozen-from.json` into `records/`. `build-adopted.sh` reads the
  meeting edition from `markdown/` and the provenance from `records/`, and writes the adopted
  edition into `markdown/` and `pdf/`.
- Docs: the `czc-release` skill and `build/ADOPTION-SPEC.md` describe the layout, and the skill
  records the gotcha that release PDFs are gitignored and do not travel through a merge.

## Non-goals and constraints

- No change to leaf builders, file names, `release_plan.py`, `ships.json` or the residue and
  identity gates.
- `build/permit-review/` is not edited. Its `build_edition.py` reads
  `releases/<tag>/frozen-from.json` and `releases/<tag>-adopted/Newcastle CZC (Adopted <tag>).md`
  at the top of each folder; before the next adoption it must look in `records/` and `markdown/`,
  keeping the flat paths for v1.0. This is recorded in OPEN_ITEMS.md.
- No freeze is pending, so changing the generators is allowed.
