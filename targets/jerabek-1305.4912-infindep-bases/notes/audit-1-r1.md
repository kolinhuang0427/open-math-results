# Blind Pro R1 Audit — `jerabek-1305.4912-infindep-bases`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Date:** `2026-12-29`  
**Audited Files (verified SHA-256):**
- [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/TARGET.md): `8cc17d311a56a4b71f1277f7ee05348fed9f11335a57e346f36b1b2b38fbcf2e`
- [`notes/attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md): `f65fa6f5994ef1befa4d2e39cd3cc1dc5e2681d84a10c5cda25f712574dcfd1f`
- [`notes/attack-3-verify.py`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-verify.py): `390f66f091bd5bbd57cb6c1f463b36a6154820dce7b267fa7c898271b2ac3931`
- **Primary Source Verified Verbatim:** Emil Jeřábek, *"Rules with parameters in modal logic I"*, `arXiv:1305.4912v2` (`modparami-rev.tex`, 4165 lines; published *APAL* 166(9):881–933, 2015, `doi:10.1016/j.apal.2015.04.004`).

## Verdict: **R1 FAIL** (1 surgical blocking defect `B1`; 4 minor nits `N1–N4`)

**Summary Assessment:** The mathematical core of the proof is genuinely extraordinary and **completely sound** across:
- **Case 0** (inconsistent logic $\lgc{Form}$),
- **Case I** (all consistent non-linear clx logics — Lemma 2.1, Lemma 2.2 Miracle Lemma, Theorem 2.3 for **both** multiple-conclusion $B$ and single-conclusion $B_1$, including arbitrary exotic finite-drop clx logics such as $\mathrm{clx}_{\{\langle \nr 3, 3\rangle\}}$ and both $L \supseteq \lgc{D4}$ and $L \nsupseteq \lgc{D4}$), and
- **Case II multiple-conclusion basis $B$** (all consistent linear clx logics $L(i_0, k_0, i_1, k_1)$ — Lemma 3.1, Theorem 3.2 exact pointwise characterization of $\Phi^{\R, 1}_{m+1, E'}$ and $\widetilde{\chi}^{\R, 1}_{m+1, E'}$ on both descriptive and Kripke frames, and Theorem 3.3 soundness, completeness, and all 8 independence countermodels for $B$).

However, **Case II's single-conclusion basis $B_1$ has a concrete blocking definition bug (`B1`)** in the $i_0 = 1, k_0 \ge 1$ regime (covering $\lgc{K4.3}$, $\lgc{K4B}$, $\lgc{K4.3Grz}$, $\lgc{K4.3BC}_k$, etc.): it defines $B_1 := B^\bot$ using Jeřábek's `def:emptyconc` verbatim, which turns every 1-conclusion rule $(\Gamma \ru \psi) \in B$ into a **2-conclusion rule** $(\Gamma \ru \psi, \bot)$, so $B_1$ is not even a set of single-conclusion rules. The fix is completely surgical (~5 lines in §3.2–3.3) and leaves all core machinery intact.

---

## 1. Primary-Source Fidelity Check (`modparami-rev.tex`)

All definitions, citations, and hypotheses were checked directly against `arXiv:1305.4912v2` (`modparami-rev.tex`):
- **`prob:infindep` (ll. 4152–4155) & §4.2 (ll. 3864–3880):** *"Do clx logics have independent bases of admissible rules with infinitely many parameters?"* Standing assumption in `sec:param-cons-relat` (ll. 399–401): $\Par$ is at most countable (bijectively enumerated as $\Par = \{p_n : n \in \omega\}$ with $P_n = \{p_i : i < n\}$ at l. 3865). Both multiple-conclusion and single-conclusion admissible rules are treated throughout §4.2 (`thm:indepbas`, ll. 4082–4087). **Exact match.**
- **Referenced results verified verbatim in `modparami-rev.tex`:**
  - `def:clx` (l. 1075), `def:extcond` & `lem:extcond` (ll. 1667, 1718), `def:clxchar` & `prop:unique` (ll. 1765, 1839), `cor:lattice` (l. 1867).
  - `def:tp` (l. 2456), `def:extrules` (l. 2488), `exm:rules` (l. 2513, including $\boxdot(y \leftrightarrow \Box y)$ simplification at l. 2518), `thm:irrextchar` (l. 2562), `thm:reflextchar` (l. 2615).
  - `lem:reflextkrip` (ll. 2683–2795): verified directly that ll. 2776–2789 (the $u \in S = W \setminus \{w\}\Up$ branch) never use $P^{e_0}$.
  - `lem:funnyfla` (ll. 2813–2929) & `lem:reflextdesc` / `cl:2` (ll. 2937–3016): verified directly that `cl:2` (ll. 2966–3008) uses solely the two $\boxdot$-conjuncts of $U$ (with $C \supseteq \{w\}\Up \iff w \in \boxdot C$), compactness, and refinedness, and never uses $u_0 \model P^{e_0}$.
  - `thm:admext` (l. 3064), `thm:extlocfin` (l. 3131, including descriptive-frame completeness at l. 3150), `thm:clxadmchar` (l. 3214).
  - `def:emptyconc` (l. 3592), `lem:emptyconc` (l. 3598), `thm:scbasislin` (l. 3623), `lem:dpcons` (l. 3691), `def:scsiderule` (l. 3767), `thm:clxadmsc` (l. 3787), `def:extrulesindep` (l. 3910), `lem:indeprulesem` (l. 3924).

---

## 2. Blocking Defect (`B1`)

### `B1` — Case II single-conclusion basis $B_1 := B^\bot$ contains infinitely many **2-conclusion** rules when $i_0 = 1, k_0 \ge 1$ ([`attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L227-L231), [#L242](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L242), [#L253](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L253), [#L257](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L257))

1. **Exact failure:**
   - Section 1 (l. 27) explicitly adopts Jeřábek's notation $\rho^\bot$ verbatim. In `modparami-rev.tex` (`def:emptyconc`, ll. 3592–3596),
     $$(\Gamma \ru \Delta)^\bot := (\Gamma \ru \Delta, \bot), \qquad B^\bot := \{\rho^\bot : \rho \in B\}.$$
   - Section 3.2 (ll. 227–231) defines the single-conclusion basis for consistent linear clx logics as
     $$B_1 := \begin{cases} B^\bot & \text{if } i_0 = 1 \text{ and } k_0 \ge 1,\\ B \setminus \{R_\bot\} & \text{if } i_0 = 0 \text{ or } k_0 = 0. \end{cases}$$
   - When $i_0 = 1$ and $k_0 \ge 1$ (e.g., $\lgc{K4.3}$, $\lgc{K4B}$, $\lgc{K4.3Grz}$, $\lgc{K4.3BC}_k$, $\lgc{K4.3.1}$), only **two** rules in $B$ have empty conclusion ($R^{\I, 0}_0$ and $Q^{\R, 0}_0$), while all infinitely many remaining rules in $B$ ($R^{\I, 0}_{m, e, b}$, $R^{\R, 0}_{m, E, j}$, $R^{\I, 1}_0$, $S^{\I, 1}_{m, e, b}$, $R^{\R, 1}_0$, $R^{\R, 1}_{m, E, j}$) **already have one conclusion** $\psi$.
   - Consequently, for every such rule $\rho = (\Gamma \ru \psi) \in B$, $\rho^\bot = (\Gamma \ru \psi, \bot)$ has **two conclusions** (`|\Delta| = 2`), so $B_1 = B^\bot$ is **not** a set of single-conclusion rules! (Compare Jeřábek's `thm:scbasislin`, ll. 3626–3630, which applies `^\bot` **only** to empty-conclusion $n = 0$ rules and leaves $n = 1$ rules unchanged.)
   - Downstream mismatches in §3.3 stem from the same slip:
     - Step 1 (l. 242): claims *"Since $B_1 \subseteq B^\bot$ (up to $(\bot \ru \bot)$)"* — false in the $i_0 = 0$ or $k_0 = 0$ branch, where $(\Gamma \ru \psi) \in B_1$ does not belong to $B^\bot = \{(\Gamma \ru \psi, \bot), \dots\}$.
     - Step 2 (l. 253): applies `lem:emptyconc` directly to $L + B_1 = L + B^\bot$ without noting why the **single-conclusion** consequence relation generated by $L + B_1$ equals the single-conclusion fragment of the **multiple-conclusion** consequence relation $L + B_1 = L + B^\bot$.
     - Step 3 (l. 257): asserts *"$W^*$ simultaneously establishes independence of $\rho$ in $B$ AND of $\rho^\bot$ in $B_1$"* — inaccurate both when $\rho$ is already a 1-conclusion rule and in the $i_0 = 0$ or $k_0 = 0$ branch where $B_1 = B \setminus \{R_\bot\}$ contains $\rho$, not $\rho^\bot$.
2. **Required fix (surgical, no change to $B$ or any countermodel):**
   - For any rule $\rho = (\Gamma \ru \Delta)$ with $|\Delta| \le 1$, define its single-conclusion version
     $$\rho_{\mathrm{sc}} := \begin{cases} (\Gamma \ru \bot) = \rho^\bot & \text{if } \Delta = \emptyset,\\ \rho & \text{if } |\Delta| = 1, \end{cases}$$
     and uniformly define $B_1 := \{\rho_{\mathrm{sc}} : \rho \in B \setminus \{R_\bot\}\}$ for every consistent linear clx logic (equivalently: replace only $R^{\I, 0}_0$ and $Q^{\R, 0}_0$ by $(R^{\I, 0}_0)^\bot$ and $(Q^{\R, 0}_0)^\bot$ when $i_0 = 1, k_0 \ge 1$, and drop $R_\bot$ when $i_0 = 0$ or $k_0 = 0$).
   - Verify all three steps cleanly for this genuine single-conclusion set $B_1$:
     - **Admissibility:** every $\rho_{\mathrm{sc}} \in B_1$ is either in $B$ or is $\rho^\bot$ for $\rho \in B$, hence $B_1 \subseteq \adm_L$.
     - **Completeness:** for every 1-conclusion rule $\rho = (\Gamma \ru \psi)$, $\rho$ and $\rho^\bot = (\Gamma \ru \psi, \bot)$ are interderivable over $L$ (by weakening and cut with $\bot \vdash_L \psi$), and $(\bot \ru \bot) \in L$, so as multiple-conclusion consequence relations $L + B_1 = L + B^\bot$. Because every rule in $L$ and $B_1$ is single-conclusion, the single-conclusion consequence relation generated by $L + B_1$ coincides with the single-conclusion fragment of the multiple-conclusion consequence relation $L + B_1$ (`modparami-rev.tex` ll. 449–454), which equals the single-conclusion fragment of $L + B = \adm_L$ by `lem:emptyconc`.
     - **Independence:** for every $\rho \in B \setminus \{R_\bot\}$, the nonempty $L$-frame $W^*$ satisfies $W^* \nmodel \bot$, hence $W^* \model \sigma \iff W^* \model \sigma_{\mathrm{sc}}$ for all $\sigma \in B \setminus \{R_\bot\}$, yielding $W^* \model B_1 \setminus \{\rho_{\mathrm{sc}}\}$ and $W^* \nmodel \rho_{\mathrm{sc}}$.

---

## 3. Minor Nits (`N1–N4`)

- **`N1` (Case I, Lemma 2.2(2), [`attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L103)):** *"Let $X \subseteq \{u, v\}$ be the antichain of minimal elements of $\{u, v\}$."* When $u \sim v$ with $u \neq v$ (two distinct points in the same reflexive cluster), both $u$ and $v$ are minimal elements of $\{u, v\}$, so $\{u, v\}$ is not an antichain. Replace with *"pick an antichain $X \subseteq \{u, v\}$ with $X\Up = \{u, v\}\Up$"* (matching Lemma 2.2(5) l. 114 and Jeřábek l. 3964). Note also that if $X = \{u\}$ already has a $\langle *_1, E \rangle$-tp $w \in F_t$ (even $w = u$ when $C_1 = \nr 1$ and $u$ is reflexive), $u, v \in X\Up \subseteq w\up$ still gives $w < u, v$, so the argument is mathematically intact.
- **`N2` (Case II, Theorem 3.3 Step 3 Type 7 l. 286 & Type 8 ll. 292–295):**
  1. The word *"proper"* in *"proper reflexive cluster immediately below $K_{\text{top}}$"* / *"proper reflexive tp"* means **strictly below (disjoint from)** $K_{\text{top}}$ (Jeřábek's `exm:rules`), whereas in `tab:axi` *"proper cluster"* means $|K| \ge 2$ (here $|K| = 1$ is allowed). Replacing *"proper"* by *"strictly below"* avoids any ambiguity.
  2. On l. 294 (*"$\{w_1\}$ does have a proper $\langle \R, E^*_{\text{concl}} \rangle$-tp $K$ in $W^*$"*), when $i_0 = 0$ and $\{e_{\text{other}}\} = E^*_{\text{concl}}$, $\{w_1\}$ already has the internal tp $K = \{w_1\} \subseteq \cls(w_1)$, so the inductive construction may skip adding a tp strictly below $\{w_1\}$ (similarly on l. 295 if $\{e'\} = \{e_{\text{other}}\}$). Theorem 3.2(1) already applies to internal tps $K \subseteq \cls(w_1)$ (independently verified both analytically and in finite-frame tests), so simply drop *"proper"* on ll. 294–295 (writing *"a $\langle \R, E^*_{\text{concl}} \rangle$-tp $K$ in $W^*$ (strictly below or inside $\cls(w_1)$)"*).
- **`N3` (Case II, Theorem 3.3 Step 2 l. 244 & Step 3 Types 1, 3, 4, 8):**
  - On l. 244, clarify that iterating all **$L$ steps** ($j_0 \to j_0+1 \to \cdots \to j_0 + L \equiv j_0 \pmod L$, applying $R^{\R, 0}_{m, E, j}$ for $j = j_0, \dots, j_0 + L - 1 \pmod L$) is what produces the final $\langle \R, E_{j_0} \rangle$-cluster even at $m = 0$ on a general (non-locally-finite) descriptive frame $W$ (where initially only $W \nmodel \gamma^{\R, 0}_{1, E_{j_0}}$ is known). Also add a brief parenthetical note that `lem:indeprulesem`(1) is applied to the $P_{m+1}$-reduct of $W$ (since Jeřábek's §4.2 assumes finite $\Par$).
  - In Step 3 Types 1, 3, 4, explicitly state $F_0 = \emptyset$ (so the first permitted $n = 0$ tp makes $W^* \neq \emptyset$), and in Type 8 mention that $w_1$ carries a fixed valuation of $p_j$ for $j \ge m^* + 1$ (e.g. false; the proof is independent of this choice).
- **`N4` (Section 4, [`attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/attack-3-proof.md#L310)):** Section 4 item 4 lists 12 named linear logics as verified via finite countermodel truncations in `attack-3-verify.py`, whereas `verify_linear_case_II` implements 6 representative finite countermodels (`F_s43bc2`, `F_r1_base`, `F_i1_base`, `F_i1_step`, `F_r0`, `F_q0`) rather than separate countermodel objects for every logic in that list. Align the prose with the exact 6 countermodels checked.

---

## 4. Independent Verification Checks Performed

1. **Author verifier executed verbatim:**
   ```text
   .venv/bin/python -B -W error -u targets/jerabek-1305.4912-infindep-bases/notes/attack-3-verify.py
   ```
   Exit code `0`:
   - `AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'RShift', 'Sub'] augops=['Add', 'BitAnd', 'BitOr'] fconsts=0 open_calls=1 nodes=6211`
   - `THM_3_2_PHI_R1_CHAR_OK n_le_3=12960 n_4=15`
   - `LEM_FUNNYFLA_K4_OK checks=176800`
   - `THM_2_3_NONLINEAR_PACKING_OK lifts=3036 dpcons=88400 countermodels=6`
   - `THM_3_3_LINEAR_4LAYER_OK gamma0=4272 bdy_k0_0=21 bdy_i0_0=672 lift_cyc=44 cex_regimes=6`
   - `ALL_CHECKS_PASSED`
2. **Independent adversarial checks conducted by `audit-1`:**
   - Verified every case of Lemma 2.1, Lemma 2.2 (including Subcase 5a exact-size lifts for exotic finite-drop logics like $\mathrm{clx}_{\{\langle \nr 3, 3\rangle\}}$ and cluster-minimal antichains), and Theorem 2.3 (including $R_{0,\emptyset,0}^\lor \vdash_{\lgc{D4}} (\Box w \ru w)$ with zero substitution of parameter $p_0$, `lem:dpcons`(iv), and non-$\lgc{D4}$ dead-end independence).
   - Verified all linear boundary regimes of $(i_0, k_0, i_1, k_1)$: `Verum` $(1,0,0,0)$, `Triv` $(0,1,0,0)$, `S5` $(0,\infty,0,0)$, `K4B` $(1,\infty,0,0)$, `GL.3` $(1,0,1,0)$, `S4.3` $(0,\infty,0,\infty)$, `K4.3` $(1,\infty,1,\infty)$, `D4.3` $(0,\infty,1,\infty)$, plus exotic finite-cap regimes $(1,0,0,2)$, $(0,1,0,2)$, $(0,2,0,1)$, and $(0,2,1,0)$ (confirming finitariness even when $k_0 = \infty$ or $k_1 = \infty$, and pairwise distinctness across all 9 rule families).
   - Ran additional Python finite-frame adversarial tests:
     - **48,338** exhaustive checks of Theorem 3.2(1) (`Phi^{R,1}` and `tilde_chi^{R,1}`) on all transitive frames $n \le 3$ under the weaker hypothesis $w \model \boxdot y \land \diadot(\boxdot y \land \neg x_0)$ — **0 failures**.
     - Type 8 internal-tp edge case ($i_0 = 0$, $w_1$ reflexive with $\{e_{\text{other}}\} = E^*_{\text{concl}}$ and no strictly-below tp): confirmed $R^{\R, 1}_{m^*, E^*, j^*}$ is still refuted by $w_1$ itself.
     - Type 8 superset-cluster trap ($w_1$ reflexive below a 3-element cluster $K$ realizing $E'_{\text{big}} \supsetneq E^*_{\text{forb}}$): confirmed $K$ neither acts as a $\langle \R, E^*_{\text{forb}} \rangle$-tp of $\{w_1\}$ nor triggers $\alpha_2(E_j)$ for $m > m^*$ with $\pi_{m^*+1}(E_j) = E^*_{\text{forb}}$.
