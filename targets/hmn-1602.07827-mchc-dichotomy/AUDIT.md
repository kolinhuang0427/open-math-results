# Blind Audit Report: `hmn-1602.07827-mchc-dichotomy`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1602.07827v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1602.07827v3` (`paper.tex`, Pavol Hell and Mayssam Mohammadi Nevisi, *"Minimum Cost Homomorphisms with Constrained Costs"*, v1 Feb. 25, 2016; v3 Aug. 22, 2016; LNCS chapter July 2016):

1. **Exact Model (`paper.tex` L69–71, L130–132, L170–173):**
   - Finite simple loop-free undirected graphs $G, H$; `MCHC(H)` takes $(G, c : V(H) \to \mathbb{N}, k)$ and asks for a homomorphism $f : G \to H$ with $\sum_{u \in V(G)} c(f(u)) \le k$; weighted variant `w-MCHC(H)` weights each vertex by $w(u)$.
2. **Exact Graph Definitions Verified from TikZ Source (`paper.tex` Figure 3, L519–553):**
   - Middle TikZ graph (`L519–535`): $X = \{a, b, c, d\}$, $Y = \{x, y, z\}$, exact edge set $\{ax, bx, cx, dx, ay, by, bz, cz\}$ — **vertex-for-vertex identical** to `H_tent` in `PROOF.md` L9.
   - Right TikZ graph (`L537–553`): $X = \{a, b, c, d\}$, $Y = \{x, y, z\}$, exact edge set $\{ax, bx, dx, ay, by, cy, bz\}$ — **vertex-for-vertex identical** to `H_net` in `PROOF.md` L10.
   - Both graphs are proved $\mathsf{NP}$-complete, covering both forbidden chordal-bipartite graphs of Lemma `pib-forbid` (`paper.tex` L489–493, Hell–Huang 2004) regardless of caption drawing order.
3. **Exact Open Problem (`paper.tex` §4 Conclusion, L904–908):**
   - *"We left open the complexity of the minimum constrained cost graph homomorphism problems in general. In particular, it remains to check whether the problem is NP-complete also for graphs $H$ that contain a bipartite net or a bipartite tent."*
4. **Exact Settlement & Honest Scope Disclosures:**
   - Theorems 1–2 prove `MCHC(H)` is $\mathsf{NP}$-complete (even on connected simple bipartite inputs) for every fixed simple graph $H$ containing an induced $H_{\mathrm{tent}}$ or $H_{\mathrm{net}}$.
   - Corollary 1 completes the full $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy across all fixed simple undirected graphs $H$: in $\mathsf{P}$ iff $H$ is a proper interval bigraph, and $\mathsf{NP}$-complete otherwise.
   - `TARGET.md` L33–35 and `PROOF.md` L22 honestly exclude graphs with loops, digraphs, and approximation hardness. *(Tiny harmless reference-numbering nit: `paper.tex` uses `llncs` `envcountsame` sequential numbering — `Theorem 2` [`thm-cycles`], `Theorem 3` [`mchc:weighted`], `Lemma 7` [`pib-forbid`], `Theorem 10` [`mchc:biclaw-thm`] — cited in `PROOF.md` L251–255 under section-based labels `Theorem 1.2`, `Lemma 2.1`, `Theorem 3.2`; the referenced theorems are unambiguous.)*

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Lemma 1 & Pinning Principle (`L28–40`) | Polynomial-weight false-twin unweighted reduction + induced-subgraph lifting ($c(z) = B + 1$ outside $V(H')$); template pinning via unique-min endomorphism gap $\ge 1$ | **PASS.** Verified exact false-twin completeness & soundness (`min`-cost representative per twin class preserves all edges in induced $H'$ and never increases total cost); verified connectedness, simplicity, bipartiteness, and $O((n+m)^2)$ size; verified pinning gap $K(C_0 + 1) > B$. |
| §2 Theorem 1 (`bipartite_tent`, `L44–138`) | Claim 1 (`1,338` endomorphisms, $C_0 = 20$, gap $+1$), exact $p_{\mathrm{tent}}, F_{\mathrm{tent}}, V_{\mathrm{tent}}$ tables, cubic `MIS` exact optimum $20K + 4M + 66n + 16m - \alpha(G)$ | **PASS.** Hand-checked every branch of Claim 1 (both bipartition-swapping Case A and bipartition-preserving Case B), exact anchor pinning $c_0 \mapsto c$ ($20K + 5M > B$), exact $p_{\mathrm{tent}}, F_{\mathrm{tent}}, V_{\mathrm{tent}}$ entries (`V = {a:66, b:79, c:65, d:70}`), and all three local-improvement flip inequalities ($b \to a: \le -7 < 0$, $d \to a: \le -10 < 0$, $(c, c) \to (a, c): \le -1 < 0$; even works for $\Delta(G) \le 6$). |
| §3 Theorem 2 (`bipartite_net`, `L141–245`) | Claim 2 (`990` endomorphisms, $C_0 = 24$, gap $+1$), exact $p_{\mathrm{net}}, F_{\mathrm{net}}, V_{\mathrm{net}}$ tables, cubic `MIS` exact optimum $24K + 38n + 16m - \alpha(G)$ | **PASS.** Verified Claim 2 exhaustively across all `990` endomorphisms, verified exact tables `p_net` (`a,b,d: [9,8,11,9]; c: [12,10,14,12]`), `F_net`, and `V_net = {a:36, b:38, c:22, d:44}`, and verified all three local-improvement flip inequalities on cubic graphs ($a \to b: \le -1 < 0$, $d \to b: \le -9 < 0$, $(c, c) \to (b, c): \le +16 - 7 - 5 - 5 = -1 < 0$). *(Tiny non-blocking prose typo at `L198` & `L201–202`: `L198` writes $1 + 2 = 3$ and $1 + 4 = 5$ for $m_4 = a$ [forgetting $c_{\mathrm{net}}(a) = 2$, so $2 + 2 = 4$ and $2 + 4 = 6$], and `L201–202` compares $5 > 3$ / $7 > 5$ instead of $5 > 4$ / $7 > 6$ [still strictly dominated]; `L207–208` and the table `L212–217` use the exact right values `4` and `6`!)* |
| §4 Corollary 1 (`L248–257`) | Full dichotomy for all fixed simple undirected graphs $H$ | **PASS.** Cleanly combines Gutin–Hell–Rafiey–Yeo (2008) [proper interval bigraphs $\in \mathsf{P}$], Hell–Nešetřil (1990) [non-bipartite $H$, $c \equiv 0$], `1602.07827v3` `thm-cycles` [not chordal bipartite], `pib-forbid` [Hell–Huang 2004], `mchc:biclaw-thm` [bipartite claw], Theorem 1 [`H_tent`], and Theorem 2 [`H_net`]. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_hmn1602.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Claims 1 & 2:** Independently enumerated all `1,338` endomorphisms of $H_{\mathrm{tent}}$ (exact $C_0 = 20$, min non-id $= 21$) and all `990` endomorphisms of $H_{\mathrm{net}}$ (exact $C_0 = 24$, min non-id $= 25$).
- **Exact Tables & Flips:** Recomputed $p_{\mathrm{tent}}, F_{\mathrm{tent}}, V_{\mathrm{tent}}$ and $p_{\mathrm{net}}, F_{\mathrm{net}}, V_{\mathrm{net}}$ by brute force over all interior vertex mappings and verified all flip inequalities across all $4^3 = 64$ neighbor triples.
- **Full Cubic Graph Reductions (`K_4, Prism_6, K_{3,3}`):** Constructed literal weighted graphs $G'$ for both `H_tent` and `H_net`, verified simplicity, connectedness, and bipartiteness, and verified exact $4^n$ global optima equal $66n + 16m - \alpha(G)$ (`H_tent`) and $38n + 16m - \alpha(G)$ (`H_net`) with exact pinning margins $20K + 4M + \mathrm{opt} < 20K + 5M < 21K$ and $24K + \mathrm{opt} < 25K$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/hmn-1602.07827-mchc-dichotomy/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats, zero complex, zero `ast.Div`; verifies Claims 1–2, exact tables and flips, raw unpinned CP-SAT on `H_tent` [`K_2, P_3, C_3`] and `H_net` [`K_4`: `YES@360247, NO@360246`], pinned CP-SAT across `15` graphs including `Petersen` and `Q_3`, and Lemma 1 unweighted false-twin + supergraph lifting inside larger chordal bipartite supergraphs).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and mathematically airtight (zero blocking flaws; one tiny harmless prose slip at `PROOF.md` L198/L201–202 writing `3`/`5` instead of `4`/`6` while `L207–217` use the exact values `4`/`6`, plus sequential vs section-based numbering note for `paper.tex`), unconditionally proving $\mathsf{NP}$-completeness for both `bipartite_tent` and `bipartite_net` and establishing the complete $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy for `MCHC(H)` across all fixed simple undirected graphs $H$ (`arXiv:1602.07827v3`, §4 Conclusion).
