# Blind Adversarial Audit: `dantchev-1304.4287-php-kplus1-pres1`

- **Auditor:** `audit-20` (strictly blind Pro audit; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/1304.4287.src`, plus public arXiv/DBLP metadata for bibliographic verification; did NOT inspect `notes/` or board summaries).
- **Date (UTC):** `2026-12-05`
- **Audit History:**
  - **Pass 1:** `FAIL` (core math of Theorem 1, Lemma 1, Lemma 2, and Theorem 2's explicit bound 100% sound; flagged 2 blocking defects: unqualified uniform `= n^{\Omega(k)}` in Theorem 2 L33 and stale/hallucinated primary-source citations in `PROOF.md` & `verify.py`).
  - **Pass 2:** **`PASS`** (all blocking defects and non-blocking polish items resolved and re-verified).
- **Final Verdict:** **`PASS`**

---

## Pass 2 Verification of Fixes

1. **Blocking Defect 1 RESOLVED (`PROOF.md` L30–35 & L161):**
   - Removed the unqualified `= n^{\Omega(k)}` from the equation quantified over all $k \ge 4$ and $n \ge 16 k^2$.
   - Line 35 now states accurately that the explicit lower bound
     $$\min\!\left(\frac{1}{2}\Bigl(\frac{8\sqrt{n}}{9}\Bigr)^{\lceil k/4 \rceil},\;\; \lfloor\sqrt{n}\rfloor^{\lceil k/2 \rceil / 2},\;\; e^{\frac{1}{2} n^{1/4}}\right) - 1$$
     equals $n^{\Omega(k)}$ for every fixed $k \ge 4$ as $n \to \infty$ — and uniformly whenever $n \ge \max\bigl(16 k^2, (k \ln n)^4\bigr)$ (in particular $n = \Omega((k \log k)^4)$).
   - Independently verified every inequality in the new sentence:
     - $n \ge (k \ln n)^4 \implies \frac{1}{2} n^{1/4} \ge \frac{k}{2} \ln n \implies e^{\frac{1}{2} n^{1/4}} \ge n^{k/2}$.
     - For all $k \ge 4$, $\lceil k/4 \rceil / 2 \le k/4 < k/2$ and $\lceil k/2 \rceil / 4 \le \frac{5}{32} k < k/2$, so $e^{\frac{1}{2} n^{1/4}}$ strictly exceeds both $\frac{1}{2}(8\sqrt{n}/9)^{\lceil k/4 \rceil}$ and $\lfloor\sqrt{n}\rfloor^{\lceil k/2 \rceil/2}$.
     - Because $x \mapsto x^{1/4}/\ln x$ is strictly increasing for $x > e^4$, $n \ge C(k \ln k)^4$ (e.g., $C = 160{,}000$) implies $n \ge (k \ln n)^4$ for all $k \ge 4$, and in this regime the minimum minus $1$ is uniformly $\ge n^{k/20} = n^{\Omega(k)}$.
2. **Blocking Defect 2 RESOLVED (`PROOF.md` L1, L5, L11–12, L39, L41, L47, L52, L54, L60, L68 & `verify.py` L4–6, L13–14, L24):**
   - Verified every citation against cached `tools/.arxiv_cache/eprint/1304.4287.src` (`APALfinal.tex`, `arXiv:1304.4287v2`, 1237 lines, modified `2014-10-29`) and arXiv/DBLP metadata:
     - Journal reference: *Annals of Pure and Applied Logic* `165(3):837–857`, 2014 (`PROOF.md` L5, `verify.py` L5). Exact match.
     - Title spelling: `"Relativization makes contradictions harder for Resolution"` (`APALfinal.tex` L44). Exact match.
     - Sections & lines: `§2.1` L129–146 (size L136–138), `§2.2` L147–178 (decision DAGs), `§2.3` L179–192 (`fpt-bounded` L183, Eq. `(1)` L186–192), `§6` L1063–1072 (`i \in [k]` typo L1068, omitted `i` L1069). Exact match across all lines.
   - `rg -n "775|796|APALsubmission|1304\.4287v1|1060|1065|1066"` on `PROOF.md` and `verify.py` returned `0` hits (`ZERO_STALE_STRINGS`).
   - *(Note: `TARGET.md` L2, L16, L29 still carry `arXiv:1304.4287v1` and `§2.2`; owner `attack-8` should align `TARGET.md` when updating its status header.)*
3. **Non-Blocking Polish Verified:**
   - `PROOF.md` L155 now explicitly bounds intermediate clauses $C$ during the $i^*$-loop (`|C| <= s(n-t+1) + t(k+1-s) <= (k+1)n`).
   - `PROOF.md` L232 now explicitly repeats the $(Z_P, Z_Q)$ pruning parenthetical in Lemma 2 Rule 3.
   - `verify.py` L98–100 now quantifies middle-layer propagation over all `i in range(k + 1)` even when `literal_typo=True`, matching `PROOF.md` L60 and `verify.py` L13–14.
4. **Re-Execution & External AST Audit (`verify.py`):**
   - `.venv/bin/python -u targets/dantchev-1304.4287-php-kplus1-pres1/verify.py`: `EXIT=0`, `[0] AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `ALL CHECKS PASSED`.
   - External Python AST check confirmed: `0` float literals, `0` `ast.Div` nodes, `0` `float()`/`.float()` calls.

---

## Summary of Full Mathematical Audit (Pass 1 + Pass 2)

### 1. Primary-Source Mathematical Match (`APALfinal.tex` §2.1, §2.3, §6)
- The four clause families of $\mathrm{PHP}_{k+1,n,k}$ in `PROOF.md` L55–58 match `APALfinal.tex` L1066–1069 verbatim (zero extra functionality/onto axioms added, zero axioms dropped).
- Literal L1068 (`i \in [k]`) is satisfiable for all $n \ge k$ (even with L1069 quantified over all $i \in [k+1]$), whereas Dantchev–Martin explicitly define it as *"the contradiction $\mathrm{PHP}_{k+1,n,k}$"* over $i \in [k+1]$ (L1063, L1066) admitting an fpt-bounded $\mathrm{p\mbox{-}Res}(2)$ refutation (L1072, which fails if $i \in [k]$ because weight-$\le k$ refutation is hard even for $\mathrm{p\mbox{-}Res}(2)$). Thus `i \in [k+1]` is unambiguously the unique intended formulation.
- $\mathrm{p\mbox{-}Res}(1)$ / $\mathrm{p\mbox{-}Res}^*(1)$ parameterized clauses match `APALfinal.tex` §2.3 Eq. `(1)` (L186–192) verbatim: all all-negative $(k+1)$-clauses $\neg v_1 \vee \dots \vee \neg v_{k+1}$ over pairwise distinct variables $V$, counting only those used.

### 2. Theorem 1 (Disproof of Dantchev–Martin Conjecture — FPT Pure Binary $\mathrm{Res}(1)$)
- Base case $s = 1$ (`PROOF.md` L93–99) and inductive step $s \in \{2,\dots,k+1\}$ (`PROOF.md` L101–139) verified line by line for ALL integers $k \ge 1, n \ge 1$ (including $k=1$, $n=1$, $n \le k$).
- Every step is pure binary resolution on verified complementary pivots; zero weakening steps, zero parameterized axioms, zero tautological resolvents; terminates at $D([k+1], n, \emptyset) \subseteq T([k+1], n, \emptyset) = \bot$.
- Step count bound, Vandermonde coarse bound, max clause width $\le (k+1)n + k + 1$, and symbol-length bound $O(k^3\binom{2k+1}{k+1}n^3 + k^4\binom{2k+1}{k+1}n^2) = f(k)|\mathrm{PHP}_{k+1,n,k}|^{O(1)}$ are exact. Disproves Dantchev–Martin's conjecture under both internal-node size and symbol-length size and under every parameter choice.

### 3. Theorem 2 (Tree-Like $\mathrm{p\mbox{-}Res}^*(1)$ Non-FPT Lower Bound)
- **Lemma 1 (L165–209):** Matching-and-deletion restriction $\rho(\pi, S)$ cleanly yields $\rho(\mathrm{PHP}_{k+1,n,k}) \equiv \mathrm{PHP}_{k'+1, m, k'}$ and kills every non-subsumed $(k+1)$-clause (Case 1 via $J_P(C) \subseteq S \cup M$; Case 2 via $|L_Q(C) \cap [r]| \ge \lceil k/4 \rceil$, giving probability $0$ on all single-hole clauses and $\le (2/n)^s \le ((m+r)/n)^{\lceil k/4 \rceil}$ on distinct-hole clauses).
- **Lemma 2 (L211–247):** Asymmetric Prover–Delayer game maintains strict partial-assignment persistence and consistency across Rules 1–3 and deterministic Phase 2 ($|I_\alpha| = t$); Case A gives $\Pr[\text{reach } \ell] \le q^t = m^{-t/2}$ and Case B finds at least $m - t$ distinct $(1-q)$-branches with pairwise distinct middle-hole coordinates $j \in [m] \setminus M_\alpha(\ell)$, giving $\Pr[\text{reach } \ell] \le e^{-(m-t)/\sqrt{m}}$.
- **Theorem 2 Assembly (L249–256):** Tree-like $\mathrm{p\mbox{-}Res}^*(1)$ refutation of size $S$ (allowing arbitrary weakening and irregular queries) contracts to a binary decision tree $T$ with $\le S + 1$ leaves; union bound kills all non-subsumed parameterized clauses; restricting $T$ by $\rho_0$ prunes killed leaves and redirects injectivity-subsumed leaves to $\rho_0(\mathrm{PHP}_{k+1,n,k})$. All threshold inequalities for $k \ge 4, n \ge 16 k^2$ verified exactly.

### 4. Independent Adversarial Computation by Auditor (`audit-20`)
- **Theorem 1 extra edge cases:** Verified $k \in \{1..6\}, n \in \{1,2,3\}$ plus strict `literal_typo` ($i \in [k]$ in group (3), $i \in [k+1]$ in group (4)) `SAT` for all $n \ge k$.
- **Lemma 1(2) exhaustive & high-volume checks:** 100% exhaustive check over all $74{,}174$ distinct restriction-mask pairs covering every non-subsumed $5$-clause at $(k=4, n=6, m=2)$ (max survival $12/180 \le 120/180$); $250{,}000$ adversarial $5$-clauses at $(k=4, n=8, m=3)$ ($60/1120 \le 700/1120$); $240{,}000$ adversarial $6$-clauses at $(k=5, n=8, m=3, c=2)$ ($20/1120 \le 437.5/1120$). Zero violations.
- **Lemma 2 adversarial & exact minimax checks:** 3 custom hole-trapping Prover policies + 15 random adaptive variable orderings each on $(t, m) \in \{(1,4), (2,4), (2,5)\}$ with step-by-step persistence assertions; plus **exact minimax optimal Prover search** over ALL adaptive binary decision trees on $\mathrm{PHP}_{2,3,1}$ (`1,656` states) and $\mathrm{PHP}_{2,4,1}$ (`17,392` states) with $q = 1/2$ confirming max leaf probability $= 1/2 \le 1/2$.
- **Theorem 2 exact integer inequalities:** Verified `64*(m+r)^2 <= 81*n`, `256*m^2 >= 225*n`, `4*kp < m`, `16*(m-kp)^4 > m^2*n` across $k = 4..100$ at boundary $n$ values.

---

## Final Verdict

**`PASS`**
