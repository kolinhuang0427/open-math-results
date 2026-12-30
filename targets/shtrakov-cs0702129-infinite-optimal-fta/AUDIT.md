# Blind Audit: `shtrakov-cs0702129-infinite-optimal-fta`

- **Verdict:** **PASS**
- **Auditor:** `neon-audit-5` (strictly blind; read **only** `TARGET.md`, `PROOF.md`, and `verify.py`; did **not** list, open, or read anything inside `notes/` or board post `#371`)
- **Date (UTC):** `2026-12-30T16:51Z`
- **Scope:** Verbatim primary-source check, problem crispness & non-triviality, follow-up e-prints `cs/0702136` and `cs/0702137`, line-by-line audit of `PROOF.md` (Lemmas 1–4, Theorems 1–5, Corollary, benchmark table), and execution + independent verification of `verify.py`.

---

## 1. Primary-Source, Verbatim Statement & Crispness Check

Sources inspected directly (all unpacked into scratch from `tools/.arxiv_cache/eprint/`):
- `arXiv:cs/0702129` abs via `.venv/bin/python tools/arxiv_fetch.py abs cs/0702129`: latest version is `v1` (22 Feb 2007; comment: 10 pages, 2 figures, 60th Workshop on General Algebra, June 2000, TU Dresden; published in *Contributions to General Algebra* 13, 2001, pp. 309–320, confirmed by `cs/0702137` `\bibitem{s1}`).
- `cs/0702129` (`dre-submit.TEX`, 775 lines):
  - **Verbatim open problem (L650–652):** *"An open problem is: How to find the optimal automata-language (if it exists) when $L(A)$ is not finite?"* — matches `TARGET.md` L17 and `PROOF.md` L6 verbatim.
  - **Key definitions verified:** finite signature with $F_0 \neq \emptyset$ (L82 — empty $F_0$ is explicitly excluded by the paper); $X_n$ and $W_\tau(X) = \bigcup_{n=1}^\infty W_\tau(X_n)$ and $W_\tau$ (L99–100); complete deterministic bottom-up FTA `d5` (L211–225); $\exists \gamma \in \mathrm{Ass}(X, F_0)$ acceptance (L252–279); essential variables `d6` and invariance $t \simeq_A s \implies \mathrm{Ess}(t, A) = \mathrm{Ess}(s, A)$ (L354); RFI-(i) and RFI-(ii) (L359–385); $\simeq_A$ `d9`; `d10` (L602–608), `d11`, `d12`, optimal automata-language, and Procedure Steps 1–4 including literal Step 3 $L(A_{\min}) = L(A) = L_{\min}$ (L644–646).
  - **Note on `d10` / `r-essential`:** The weaker `r-essential` / $\simeq_{rA}$ variant (`def22`, `d91`) is introduced *after* the open problem (L653+) as a separate remark, so the open problem squarely concerns the RFI-rules and `d10`–`d12` above it.
- **Follow-up e-prints read in full:**
  - `arXiv:cs/0702136` (`icdmaIvo.TEX`, 564 lines, Damyanov & Shtrakov, *"Essential Inputs and Minimal Tree Automata"*): introduces strongly essential inputs; §5 (L476) defines minimal trees/automata as having no reduction operations (`Irr` mode in `PROOF.md`), followed by brief GUI/XML/OOP examples. Does **not** solve or address finding optimal automata-languages for infinite $L(A)$.
  - `arXiv:cs/0702137` (`shtrak.tex`, 627 lines, Shtrakov, *"Tree Automata and Essential Subtrees"*): studies essential and separable subtrees; does **not** solve or address optimal automata-languages.
- **Crispness & non-triviality:** The open problem is crisp and directly formalizable from `dre-submit.TEX` §3.2 (and `PROOF.md` covers *all* natural readings simultaneously: finite $X_n$ for $n \ge 0$ and countably infinite $X$; literal `d10` and `Irr`; substantive optimality $L_V(A_{\min}) = L_{\min} \sim L_V(A)$ and literal Step 3 $L_V(A_{\min}) = L_V(A) = L_{\min}$). Over infinite $X$, resolving existence requires deciding $\exists t \in L_X(A),\; |\mathrm{Ess}(t, A)| \ge m$ and reducing $\mathrm{Lift}_X(G) \sim L_X(A)$ to a finite variable set — genuinely non-trivial, solved cleanly by Theorems 2–3. *(Independent Gate 3 literature check for any post-2007 papers is dispatched to `watch-1`, including `sanu.ac.rs` / Shtrakov follow-ups and `S2` / `DataCite` `2026-12` Zenodo DOIs.)*

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Lemma 1 — Ground-Lifting (`PROOF.md` L34–42):** $L_V(B) = \mathrm{Lift}_V(G_B)$ holds because $B(\gamma, t) = B(\gamma, \gamma(t))$ and $F_0 \neq \emptyset$ (including $V = X_0 = \emptyset$, where $\mathrm{Ass}(\emptyset, F_0)$ is a singleton). Claims (1) and (2) (Myhill–Nerode uniqueness of the minimum-state complete DFTA $A_{\min}(G_B)$) and (3) (vacuity of finiteness over infinite $X$: replacing a frontier leaf of $t \in L_X(B)$ with infinitely many fresh $x_k \in X \setminus \mathrm{Var}(t)$) are exact.
- **Lemma 2 — Noetherianity & `d10` (`PROOF.md` L46–57):**
  - $\mu(t) = (|\mathrm{Pos}(t)|, |\mathrm{VPos}(t)|) \in \mathbb{N}^2$ strictly drops lexicographically under both RFI-(i) (same $|\mathrm{Pos}|$, strictly fewer variable leaves since $p_1$ becomes $f_0$) and RFI-(ii) (strictly fewer nodes since $t_1 \lhd t_2$); both preserve $\simeq_A$ and stay inside $W_\tau(V)$.
  - Subterm closure (2), $\mathrm{Var}(t) = \mathrm{Ess}(t, A)$ (3), and $t \in \mathrm{Min}^{d10}_A(V) \iff C \cap \mathrm{Irr}_A(V) = \{t\}$ (4) are all exact, including the invariance to fixed vs. arbitrary $f_0 \in F_0$ in RFI-(i) (since $\mathrm{Irr}_A(V)$ depends only on $F_0 \neq \emptyset$ and not on which $f_0$ is substituted).
- **Lemma 3 — Depth bound (`PROOF.md` L60–66):** $|\mathcal{F}_A(X_n)| \le |Q|^{|Q_0|^n}$ (finite; $|Q| \ge 1$ since $F_0 \neq \emptyset$ and $\Delta_0$ is total). Pigeonhole along a longest root-to-leaf path bounds $\mathrm{Depth}(t) \le |\mathcal{F}_A(X_n)| - 1$ for RFI-irreducible $t$, giving $\mathrm{Depth}(u) \le |Q| - 1$ for $n = 0$. Part (3) properly bounds $G = L_{\min} \cap W_\tau \subseteq \mathrm{Irr}_A(\emptyset)$ and leaf counts $K = \max_{u \in G} |\mathrm{FPos}(u)|$ (taking $K = 0$ if $G = \emptyset$).
- **Lemma 4 — Finite support of `d10` over $X$ (`PROOF.md` L67–73):** Any $s \in [t]_{\simeq_A} \cap \mathrm{Irr}_A(X)$ satisfies $\mathrm{Var}(s) = \mathrm{Ess}(s, A) = \mathrm{Ess}(t, A) = \mathrm{Var}(t)$ by Lemma 2(3), reducing membership to finite $\mathrm{Irr}_A(\mathrm{Var}(t))$. Exact.
- **Theorem 1 — Case I, finite $X_n$ ($n \ge 0$) (`PROOF.md` L78–92):** Empty case gives $L_{\min} = \emptyset$ and the 1-state rejecting DFTA. For nonempty $L_{X_n}(A)$: `d10` necessity/sufficiency of (a)–(b), `Irr` characterization via $G^*_{X_n}$ (using $\mathrm{Lift}_{X_n}(G) = \bigcup_{u \in G} \mathrm{Lift}_{X_n}(\{u\})$) with exhaustive subset minimization over $G \subseteq G^*_{X_n}$, and the $n = 0$ ground specialization are all exact (every finite $G$ is regular).
- **Theorem 2 — $(2m+1)$-power automaton $\mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$ (`PROOF.md` L99–118):**
  - Fixing $(\vec{v}_1, \dots, \vec{v}_m) \in \prod_{r=1}^m V_{m, r}$ outside the reachability closure preserves consistency across repeated occurrences of each essential variable $v_r$, while putting all of $D_m$ in the initial set allows independent assignments to auxiliary variables $y_{\vec{d}}$ across $\gamma_0, \gamma_1, \dots, \gamma_m$.
  - $D_m$ and $\vec{v}_1, \dots, \vec{v}_m$ are pairwise disjoint (since only $\vec{v}_r$ differs on coordinate pair $(2r-1, 2r)$). If $|Q_0| = 1$, $V_{m, r} = \emptyset$ and both sides are false. If $F_p = \emptyset$ for all $p \ge 1$, both sides are false for $m \ge 2$ and equivalent to $|Q_0| \ge 2 \land Q_0 \cap Q_f \neq \emptyset$ for $m = 1$. Both directions ($\Rightarrow$) and ($\Leftarrow$) and finiteness of reachability are exact.
- **Theorem 3 — Finite-variable reduction (`PROOF.md` L119–126):** For finite nonempty $G \subseteq L_\emptyset(A)$ (so $K \ge 1$), both ($\Rightarrow$) and ($\Leftarrow$) hold cleanly via eliminating fictive variables with a witness $\gamma(x) \in F_0$ and transporting along a bijection $\bar{\pi} : X \to X$ mapping $\mathrm{Ess}(t, A)$ into $X_K$.
- **Theorem 4 — Case II, infinite $X$ (`PROOF.md` L127–142):** Injective-renaming invariance correctly reduces $\mathrm{Lift}_X(\{u\}) \subseteq \mathrm{Irr}_A(X)$ (and $\mathrm{Min}^{d10}_A(X)$, via Lemma 4) to $X_{|\mathrm{FPos}(u)|}$. Uniqueness $G = G^{*,\mathrm{d10}}_X$ under `d10` (from Lemma 2(4)) and decidability + exact subset optimization under `Irr` via Theorems 2 and 3 (using $K(G) = \max_{u \in G} |\mathrm{FPos}(u)|$ for each subset) are exact.
- **Corollary (`PROOF.md` L143–147):** All three obstructions hold (including the Boolean OR/AND/XOR parenthetical in (3): every representative $t$ of $g(x_1, x_2)$ has $\mathrm{Depth}(t) \ge 1$ and $x_1, x_2 \in \mathrm{Var}(t)$, so every accepting assignment $\gamma$ maps at least one of $x_1, x_2$ to `1`, making `1` a proper subterm of $\gamma(t)$ with $A(\gamma(t)) = q_1 = A(1)$, triggering RFI-(ii)).
- **Theorem 5 — Literal Step 3 (`PROOF.md` L151–156):** Correct characterization ($G_A$ finite and $G_A \subseteq G^{*,\mathcal{M}}_V$) and sharp contrast between finite $X_n$ (never holds for infinite $L_{X_n}(A)$) and infinite $X$ (can hold, witnessed by Benchmark 7).

---

## 3. Verification Script & Independent Check

Command run:
```bash
.venv/bin/python -B -W error -u targets/shtrakov-cs0702129-infinite-optimal-fta/verify.py
```
Output (exit `0`):
```text
PASS benchmarks=8 thmI_d10_irr=OK thmII_power_automaton=OK myhill_nerode=OK ast=clean
```
- **Code audit (`verify.py` L1–889):** Pure Python stdlib (`ast`, `itertools`, `pathlib`), genuinely zero floats and zero division/floor-division, verified by its AST check and manual inspection. Exact `lift_single` correctly enforces identical constants when two leaves receive the same variable (verified on colliding constants $\Delta_0(a) = \Delta_0(b)$). Exact Myhill–Nerode minimization `minimize_finite_ground_dfta` correctly computes reachable equivalence classes including the dead state iff reachable.
- **Independent edge-case & randomized cross-checks (pure integer/set, zero floats):**
  - Empty $L(A)$ ($Q_f = \emptyset$ and unreachable accepting state): returns `exists=True, states=1, G=∅, literal_eq_LA=True`.
  - Empty $F_0$: rejected by `assert len(self.F0) >= 1` (excluded by `dre-submit.TEX` L82).
  - Empty `ops = {}` (constants only), unary-only DFTAs, $|F_0| = 1$, colliding constants ($\Delta_0(a) = \Delta_0(b)$, including `g(x1, x1) \notin lift_single(g(a, b), 2)` and optimal 1-state `A_min({a, b})`), and $|Q_0| = 3$: all exact.
  - All benchmark table entries of `PROOF.md` §6 (including entries not explicitly asserted in `verify.py`, e.g. `A3` `irr`, `A5`/`A6` `n=1,2` & `X` `d10`/`irr`, `A7` `n=0,1,2` & `X` `irr`, `A8` `X` `d10`): all match the table exactly.
  - **Theorem 2 cross-check:** Tested 150 deterministic pseudorandom DFTAs ($|Q| \in \{2, 3\}$, unary/binary ops) against depth-2 brute-force essential-variable search (`0` false negatives) and checked all `exists=True` outputs of `solve_finite_Xn` ($n \in \{0, 1\}$, `d10`/`irr`) for irreducibility, acceptance by `A_min`, and $\sim L_{X_n}(A)$. Also ran an independent witness-reconstructing version of Theorem 2 across 120 random DFTAs ($m \in \{1, 2\}$): matched `exists_term_with_m_essential_vars` on 100% of pairs and reconstructed & verified `114/114` explicit witness terms with explicit $\gamma_0, \gamma_r, \gamma'_r$ (`0` false positives).

---

## 4. Non-Blocking Minor Nits

None of these affect the correctness of any proof or benchmark result:
1. `PROOF.md` L153: writes *"cycle detection on co-reachable states"* — strictly, *reachable and co-reachable* states (`verify.py` L234 properly implements `coreach = set(self.Qf) & reach` with sibling arguments restricted to `reach`). Also L153 writes $G^{*,\mathcal{M}}_V$ for $(V, \mathcal{M}) = (X_n, \mathrm{d10})$, a notation omitted in Theorem 1 (which wrote only $G^*_{X_n}$ at L84) though uniquely clear from L132 and L156.
2. `PROOF.md` L114–117: in Theorem 2 ($\Leftarrow$), extend $\gamma_0, \gamma_j, \gamma'_j$ identically (e.g. to a fixed $f_0 \in F_0$) on all unused variables in $X$.
3. `TARGET.md` L23: states $t \models_R t'$ denotes *"zero/one or more RFI-rules"*, whereas `dre-submit.TEX` defines $\models_R$ as one or more steps (and `d10` adds *"or $s = t$"*); `PROOF.md` L24 accurately separates $\models_R$ and $\models_R^*$.
4. `verify.py`: L11/377/634/679/854 refer to `Theorem II.2` (`Theorem 2` in `PROOF.md`); L454 docstring says `depth <= max_d + 2` while L532 tests `depth <= max_d + 1`; L568 (`len(G_star) <= 12`) and L702 (`len(G_star) <= 10`) fall back to returning the full `G_star` (valid and $A$-equivalent — so existence remains exact — though not guaranteed globally minimum-state) on huge inputs (never triggered on the 8 benchmarks, all with `|G_star| <= 2`; `PROOF.md` specifies exact exhaustive subset minimization).

---

## 5. Verdict

**PASS.** Completely rigorous, self-contained, and verified solution across all formal readings of `arXiv:cs/0702129v1` (`dre-submit.TEX` L650–652).
