# Independent Blind Adversarial Audit — `bonatti-jair3426-circfix-dllite-r`

- **Final Verdict (Pass 2):** **`PASS`**
- **Pass-1 Verdict:** `NEEDS_FIX` (2 blocking fixes + 4 minor polish items; all verified resolved in Pass 2).
- **Auditor:** `audit-5` (blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR directly).
- **Target:** `targets/bonatti-jair3426-circfix-dllite-r/` (Bonatti–Faella–Sauro, *Defeasible Inclusions in Low-Complexity DLs*, *JAIR* **42**, 2011, pp. 719–764; canonical DOI `10.1613/jair.3360`, legacy folder slug preserved).

---

## 1. Primary-Source & Hygiene Verification (`PASS`)

- **Canonical *JAIR* VoR verified directly:**
  - Landing page: `https://www.jair.org/index.php/jair/article/view/10738` (HTTP 200, `21,341` B, DOI `10.1613/jair.3360`, zero errata/corrigendum/retraction notices).
  - VoR PDF: `https://www.jair.org/index.php/jair/article/download/10738/25647` (HTTP 200, `46` pp., `573,097` B, SHA-256 `3391081bff9ef0839f2473df8e4f79529d5754f28d3ec145f6d2772e25fa4f63`, matching `TARGET.md` L11 bit-for-bit).
- **Exact definitions & verbatim statement checked against VoR PDF:**
  - $\mathrm{DL}\text{-lite}_R$ syntax (p. 722 / PDF p. 4): $C_L ::= A \mid \exists R$, $R ::= P \mid P^-$, $C_R ::= C_L \mid \neg C_L$; positive RIs $R \sqsubseteq R'$; concept assertions $A(a)$ and role assertions $P(a, b)$; GDIs $C_L \sqsubseteq_n C_R$; strict partial priority order $\prec$ over $\mathcal{K}_D$; arbitrary (finite or infinite) non-empty domains $\Delta^{\mathcal{I}}$; non-UNA.
  - $\mathrm{Circ}_{\mathrm{fix}}$ (Defs. 3.3–3.4, pp. 723–724 / PDF pp. 5–6): $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}}$, $a^{\mathcal{I}} = a^{\mathcal{J}}$, all $A \in N_C$ fixed, all $P \in N_R$ varying; $\mathcal{I} <_{\mathrm{fix}} \mathcal{J}$ iff (4) $\forall \delta \in \mathcal{K}_D$, $\mathrm{sat}^{\mathcal{I}}(\delta) \not\supseteq \mathrm{sat}^{\mathcal{J}}(\delta) \implies \exists \delta' \in \mathcal{K}_D$ with $\delta' \prec \delta$ and $\mathrm{sat}^{\mathcal{I}}(\delta') \supset \mathrm{sat}^{\mathcal{J}}(\delta')$, and (5) $\exists \delta \in \mathcal{K}_D$, $\mathrm{sat}^{\mathcal{I}}(\delta) \supset \mathrm{sat}^{\mathcal{J}}(\delta)$.
  - Open question verbatim checked against §6.2 p. 736 (PDF p. 18), Theorem 6.9 p. 738 (PDF p. 20), and §9 pp. 755–756 (PDF pp. 37–38).
- **Hygiene & Dedup (re-verified in Pass 2):**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`slug='bonatti-jair3426-circfix-dllite-r'`, non-empty flat `source:`, `doi='10.1613/jair.3360'`, `identifiers=['doi:10.1613/jair.3360', 'zbl:1247.68265', 'arxiv:1401.3901v1']`, `status='candidate'`, `contested=False`).
  - Zero stale `jair.3426` inside `TARGET.md` body (appears only in front-matter `slug:`) and zero in `PROOF.md`.
  - Zero leaks (`## Literature Check`, `notes/`, `file://`, API telemetry) in `TARGET.md` and `PROOF.md`.
  - Balanced math delimiters: `TARGET.md` (`$$=0`, `$=196`), `PROOF.md` (`$$=16`, `$=2322`).
  - `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md` (explicitly noting not externally peer-reviewed / not formalized in Lean 4, conditional collapse for refuting Theorem 6.9, and excluding specificity-based priorities).
  - Zero sibling targets in `targets/*/TARGET.md` (`targets/bonatti-jair2763-alc-circ-empty-tbox/` is Bonatti–Lutz–Wolter 2009 *JAIR* 35 `10.1613/jair.2763` on $\mathcal{ALC}$, a distinct paper).

---

## 2. Mathematical Audit of `PROOF.md` (`PASS` after Pass-2 Fixes)

### Pass-1 Findings — All Verified Resolved in Pass 2
1. **Blocking #1 (`PROOF.md` L68 — Inverted priority direction in $L(G)$): FIXED & VERIFIED.**
   - Pass 1 flagged `L(G) = {\delta' \in \mathcal{K}_D : \exists \delta \in G,\, \delta' \prec \delta}` as inverted against Def. 3.3(4) and confirmed via a 2-role clean-room counterexample (`CLEANROOM_L68_COUNTEREXAMPLE_OK`).
   - Pass 2 verified `PROOF.md` L68 now reads $L(G) = \{\delta' \in \mathcal{K}_D : \exists \delta \in G,\, \delta \prec \delta'\}$ and $K(G) = \mathcal{K}_D \setminus L(G)$, matching Def. 3.3(4), L73, and `verify.py` L957.
2. **Blocking #2 (`PROOF.md` L190 — Vacuous satisfaction gap in Part 2 $(1) \implies (2, 3, 4)$): FIXED & VERIFIED.**
   - Pass 1 flagged that claiming violated $\gamma^p_{X/Y/D}$ cannot be satisfied in $\mathcal{J}'$ solely by fixed-concept disjointness overlooked vacuous satisfaction via dropping varying LHS $\exists Ch^p_{j-1}$.
   - Pass 2 verified `PROOF.md` L190 now proves $G \cap \text{Layer 0} \neq \emptyset$ cleanly by contradiction: assuming no Layer-0 GDI in $G$, bipartite $\prec$ gives non-loss of all GDIs ($\mathrm{sat}^{\mathcal{J}'}(\delta) \supseteq \mathrm{sat}^{\mathcal{I}_\theta}(\delta)$); induction on $j = 0, \dots, 2m$ preserves $z_{x, y} \in (\exists Ch^p_j)^{\mathcal{J}'}$ for every $z_{x, y} \in Z^{\mathcal{I}_\theta}$ and $p \in \{H, V\}$ (blocking vacuous satisfaction at $z_{x, y}$); fixed-concept disjointness blocks gaining any violated $\gamma^p_{X/Y/D}$ at $z_{x, y}$; and vacuous satisfaction at $y_R, c$ in $\mathcal{I}_\theta$ plus full satisfaction of $\gamma^p_0, \beta^w$ yields $G = \emptyset$, contradiction.
3. **Minor Polish Items: ALL VERIFIED RESOLVED.**
   - `PROOF.md` L68 explicitly defines $\sigma(\tau, \rho')$ and $\sigma_{\mathcal{J}}(x)$.
   - `PROOF.md` L77 explicitly initializes $\mathrm{dp}_{\mathrm{new}}[U] = \mathrm{false}$ for each $x_i$ and replaces $\mathrm{dp}$ with $\mathrm{dp}_{\mathrm{new}}$.
   - `PROOF.md` L33 & L45 clarify $a^{\mathcal{J}}, a^{\mathcal{I}'}$ outside $N_I^{\mathcal{KB}}$ and $P^{\mathcal{J}} = P^{\mathcal{I}'} = \emptyset$ outside $N_R^{\mathcal{KB}}$. *(Cosmetic non-blocking note: L45 ends with a stray trailing `*` after `N_R^{\mathcal{KB}},`; does not affect math or delimiters.)*
   - `verify.py` L1–L30 removes the stale docstring item 4.

### Complete Proof Step Verification
- **Lemma 1 (Transitivity of $<_{\mathrm{fix}}$, L27–L31):** Verified airtight.
- **Lemma 2 (Single-Exponential Model Property, L33–L51):** Verified for finite and infinite domains, arbitrary role inclusions ($\sqsubseteq^*$-closure), ABox role assertions via $E_0(R)$, and non-UNA coincidences.
- **Corollary (KB consistency in $\mathbf{P}$, L55–L57):** Verified airtight.
- **Lemma 3 ($\mathbf{NEXP}/\mathbf{coNEXP}$ subset-DP upper bound, L59–L81):** Verified exact equivalence and $2^{O(|\mathcal{KB}|)}$ deterministic runtime.
- **Part 2 Construction & Size Counts (L97–L171):** Pure $\mathrm{DL}\text{-lite}_R$ syntax (zero RIs, zero $\bot$, strictly bipartite depth-1 $\prec$); exact counts $|N_C| = 4m + d + 4$ and $|N_R| = 44m + 10d + 17$; exact binary-increment automaton bijection with $\{(x, \mathrm{succ}(x)) : x \neq 1^m\}$ (including $m = 1$); exact priority-table correspondence across modes $H, V, 0$.
- **Part 2 $(1) \implies (2, 3, 4)$ (L179–L198):** Verified airtight (Layer-0 non-emptiness, mode uniqueness on $B = \{c\}$, $R^{\mathcal{J}'} = \emptyset$ on $A_R = \{y_R\}$, enabler witness forcing unique selectors and exact type $(x, y, t)$ for all $d \ge 2$, blocker chain forcing $z_{x', y} \in (\exists R)^{\mathcal{J}'}$, and mode-$0$ uniqueness contradiction).
- **Part 2 $(2, 3, 4) \implies (1)$ (L200–L222) & Empty-ABox Remark (L226):** Verified airtight (Steps 1–4 including coincidences, pre-existing $W_w$ edges, step-$k$ truncation for $k \in \{1, \dots, 2m+1\}$ with zero inverse-chain side effects, and empty-ABox $E_R, E_Z$ encoding).

---

## 3. Code & Clean-Room Verification (`PASS`)

- **Pass-2 command run:** `.venv/bin/python -B -W error -u targets/bonatti-jair3426-circfix-dllite-r/verify.py` -> exit `0`.
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=10409
  INC_AUTOMATON_OK m_pairs=[(1, 1), (2, 3), (3, 7)]
  TILING_REDUCTION_OK cb=18 coinc=14 undef=20 d3=18 m2=74 m1_d2=(NC=10,NR=81,CI=147,GDI=68,prec=48) invalid_cases=8_ALL_IMPROVED
  NEXP_DP_XCHECK_OK pairs=34 minimal=5
  SIZE_GROWTH_OK rows=[(1, 10, 81, 147, 68, 48), (2, 14, 125, 235, 108, 80), (3, 18, 169, 323, 148, 112), (4, 22, 213, 411, 188, 144), (5, 26, 257, 499, 228, 176), (6, 30, 301, 587, 268, 208)]
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:**
  - Exact imports: `['ast', 'sys']`.
  - Banned constructs (`float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **0**.
  - Disclosed ops (`divmod`, `%`, shifts, bitwise): **0**.
  - Zero `__pycache__` or `.pyc` files in target directory; zero `/tmp` scratch remaining.
- **Independent zero-shared-code clean-room checks (run in `/tmp` and deleted afterward):**
  1. 3-level priority partial order ($\delta_0 \prec \delta_1 \prec \delta_2$, incomparable $\delta_3$) + RI $P_0 \sqsubseteq P_1$ + ABox role assertion $P_0(a, b)$ under non-UNA coincidence ($a^{\mathcal{I}} = b^{\mathcal{I}} = u_0$) + binary-increment automaton for $m = 1..4$:
     `CLEANROOM_AUDIT5_OK dp_models=9 dp_minimal=6 dp_exact_matches=9 inverted_L_mismatches=0 inc_m1_to_4=[(1, 1), (2, 3), (3, 7), (4, 15)]`
  2. Direct 2-role counterexample verifying the L68 fix (`dp_correct` matches brute-force on all 3 states; old inverted `L(G)` mismatched on both non-trivial states):
     `CLEANROOM_L68_COUNTEREXAMPLE_OK results=[((0, 0, 0, 0), False, False, False), ((1, 1, 0, 0), True, True, False), ((0, 0, 1, 1), False, False, True)]`
