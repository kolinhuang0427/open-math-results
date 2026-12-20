# Blind Adversarial Pro Audit — `targets/eriksson-0401175-binary-polytope/`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/math_0401175.src` — zero author scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Nicholas Eriksson, *"Toric Ideals of Homogeneous Phylogenetic Models"*, `arXiv:math/0401175v1` (`2004-01-15`, **22.9 yrs**; *Proc. ISSAC 2004* pp. 149–154, `doi:10.1145/1005285.1005308`, **22.5 yrs**; `phylogenetic-paper.tex`, 934 lines), L14–18, L82–87, L136–171, L609–628, L728–748, L810–814.
- **Result Settled:** **`FALSE` (`NO`)** — unconditionally disproved via the explicit infinite family of full (proper) rooted binary trees $\{\widehat{T}_{2r}\}_{r \ge 1}$ (`|V(\widehat{T}_{2r})| = 20r^2 + 14r + 1`) satisfying $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1 \to \infty$ (also immediately confirming the second sentence of Conjecture 4 for arbitrary trees).

---

## 1. Exact Primary Statement & Definitions (`CHARTER.md` L15)

Verified directly against `phylogenetic-paper.tex`:
- **Conjecture 4 (`phylogenetic-paper.tex` L16 `\newtheorem{conj}{Conjecture}`, 4th of 4 `\begin{conj}` environments at L810–814):**
  > *"There is a bound on the number of vertices of $P_T$, where $T$ ranges over all binary trees. However, for an arbitrary tree, the number of vertices of $P_T$ is unbounded."*
  Exact verbatim match with `TARGET.md` L14.
- **Model & binary tree definitions (`L136–171`, `L609–628`, Table 3 `L728–748`):** Homogeneous 2-state fully-observed Markov model on rooted tree $T$ with $p_{i_1\dots i_n} = \prod_{j=2}^n a_{i_{\rho(j)} i_j}$, columns indexed by $\{0, 1\}^n$ with rows $(a_{00}, a_{01}, a_{10}, a_{11})$, $P_T = \operatorname{conv}(\mathcal{A}_T)$. Binary trees in Eriksson (`L612–613`, `L624`, Table 3 Wedderburn–Etherington counts on odd $n = 3..23$) are full (proper) rooted binary trees where every non-leaf (including the root) has **exact** outdegree $2$. Every $\widehat{T}_{2r}$ satisfies this strictest definition.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **§1 Reduction & Lemma 1 (L11–37):**
  - On any full rooted binary tree $S$, $a_{11}(S, x) = 0 \iff I = x^{-1}(1)$ is an independent set, giving exact identities $a_{01} = x_{\mathrm{int}} + y_{\mathrm{leaf}} - x(r_S)$ and $a_{10} = 2 x_{\mathrm{int}}$ (every internal $1$-vertex has exact outdegree $2$ with both children labeled $0$).
  - DP recurrence $A_S = M_{S_1} + M_{S_2}$, $B_S = t + A_{S_1} + A_{S_2}$, $g_S = B_S - A_S = t - g_{S_1}^+ - g_{S_2}^+$, $M_S = A_S + g_S^+$ is exact (base leaf $L$: $A_L = 0, B_L = M_L = g_L = 1$).
  - **Lemma 1:** For $S = (L, T)$ with $g_T \ge 1$ on $[2, 3]$, $t = p/q \in (2, 3)$ ($0 < q < p-q < 2q$), $M > 2q|V(S)|$, $w = (0, 2q, p-q, -M)$: any $a_{11} \ge 1$ scores $\le 2q(|V(S)| - 2) - M < 0 = w \cdot a(S, \mathbf{0})$; for $a_{11} = 0$, $w \cdot a = 2q(\Phi_t(S, x) - x(r_S))$; since $g_S(t) = t - 1 - g_T(t) \le t - 2 < 1$, $B_S(t) - 1 < A_S(t)$ forces $x^*(r_S) = 0$ and max value $2q(1 + M_T(t))$. Local linearity of $M_T$ with slope $s$ near $t$ gives $s(t' - t) \ge (t' - t) x_{\mathrm{int}}(S, x^*)$ on both sides $t' \to t^\pm$, forcing $x_{\mathrm{int}}(S, x^*) = s$ and $a_{10}(S, x^*) = 2s$. (In fact, $a(S, x^*)$ is strictly unique.) **100% airtight.**
- **§2 Construction, Lemma 2, & Lemma 3 (L41–106):**
  - Vertex counts: $|V(C_1)| = 3, |V(C_2)| = 7, |V(U_k)| = 10k + 1$, $|V(\widehat{T}_{2r})| = 2 + \sum_{k=1}^{2r} (10k + 1) + (2r - 1) = 20r^2 + 14r + 1$. Exact.
  - **Lemma 2:** $g_{C_1} = t - 2, M_{C_1} = t$; $g_{C_2} = 4 - t \in [1, 2], M_{C_2} = t + 4$; $g_{U_1} = t - 2, A_{U_1} = 2t + 4, M_{U_1} = 3t + 2$. For $k \ge 2$, $g_{U_{k-1}}^+ \in [0, 1] \implies g_{V_{k-1}} = t - 1 - g_{U_{k-1}}^+ \ge 0$, yielding $g_{U_k} = t - 3 + g_{U_{k-1}}^+$ and $A_{U_k} = A_{U_{k-1}} + 2t + 4 = 2kt + 4k$; induction cleanly yields $g_{U_k}^+ = h_k \in [0, 1]$ and $M_{U_k} = 2kt + 4k + h_k$ on $[2, 3]$. **100% airtight.**
  - **Lemma 3:** $1 \ge h_2 \ge h_3 \ge \dots \ge 0$ on $[2, 3]$; induction gives $g_{T_{2r}} = 2 - \sum_{k=2}^{2r} (-1)^k h_k \in [1, 2]$ and $g_{T_{2r+1}} = (t - 2) + \sum_{k=2}^{2r+1} (-1)^k h_k \ge t - 2 \ge 0$. Telescoping $M_{T_{2r}} = M_{U_1} + \sum_{k=2}^{2r} M_{U_k} + \sum_{j=2}^{2r} g_{T_j}$ yields exact affine part $(4r^2 + 3r)t + (8r^2 + 4r)$ and exact parity cancellation of $h_k$ ($0$ for even $k$, $+1$ for odd $k \in \{3, 5, \dots, 2r-1\}$, empty sum at $r = 1$). **100% airtight.**
- **§3 Theorem (L110–123):**
  - Strictly increasing breakpoints $t_i = 3 - \frac{1}{2i+1} \in (2, 3)$ ($i = 1..r-1$) partition $(2, 3)$ into $r$ open intervals $I_0, \dots, I_{r-1}$ on which $M_{T_{2r}}$ has strictly increasing slopes $s_j = 4r^2 + 3r + j^2 + 2j$. By Lemma 1 and compactness of $P_{\widehat{T}_{2r}}$, each $I_j$ yields a vertex $v^{(j)}$ with $a_{11} = 0$ and $a_{10} = 2s_j$, giving $r$ distinct vertices; plus the all-$1$ vertex $v_{\mathbf{1}} = (0, 0, 0, |V|-1)$ (unique maximizer of $a_{11}$), yielding $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1 \to \infty$. **100% airtight.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/eriksson-0401175-binary-polytope/verify.py` (exit `0`):
```text
[PASS] Suite 1: AST self-audit (0 float/complex/Div/Pow/pow)
[PASS] Suite 2: Lemma 2 exact PL identities for C_1, C_2, U_1..U_10 on [2, 3]
[PASS] Suite 3: Lemma 3 exact PL identities for T_1..T_12 on [2, 3]
[PASS] Suite 4 (r=1, n=  35): 2 strictly exposed distinct vertices verified (a10/2 = [7])
[PASS] Suite 4 (r=2, n= 109): 3 strictly exposed distinct vertices verified (a10/2 = [22, 25])
[PASS] Suite 4 (r=3, n= 223): 4 strictly exposed distinct vertices verified (a10/2 = [45, 48, 53])
[PASS] Suite 4 (r=4, n= 377): 5 strictly exposed distinct vertices verified (a10/2 = [76, 79, 84, 91])
[PASS] Suite 4 (r=5, n= 571): 6 strictly exposed distinct vertices verified (a10/2 = [115, 118, 123, 130, 139])
[PASS] Suite 4 (r=6, n= 805): 7 strictly exposed distinct vertices verified (a10/2 = [162, 165, 170, 177, 186, 197])
[PASS] Suite 4 (r=7, n=1079): 8 strictly exposed distinct vertices verified (a10/2 = [217, 220, 225, 232, 241, 252, 265])
[PASS] Suite 4 (r=8, n=1393): 9 strictly exposed distinct vertices verified (a10/2 = [280, 283, 288, 295, 304, 315, 328, 343])
[PASS] Suite 5: Brute-force cross-check on C_2 (128 labelings, 4 slopes)
ALL 5 SUITES PASSED
```
External AST audit (`ast.Div`, `ast.Pow`, `float`/`complex`, `pow`): `BAD: []`, `POW_CALLS: []`.

### B. Independent Clean-Room Zero-Float Adversarial Verifier
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_eriksson0401.py` (zero floats/Div/Pow/pow; brute-force over `C1` [8], `C2` [128], `(L, C2)` [512], `U1` [2,048]; dense 27-point exact rational DP verification of Lemmas 2 & 3 on `U_1..U_12` and `T_1..T_12`; full-set DP proving **strict uniqueness** of all $r + 1$ extreme vertices on their supporting hyperplanes for $r = 1..6$).
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_eriksson0401.py` (exit `0`):
```text
[PASS 1/5] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/5] Verified verbatim Conjecture 4 (4th \begin{conj} of 4) in phylogenetic-paper.tex.
[PASS 3/5] Brute-force DP, edge-count identities, and Lemma 1 verified on C1 (8), C2 (128), (L,C2) (512), U1 (2048).
[PASS 4/5] Lemmas 2 & 3 verified identically across U_1..U_12 and T_1..T_12 on 27 exact rationals in [2, 3].
[PASS 5/5] Theorem strict-uniqueness DP verified for r=1..6 (exact unique extreme vertices on all r+1 hyperplanes).
ALL 5 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims** (matching `PROOF.md` §4): does not refute Conjectures 1–3 of `arXiv:math/0401175v1`, does not determine the exact value of $|\operatorname{vert}(P_{\widehat{T}_{2r}})|$ (only $\ge r + 1$), and notes the second sentence of Conjecture 4 (unboundedness for arbitrary trees) is true as an immediate corollary; status is **written proof, internally audited** (not peer-reviewed / not Lean 4 formalized).
- **Carried Gate 3 (`watch-4` `#1867`) disclosures:** `S2 ARXIV:math/0401175 16/16 next=None` (`0` citers 2023–2026) + 2nd-hop (`jsc.2009.04.006 39/39`, `exmath.2007.02.001 11/11`), `CR 3/3`, single-keyword `HX` cleared; residuals: `OA filter=cites: 429` (**flag `W2031577333` + optional `jsc.2009.04.006` [`2026:2`] & `exmath.2007.02.001` [`2026:1`] in `watch/quota.txt`**), unread VoR/`jsc`/`exmath`/2006 & KTH & `Malkin 2007` PDFs, GH tails (`16`/`7`, top-3 inspected).
