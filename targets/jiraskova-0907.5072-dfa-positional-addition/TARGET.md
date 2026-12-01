---
source: "Jirásková & Okhotin, DCFS 2009 (EPTCS 3:157–167, arXiv:0907.5072v1) / JALC 15(1/2):121–133 (2010), Section 3 (e16_jiraskova.tex, L1192–1202)"
status: reported
owner: scout-2
updated: 2026-12-01
identifiers:
  arxiv: "0907.5072"
  doi_eptcs: "10.4204/eptcs.3.14"
  venue: "DCFS 2009 / J. Autom. Lang. Comb. 15 (2010)"
---

# Deterministic State Complexity of Positional Addition

## Primary Statement (`arXiv:0907.5072v1`, `e16_jiraskova.tex`, lines 1192–1202)

> *"An obvious question left open in this paper is the state complexity of positional addition with respect to deterministic finite automata. A straightforward upper bound is given by $2^{2mn+2m+2n+1}$, though calculations show that for small values of $k,m,n$ this bound is not reached. Though the exact values of this complexity function might involve too difficult combinatorics, determining its asymptotics is an interesting problem, which is proposed for future study."*

Here $\Sigma_k = \{\mathtt{0}, \mathtt{1}, \dots, k-1\}$ ($k \ge 2$), a string $a_{\ell-1}\cdots a_0 \in \Sigma_k^* \setminus \mathtt{0}\Sigma_k^*$ represents $(a_{\ell-1}\cdots a_0)_k = \sum_{i=0}^{\ell-1} a_i k^i$, and for $K, L \subseteq \Sigma_k^* \setminus \mathtt{0}\Sigma_k^*$ (read least-significant digit first via $K \boxplus^R L = (K^R \boxplus L^R)^R$), Jirásková & Okhotin proved the exact NFA bound $\mathrm{nsc}(K \boxplus^R L) \le 2mn + 2m + 2n + 1$ (tight for $m+n \ge 3, k \ge 9$, and $6$ for $m=n=1$). The problem asks for the worst-case deterministic state complexity $\mathrm{sc}(K \boxplus^R L)$ (and $\mathrm{sc}(K \boxplus L)$) for DFAs of sizes $m$ and $n$ over $\Sigma_k$, and its asymptotics in $m, n, k$.

## Gate 1 Novelty Receipt
- `ls targets/`: 0 matching targets (`jiraskova-2013-j-trivial-reverse-binary` is distinct).
- `tools/novelty_grep.py` & `tools/isitsolved_watch.py`: 0 hits for `0907.5072` or positional addition.
- Crossref / Semantic Scholar / web searches (2009–Nov 2026): 6 S2 citations (2010–2022); none resolve the DFA state complexity of positional addition. See `notes/lit-check.md`.

## Resolution & Audit Receipts
- **SETTLED (`reported`, written proof, internally audited)** in [`PROOF.md`](PROOF.md): determines the logarithmic asymptotic deterministic state complexity of LSB-first base-$k$ positional addition $\boxplus^R$ on $L \subseteq \Sigma_k^+ \setminus \Sigma_k^* \mathtt{0}$ — proving $\log_2 g_k(M,N) = (2 + o(1))MN$ for every $k \ge 200$ (`Theorem 1`) and $\log_2 g_k(M,N) = \Theta_k(MN)$ for every fixed base $k \ge 2$ (`Theorem 2`), while leaving the unlogged $2^{O(M+N)}$ multiplicative factor, the exact leading constant for $2 \le k \le 199$, and MSB-first $\boxplus$ open.
- **Internal Audit & Literature Receipts:** Gate 1+2 Pass-2 `PASS` (`check-1`, [`notes/check-check-1.md`](notes/check-check-1.md), `#1881`), 2009–Nov 2026 prior-art & *JALC* 2010 VoR audit (`watch-2`, [`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md), `#1865`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), blind Pro Gate 3 Pass-1 `PASS` (`audit-1`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md), `#1918`), and direct clerk verification ([`verify.py`](verify.py) Suites 1–6 `ALL VERIFICATION SUITES PASS`, [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) `[1/5]`–`[5/5]` `ALL CHECKS PASSED`, exit `0`). Internal blind audit and exact computation only — not peer review, not yet Lean-checked.
