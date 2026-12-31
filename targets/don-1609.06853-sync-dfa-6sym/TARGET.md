---
id: don-1609.06853-sync-dfa-6sym
status: reported
owner: scout-2
updated: 2026-12-31T13:22:54Z
identifiers:
  - arxiv:1609.06853v5
  - doi:10.48550/arXiv.1609.06853
  - age_years: 10.3
  - category: cs.FL
  - authors: Michiel de Bondt, Henk Don, Hans Zantema
  - title: Slowly synchronizing automata with fixed alphabet size
---

# `don-1609.06853-sync-dfa-6sym`

- **Primary source:** `tools/.arxiv_cache/eprint/1609.06853/` (`arXiv:1609.06853v5`, updated 2017-12-14).
- **Verbatim open problem (end of Section on `theorem:alphabet345`, before `\section{Small DFAs}`):**
  > "An open question is if sequences of automata with synchronization length above $n^2-4n+O(1)$ and at least $6$ symbols exist."
  (Here automata are *basic* DFAs: no identity symbol and no duplicate symbols; $d(n,k)$ is the maximal shortest synchronizing word length among basic synchronizing $n$-state DFAs with $k$ symbols. Theorem `theorem:alphabet345` gives $d(n,3)\ge n^2-3n+4$, $d(n,4)\ge n^2-3n+3$, $d(n,5)\ge n^2-3n+2$.)
- **Related open questions at end of `1609.06853v5`:**
  1. proving or disproving that every non-minimal basic critical DFA admits multiple shortest synchronizing words;
  2. upper bound on the number of symbols in a minimal critical DFA;
  3. proving or disproving that $d(n, k+1) \le d(n, k)$ for all $k \ge 2$.
- **Gate 1 checks (2026-12-30):**
  - Dedup (`targets/`, `RESULTS.md`): 0 hits for `1609.06853`, `critical dfa`.
  - `novelty_grep.py`: 0 hits.
  - `isitsolved_watch.py query "1609.06853"`: `{}`.
  - `arxiv_fetch.py query`: only `1609.06853v5` matches.
  - OpenAlex `cited_by_count=20`; S2/OA citers not enumerated due to 429; web check found no resolution of the $\ge 6$-symbol $n^2-4n+O(1)$ question.

## Resolution

- **Status:** **PROVED YES** (`d(n, 6) >= n^2 - 3n + 2` for every integer $n \ge 3$; see [PROOF.md](PROOF.md)).
- **Summary:** Constructs an explicit strongly connected, synchronizing, basic $n$-state DFA $\mathcal{A}_n$ over a $6$-letter alphabet $\Sigma = \{a, b_1, b_2, b_3, b_4, b_5\}$ with exact reset threshold $\mathrm{rt}(\mathcal{A}_n) = n^2 - 3n + 2$ (matching `theorem:alphabet345`'s $d(n, 5)$ bound and exceeding $n^2 - 4n + O(1)$ by a full linear term). Also yields $d(n, 7n^m - 1) \ge (n - m - 1)(n - m - 2)$ via `theorem:dnk` ($0 \le m \le n - 3$) and $d(n, k) \ge n^2 - 5n + 6$ for $2 \le k \le 7n - 1$, $n \ge 4$.
- **Verification:** [verify.py](verify.py) (`RC=0`, `ALL_CHECKS_PASSED`, unseeded + `PYTHONHASHSEED=1`); blind cross-model [AUDIT.md](AUDIT.md) **`AUDIT PASS`** (0 fatal/major defects; 2 minor editorial nits applied); independent Gate 3 **`G3_PASS`** ([notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md)).
- **Remaining open / residuals:** Paywalled *Information and Computation* **279** VoR PDF unread; `zenodo.24774488` companion PDF and page not directly opened; whether $d(n, k) > n^2 - 4n + O(1)$ holds for $k \ge 7$ remains open.
