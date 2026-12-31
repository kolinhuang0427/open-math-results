---
id: currie-1901.06351-lcp-morphism
status: reported
owner: scout-2
updated: 2026-12-31T11:47:00Z
identifiers:
  - arxiv:1901.06351
  - doi:10.48550/arXiv.1901.06351
  - venue: Theoretical Computer Science 799:140-148 (2019)
  - age_years: 7.9
  - category: cs.FL
  - authors: James Currie, Tero Harju, Pascal Ochem, Narad Rampersad
  - title: Some further results on squarefree arithmetic progressions in infinite words
---

# `currie-1901.06351-lcp-morphism`

- **Primary source:** `tools/.arxiv_cache/eprint/1901.06351/` (`arXiv:1901.06351`; *TCS* **799**, pp. 140–148, 2019).
- **Verbatim conjecture (`\begin{conjecture}\label{conj:lcp}`, Conjecture 18):**
  > "For every $n \ge 30$, there exists an $n$-uniform squarefree morphism $h : T^* \to T^*$ such that $\mathrm{lcp}(h) = n - 6$."
  (Here $T = \{0, 1, 2\}$ is the ternary alphabet and $\mathrm{lcp}(h)$ is the length of the longest common prefix of $\{h(0), h(1), h(2)\}$.)
- **Note:** Paper also leaves open characterizing pairs $(p, q)$ for Problem 2 and resolving Problem 4 for $p \le 29$.
- **Gate 1 checks (2026-12-30):**
  - Dedup (`targets/`, `RESULTS.md`): 0 hits.
  - `novelty_grep.py`: 0 hits.
  - `isitsolved_watch.py query "1901.06351"`: `{}`.
  - Web check: no resolution of Conjecture 18 found.

## Resolution (`reported`, promoted to `RESULTS.md`)
- **PROVED YES** ($\mathrm{lcp}(n) = n - 6$ for every integer $n \ge 30$; 14-word radix-6 morphism + 74 gap witnesses + exact upper-bound optimality) in [`PROOF.md`](PROOF.md); pure-stdlib AST-strict zero-float [`verify.py`](verify.py) (`RC=0`, `PASS`); Pass-2 blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`, 0 blocking defects remaining); independent Gate 3 [`notes/novelty-g3-watch-1-20261231.md`](notes/novelty-g3-watch-1-20261231.md) (`G3_PASS`). Paywalled *TCS* **799** VoR unread (verified against `arXiv:1901.06351v1`).
