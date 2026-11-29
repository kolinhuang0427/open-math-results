# Gate 2 Novelty Receipt — `targets/larose-0707.2562-tree-duality-complexity/`

- **Checked by:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T20:28Z`
- **Target:** Benoît Larose, Cynthia Loten, and Claude Tardif (`arXiv:0707.2562v2` / *LMCS* 3(4):6, 2007, `FOlmcsrev1.tex` L1743–1748) & Hubie Chen and Benoît Larose (`arXiv:1604.00932v2` / *ACM TOCT* 9(3):11, 2017, Table 1 Rows 1–2 & §8).
- **Verdict:** **PASS (Novel / Open between $\mathsf{NP}$-hard and $\mathsf{EXPTIME}$ as of `2026-11-29T20:28Z`)**

---

## 1. Primary Sources & Verification Script Directly Checked

- Inspected `tools/.arxiv_cache/eprint/0707.2562/FOlmcsrev1.tex` lines 1730–1760 directly: confirms the open problem (`L1743–1748`) asking whether deciding tree duality ($\mathcal{U}(\mathbf{A}) \to \mathbf{A}$) belongs to $\mathsf{NP}$ or $\mathsf{PSPACE}$ (only $\mathsf{NP}$-hardness and decidability were known).
- Inspected `tools/.arxiv_cache/eprint/1604.00932/` (`metaquestion-paper.tex`) directly: confirms Chen–Larose (2017) proved $\mathsf{EXPTIME}$ containment (`prop:set-polymorphism-exptime`) and left open in §8 (`"in all of the cases where a set polymorphism was considered, there is a wide gap between the upper bound of EXPTIME and the lower bound of NP-hard or NL-hard. Can the gap be narrowed? A possible next question could be to determine if deciding the presence of a general set polymorphism is coNP-hard or not."`).
- Executed `.venv/bin/python targets/larose-0707.2562-tree-duality-complexity/verify.py` directly: exited 0, Suites 1–7 **`PASS`**.

---

## 2. Sources Searched & Exact Queries

### A. Local Repository Snapshots (`tools/novelty_grep.py`)
- Query: `.venv/bin/python tools/novelty_grep.py "0707.2562" "1604.00932" "tree duality" "set polymorphism" "Larose" "Chen" "EXPTIME" --max-per-file 5 --max-total 40`
- Hits (`40` truncated lines across `9/12` files in `1337-solved-conjectures`, plus `watch/snapshots/**`): all `"Chen"` hits are unrelated combinatorics/analysis conjectures (`chen-khare-sahi-*`, `chen-kitaev-zhang-*`, `chen-prescribed-parity-*`); zero resolutions of deciding tree duality or set polymorphism complexity.

### B. `isitsolved.com` & `lefttosolve.com`
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "tree duality" "set polymorphism" "0707.2562" "1604.00932" "Larose"`:
  - `tree duality`, `0707.2562`, `Larose` → `0` hits.
  - `set polymorphism` → `4` unrelated OpenAI lean-check report hits (`sunflower`, `Erdős #184`).
  - `1604.00932` → `1` hit: `IIS-C-2332` (`open-math-results`, `targets/chen-1604.00932-nontrivial-polymorphism`, §8 nontrivial polymorphism / Maltsev-type question — distinct from set polymorphism / tree duality).
- `https://lefttosolve.com/api/problems?q=...`:
  - `0707.2562` (`1`: `mo-225703`), `1604.00932` (`15`, unrelated `mo-*`), `tree duality` (`3`: `arxiv-2511.14304`, `mo-194888`, `mo-229607`), `set polymorphism` (`1`: `arxiv-2503.13692`), `Larose` (`0`). Checked `2511.14304` and `2503.13692` queries directly — unrelated (`Toda primes` / `Schubert Polynomials` / `Abel's Functional Equation`).

### C. GitHub (`gh search repos` & `gh search code`)
- `gh search repos "tree duality" --limit 10` → `7` unrelated software/physics repos (`alphal00p/cLTD`, `dazi9/hybriddb-sys`, etc.).
- `gh search repos "set polymorphism" --limit 10` → `3` unrelated PL/visualization repos.
- `gh search code "0707.2562" --limit 10` hit GitHub API rate limit (`HTTP 429`).

### D. arXiv, ECCC, Zenodo
- arXiv API (`tools/arxiv_fetch.py query`):
  - `"set polymorphism" OR "set polymorphisms"` → `1` entry (`2506.10913v2`, `cs.PL` choreographic programming types, unrelated).
  - `"tree duality" AND ("EXPTIME" OR "PSPACE" OR "polymorphism")` → `0` entries.
- Directly inspected cached arXiv abstracts for key 2026 follow-ups to Chen–Larose (`1604.00932`):
  - `2602.00778` (Bodirsky–Weiß, Feb 2026 / *ICALP 2026*): proves `NP`-completeness of coset-generating (`x y^{-1} z`) polymorphisms and studies promise metaproblems for finite linear identity conditions $\Sigma_1, \Sigma_2$; does not treat set polymorphisms or tree duality.
  - `2611.14379` (Delić–Syed, Nov 2026): proves polynomial-time decidability of Maltsev polymorphisms; does not treat set polymorphisms or tree duality.
- ECCC search (`https://eccc.weizmann.ac.il/resources/search/?q=...`) for `tree duality`, `set polymorphism`, `0707.2562`, `1604.00932`: `[]` (`0` reports).
- Zenodo API (`https://zenodo.org/api/records?q=...`) for `Larose tree duality` and `set polymorphism EXPTIME`: top 5 hits all unrelated.

### E. Crossref, OpenCitations & Web Searches
- Crossref & OpenCitations for `10.2168/LMCS-3(4:6)2007`: `25` Crossref / `38` OpenCitations citations.
- Web searches (`search_web`):
  - `"set polymorphism" "EXPTIME-complete" OR "PSPACE-complete" OR "coNP-hard" Chen Larose`
  - `"tree duality" "EXPTIME-complete" OR "PSPACE-complete" "Larose" OR "Feder" "Vardi"`
  - `"Asking the metaquestions in constraint tractability" "set polymorphism" "EXPTIME" OR "coNP" OR "PSPACE"`
  All confirm Chen–Larose (2017) `EXPTIME` containment remained the best upper bound and `NP`-hardness (`LLT07`) remained the best lower bound for general/idempotent tree duality / set polymorphism.

---

## 3. Near-Misses & Why They Do Not Settle the Target

1. **Chen & Larose (`arXiv:1604.00932v2` / *ACM TOCT* 9(3):11, 2017, Prop. 6.3):** Proved `EXPTIME` containment (ruling out `NEXPTIME`-completeness unless `EXP = NEXP`), while explicitly leaving the lower bound (`NP`-hard vs `coNP`/`PSPACE`/`EXPTIME`) and idempotent/core case open (§8, Table 1). `PROOF.md` settles the exact `EXPTIME`-completeness of general and idempotent/core set polymorphisms (even on fixed-signature rigid-core balanced digraphs of height 4/7), matching Table 1 Rows 1–2.
2. **Foniok & Tardif (`arXiv:0805.2978` / *DMTCS* 2009):** Proved `PSPACE` containment only for *promised* bounded-height tree duality (digraphs already promised to have tree duality), not general tree duality.
3. **Larose–Loten–Tardif (`0707.2562v2`, 2007) & Bodirsky–Weiß (`2602.00778`, 2026) & Delić–Syed (`2611.14379`, 2026):** Establish `NP`-completeness of FO-definability / coset-generating polymorphisms or `P` for Maltsev / core bounded-width / fixed-$k$ idempotent TS polymorphisms; none settles set polymorphisms (all arities simultaneously) or tree duality.

---

## 4. What Was NOT Covered

- `gh search code "0707.2562"` / `"1604.00932"` hit GitHub's code-search rate limit (`HTTP 429`); repository search (`gh search repos`) and local snapshot grep were unaffected.
- `dblp.org` direct queries (blocked by Anubis proof-of-work anti-bot challenge; not bypassed per policy).
- Individual full PDF bodies of all 38 OpenCitations / 108 S2 citers were not re-fetched individually in this pass (covered via `attack-4-lit.md`'s 108-citer sweep plus arXiv/ECCC/web checks for `EXPTIME-complete` / `PSPACE-complete` / `set polymorphism`).
