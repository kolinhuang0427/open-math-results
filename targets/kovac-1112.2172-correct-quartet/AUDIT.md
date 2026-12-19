# Blind Audit Report: `kovac-1112.2172-correct-quartet`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1112.2172v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1112.2172v2` (`prelims.tex` L60–68, `phylo.tex` L154–157, and `conclusion.tex`, Jakub Kováč, *"On the complexity of rearrangement problems under the breakpoint distance"*, *J. Comput. Biol.* **21**(1):1–15, 2014):

1. **Exact Models (`prelims.tex` L60–68):**
   - Mixed (general linear + circular) breakpoint model: arbitrary matchings on $2g$ extremities, $\mathrm{sim}(\pi, \sigma) = |\pi \cap \sigma| + \frac{1}{2}|T(\pi) \cap T(\sigma)|$, $d(\pi, \sigma) = g - \mathrm{sim}(\pi, \sigma)$.
   - Circular model: perfect matchings, $\mathrm{sim}(\pi, \sigma) = |\pi \cap \sigma|$.
2. **Exact Open Problem (`phylo.tex` L154–157):**
   - *"The alternative quartets $((\pi_1,\pi_3), (\pi_2,\pi_4))$ and $((\pi_1,\pi_4), (\pi_2,\pi_3))$ yield score $\le 20m$, so this result also implies the NP- and APX-hardness of the LARGE PHYLOGENY problem. It remains an open problem whether computing the correct quartet (without reconstructing the ancestors) is hard."*
3. **Exact Settlement & Honest Scope Disclosures:**
   - Theorem 1 proves $\mathsf{NP}$-hardness of computing an optimal unrooted quartet topology (without reconstructing ancestors or scores, and under any tie-breaking rule — in fact with strict uniqueness and zero ties!) in **both** the mixed and purely circular multichromosomal breakpoint models.
   - `TARGET.md` L32 and `PROOF.md` L21 honestly exclude the unichromosomal and multilinear models.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Lemma 1 (`L39–62`) | Vertex-potential weak LP duality (D1)–(D4) for general breakpoint quartets with arbitrary non-$\Pi$ edges, arbitrary telomeres, and half-edge cross-component attributions | **PASS.** Every edge in $\alpha_1 \cap \alpha_2 \cap \Pi$, $(\alpha_1 \cap \alpha_2) \setminus \Pi$, $(\alpha_1 \setminus \alpha_2) \cap \Pi$, $(\alpha_2 \setminus \alpha_1) \cap \Pi$, and every shared telomere $T(\alpha_1) \cap T(\alpha_2)$ is upper-bounded by (D1)–(D4), with each $z_1(v)$ and $z_2(v)$ consumed at most once since $\alpha_1, \alpha_2$ are matchings. |
| §2 Construction (`L66–103`) | $G' = 4G$, $B = 2m + 2K - 1$, $L$-cycles ($12$), $R$-cycles ($8$), twisted $g_e^{\mathrm{tw}}$ and untwisted $g_e^{\mathrm{un}}$ edge gadgets ($6$ fresh vertices + blue $10$-cycle), $B$ `PAD4` copies; $|V| = 28m' + 4B$ | **PASS.** Verified exact degrees (all four genomes $\pi_1, \dots, \pi_4$ are valid perfect matchings — purely circular genomes with zero telomeres), exact parity, $O(m)$ time, and exact `Rt`/`Rf` blue-$10$-cycle edge orientations. |
| §3 Lemma 2 (`L106–168`) | Pure-integer $\{0, 1, 2\}$ duals (Tables 1–3) + explicit $T_2$ witness: $S_{\mathrm{circ}}(T_2) = S_{\mathrm{mixed}}(T_2) = 40m' + 8B$, $S_{\mathrm{mixed}}(T_3) \le 40m' + 6B$, and `PAD4` $\le 6$ under $T_1$ | **PASS.** Verified every table entry and every edge of $\Pi$ mechanically (see §3 below) and hand-checked the explicit circular matching witness $(\alpha_1^*, \alpha_2^*)$ for $T_2$ (`L154–167`). |
| §4 Lemma 3 (`L173–188`) | Telomere & `PAD4` cross-edge decoupling: $S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) + 6B \le S_{\mathrm{circ}}(T_1) \le S_{\mathrm{mixed}}(T_1) \le S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) + 6B + \frac{1}{2}$ | **PASS.** Exact parity argument on $|C| + |D_1|$ and $|C| + |D_2|$ (both even since $|V_{\mathrm{main}}|$ is even), pairing $\lfloor |C|/2 \rfloor$ common edges (loss $0$) plus at most $\frac{1}{2}$ loss if $|C|$ is odd. |
| §4 Lemma 4 (`L189–249`) | Self-contained Normal Form Lemma (Props. 1–6) on $V_{\mathrm{main}}$ for $T_1$: $\alpha_1 \subseteq \pi_1 \cup \pi_2$ uniform on every $L$- and $R$-cycle, $\alpha_2 \subseteq \pi_3 \cup \pi_4$ | **PASS.** Audited every vertex-distinctness and score-accounting case of Props. 1, 2, 3, 4 (verifying `cz, dz \notin \Pi` since Prop. 1 locks $I$ to $A$ in $\alpha_2$!), 5 (no-adjacent-unsupported + simultaneous majority/red cycle replacement), and 6 (even parity of outer rail edges + Prop. 3 forbidding opposite-rail 2-outer-rail splits, leaving only Cases A, B1, B2). *(One tiny non-blocking termination-measure nit in Prop. 3 `L213–215`: when $x \in L_{\mathrm{r}}$ and $y \in C$, replacing $\{\ell_1 x, \ell_2 y\}$ with $\{\ell_1 \ell_2, xy\}$ keeps `#non-weak L_r-edges` at $1 \to 1$; the exact potential that strictly decreases by $\ge 1$ in all three subcases of Prop. 3 is **`#L_r-vertices incident to a non-weakly-supported edge in \alpha_2`** [drops from $\{x, \ell_1\}$ to $\{x\}$, and in subcase 3 from $\{x, \ell_1, \ell_4, z\}$ to $\{x, z\}$]!)* |
| §4 Lemma 5 & §5 Theorem 1 (`L250–287`) | $S_{\mathrm{circ}}(V_{\mathrm{main}}, T_1) = 41m' + \mathrm{MaxCut}(G')$; strict gap $+2$ (YES) vs. $-\frac{3}{2}$ / $-2$ (NO) with zero ties in both models | **PASS.** Checked every constant ($20m' + 18m' + 3m' + \mathrm{MaxCut}(G') = 41m' + \mathrm{MaxCut}(G')$), substitution $m' = 4m, B = 2m + 2K - 1$, strict gap in both circular and mixed models, and $T_3$ strictly dominated in both regimes. |

---

## 3. Independent Exact Zero-Float & Raw CP-SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_kovac1112.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `ortools` CP-SAT scaled by $2$):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & CP-SAT CHECKS PASSED.`).
- **Tables 1–3 Exact Integer Duals (`(D1)–(D4)`) + $T_2$ Witness:** Verified on full $4 \cdot K_4$ ($|V| = 748$, $B = 19$) and $4 \cdot \mathrm{Prism}_6$ ($|V| = 1{,}108$, $B = 25$) — exact zero violations across every edge of $\Pi$, and exact $T_2$ circular matching witness hitting $40m' + 8B$.
- **Prop. 6:** Exhaustively verified all `32/32` `(twist, pu1, pv1, pu2, pv2)` configurations.
- **Zero-Assumption Raw Exact CP-SAT (ALL 3 topologies, exact mixed & circular models, ZERO Normal-Form assumptions):** Verified on the 3-regular multigraph $K_2^{(3)}$ ($m = 3, \mathrm{MaxCut} = 3$) at $B = 2$ (YES: $2S = (T_1:276, T_2:272, T_3:255) \to$ unique $T_1$) and $B = 4$ (NO: $2S = (T_1:300, T_2:304, T_3:279) \to$ unique $T_2$).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/kovac-1112.2172-correct-quartet/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats, zero complex, zero `ast.Div`; `12/12` full $4G$ YES/NO instances incl. `4*K_4, 4*Prism_6, 4*K_{3,3}, 4*Cube_8, 4*Wagner_8, 4*Petersen`, `32/32` Prop. 6, and exact mixed-model CP-SAT on `K_2, C_3, K_4, C_5, PAD4` plus padded threshold flip on `K_2`).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and mathematically airtight (zero blocking flaws; one tiny non-blocking termination-measure precision note in Prop. 3 `L213–215` using `#bad L_r-vertices` instead of `#non-weak L_r-edges`), unconditionally resolving Jakub Kováč's 15.0-year-old Correct Quartet open problem (`arXiv:1112.2172v2` / *J. Comput. Biol.* 2014, §5 `phylo.tex` L154–157) in both the mixed and purely circular multichromosomal breakpoint models.
