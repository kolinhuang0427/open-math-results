# Gate 3 Novelty Receipt — `targets/phcom-o2-mee-implication`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-3` (`#782`, `2026-12-17T06:48Z`)
- **Timestamp (UTC):** `2026-12-17T07:05Z` (checks run `06:58Z–07:05Z`)
- **Target:** `targets/phcom-o2-mee-implication` — `phcom [*O2]` / `[*L22]`, `MEE_→` over `{∨, ∧, ¬, →}` under literal-occurrence, AST/prefix/postfix, gate-count, full-paren infix, and minimal-paren infix sizes (with/without `⊤, ⊥`, `< k` vs `<= k`), many-one `Σ_2^p`-complete. *(Credit note: `L(ψ)` alone reduces in 1 line to Jaakkola `arXiv:2610.34516v1`, Oct 25 2026, credited in `PROOF.md` and `AUDIT.md`.)*
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-2` (`AUDIT.md` §5)

1. **Nov–Dec 2026 follow-ups to Jaakkola `arXiv:2610.34516v1`:**
   - `tools/arxiv_fetch.py query --id-list 2610.34516 --no-cache` + direct `https://arxiv.org/abs/2610.34516`: sole latest version is **`2610.34516v1`** (`2026-10-25T19:18:36Z`).
   - `gh api repos/ReijoJaakkola/ReijoJaakkola.github.io/commits?per_page=3`: latest commits `2026-12-16T10:58Z–13:24Z` cover FLT manuscript, contact bounds, and PA/FLT logic monograph (no propositional `MEE_→`).
   - `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`, `2026-12-16`): `0` matches for `minimum equivalent`, `formula minim`, `jaakkola`, `buchfuhrer`, `mee`.
   - `tools/isitsolved_watch.py query --no-fail 2610.34516 "Minimum Equivalent Expression" "Jaakkola" "Buchfuhrer"`: `2610.34516` = `0`, `Jaakkola` = `0`, `Buchfuhrer` = `0`, `Minimum Equivalent Expression` = `21` unrelated reports.
   - `lefttosolve.com/api/problems?q=minimum+equivalent&limit=20`: `0` relevant hits.
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `minimum equivalent`, `2610.34516`, `jaakkola`.
   - `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278`-path Tier-1 snapshot): `MEE paths: []` (`0` hits for `minim`/`mee`/`implication`/`jaakkola`).
   - `gh search code "2610.34516"`, `"minimum equivalent expression" "implication"`, `"MEE" "implication" "Sigma_2"`: `0` competing resolutions.
2. **Citation graphs (OpenCitations v2 + Crossref):**
   - `OC 10.1613/jair.1.17422` (Jaakkola et al. *JAIR* 2025): **`0` citers**.
   - `OC 10.1137/s0097539799362639` (Hemaspaandra–Wechsung *SICOMP* 2002, Crossref `ref-by: 10`): **ALL `11/11` citers resolved** (`Hemaspaandra–Rothe–Spakowski 2005`, `Bauland–Hemaspaandra 2007`, `Henke et al. 2020`, `arXiv:1104.2312v1`, `Gurski–Rothe–Weishaupt 2023`, `Buchfuhrer–Umans 2011`, `Ambainis CCC 2014`, `LNCS 3-540-28520-2_5/_8`, `Elhalawaty–Ismail 2019`, `Baumeister–Brandt–Fischer 2012`) — `0` cover `MEE_→` under connective/negation/constant/AST/infix size.
   - `OC 10.1109/sfcs.1997.646147` (Hemaspaandra–Wechsung *FOCS* 1997, Crossref `ref-by: 9`): **ALL `12/12` citers resolved** (`Schaefer CCC 1999`, `BU08`, `Cannone et al. 2010`, `Liberatore 2008` ×2, `Umans 1998/1999/2006`, `Makhija–Gatterbauer 2024`, `Wei–Liu–Cheung 2019`, `LNCS 3-540-28520-2_5/_8`) — `0` cover `MEE_→`.
3. **Google Search (`6` targeted queries):**
   - `"2610.34516" OR "Jaakkola" "minimum equivalent expression"`, `"minimum equivalent expression" "implication" "complete" OR "complexity"`, `"Buchfuhrer" "Umans" "implication" "MEE"`, `"MEE" "connective" OR "infix" OR "AST" "Sigma_2"`, `"minimum equivalent" "implication" 2024..2026`, `"Reijo Jaakkola" "minimum" ... 2026`: `0` prior proofs for `MEE_→` under connective/negation/AST/infix measures.

## Coverage Gaps / Limitations
- OpenAlex `W2070023605` (`10.1016/j.jcss.2010.06.011`, `cited_by: 82`): free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- arXiv keyword query `all:"2610.34516" OR ...` timed out once (ID lookup + direct `abs/2610.34516` HTML check succeeded).
- Note for Gate 5 (`AUDIT.md` §4–5): apply minor cleanups `M1`–`M3` (`PROOF.md` L41, L114, L135–139) and preserve the transparent `CHARTER.md` L15 framing crediting Jaakkola `arXiv:2610.34516v1` for `L(ψ)`.
