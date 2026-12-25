# Blind Audit: `manyem-cjtcs2008.003-maxflowpb-not-sigma1`

**Auditor:** `audit-5` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary source VoR PDF `cj08-03-1.pdf`)
**Date (UTC):** 2026-12-25
**Verdict:** **`PASS`**

## Executive Summary

The proof of Manyem (2008) Conjecture 2.6 is **complete, self-contained, and mathematically airtight**:
- The primary-source conjecture, definitions, and Eqs. (2.16)–(2.21) from Prabhu Manyem (*Chicago Journal of Theoretical Computer Science* **2008**, Art. 3, pp. 1–24, `doi:10.4086/cjtcs.2008.003`, post-July-2011 VoR `cj08-03-1.pdf`, §2.1.2, pp. 12–15) are quoted and matched verbatim (including the accurate editorial note on the quantifier-pulling typo in Eq. (2.20) lines 2–4).
- **Lemma 1** (Substructure Agreement), **Theorem 1** ($\varphi_2 \in \Pi_1 \setminus \mathrm{ESO}\text{-}\Sigma_1$, even restricted to simple ordered $s$–$t$ DAGs satisfying $\varphi_1, \varphi_3, \varphi_4, \varphi_5$ under both versions of Eq. (2.20), plus the full-path remark $P_1'$), **Theorem 2** ($\mathrm{MAXFLOWPB} \in \mathrm{MAXP}\Pi_1 \setminus \mathrm{MAXNP}\Sigma_1$ via a self-contained Grädel tableau upper bound and a 2-path-to-1-bottleneck rewiring lower bound), and **Corollary 3** ($\mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$) are all rigorous across all boundary cases ($k = 0$, $a = 1$, arbitrary second-order arities, directed and undirected unit-capacity graphs).
- Both `verify.py` (AST-clean, zero floats/divisions) and an independent zero-shared-code audit verifier (`/tmp/audit_manyem.py`, testing exhaustive $k$-subsets, brute-force $2^{12} = 4096$ $s$–$t$ cuts across all $(q_1, q_2)$ rewires, literal evaluation of 3,600 random quantifier-free FO formulas with arbitrary second-order relations, and exact verification of the $c$-digit base-$N$ $\mathrm{Succ}_c$ Horn expansion) pass completely.

---

## 1. Primary-Source Verification

Downloaded the official open-access VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2008/3/cj08-03-1.pdf`, 24 pages) and checked pages 1–18 directly:

- **Verbatim Conjecture 2.6 (§2.1.2, p. 14):**
  > **Conjecture 2.6.** *The property, that an edge belongs at most one edge-disjoint $s-t$ path in a solution, (and hence the $\mathrm{MAXFLOWPB}$ problem) can be expressed with a $\Pi_1$ formula, but not with a $\Sigma_1$ formula.*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Formulas & Vocabulary (§1.2 pp. 5–6, §2.1 pp. 6–15, Table 3 p. 17):**
  - Ordered structures with explicit binary successor relation $\mathrm{succ}(a, b)$ (Definition 1.11, p. 5; no function symbols), constants $s, t, \min, \max$, and equality $=$.
  - Eqs. (2.16)–(2.21) on p. 13 match `PROOF.md` verbatim; confirmed directly in the PDF that Eq. (2.20) line 1 is $\forall z_1 \forall z_2 \forall w_4\, (P(z_1, z_2, w_4) \wedge \forall z_3 \neg[P(z_1, z_3, w_4) \wedge P(z_3, z_2, w_4)] \to G(z_1, z_2))$ while lines 2–4 erroneously pull $\forall z_3$ out of the antecedent without flipping it to $\exists z_3$.
  - `MAXP\Pi_1`, `MAXP\Sigma_1`, `MAXP\Sigma_0`, `MAXNP\Sigma_1` match Manyem Theorem 2.2 (p. 7), §2.1.4–2.1.5 (p. 15), and Table 3 (p. 17). (OpenAlex/citation sweep left to Gate 3 watcher per instructions.)

---

## 2. Step-by-Step Mathematical Audit

- **Lemma 1 (Substructure Agreement):** Purely relational vocabulary with constants all contained in $U$; structural induction on quantifier-free $\eta(\vec{u})$ for $\vec{u} \in U^m$ (including $m = 0$) is immediate and exact.
- **Theorem 1 ($\varphi_2 \in \Pi_1 \setminus \mathrm{ESO}\text{-}\Sigma_1$):**
  - Upper bound: Eq. (2.17) is a 4-universal-variable Horn $\Pi_1$ sentence.
  - Lower bound: For any $p \ge 0, k \ge 0$, $A_0$ on $N = 3k + 6$ vertices ($s = \min = 0$, $t = \max = 3k+5$, $H_0 = \{1\}$, $H_r = \{3r-1, 3r, 3r+1\}$ for $1 \le r \le k+1$) is a simple directed $s$–$t$ DAG (every arc strictly $<$-increasing, no $(s, t)$ arc, every vertex on a directed $s$–$t$ path), and $P_0 = \{(1, t, 1)\}$ satisfies $\varphi_1$–$\varphi_5$ (both line 1 and lines 2–4 of Eq. (2.20)). Pigeonhole on $k + 1$ disjoint gadgets vs $|\{a_1, \dots, a_k\}| \le k$ finds $H_{r_0} \cap U = \emptyset$. Adding $(w_{r_0}, v_{r_0}, w_{r_0})$ and $(w_{r_0}, v_{r_0}, w'_{r_0})$ preserves $\varphi_1, \varphi_3, \varphi_4, \varphi_5$ (both versions, since every triple in $P_1$ lies in $G$), breaks $\varphi_2$ on $(w_{r_0}, v_{r_0})$, and preserves $P \cap U^3$. The full-path remark $P'_1$ is also verified (all 6 added triples have 1st and 3rd coordinates in $H_{r_0}$, disjoint from $U$; $\varphi_1, \varphi_3, \varphi_4$, and Eq. (2.20) line 1 hold while $\varphi_2$ fails on $(v_{r_0}, t)$).
- **Theorem 2 ($\mathrm{MAXFLOWPB} \in \mathrm{MAXP}\Pi_1 \setminus \mathrm{MAXNP}\Sigma_1$):**
  - Upper bound ($\mathrm{MAXP}\Pi_1$): Self-contained Grädel (1991) tableau construction (independent of the Eq. (2.20) lines 2–4 typo). Because $s \neq t$ implies $N \ge 2$, a fixed $c \ge 2$ suffices so $N^c$ exceeds Edmonds–Karp's polynomial time/space bound for all $N \ge 2$ (encoding $(G(i, j), [i=s], [j=t])$ in the finite tape alphabet at cells $(\min, \dots, \min, i, j)$). The $c$-case carry-position expansion of $\mathrm{Succ}_c(\vec{r}, \vec{r}')$ in antecedents produces pure universal Horn clauses; deterministic initialization + deterministic local transitions + mutual exclusion enforce a unique valid tableau $\vec{T}^*$; and $\mathrm{maxflow}(G) \le \deg^+(s) \le N - 1 < N$ ensures $|\{w \in V : w < \mathrm{maxflow}(G)\}| = \mathrm{maxflow}(G)$ exactly.
  - Lower bound ($\notin \mathrm{MAXNP}\Sigma_1$): Global $\Sigma_1$ feasibility conjuncts $\exists \vec{y}\,\gamma(\vec{y})$ are validly absorbed into Eq. (1) because $\mathrm{maxflow}(A) \ge 0$ always. On $G_2$ ($L = 4(a+k)+2$, $N = 2L+2$, $\mathrm{maxflow}(G_2) = 2$), $|U \cap \{1, \dots, 2L\}| \le 2(a+k) < 2(a+k)+1$ disjoint adjacent pairs per path guarantees untouched edges $(u_1, w_1)$ on $P_1$ and $(u_2, w_2)$ on $P_2$. Rewiring to $G' = (G_2 \setminus \{(u_1, w_1)\}) \cup \{(u_1, u_2), (w_2, w_1)\}$ preserves simplicity, no $(s, t)$ arc, DAG acyclicity (checked at all boundary values $q_1, q_2 \in \{1, 2(a+k)+1\}$), full $s$–$t$ path coverage, and $G' \cap U^2 = G_2 \cap U^2$, while reducing max flow to exactly $1$ (both directed and undirected, via the exact singleton cut $\delta^+(S) = \delta(S) = \{(u_2, w_2)\}$), yielding the contradiction $\ge 2 > 1$.
- **Corollary 3 ($\mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$):** Immediate from Theorem 2 and Manyem Theorem 2.2 ($\mathrm{MAXP}\Pi_1 = \mathbf{P}_{\mathrm{opt}}^{\mathrm{pb}}$).
- *Cosmetic non-blocking note:* In `verify.py`, the local variable `phi5_eq219` checks Eq. (2.20) line 1 (harmless internal identifier).

---

## 3. Verification Execution Results

### Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/manyem-cjtcs2008.003-maxflowpb-not-sigma1/verify.py`
Exit code: `0`
```
AST_CLEAN_OK
THEOREM1_OK k=0..5
THEOREM2_OK cases=7 rewires=35
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Check (`/tmp/audit_manyem.py`, 0.10s)
Command: `.venv/bin/python -B -W error -u /tmp/audit_manyem.py`
Exit code: `0`
```
THM1_EXHAUSTIVE_OK subsets=53 qf_evals=2120
THM2_EXHAUSTIVE_OK brute_cuts=9x4096 rewires=74 qf_evals=1480
GRADEL_SUCC_C_OK
INDEPENDENT_MANYEM_AUDIT_PASSED elapsed=0.10s
```
Verified:
- Exhaustive check over all $\binom{3k+4}{k}$ internal $k$-subsets for $k = 0, 1, 2$ (53 subsets) with direct nested-loop evaluation of Eqs. (2.16)–(2.20) on $P_0, P_1, P_1'$ and 2,120 random quantifier-free FO formula evaluations with random second-order relations $Q_1, Q_2$.
- Exhaustive check over all $(q_1, q_2)$ rewires for $(a, k) \in \{(1, 0), (1, 1), (2, 1)\}$, including brute-force verification of all $2^{12} = 4{,}096$ $s$–$t$ cuts (directed and undirected) on $G_2$ and all 9 rewires $G'$ for $(a, k) = (1, 0)$, plus independent Ford–Fulkerson, DFS acyclicity, and 1,480 random quantifier-free FO formula evaluations.
- Exact verification of the $c$-digit base-$N$ $\mathrm{Succ}_c$ Horn expansion across $(c, N) \in \{(2, 2), (2, 3), (3, 2), (3, 3), (3, 4)\}$.
