# Blind Adversarial Audit: `rothe-cjtcs2000.001-dd-seq-approx-theta2p`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

**Verdict: `PASS` (0 blocking defects, 0 minor defects).** The proof completely and rigorously establishes that `DD-SEQ-r-APPROX` is **$\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** for every fixed rational $r = p/q > 1$ under Rothe's existential decreasing-degree sequential coloring model (`DD-SEQ`), resolving Rothe's open question (*CJTCS* 2000, Art. 1, numbered p. 14 / PDF p. 16) for all rational $r > 1$ (alongside the companion exact case $r = 1$). Every lemma, degree inequality, interval-counting step, Diophantine identity, and parity case was checked line-by-line and confirmed by both the AST-clean `verify.py` and an independent zero-shared-code test suite (`/tmp/audit_rothe.py`).

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from *CJTCS* (`/tmp/rothe_cjtcs2000.pdf`, `https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf`, 18 PDF pp. = `i–ii` + numbered pp. 1–16, published 29 Feb. 2000, `doi:10.4086/cjtcs.2000.001`):

1. **Exact Open Problem (§3, numbered p. 14 / PDF p. 16):**
   > *"What about the recognition problem for approximating $\chi(G)$ within a fixed factor $r \ge 1$ ($r$ rational) of optimal? As mentioned in the introduction, these questions were successfully resolved [HR98] for the case of approximating the independence number with respect to the minimum-degree greedy heuristic. However, lower bounds for graph coloring problems in general tend to be harder to achieve than those for independent set problems. (But note that $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ also is an upper bound for these chromatic number problems—just like $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is an upper bound for the independence number problems.)"*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions (§2–§3, numbered pp. 3–5 / PDF pp. 5–7):**
   - Simple finite undirected graphs; `SEQ` assigns color $1$ to $v_1$ and minimum available positive integer to each subsequent vertex; `DD` chooses any decreasing-degree vertex ordering with existential nondeterministic tie-breaking (*"Does there exist a sequence of nondeterministic choices..."*, Proposition 1 p. 5). Exact match.
   - Scope is stated accurately and without overclaiming (`DD-SEQ` with existential tie-breaking for all fixed rational $r > 1$; companion folder covers $r = 1$; does not claim `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking).

---

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Forbidden-Set Isomorphism & Greediness) & Disjoint Union:** Verified airtight. Order isomorphism $(\mathbb{Z}_{\ge 1}, <) \cong (\mathbb{Z}_{\ge 1} \setminus F, <)$ gives $\mathrm{SEQ}_F(G, \pi)(v) = f_{\mathrm{SEQ}(G, \pi)(v)}$ and contiguous color interval $\{m+1, \dots, m + |\mathrm{SEQ}(G, \pi)|\}$ for $F = \{1, \dots, m\}$.
- **Lemma 2 (Degree-Separated Join $G_1 \triangleright G_2$):** Verified airtight, including edge cases $\ell = 0$ and pre-existing degree-$1$ leaves in $G_1$ and $G_2$ (all vertices of $G_1$ reach degree $\ge |V(G_1)| + \Delta(G_2) + 2 > \Delta(G_2) + |V(G_1)| \ge \deg(v) \ge 2 > 1$ for $v \in V(G_2)$). Note also $\Delta(G_2) \le |V(G_2)| - 1 \implies \ell \le |V(G_1)|$, so right-associated $G_1 \triangleright (\cdots \triangleright G_m)$ has size at most $\sum (n_j^2 + n_j)$ (polynomial in input size).
- **Lemma 3 (Exact $3/2$-Amplification Gadget $D_3(G)$) & Corollary 4 ($D_3^{\circ k}(G)$):** Verified completely airtight.
  - Degree separation $L_1 + \delta(G) > L_2 + \Delta \ge L_2 + \delta(G) > L_3 + \Delta \ge L_3 + \delta(G) \ge 2n + 3 > 1$ forces strict layer order $1 \to 2 \to 3 \to \text{leaves}$ while preserving internal degree ties inside every $G_{i, c}$, and leaves $D_3(G)$ non-isolated with $\chi = 2\chi(G) \ge 4$ for safe iteration.
  - Lower bound $\mathrm{dd}(D_3(G)) \ge 3\,\mathrm{dd}(G)$: no edges exist within $G_{i, a} \cup G_{i, b}$ so interleaving inside layer $i$ cannot interfere; WLOG $a_1 \le b_1$ implies $a_1 + 1 \le b_1 + 1$, so $F_B = V_1 \cup V_2 = \{1, \dots, \max(b_1, a_1 + b_2)\}$ is gap-free of size $\ge a_1 + b_2 \ge 2d$, and $U_3 \cap F_B = \emptyset$ with $|U_3| \ge d$ yields $|F_B \cup U_3| \ge 3d$.
  - Upper bound $\mathrm{dd}(D_3(G)) \le 3\,\mathrm{dd}(G)$: explicit valid `DD`-ordering $\widehat{\pi} = (\sigma_1, \sigma_2, \sigma_3, \text{leaves})$ achieves $3d$ (leaves take color $1$ or $2 \le 6 \le 3d$).
  - Size $|V(D_3(G))| = 6n\Delta + 24n = O(n^2)$, so $D_3^{\circ k}(G)$ has size $n^{O(2^k)}$ (polynomial for fixed $k$).
- **Lemma 5 (Forced Crown Gadget $C_s^{\mathrm{forc}} \triangleright G_0$):** Verified airtight for all $s \ge 3$ and nonempty non-isolated $G_0$: every $a_i, b_i$ receives $\ge 1$ leaf, tier ordering $M_0 + s > \dots > M_0 + 1 > M_0 \ge \deg(v) \ge 2s + 1 > 1$ forces $a_i, b_i \mapsto i$ in every `DD`-ordering, giving $\chi = \chi(G_0) + 2$ and $\mathrm{dd} = \mathrm{dd}(G_0) + s$.
- **Section 3.1 ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$):** Verified airtight ($n = 0$ accepted; $2n$ non-adaptive NP queries recover $\chi(G)$ and $\mathrm{dd}(G)$; accept iff $q \cdot \mathrm{dd}(G) \le p \cdot \chi(G)$).
- **Section 3.2 ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness):** Verified airtight across all $r = p/q > 1$ ($p > q \ge 1, \gcd(p, q) = 1$). Verified: Stockmeyer's 6-vertex-per-clause `3-SAT -> 3-COLOR` graph (reprinted in Rothe pp. 7–8) always satisfies $|V(F_i)| \ge 3$, $\Delta(F_i) \ge 2$, and $\chi(F_i) = 3$ (SAT) / $4$ (UNSAT); leaf-equalization requires only $\chi(G) \ge 2, \Delta(G) \ge 2$ and guarantees non-isolated $B_0^{\mathrm{eq}}, A_0^{\mathrm{good}}$ with $\chi = \mathrm{dd}$; Diophantine identities $a \cdot 2^k + b = qM$ and $a \cdot 3^k + b = pM$ hold; $a \ge 1, b \ge 0$ (both $a = 1, b = 0$ and $a + b \ge 2$ work); Case 1 ($t$ even, $Y = X$) gives $q \cdot \mathrm{dd}(H) = pqMX + qs > pqMX + 2p = p \cdot \chi(H)$; Case 2 ($t$ odd, $Y = X + 1$) gives $q(qMY + 2) < p \cdot \chi(H)$ and $q(pMX + s) \le pqMX + 2p + q \le pqMX + pqM + 2p = p \cdot \chi(H)$ since $pM \ge 2 > 1$.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-approx-theta2p/verify.py
AST_CLEAN_OK
LEMMA1_FORB_ISOMORPHISM_OK
LEMMA2_ORDERED_JOIN_OK
LEMMA3_D3_AMPLIFIER_OK bases=4 asym_p6=64 intervals=d2..5
LEMMA5_CROWN_AND_D3_ITER2_OK s=3..5 d3_iter2_dd=18
RATIONAL_RATIOS_OK count=9 e2e_3_2_t=0..2
ALL_CHECKS_PASSED
```
- Exit code `0`, AST-pure (`537` lines, zero floats/complex/divisions).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_rothe.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_rothe.py
INDEPENDENT_ROTHE_AUDIT_DONE crown_d3=True ell0_leaves=True e2e_4_3_stockmeyer=True rationals_checked=696 elapsed=1.01s
```
- Exit code `0`. Independently tested:
  - $D_3(G)$ on a 12-vertex non-equalized graph $G$ with $\chi(G) = 2 < \mathrm{dd}(G) = 3$, confirming exact $\chi(D_3(G)) = 4$ and $\mathrm{dd}(D_3(G)) = 9$.
  - Lemma 2 edge cases $\ell = 0$ ($K_2 \triangleright C_6$) and pre-existing degree-$1$ leaves ($P_4 \triangleright P_4$).
  - Exact Stockmeyer `3-SAT -> 3-COLOR` chromatic numbers ($\chi = 3$ SAT, $\chi = 4$ UNSAT) and end-to-end graph construction for $r = 4/3$ ($a = 1, b = 1, s = 3$, exercising Lemma 2 + Lemma 3 + Lemma 5 simultaneously) across $t \in \{0, 1, 2\}$.
  - Full Diophantine and parity sweep across all `696` reduced rationals $1 < p/q \le 50$ ($1 \le q < 35, q < p \le 50$) for $d = 1..4, t = 0..2d$.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-3`.
