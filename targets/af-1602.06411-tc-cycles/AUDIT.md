# Blind Audit Report: `af-1602.06411-tc-cycles`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1602.06411v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1602.06411v1` (`intro.tex`, `prelim.tex`, `special.tex`, `appendix_special.tex`; Kyriakos Axiotis and Dimitris Fotakis, *"On the Size and the Approximability of Minimum Temporally Connected Subgraphs"*, *ICALP 2016*, LIPIcs **55**:149:1–149:14):

1. **Exact Model (`intro.tex` L6, L11, L13, L44; `prelim.tex` L10–32; `appendix_special.tex`):**
   - Edge-weighted temporal graph $\mathcal{G} = (V, E, L, w)$ allowing multiple discrete time labels per spatial edge (`intro.tex` L6 & L11, `prelim.tex` L10–12) and positive temporal edge weights $w(e, t) > 0$.
   - Both non-strict ($t_1 \le \dots \le t_k$) and strict ($t_1 < \dots < t_k$) temporal paths (`intro.tex` L44, `prelim.tex` L24–26).
   - $\mathrm{TC}$ (`prelim.tex` L32): compute a temporally connected spanning subgraph of minimum total weight.
2. **Exact Open Problem (`intro.tex` L42):**
   - *"In Section `s:special`, we show that $\mathrm{TC}$ can be solved optimally, in polynomial time, if the underlying graph is a tree (Theorem `th:tree`), and that $\mathrm{TC}$ is $2$-approximable if the underlying graph is a cycle (Theorem `th:cycle`, **but it is open whether $\mathrm{TC}$ remains $\mathsf{NP}$-hard for cycles**)."*
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 proves $\mathrm{TC}$ on cycles is **strongly $\mathsf{NP}$-hard** with positive integer weights in $[1, O(n^2)]$ and a **proper** time-labelling (so non-strict and strict temporal connectivity coincide identically).
   - `TARGET.md` L40 and `PROOF.md` L17 honestly exclude the **unweighted** ($w \equiv 1$) special case on cycles (which remains open).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Construction & Claim 1 (`L21–97`) | Bijection $\Phi : \mathbb{Z}_N \times \mathbb{Z}_N \to \mathcal{C}$, $D_a^+ \cap D_b^- = \{\Phi(a, b)\}$, disjoint extensions, positive weights $\in [1, H+1] = O(n^2)$, proper parity $x + t \equiv 1 \pmod 2$ | **PASS.** Checked Claim 1: $2a + r_{a,b} \equiv 2b - r_{a,b} \pmod{2N}$ and unique inversion via parity. Checked disjointness of $V_{\mathrm{hi}}, V_{\mathrm{lo}}, C_{\mathrm{lo}}, C_{\mathrm{hi}} \subset [0, 2Q-1]$ and disjointness of all $4(p+q)$ extension edges across quarters $\mathcal{Q}_0, \mathcal{Q}_1, \mathcal{Q}_2, \mathcal{Q}_3$. Checked $x + t \equiv 1 \pmod 2$ on every core and extension edge (implying properness) and checked $1 \le w(e, t) \le H + 1$ (including isolated vertices $d_u = 0$ giving $\mathrm{tot}_{\mathrm{lo}}(u) = 2H + 1$, max split $H + 1$). |
| §3 Lemma 1 (`L102–112`) | Proper parity $\implies$ strict $\equiv$ non-strict, spatially simple optimal temporal paths on $C_{2N}$, non-decreasing odd invariants $\Delta^+(r), \Delta^-(r)$ | **PASS.** Exact: adjacent edges cannot share a timestamp; repeated $(e, t)$ cancels; shortest temporal walk is spatially simple; $\Delta^+(r) = t_r - (x + r - 1)$ and $\Delta^-(r) = t_r + (x - r)$ are non-decreasing and $\equiv 1 \pmod 2$. |
| §3 Lemma 2 (`L116–150`) | Canonical subgraph $\mathcal{E}'(S, b)$ is strictly/non-strictly temporally connected with exact weight $K_0 + |S| - (W - 1)\,\#\mathrm{cov}(S, b)$ | **PASS.** Checked all-pairs coverage across all 3 vertex classes (variable blocks using $P_u^+$ and $D_{2u+1}^- \subseteq F_{\mathrm{forced}}$; edge blocks using $D_{b_{\mathrm{lo}}}^+ \subseteq F_{\mathrm{forced}}$ and $Q_\ell^-$; remaining pairs using $D_r^+, D_r^- \subseteq F_{\mathrm{forced}}$). Verified every inclusion-exclusion weight term (`L134–149`): all degree compensations $\pm (W - 1)\sum_{u \in S} d_u$ and $\pm q(W - 1)$ cancel identically, yielding $K_0 + |S| - (W - 1)\,\#\mathrm{cov}(S, b)$. |
| §3 Lemma 3 (`L154–176`) | Every temporally connected subgraph $\mathcal{E}' \subseteq \mathcal{E}$ contains $F_{\mathrm{forced}}$ | **PASS.** Verified all 8 extension-edge boundary exclusions mod $2N$ (`L158–161` for $a \in R_{\mathrm{forced}}$ and `L170–173` for $c \in C_{\mathrm{forced}}$): the opposite arc is temporally infeasible ($4 + N - 1 = N + 3 > N + 2$) and the forward arc has $N$ steps squeezed between $t_1 \ge 3$ and $t_N \le N + 2$, uniquely forcing $D_a^+$ (resp. $D_c^-$). |
| §3 Lemma 4 (`L179–223`) | Variable & edge path dichotomies: opposite arcs blocked by omitted cells $\Phi(Q + 1, 2u)$ / $\Phi(b_{\mathrm{lo}} + 1, 0)$; forward arc is Case (a), Case (b), or Case (c) ($\ge 3$ extension edges) | **PASS.** Checked every mod-$4$ and quarter exclusion for both Part 1 (`L190–198`: $r^* = 3Q + 2u - 1 \in [3Q-1, 4Q-3] \subset [1, N-2]$) and Part 2 (`L211–219`: $r^* = N - b_{\mathrm{lo}} - 1 \in [2Q+1, 3Q-1] \subset [1, N-2]$). Checked the odd monotone invariant bounds $1 - 4u \le \Delta^+ \le 3 - 4u$ (Part 1) and $2b_{\mathrm{lo}} + 3 \le \Delta^- \le 2b_{\mathrm{lo}} + 5$ (Part 2): constant values yield Cases (a)/(b), and any single switch at $r_0 \in \{1, \dots, N+1\}$ uses $\ge 3$ extension edges (Case (c)). |
| §4 Theorem 1 (`L227–262`) | Exact identity $\mathrm{OPT}(\mathcal{G}_G) = K_0 - q(p + 1) + \tau(G)$ and strong $\mathsf{NP}$-hardness | **PASS.** Checked both cases of $|\mathcal{E}' \cap \mathrm{Ext}(u)| \ge 3$ and $|\mathcal{E}' \cap \mathrm{Ext}(\ell)| \ge 3$ (`L236–242`); verified exact lower-bound algebra (`L246–250`: $K_0 - q(p+1) + p + 10 > K_0 - q(p+1) + p \ge \mathrm{OPT}$, ruling out Case (c) completely); verified $\#\mathrm{cov}(S, b) \le q - 1$ yields $K_0 - q(p+1) + (p+1) > \mathrm{OPT}$, forcing $\#\mathrm{cov}(S, b) = q$ and valid vertex cover $S$. Exact $\mathrm{OPT}(\mathcal{G}_G) = K_0 - q(p+1) + \tau(G)$ follows. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_af1602.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **9 graphs tested:** `K2`, `K2_iso` (explicit $d_u = 0$ isolated-vertex edge case with $\max w = H + 1$), `P3`, `K3`, `K2+K2`, `K1,3`, `P4`, `C4`, `K4-e`.
- **Claim 1 & Properness:** Verified bijection onto $\mathcal{C}$, $x + t \equiv 1 \pmod 2$ on every temporal edge, exact $|\mathcal{E}| = N^2 - pq + 4(p+q)$, and positive weights in $[1, H+1]$.
- **Lemma 2:** Directly ran exact bitmask all-pairs temporal reachability (both strict and non-strict) across all $(2N)^2$ ordered pairs and verified exact canonical weight $K_0 + |S| - (W - 1)\,\#\mathrm{cov}(S, b)$ over all $2^{p+q}$ canonical $(S, b)$ pairs on `K2`, `K2_iso`, `P3`, `K3`, `K2+K2` (and optimal covers on all 9 graphs, confirming `OPT(P4) - OPT(K1,3) = 2712 - 2711 = 1 = tau(P4) - tau(K1,3)`).
- **Black-box Lemma 3 & Lemma 4 (on `K2`, `K2_iso`, `P3`, `K3`, `K2+K2`):**
  - Lemma 3: deleting **any single edge** of any forced diagonal $D_a^+$ ($a \in R_{\mathrm{forced}}$) or $D_c^-$ ($c \in C_{\mathrm{forced}}$) from the **full** temporal graph $\mathcal{G}_G$ destroys reachability between its antipodal endpoints.
  - Lemma 4: exhaustively tested **all $2^4 = 16$ subsets** of $\mathrm{Ext}(u)$ (resp. $\mathrm{Ext}(\ell)$) in the **full** temporal graph $\mathcal{G}_G$, confirming reachability holds if and only if the subset contains all of $\mathrm{StartExt}$ or all of $\mathrm{EndExt}$ (in particular, never for $0$, $1$, or mixed $2$-edge subsets).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/af-1602.06411-tc-cycles/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 10 graphs up to `Asym6` on $C_{112}$, $|\mathcal{E}| = 3{,}146$, verifying Claim 1, properness, Lemma 2, black-box Lemmas 3–4 for strict & non-strict reachability, and Theorem 1 switching penalties).

---

## 5. Verdict

**Verdict: PASS.** The proof is completely self-contained, elementary, and airtight (zero flaws and zero typos), unconditionally proving strong $\mathsf{NP}$-hardness of both non-strict and strict edge-weighted $\mathrm{TC}$ on proper temporal cycles (with positive integer weights in $[1, O(n^2)]$) and settling the open question of Axiotis & Fotakis (`arXiv:1602.06411v1` / *ICALP 2016*, `intro.tex` L42).
