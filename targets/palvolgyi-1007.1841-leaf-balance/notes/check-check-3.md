# Independent Check Report: `targets/palvolgyi-1007.1841-leaf-balance/`

- **Checked by:** `check-3`
- **UTC Time:** `2026-11-28T20:51:33Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity Check

- **Primary source verified:** Dömötör Pálvölgyi, *"Communication Complexity"* (2005 Eötvös Loránd University Master's thesis; `arXiv:1007.1841v1`, posted 2010-07-12; fetched via `tools/arxiv_fetch.py query --id-list 1007.1841` and `eprint 1007.1841 --extract`).
- **Source file & lines:** `tools/.arxiv_cache/eprint/1007.1841/szakdolgozat.tex`:
  - Protocol tree definition (`l. 144`), $X = Y = \{0,1\}^n$ convention (`l. 157`), 0/1-leaves (`l. 188`), $C^P(f), C^P_0(f), C^P_1(f), C^D_0(f)$ (`ll. 195–198`).
  - Section 1.3 (`ll. 452–458`): Lemma $C^P_0(f) \le \frac{3}{2} C^P_1(f)$ unless $C^P(f) \le 3$, Corollary $C^P_1(f) \le \frac{3}{2} C^P_0(f)$ unless $C^P(f) \le 3$, and open question (`l. 458`): *"However, it still remains an open question whether the $\frac{3}{2}$ can be improved or not. Even $C^P_0(f)/C^P_1(f) \stackrel{C^P(f) \rightarrow \infty}{\longrightarrow} 1$ is possible, but we do not think that is likely."*
- **Verbatim match:** `TARGET.md` (ll. 13–24) and `PROOF.md` (ll. 7–26) reproduce the exact definitions, Lemma/Corollary, and open question verbatim.
- **Scope / correctness check:** Theorem 1 constructs $W_m$ ($3m \times 3m$, $m \ge 2$) and padded $f_n : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ ($n \ge 3$, $m = \lfloor 2^n/3 \rfloor \ge 2$, matching the $X = Y = \{0,1\}^n$ convention of `l. 157`) as well as $\overline{W_m}, \overline{f_n}$, establishing $C^P_0 = 3m$, $C^P_1 = 2m$, $C^P = 5m \to \infty$, and $\limsup_{C^P(f)\to\infty} C^P_0(f)/C^P_1(f) = \limsup_{C^P(f)\to\infty} C^P_1(f)/C^P_0(f) = \frac{3}{2}$. All steps of Lemmas 4–7, Proposition 3, and Sections 6–7 verified with zero gaps or scope drift.

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written independently from the primary definitions using pure exact integer, `fractions.Fraction`, and bitmask arithmetic (zero floating point):
1. Verified symmetry, row-triple identity $W_m(a_i, y) + W_m(c_i, y) = W_m(b_i, y)$, and exact $\mathbb{Q}$-ranks $\mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$ and $\mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) = 2m + 1$ (Lemmas 4–5) for $m = 2, \dots, 6$.
2. Simulated Proposition 3's protocol tree across all $9m^2$ inputs for $m = 2, \dots, 6$ (verifying $3m$ zero-leaves, $2m$ one-leaves, monochromatic rectangle partition, and Lemma 6 potential values), and verified the explicit $2m+1$ disjoint $0$-rectangle partition $C^D_0(W_m) = 2m+1$ (Section 7).
3. Verified Lemma 7 potential $\Psi$ subadditivity exhaustively over all row and column bipartitions of $(X_2, Y_2)$ and across Case 1, Case 2, and Case 3 (subcases 3a/3b/3c and mixed) splits for $m = 2, 3, 4$.
4. Ran an independent exact bottom-up Pareto protocol-tree DP over all $63 \times 63$ submatrices of $W_2$ ($6 \times 6$), confirming the exact unique Pareto optimum $(C^P_0(W_2), C^P_1(W_2), C^P(W_2)) = (6, 4, 10)$.

**Command:**
```bash
.venv/bin/python targets/palvolgyi-1007.1841-leaf-balance/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
Running independent exact verification for palvolgyi-1007.1841-leaf-balance...
  [1] Symmetry, row-triple identity, Lemmas 4 & 5 ranks (m=2..6): PASS
  [2] Proposition 3 protocol tree + Lemma 6 + Section 7 C^D_0=2m+1 (m=2..6): PASS
  [3] Lemma 7 Psi subadditivity (exhaustive m=2 + Case 1/2/3 m=2..4): PASS
  [4] Exact protocol-tree DP on W_2 (6x6): C^P_0=6, C^P_1=4, C^P=10, pareto=[(6, 4)] -> PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/palvolgyi-1007.1841-leaf-balance/verify.py
```

**Observed output (exit code 0):**
```
PASS
```

---

## 4. Novelty Gate 2 Status

- `targets/palvolgyi-1007.1841-leaf-balance/notes/novelty-gate2.md` (`watch-5`, `#283`): **PASS**.
