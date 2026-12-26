# Pass-1 Adversarial Audit: `katz-domshlak-jair2498-s1-satisficing`

- **Auditor:** `audit-5` (strictly blind Pass-1 audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR PDF directly; did not read `notes/` or prior board posts).
- **Verdict:** **`PASS`**
- **Summary:** The proof of $\mathrm{NP}$-completeness of plan existence (and $\mathrm{NP}$-hardness of satisficing plan generation) for $\mathbf{S}_b^b(1)$ (and hence $\mathbf{S}_b(1)$, $\mathbf{S}^b(1)$, and $\mathbf{S}(1)$) is **complete, self-contained, and mathematically airtight** across all structural constraints, edge cases, and both reduction directions. Both `verify.py` and an independent zero-shared-code clean-room checker (including exact bitmask BFS on the full 18-variable UNSAT instance $\Pi_{(a)\land(\neg a)}$ and weak-connectivity verification) pass without issue. Ready for Gate 3 novelty verification.

---

## 1. Primary-Source Verification (VoR PDF Checked Directly)

Fetched canonical publisher landing page via `https://doi.org/10.1613/jair.2498` (`0` errata/corrigenda) and downloaded the publisher VoR PDF (`https://jair.org/index.php/jair/article/download/10548/25253`):

- **File & page-span verification:** `1,348,975` bytes, **`86` pages** (exact match to published *JAIR* **32** (2008), pp. `203–288`: $288 - 203 + 1 = 86$ pp.), SHA-256 `dedecad95de9971ff7f11078e4d42300e05d5da138f91e6d750f39ed0e975004` — exact match to `TARGET.md:11, 20`.
- **Metadata & license:** Submitted 11/07, published 05/08, PDF p. 1 copyright notice `©2008 AI Access Foundation. All rights reserved.` — exact match to `TARGET.md:6–12, 19`.
- **Verbatim open question (`TARGET.md:24–30` vs. VoR §1.2, p. 212 / PDF p. 10):** Both the Figure 5 caption and the sentence *"An additional question that remains open is the complexity of satisficing plan generation for $\mathbf{S}(1)$."* match the VoR character-for-character. In Figure 5(b), cell $(\mathbf{S}_b^b, k = 1)$ is empty, $(\mathbf{S}_b^b, k = 2)$ is shaded `NPC` (Theorem 12, p. 244), and $(\mathbf{S}_b^b, k = \Theta(n))$ is `NPC`; in Figure 5(a), $(\mathbf{S}_b^b, k = 1)$ is shaded `NPC` (Theorem 11, p. 243). Matches `PROOF.md:155–156`.
- **Definitions checked against VoR:**
  - $\mathbf{UB}$ binary variables, unary value-changing actions (Def. 1 pp. 204–205; §2 p. 213), causal graph $CG(\Pi)$ (Def. 2 p. 205), directed-path singly connected $\mathbf{S}$ and bounded-degree $\mathbf{S}_b^b$ (pp. 206–207), $k$-dependence (Def. 3 p. 210): exact match to `PROOF.md:13–25`.
  - Lemma 1 of Brafman & Domshlak (*JAIR* **18**, 2003, cited verbatim on VoR p. 213 / PDF p. 11): for any solvable $\Pi \in \mathbf{S}$ on $n$ variables, any irreducible plan $\rho$ satisfies $|\rho_{\downarrow v}| \le n$ for every $v \in V$, hence $|\rho| = \sum_v |\rho_{\downarrow v}| \le n^2$.

---

## 2. Adversarial Mathematical Audit (`PROOF.md`)

- **Full-class $\mathrm{NP}$-membership (`PROOF.md:35`):** Directly follows from Lemma 1 of Brafman & Domshlak (2003) (VoR p. 213): every solvable $\Pi \in \mathbf{S}$ (and thus all of $\mathbf{S}(1)$, $\mathbf{S}_b(1)$, $\mathbf{S}^b(1)$, $\mathbf{S}_b^b(1)$, not merely the reduction image) admits a plan of length $\le n^2$, verifiable in polynomial time. For the explicit image $\Pi_{\mathcal{F}}$, exact plan length is $2N + \sum_{w \in W} p_w + 4(m_+ + m_-) = O(\|\Pi_{\mathcal{F}}\|)$ (`PROOF.md:35, 126`).
- **Preprocessing & degenerate cases (`PROOF.md:39–44`):** Tautology deletion and intra-clause literal deduplication preserve satisfiability; empty-formula and tautology-only instances map to $\Pi_{\mathrm{YES}} \in \mathbf{S}_b^b(1)$ (`L41`); empty-clause instances map to $\Pi_{\mathrm{NO}} \in \mathbf{S}_b^b(1)$ (`L42`). Remaining instances satisfy $M \ge 1$, $N \ge 1$, clause sizes $\in \{1, 2, 3\}$ with distinct variables.
- **Step 1 — Monotone form $(\mathcal{P}, \mathcal{N})$ (`PROOF.md:46–59`):** Claim 1 (`L56–58`) is airtight. Adding $P_r = \{v_r^+, v_r^-\}$ and $N_r = \{v_r^+, v_r^-\}$ forces $\alpha(v_r^-) = \neg \alpha(v_r^+)$, ensures $m_+ = N + M \ge 2$, $m_- = N \ge 1$, $|P_j| \in \{1, 2, 3\}$ distinct variables, $|N_k| = 2$, $p_w \ge 1$ positive occurrences, and unique negative occurrence $k_w \in [m_-]$ for every $w \in W$.
- **Step 2 & Step 3 — Construction & $\Pi_{\mathcal{F}} \in \mathbf{S}_b^b(1)$ (`PROOF.md:61–115`):**
  - Exact counts verified: $|V| = 3(m_+ + m_-) + 2N + \sum_{w \in W} p_w$ and $|A| = 3(m_+ + m_-) + 2N + 2\sum_{w \in W} p_w + 2m_-$ (`L97`).
  - Every action is unary, value-changing, and $1$-dependent (distinct prevail and effect variable).
  - Exact degree bounds verified: $\max \mathrm{in\text{-}deg} \le 4$ (at $c_j$ with $|P_j| \le 3$ plus $z_j$), $\max \mathrm{out\text{-}deg} \le 2$ (split via $H_w$ chains and unique negative occurrence $k_w$).
  - Weak connectivity verified (matching VoR p. 206 footnote 1): $Z$ is a path; every $c_j, c'_k$ connects to $Z$ and its $d_j, d'_k$; every $H_w$ connects to $c'_{k_w}$ and $c_{j_{w,b}}$.
  - DAG verified via strict layer function (`L108`). Directed-path singly connected ($\mathbf{S}$) verified (`L109–113`): pairwise-disjoint chains $\{Z\} \cup \{H_w\}$ each send at most one arc into any $c \in C$, and every $d \in D$ has in-degree $1$ and out-degree $0$. *(Non-blocking editorial nit: `PROOF.md:113` reuses the letter $b$ for the chain index $j_{w,b} = j$ inside the $b \in C$ case; unambiguous in context.)*
- **Step 4 — Equivalence (`PROOF.md:117–147`):**
  - **($\Rightarrow$)** Five-phase plan (`L119–126`) is sequentially applicable, achieves total goal $G$, and has exact length $2N + \sum_{w \in W} p_w + 4(m_+ + m_-)$.
  - **($\Leftarrow$)** Every $v \in Z \cup \bigcup_w H_w$ flips $0 \to 1$ at a unique step $t(v) \in [L]$ (no $1 \to 0$ actions), enforcing strict chain orderings. For each $P_j$ (`L140`) and $N_k$ (`L143`), bracketing a firing step $s$ of $\mathrm{pos\_done}_j$ / $\mathrm{neg\_done}_k$ by the last prior $0 \to 1$ flip $p < s$ and first subsequent $1 \to 0$ flip $q > s$ of $c_j$ / $c'_k$ defeats any multi-pulse interleaving and yields $t(x_w) < t(y_{w,b}) < p < s < q \le t(z_j) \le t(z_{m_+})$ ($\alpha(w) = \mathrm{T}$) and $t(z_{m_+}) < t(z'_k) < p < s < q \le t(x_w)$ ($\alpha(w) = \mathrm{F}$). Claim 1 yields a satisfying assignment for $\mathcal{F}$.
- **Scope & non-claims (`TARGET.md:54–60`, `PROOF.md:162–169`):** Crisp, accurate, no overclaims, zero scratchpad text or stray `notes/` links.

---

## 3. Verifier (`verify.py`), Clean-Room Verification, and Hygiene

- **Author verifier:** Executed `.venv/bin/python -B -W error -u targets/katz-domshlak-jair2498-s1-satisficing/verify.py` (exit `0`), verbatim stdout matching `TARGET.md:49–51`:
  ```text
  AST_SELF_AUDIT=PASS nodes=5049
  SBB1_REDUCTION_OK formulas=7 assign_checks=44 max_in=4 max_out=2 exact_bfs=5
  ALL_CHECKS_PASSED
  ```
- **Independent AST inspection of `verify.py`:** Confirmed `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `unops=['Not']`, `float_consts=[]`, zero `AugAssign`, zero disallowed calls; non-vacuous DP all-pairs path count (`L320–330`), Claim 1 exhaustive assignment checks, forward-plan simulation, and exact UB BFS (`L388–421`, `L612`). *(Non-blocking nit: `verify.py:39` `banned_calls` omits `compile`/`__import__`/`Decimal`/`Fraction`, none of which occur in the AST.)*
- **Zero-shared-code clean-room verifier (run in `/tmp` and deleted afterward):** Independently implemented preprocessing, Step 1, Step 2, weak-connectivity check, 3-color DFS acyclicity, memoized-DFS all-pairs directed-path count $\le 1$, exact $|V|/|A|$ count verification, 5-phase forward simulation, reverse-direction plan-to-$\alpha$ decoding via $t(x_w) < t(z_{m_+})$, and exact bitmask state-space BFS across all edge cases (empty formula, tautology-only, empty clause, duplicate literals, 14-variable full `unit_sat`, and **full 18-variable `unit_unsat` $\Pi_{(a)\land(\neg a)}$**), plus 4 compact cores and 3 larger 3-SAT formulas. Verbatim stdout:
  ```text
  CLEANROOM_KATZ2498_PASS full_bfs=6 unsat18_verified=True cores=4 larger=3 max_in=4 max_out=2
  ```
- **Metadata & hygiene:** `tools/gen_index.parse_target_md` clean (`slug='katz-domshlak-jair2498-s1-satisficing'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T18:58:20Z'`, `contested=False`); `outcome: disproved`; `0` siblings; `0` `CONTESTED.md`; balanced delimiters (`TARGET.md`: `$$=0, $=154`; `PROOF.md`: `$$=14, $=1092`); `0` body leaks; `0` `__pycache__`.
