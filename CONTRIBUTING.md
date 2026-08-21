# Contributing

Suggestions are welcome — this list is useful in direct proportion to the
people who correct it. By contributing you agree to abide by the org's
[code of conduct](https://github.com/openplan-labs/.github/blob/main/CODE_OF_CONDUCT.md).

## Adding an entry

Open a pull request that edits `README.md` only. The site under `docs/` is
generated from the README by `scripts/build_site.py`; CI rebuilds it and fails
if the two drift, so run `python3 scripts/build_site.py` before pushing if you
want the check green on the first try.

An entry should be:

- **Real and reachable.** The link must resolve; CI runs a link checker. A
  handful of hosts are excluded from it in `.github/workflows/lint.yml` --
  they answer from a normal network but time out from GitHub runners -- so
  those entries are verified by hand instead.
- **About PDDL or automated planning.** A general AI library with a planning
  corner probably belongs elsewhere.
- **Maintained or canonical.** Archived repos are fine when they are the
  reference implementation of a published system; abandoned experiments are
  not.
- **Formatted like its neighbours:** `- [Name](https://example.com) - One
  sentence, ending with a period.` Alphabetical within its section.
- **Described plainly.** Say what it does and what it does not do. No
  "blazingly fast", no emoji.

One entry per pull request is easiest to review, but grouped additions to a
single section are fine. If you are adding your own project, say so in the PR
description — self-submissions are welcome and held to the same bar as
everything else.

## Removing or fixing an entry

Dead links, renamed projects, and better canonical URLs are all worth a PR on
their own. If a project has moved, point at the new home rather than deleting
it.

## Checks that run on your PR

- `awesome-lint` on `README.md` (format, badge, and that the ToC matches the
  headings -- it does *not* check ordering within a section, so that one is on
  the reviewer),
- `lychee` link checker over the README,
- a freshness check that `docs/` matches the README.
