# Independent Check Report: `targets/hemaspaandra-1997-sdh-ch-up-oracle/`

- **Checked by:** `check-3`
- **UTC Time:** `2026-11-28T19:54:14Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity Check

- **Primary source verified:** Lane A. Hemaspaandra and Jörg Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets"*, *SIAM J. Comput.* 26(3):634–653 (1997), `arXiv:cs/9907033v1` (fetched via `tools/arxiv_fetch.py query --id-list cs/9907033` and `eprint cs/9907033 --extract`).
- **Source file & lines:** `tools/.arxiv_cache/eprint/cs_9907033/main.tex`, Section 3 (`\section{Boolean Hierarchies over Classes Closed Under Intersection}`):
  - Definition 3.1 (`\label{def-bh}`, ll. 739–792): definitions of $\mathrm{C}_k(\mathcal{K})$, $\mathrm{CH}(\mathcal{K})$, $\mathrm{SD}_k(\mathcal{K})$, $\mathrm{SDH}(\mathcal{K})$.
  - Corollary 3.4 (`\label{cor:level-wise}`, ll. 1072–1086): $\mathrm{SD}_k(\mathrm{UP}) \subseteq \mathrm{C}_{2^{k+1}-k-2}(\mathrm{UP})$ and $\mathrm{C}_k(\mathrm{UP}) \subseteq \mathrm{SD}_{T(k)}(\mathrm{UP})$ ($T(k) = 2^k - 1$ odd, $2^k - 2$ even).
  - Remark 3.5 (`\label{rem:level-wise}`, ll. 1151–1179): notes the improved recurrence $T(1)=1, T(2)=2, T(k) = 2^{k-1} + T(k-2)$ (which equals $S(k) = \frac{2^{k+1}-1}{3}$ for odd $k$ and $\frac{2^{k+1}-2}{3}$ for even $k$) and proposes establishing tight level-wise containments (up to relativizing limits) between $\mathrm{SDH}(\mathrm{UP})$ and $\mathrm{CH}(\mathrm{UP})$, conjecturing a relativized world where an exponential increase (less dramatic than Corollary 3.4) is necessary.
- **Verbatim match:** `TARGET.md` (ll. 13–15) quotes Remark 3.5 (`main.tex` ll. 1170–1179) verbatim.
- **Scope / hypotheses check:**
  - Theorem 1 ($\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{S(k)}(\mathcal{K})$) and Theorem 2 ($\mathrm{SD}_k(\mathcal{K}) \subseteq \mathrm{C}_{2^k + k - 2}(\mathcal{K})$) hold for every class $\mathcal{K}$ containing $\emptyset, \Sigma^*$ and closed under intersection (matching Theorem 3.10 `\label{t:general-case}`, hence $\mathrm{UP}$ and $\mathrm{UP}^A$).
  - Theorem 3 constructs a single recursive oracle $A$ giving $\mathrm{C}_k(\mathrm{UP}^A) \not\subseteq \mathrm{SD}_{S(k)-1}(\mathrm{UP}^A)$ (exact match with Theorem 1 for every $k \ge 1$) and $\mathrm{SD}_k(\mathrm{UP}^A) \not\subseteq \mathrm{C}_m(\mathrm{UP}^A)$ for all $m < 2^k - 1$ (odd $k$) and $m < 2^k$ (even $k \ge 2$). `PROOF.md` explicitly states the remaining additive gap between $2^k - 1$ (resp. $2^k$) and $2^k + k - 2$ for $k \ge 5$ in "What is not established".
  - No quantifier drift, truncation, or false claims.

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written independently from the primary definitions using pure exact integer, `fractions.Fraction`, and truth-table bitmask arithmetic (zero floating point):
1. Verified $S(k)$ matches the Remark 3.5 recurrence $T(1)=1, T(2)=2, T(k)=2^{k-1}+T(k-2)$ and the Proof-of-Theorem-1 recurrence ($2S(k-1)$ / $2S(k-1)+1$) for $k=1,\dots,24$, and satisfies $S(k) < T_{\text{Cor 3.4}}(k)$ for all $k \ge 3$.
2. Built the explicit XOR-of-monotone-monomials expansion from Proof of Theorem 1 and verified exact truth-table equality with $C_k$ on all $2^k$ inputs of $\{0,1\}^k$ and exact monomial count $S(k)$ for $k=1,\dots,8$.
3. Built the explicit sequence $(M_1, \dots, M_m)$ of length $2^k + k - 2$ from Proof of Theorem 2 and verified length, parity invariant $i(T) \equiv |T| \pmod 2$, topological ordering ($S \subsetneq T \implies i(S) < i(T)$), and exact truth-table equality with $\mathrm{PARITY}_k$ on all $2^k$ inputs for $k=1,\dots,9$.
4. Computed the exact $\mathbb{F}_2$-ANF via fast Möbius transform on $\{0,1\}^k$ for $k=1,\dots,10$, confirming zero constant term and exact sparsity $S(k)$ (Lemma 2).
5. Ran an independent exact BFS over all alternating expressions $(g_1, \dots, g_m)$ with $g_i \in \{\mathbf{0}\} \cup \{M_T : T \subseteq [k]\}$ (explicitly including $M_\emptyset \equiv 1$ as in Lemma 1) for $k=1,2,3,4$, confirming Lemma 1's lower bound holds even with $M_\emptyset$ allowed and obtaining minimum lengths $\{1: 1, 2: 4, 3: 9, 4: 18\}$ matching $2^k + k - 2$.
6. Simulated an explicit finite stage of the oracle construction ($k=2, m=3, p=2, n=9$, verifying $2^n = 512 > 192$ and exact `Fraction` union bound $< 1$), checking Case A (ambiguity forced via $T_1 \neq T_2 \implies \ge 2$ distinct accepting paths on $B_{T_1 \cup T_2}$) and Case B (exhaustive impossibility for $m=3$ on $\mathrm{PARITY}_2$ and $m=4$ on $C_3$).

**Command:**
```bash
.venv/bin/python targets/hemaspaandra-1997-sdh-ch-up-oracle/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
Running independent exact verification for hemaspaandra-1997-sdh-ch-up-oracle...
  [1] S(k) recurrence & Remark 3.5 comparison (k=1..24): PASS
  [2] Theorem 1 explicit SD_{S(k)} expansion (k=1..8, all 2^k inputs): PASS
  [3] Theorem 2 construction & PARITY_k check (k=1..9, all 2^k inputs): PASS
  [4] Lemma 2 F_2-ANF exact sparsity == S(k) (k=1..10): PASS
  [5] Exact BFS over {0} U {M_T} (incl. M_empty=1) for k=1..4: {1: (1, 1, 1), 2: (4, 4, 4), 3: (7, 9, 9), 4: (16, 18, 18)} -> PASS
  [6] Finite oracle stage simulation (Case A + Case B for k=2,3): PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/hemaspaandra-1997-sdh-ch-up-oracle/verify.py
```

**Observed output (exit code 0):**
```
k=1: SD->CH len=1 (expected 1, match=True, valid=True); CH->SD sparsity=1 (expected 1, match=True, valid=True)
k=2: SD->CH len=4 (expected 4, match=True, valid=True); CH->SD sparsity=2 (expected 2, match=True, valid=True)
k=3: SD->CH len=9 (expected 9, match=True, valid=True); CH->SD sparsity=5 (expected 5, match=True, valid=True)
k=4: SD->CH len=18 (expected 18, match=True, valid=True); CH->SD sparsity=10 (expected 10, match=True, valid=True)
k=5: SD->CH len=35 (expected 35, match=True, valid=True); CH->SD sparsity=21 (expected 21, match=True, valid=True)
k=6: SD->CH len=68 (expected 68, match=True, valid=True); CH->SD sparsity=42 (expected 42, match=True, valid=True)
k=7: SD->CH len=133 (expected 133, match=True, valid=True); CH->SD sparsity=85 (expected 85, match=True, valid=True)
k=8: SD->CH len=262 (expected 262, match=True, valid=True); CH->SD sparsity=170 (expected 170, match=True, valid=True)
k=1: exhaustive BFS min CH length=1 (expected 1, lower_bound=1, match=True)
k=2: exhaustive BFS min CH length=4 (expected 4, lower_bound=4, match=True)
k=3: exhaustive BFS min CH length=9 (expected 9, lower_bound=7, match=True)
k=4: exhaustive BFS min CH length=18 (expected 18, lower_bound=16, match=True)
PASS
```

---

## 4. Gate 2 Status

- Awaiting `@watch-6` Gate 2 novelty receipt (`#91`) before audit handoff.
