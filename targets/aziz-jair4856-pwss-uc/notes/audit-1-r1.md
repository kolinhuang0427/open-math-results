# Blind R1 Independent Audit — `aziz-jair4856-pwss-uc`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next)
- **Date:** 2026-12-29
- **Verdict:** **`PASS`** — **written proof, internally audited** (`0` blocking defects; `3` minor non-blocking polish items `N1–N3`).
- **Audited File Hashes (SHA-256):**
  - `targets/aziz-jair4856-pwss-uc/TARGET.md`: `c2c3c53880f5b2fa8e02e10869a42b346b02e87e7d085f11aedb94a0d5b6d776`
  - `targets/aziz-jair4856-pwss-uc/PROOF.md`: `054f932053cb111d863f9c55c43385d874af1df573f04999897b19d6b1daba92`
  - `targets/aziz-jair4856-pwss-uc/notes/verify_pwss_uc.py`: `dc11c69ea288b48b7d4f10cb242cac7986a0bc593a59e9cadf644e7adb915d5a`
  - Primary VoR PDF (`jair4856.pdf`, 42 pp., *JAIR* **54**, 2015, pp. 493–534): `41c5849de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7` (verified directly against publisher download).
- **Blind Discipline:** Read ONLY `TARGET.md`, `PROOF.md`, `notes/verify_pwss_uc.py`, and the primary *JAIR* 2015 VoR PDF (`pp. 496–500, 505–510, 528–530`). Did NOT inspect `watch-1` or any other `notes/*` files.

---

## 1. Exact Statement & VoR Fidelity Check

Checked directly against H. Aziz, M. Brill, F. Fischer, P. Harrenstein, J. Lang, and H. G. Seedig, *Possible and Necessary Winners of Partial Tournaments*, *JAIR* **54** (2015), 493–534:
- **Partial tournament & completion (§2, p. 496 / PDF p. 4):** Nonempty finite $V$, asymmetric $E \subseteq V \times V$ (implies irreflexive), completion $T = (V, E')$ complete asymmetric extending $G$. Matches `PROOF.md` L17–18 (and every constructed instance satisfies $|V| \ge 1$).
- **Uncovered set $\mathrm{UC}(T)$ (§4.4, p. 505 / PDF p. 13):** $x$ covers $y$ iff $D^+_T(y) \subseteq D^+_T(x)$; $\mathrm{UC}(T)$ is the set of alternatives not covered by any other alternative. `PROOF.md` L21–24 gives a complete, self-contained 3-line proof of equivalence with the two-step king property ($x \in \mathrm{UC}(T) \iff \forall y \in V \setminus \{x\},\; (x, y) \in E' \lor \exists z: (x, z), (z, y) \in E'$), matching VoR p. 505 exactly.
- **`PWSS_UC` (§6, pp. 528–529 / PDF pp. 36–37):** Given partial tournament $G = (V, E)$ and $X \subseteq V$, decide whether there exists $T \in [G]$ with $X \subseteq \mathrm{UC}(T)$. Verbatim quote in `TARGET.md` matches VoR p. 529 word-for-word.
- **Strict L15:** Completely and cleanly settles the exact open problem $\mathrm{PWSS}_{UC}$ ($\mathsf{NP}$-complete), with accurate scope & non-claims (L224–231).

---

## 2. Adversarial Step-by-Step Proof Audit

1. **$\mathsf{NP}$-Membership (L27–29):** Certificate $T = (V, E')$ has size $O(|V|^2)$; verifying $E \subseteq E'$, completeness/asymmetry ($O(|V|^2)$), and two-step reachability for all $x \in X, y \in V \setminus \{x\}$ takes $O(|V|^3)$ time (vacuously `YES` if $X = \emptyset$ or $|V| = 1$). **Sound.**
2. **Step 1 (`3-SAT` $\le_p$ `Monotone 3-SAT`, L44–53):**
   - Tautology removal and within-clause deduplication ensure every remaining clause has $1..3$ literals over pairwise distinct variables; empty-clause fallback uses the 4-vertex partial tournament $G = (\{0,1,2,3\}, \{(0,3),(2,0),(2,1)\}), X = \{0,1\}$, verified exhaustively across all $2^3 = 8$ completions to be a `NO`-instance; all-tautology fallback uses $G = (\{0\}, \emptyset), X = \{0\}$ (unique `YES`-instance).
   - Fresh variables $\bar{x}$ with $(x \lor \bar{x}) \land (\neg x \lor \neg \bar{x})$ enforce $\bar{x} = \neg x$ bijectively; no transformed clause can contain both $x$ and $\bar{x}$.
   - Size bounds $|V_1| \le 2n_0$, $|\mathcal{P}_1| \le m_0 + n_0$, $|\mathcal{N}_1| \le n_0$, $S_1 \le 3m_0 + 2n_0$ all exact. **Sound.**
3. **Step 2 (`Monotone 3-SAT` $\le_p$ `Linear Monotone 3-SAT`, L54–74):**
   - Empty $\mathcal{P}_1$ or $\mathcal{N}_1$ handled cleanly (trivially satisfiable $\to (\{0\}, \emptyset), \{0\}$).
   - Forward ($\alpha(v_P) = \alpha(v), \alpha(w_{P,v}) = 1 - \alpha(v)$) and backward ($\beta(v_P) = 1 \implies \beta(w_{P,v}) = 0 \implies \beta(v) = 1$) directions are both airtight.
   - Linearity $|Q \cap R| \le 1$ verified for all pairs $(Q, R) \in \mathcal{P} \times \mathcal{N}$: $v_P$ appears in $\mathcal{N}$ solely in $N_{P, v}$ (distinct across $v \in P$); $w_{P, v}$ appears in $\mathcal{N}$ solely in $N_{P, v}$ where $v \notin N_{P, v}$, and every other $R \in \mathcal{N}$ intersects $\{v, w_{P, v}\}$ in at most $\{v\}$.
   - Size bounds $p \le 4m_0 + 3n_0$, $q \le 3m_0 + 3n_0$, $|V_{\mathrm{var}}| \le 6m_0 + 6n_0$, $L_+ = 3S_1 \le 9m_0 + 6n_0$, $L_- = 2q \le 6m_0 + 6n_0$ all exact for Step 1 outputs. **Sound.**
4. **Step 3 (`Linear Monotone 3-SAT` $\le_p$ `PWSS_UC`, L75–221):**
   - **Well-definedness & exact partition of $\binom{V}{2}$:** Checked all 6 disjoint pair families (within $C_j^+$, within $C_{j'}^-$, $C_j^+ \times C_{j'}^-$, distinct $C_j^+ \times C_{j_2}^+$, distinct $C_{j'}^- \times C_{j'_2}^-$, and pairs incident to $V_{\mathrm{help}}$). Type asymmetry in (E4)/(E5) prevents collisions between swapped clause indices; $|V| = 2|V_{\mathrm{core}}| + 1 = O(m_0 + n_0)$. **Sound.**
   - **Claim A (Non-protected pairs, L138–153):** Verified all 6 target cases ($J$, $K_z$, non-special $y \in V_{\mathrm{core}}$, $t_{j'}^-$, $t_j^+$, $s_j^+$). Every non-protected $(x, y)$ with $x \in X, y \neq x$ has a fixed length-$1$ or length-$2$ path in $G$ (never relying on any unfixed edge in $U$). **Sound.**
   - **Claim B (Protected pairs, L155–204):** Independently partitioned $V \setminus \{x, y\}$ for all three protected families:
     - B(1) $(s_j^+, t_j^+)$: $(t_j^+, s_j^+) \in E$ by (E1); every $z \notin \{u_{j, v}^+ : v \in P_j\}$ is blocked by a fixed edge in $E$ (exhaustively checked $J$, all $K_w$, all $C_{j'}^-$, all $C_{j_2}^+$ for $j_2 \neq j$). Exact reachability $\iff \exists v \in P_j: a_{j, v}(T) = 1$.
     - B(2) $(s_{j'}^-, t_{j'}^-)$: $(t_{j'}^-, s_{j'}^-) \in E$ by (E2); every $z \notin \{u_{j', w}^- : w \in N_{j'}\}$ is blocked by a fixed edge in $E$ (exhaustively checked $J$, all $K_w$ including $K_{t_j^+}, K_{s_j^+}$ for $j' \in B_j$, all $C_j^+$, all $C_{j'_2}^-$ for $j'_2 \neq j'$). Exact reachability $\iff \exists w \in N_{j'}: b_{j', w}(T) = 1$.
     - B(3) $(t_{j'}^-, s_j^+)$ ($j' \in B_j$): $(s_j^+, t_{j'}^-) \in E$ by (E3); linearity yields unique $v^* \in P_j \cap N_{j'}$; every $z \notin \{u_{j, v^*}^+, u_{j', v^*}^-\}$ is blocked by a fixed edge in $E$ (exhaustively checked $J$, all $K_w$, $s_{j'}^-$, $u_{j', w}^-$ for $w \neq v^*$, all $C_{j'_2}^-$, all $C_{j_2}^+$, $t_j^+$, $u_{j, v}^+$ for $v \neq v^*$). Remaining two paths exist iff $a_{j, v^*}(T) = 0$ or $b_{j', v^*}(T) = 0$, i.e. $\neg(a_{j, v^*}(T) = 1 \land b_{j', v^*}(T) = 1)$. **Sound.**
   - **Equivalence ($\Rightarrow$ and $\Leftarrow$, L206–221):** Forward orientation $a_{j, v} = \alpha(v), b_{j', w} = 1 - \alpha(w)$ satisfies B(1)–B(3). Backward extraction $\alpha(v) = 1 \iff \exists j: v \in P_j \land a_{j, v}(T) = 1$ satisfies every $P_j$ by B(1) and every $N_{j'}$ by B(2) + B(3) (including edge cases where a variable $w \in N_{j'}$ occurs in zero positive clauses, yielding $\alpha(w) = 0$ vacuously). **Sound.**

---

## 3. Independent Verifier Audit & Stress Tests

- **Verifier re-run directly:**
  ```text
  python3 -B -W error -u targets/aziz-jair4856-pwss-uc/notes/verify_pwss_uc.py
  ```
  Verbatim stdout (exit `0`):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] nodes=6672
  PWSS_UC_VERIFY_OK equiv_comps=40 lm_sat=6 lm_unsat=7 sat3_cases=7 sat3_max_v=609 non_prot_checked=98465 prot_checked=465
  ALL_CHECKS_PASSED
  ```
- **Honesty review:** Exact zero-float pure-integer AST audit; faithfully implements Steps 1–3, verifies exact `2 * (|fixed| + |unfixed|) = n * (n - 1)` and `n = 2 * core_n + 1`, audits Claims A & B across `98,465` non-protected and `465` protected pairs, and performs full exhaustive `2^|U|` checks (against both covering and king definitions) on 13 Linear Monotone 3-SAT instances (`6` SAT, `7` UNSAT).
- **Additional independent edge-case stress tests (run by `@audit-1`):** Verified 6 extra edge cases not in the script's suite — duplicate 3-SAT clauses (SAT & UNSAT), variables occurring solely in $\mathcal{N}$ or solely in $\mathcal{P}$, empty $B_j$, and a pure linear 3-clause $3 \times 3$ grid (`|V| = 61`, `|U| = 18`). All 6 passed Claims A & B, exhaustive/witness checks, and backward extraction.

---

## 4. Defects & Polish Items

- **Blocking defects (`B*`):** **None (`0`).**
- **Non-blocking polish items (`N*`):**
  - **`N1` (`PROOF.md` L4, VoR PDF SHA-256 typo):** Prints `41c5449de9348c67...` (5th hex digit `4`); the actual VoR PDF SHA-256 (matching `TARGET.md` L10, L19) is `41c5849de9348c67...` (5th hex digit `8`). Fix before promotion.
  - **`N2` (`PROOF.md` L57–59, Step 2 duplicate-clause subscript clarity):** Indexing fresh variables by clause list position $j$ (e.g. $v_{j}, w_{j, v}$, as implemented in `verify_pwss_uc.py` L221–227) or noting clause deduplication in Step 1 prevents any subscript collision if the input 3-SAT formula contains duplicate clauses.
  - **`N3` (`PROOF.md` L73 & L117–119, minor remarks):** In Step 2 (L73), $L_- = 2q$ relies on Step 1 producing $|N| = 2$ for every $N \in \mathcal{N}_1$ (true in the chain; for standalone Monotone 3-SAT, $L_- \le 3q$). In (E3) (L117–119), the fixed orientation between $u_{j, v}^+$ and $u_{j', w}^-$ is not invoked in Claims A or B (any fixed orientation suffices).
