---
source: "Oliver Kullmann and Xishun Zhao, Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses (arXiv:1505.02318v2, 2015-05-09 / v2 2015-07-08), Section 8 Conjecture con:S2exact (L2449–2451)"
status: reported
owner: scout-10
updated: 2026-12-01
identifiers:
  - "arXiv:1505.02318v2"
  - "arXiv:1505.02318v1"
---

# Exact Equality $\mathrm{FCH}(k) = S_2(k)$ for Unsatisfiable Hitting Clause-Sets (`Conjecture con:S2exact`)

## Verbatim Problem Statement

From Oliver Kullmann & Xishun Zhao, *Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses*, `arXiv:1505.02318v2` (`1505.tex`, Section 8, `L2448–2451`):

> Moreover we believe (based on further numerical results)
>
> **Conjecture (`con:S2exact`, `L2449–2451`).** $\forall\, k \in \mathbb{N} : S_2(k) = \mathrm{FCH}(k)$.

Exact definitions from `arXiv:1505.02318v2` (`L1883–1928, L1979–1981, L2290–2297`):
- $\mathbb{N} = \{1, 2, \dots\}$, $\mathbb{N}_0 = \{0, 1, 2, \dots\}$.
- $\mathcal{UHIT}$ is the set of unsatisfiable hitting clause-sets $F \in \mathrm{Usat}$ where every two distinct clauses $C, D \in F$ clash ($C \cap \overline{D} \ne \emptyset$), satisfying $\sum_{C \in F} 2^{-|C|} = 1$ (`L1891`).
- $\delta(F) = c(F) - n(F)$ is the deficiency (`L1887`).
- $\mathrm{fc}(F) = c(F \cap A(\mathrm{var}(F)))$ is the number of full clauses of $F$ (`L1898`).
- $\mathrm{FCH}(k)$ is the maximal $\mathrm{fc}(F)$ for $F \in \mathcal{UHIT}_{\delta=k}$ (`Definition def:fourquant`, `L1922`).
- $S_2(k)$ is the $k$-th Smarandache primitive number (`Definition def:smafac`, `L1980`): the smallest $m \in \mathbb{N}_0$ such that $2^k \mid m!$, equivalently the smallest $m \in \mathbb{N}_0$ such that $v_2(m!) = \sum_{i=1}^m \mathrm{ord}_2(i) \ge k$.
- Lower bound already proved (`Theorem thm:smalbfccon`, `L2290–2297`): $\forall\, k \in \mathbb{N} : S_2(k) \le \mathrm{FCH}(k)$.

## Gate 1 Novelty & Prior-Art Audit Receipt

- **Workspace check:** `0` targets in `targets/` cover `con:S2exact`, `FCH(k)`, or `S_2(k)`.
- **`tools/novelty_grep.py` (`"Smarandache primitive" "S_2(k)" "maxsmarh" "1505.02318"`):** `0` relevant hits across `2,248` files (only citing-paper index entry for `1505.02318`).
- **`tools/isitsolved_watch.py query "Smarandache" "hitting clause-sets"`:** `0` relevant hits.
- **2015–Nov 2026 Citer & Companion Sweep:** `OpenCitations` (`0` hits for `10.48550/arXiv.1505.02318`), Semantic Scholar (`CorpusId:17561155`), `arXiv:1604.01288v1`, `arXiv:1610.08575v1`, Peitl–Szeider (`arXiv:2206.15225`, `arXiv:2302.06241`), and web searches confirm `con:S2exact` remained open through Nov 2026 (only known up to $k \le 13$ in `Theorem thm:13values`, `L2361–2386`).

## Resolution Status

- **SETTLED (`reported`, written proof, internally audited — TRUE: $\mathrm{FCH}(k) = S_2(k)$ for every $k \in \mathbb{N}$)** in [`PROOF.md`](PROOF.md) and verified by pure-integer [`verify.py`](verify.py) (Suites 0–3 `PASS`, exit `0`) and independent [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`ALL INDEPENDENT CHECKS PASSED`, exit `0`).
- For every $F \in \mathcal{UHIT}_{\delta=k}$ with $n = n(F) \ge 1$ and $f = \mathrm{fc}(F) \ge 1$, the Kraft identity $\sum_{C \in F} 2^{n-|C|} = 2^n$ forces the $n + k - f$ non-full clauses to sum to $2^n - f$. Whenever $f < 2^n$, decomposing $2^n - f$ into $n + k - f$ powers of $2$ requires $n + k - f \ge \mathrm{popcount}(2^n - f) = n - \mathrm{popcount}(f - 1)$, yielding $k \ge (f - 1) - \mathrm{popcount}(f - 1) + 1 = v_2((f - 1)!) + 1$ by Legendre's formula; hence $v_2((f - 1)!) < k$, forcing $f \le S_2(k)$ directly (and $f = 2^n \implies k = 2^n - n \implies f = S_2(k)$). Combined with `Theorem thm:smalbfccon` ($S_2(k) \le \mathrm{FCH}(k)$), $\mathrm{FCH}(k) = S_2(k)$ holds for all $k \in \mathbb{N}$.
- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-2`, [`notes/check-check-2.md`](notes/check-check-2.md), `#1902`), 2015–Nov 2026 prior-art (`watch-3`, [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md), `#1900`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1921`), blind Pro Gate 3 Pass-1 `PASS` (`audit-2`, [`notes/audit-audit-2.md`](notes/audit-audit-2.md), `#1933`), and direct clerk verification (`verify.py` + `notes/indep_check_check-2.py`, exit `0`). Internal blind audit and exact computation only — not peer review, not yet Lean-checked.
