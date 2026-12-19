# Blind Adversarial Audit — `targets/bcsx-0809.2378-complexity1-matroids`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Bhattacharyya–Chen–Sudan–Xie `arXiv:0809.2378v1/regularity.tex` L470–515, L715–728, L965–995)
- **Timestamp (UTC):** `2026-12-12T03:09:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:0809.2378v1/regularity.tex`):**
   - Verbatim match to Definition 2.2 (L473–478), Lemma 2.4 (`lem:graphicisone`, L486), Lemma 2.5 (`lem:oneistestable`, L504–509), Section 4 open question (*"It is an open question to come up with a natural characterization of matroids having complexity $1$"*, L718–723), and Appendix B Claim B.1 (`clm:cog`, L968–971) & its $K_{3,3}$ remark (L987–991).

2. **Proof Audit (`PROOF.md` Theorems 1–4, Proposition 4, Lemma 4.1, Corollaries 2.1 & 4.2):**
   - **Theorem 1 (Exact matroid-theoretic characterization):** Airtight equivalence of $\kappa(M) \le c$, hyperplane union $E \setminus \{e\} = \bigcup_{t=0}^c H_t$ (via Mac Lane–Steinitz exchange), cocircuit intersection $\bigcap_{t=0}^c C_t^* = \{e\}$, dual circuit intersection, and dual linear functionals over $\mathbb{F}$.
   - **Theorem 2 & Corollary 2.1 ($\mathrm{NP}$-completeness for binary matroids):** Airtight. Membership in $\mathrm{NP}$ (for $\le c$ and $= 1$) and $\mathrm{DP}$ (for $= c$, $c \ge 2$), simplicity/rank/connectedness of $M(G)$, exact complexity $\le c$ at every $e_v$ and $f_{uv}$, and exact bijection between complexity $\le c$ at $e_0$ and proper $(2^{c+1} - 1)$-colorings of $G$ all verified line-by-line (including $G \sqcup K_{2^c}$ for $c \ge 2$). Rules out any $\mathrm{P}$ characterization (unless $\mathrm{P} = \mathrm{NP}$) or $\mathrm{coNP}$ characterization (unless $\mathrm{NP} = \mathrm{coNP}$).
   - **Theorem 3 (Cographic characterization & refutation of `TR08-088` Claim B.1):** Airtight. Proves $\kappa(\mathcal{M}^*(G)) \le 1 \iff \mathcal{M}^*(G)$ simple (via Menger's edge theorem for two edge-disjoint $x$–$y$ paths in $H \setminus e$), yielding a $\mathrm{P}$ algorithm and refuting the "only if" direction of `TR08-088` Claim B.1 and its $K_{3,3}$ remark ($\kappa(\mathcal{M}^*(K_{3,3})) = \kappa(\mathcal{M}^*(K_4)) = \kappa(\mathcal{M}^*(K_3 \square K_2)) = 1$).
   - **Proposition 4 (Closure properties & witnesses):** All 7 items checked (direct sums, deletions, series extensions with 2-cocircuit $\{e, e'\}$, non-closure under contraction/minors via the 14-element rank-10 simple connected $F_7^{\mathrm{ser}}$ with $\kappa = 1$ and contraction minor $F_7$ with $\kappa = 2$, non-closure under duality via $F_7^*$ vs $F_7$, infinite non-regular family $M(C_{2t+1})$ reducing to $M(C_3) \cong F_7^*$, and $\kappa(R_{10}) = 1$).
   - **Lemma 4.1, Theorem 4, & Corollary 4.2 (All simple regular matroids have $\kappa(M) \le 1$):** Airtight! Verified generalized parallel connection closure for $d = \dim(V_1 \cap V_2) \in \{0, 1, 2\}$ (both Case A and Case B), strong induction via Seymour's (1980, (14.3)) regular matroid decomposition into graphic / cographic / $R_{10}$ and $1$-/$2$-/$3$-sums, exact $\mathbb{F}_2$-cycle space identification in $V = (V_1 \oplus V_2)/\{(w, w) : w \in W\}$, non-existence of simultaneous parallel copies of $t \in T$ in both $E(M_1)\setminus T$ and $E(M_2)\setminus T$, deletion of parallel $t \in T$ to obtain strictly smaller simple regular $M_i'$ with $E_i' \cap W = T$, and local testability via `TR08-088` Lemma 2.5.

3. **Verification (`verify.py`):**
   - Pure integer bitmask arithmetic (zero floats). Executed `.venv/bin/python -B -W error -u targets/bcsx-0809.2378-complexity1-matroids/verify.py`: exits `0`, prints `PASS`.

## What Is NOT Established

Accurately delimited in `PROOF.md` §Remaining Boundary Question: deciding $\kappa(M) = 1$ for intermediate minor-closed classes (e.g., simple binary matroids excluding $F_7$ or $F_7^*$) and characterizing complexity-$1$ matroids over $\mathbb{F}_p$ ($p \ge 3$) remain open.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
