# Gate 2 Novelty Receipt — `gss-1602.01641-simplex-orderings`

- **Timestamp (UTC):** `2026-12-13T08:40Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof of Conjecture 1 or counterexample to Conjecture 2 found in any searched source; `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, live arXiv `1602.01641v1`, `S2` [`2` citers], Emeric Gioan's LIRMM page, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Emeric Gioan, Kevin Sol, & Gérard Subsol, *Orientations of Simplices Determined by Orderings on the Coordinates of their Vertices*, `arXiv:1602.01641v1` (Feb 4, 2016; prelim. *CCCG 2011*, pp. 187–192), §3.2 Conjecture 1 (`L898–901`: fixed `iff` formally fixed — **TRUE** for all `n >= 2`, explicit formal expression via gap variables allowing repeated identical monomials) and §3.3 Conjecture 2 (`L1020–1023`: fixed `iff` formally fixed by expansion — **FALSE** at `n = 5`, dim `4`, via explicit `C^*`). *(Multiplicity-free `{0, +-1}`-coefficient formal expressions, partial orderings, and enumeration are explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`08:38Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1602.01641`, `gss-`, `Gioan`, `Subsol`, `Kevin Sol`, or `simplex ordering`.
2. **`novelty_grep.py` (`298` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `08:38Z`):** `0` relevant hits (single substring match `2611.00907` matched `subsolutions`).
3. **Live arXiv API (`08:38Z`):** `1602.01641v1` (`2016-02-04T11:26:14Z`) remains latest version (no DOI / journal_ref on arXiv).
4. **Citation Tracking (`ARXIV:1602.01641` & *CCCG 2011*):**
   - `S2 ARXIV:1602.01641/citations`: **`2` works**: (1) `2509.01581` (*A gauge theory of complex adaptive systems*, Sept 2025 — unrelated discrete simplicial gauge theory), (2) Kevin Sol's 2013 French PhD thesis (*Une approche combinatoire novatrice fondée sur les matroïdes orientés...*, predates `arXiv:1602.01641v1`).
   - Emeric Gioan's LIRMM homepage (`https://www.lirmm.fr/~gioan/`, checked via search snippet) lists no journal follow-up resolving Conjectures 1–2 for `n >= 5` (only *MICCAI 2012* application `10.1007/978-3-642-33454-2_66`, `CR` `4`, `OC` `6`).
5. **GitHub Code Search (`gh api search/code`, `08:38Z`):** `"1602.01641"` (`9`, `GDMC2024`/CSV noise), `"Gioan" "Subsol" "conjecture"` (`1`, `GDMC2024`), `repo:open-goat/pequalnp-proofs "1602.01641"` (`0`).
6. **Web Search (`google_search`, `08:38Z`):** `"1602.01641" OR "Gioan" "Subsol" "orientation" "simplex" "conjecture"`, `"Kevin Sol" "orientation" "simplex" OR "formal sign" OR "fixed simplex"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- *CCCG 2011* proceedings (pp. 187–192) is not indexed with a DOI in Crossref/S2; Kevin Sol's 2013 French thesis (`lirmm`) and non-arXiv oriented-matroid theses were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
