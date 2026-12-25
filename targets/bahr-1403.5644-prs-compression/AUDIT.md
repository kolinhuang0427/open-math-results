# Blind Adversarial Audit: `bahr-1403.5644-prs-compression`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Pass 1 Verdict:** `NEEDS_FIX` (3 blocking bugs + 3 minor polish items)
- **Pass 2 Verdict:** **`PASS`**

---

## Executive Summary

**Pass 2 Verdict: `PASS`.** All three blocking bugs and all three minor polish items identified in Pass 1 have been cleanly and rigorously resolved in `PROOF.md` and `verify.py`, introducing no new flaws or hidden assumptions. The proof establishes the **Generalized Compression Lemma for Strong $p$-Convergence** ($s \twoheadrightarrow_p t \implies s \to_p^{\le \omega} t$) for every **left-linear, left-finite TRS** over a countable signature with finite arities and all partial terms $s, t \in \mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$, answering **NO** to Patrick Bahr's open question in *LMCS* **10**(2:6)2014, §6.3, p. 49 (immediately after Theorem 6.15), together with clean extensions of **Corollary 6.17** (`cor:prsMrsEq`) and **Proposition 6.8** (`prop:comprPerpRed`).

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from *LMCS* (`/tmp/bahr_lmcs2014.pdf`, `https://lmcs.episciences.org/751/pdf`, 52 pp., *LMCS* **10**(2:6)2014, pp. 1–52, `doi:10.2168/LMCS-10(2:6)2014`, CC-BY-ND 2.0 on p. 52):

1. **Exact Open Problem (§6.3, p. 49, right after Theorem 6.15):**
   > *"We do not know whether full orthogonality is essential for the Compression Lemma."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions:**
   - Signature $\Sigma$ countable, finite arities $\mathrm{rank}(f) \in \mathbb{N}$ (§1.4, p. 4); rules $l \to r$ with $l \in \mathcal{T}^\infty(\Sigma, \mathcal{V}) \setminus \mathcal{V}$, $r \in \mathcal{T}^\infty(\Sigma, \mathcal{V})$, $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, left-finite = finite $l$, left-linear = linear $l$ (§1.5, pp. 5–6).
   - Strong $p$-continuity / strong $p$-convergence (Def. 3.2, p. 11) and Lemma 3.11 (p. 16): exact match.
   - Destructiveness & fragility (Definition 6.1 & Fact 6.2, pp. 42–43): $S : s \twoheadrightarrow_p \bot$ is *destructive* iff $\varepsilon$ is volatile in $S$, equivalently iff $S$ is **open** and ends in $\bot$ (distinct from closed collapsing reductions such as $f(\bot) \to_\varepsilon^1 \bot$). Pass-2 `PROOF.md` matches Definition 6.1 / Fact 6.2 verbatim.

---

## 2. Pass-2 Resolution of All Pass-1 Findings

### Blocking Fixes (All Verified Airtight)

1. **Blocking 1 — Partial terms collapsing finitely to $\bot$ in Lemma 2 Case A & Main Theorem Case 3 Case A (`PROOF.md` lines 124–131, 152–154):**
   - **Subcase A2** ($S_{2, p}$ has a root step): Now emits $w^{(d)}|_p \to^+ w'_p$ ending with a root step at $p$ (verified in both finite and length-$\omega$ branches of Lemma 1), drops $p$ from $F_{d+1}$ whenever $w'_p = \bot$, and keeps $p$ otherwise—preserving the round invariant that every $p \in F_d$ with $|p| < d$ satisfies $w^{(d)}(p) \neq \bot$.
   - **Subcase A3** ($S_{2, p}$ has no root steps, so $t_p = \bot$): Now explicitly splits on whether $S_{1, p} : w^{(d)}|_p \to_p^{\le \omega} \bot$ is **finite** (emit all of $S_{1, p}$, reaching $w'_p = \bot$, and drop $p$ from $F_{d+1}$) vs. **length $\omega$** (necessarily infinitely many root steps since $\bot$ has no redexes; emit finite prefix up to and including its first root step reaching $w'_p \neq \bot$, and keep $p$ with $(S'_{1, p}, \varepsilon : \bot \to_p^0 \bot)$). Both finite-emission and infinite-emission convergence cases verified completely.
2. **Blocking 2 — Corollary 2 / Proposition 6.8 (`PROOF.md` lines 166–167):**
   - Statement now uses Bahr's exact Definition 6.1 / Fact 6.2 (open $S : s \to_p^\lambda \bot$, $\varepsilon$ volatile in $S$).
   - Proof introduces a fresh constant $c_\bot \notin \Sigma$, forms $\mathcal{R}' = (\Sigma \uplus \{c_\bot\}, R)$ (still left-linear, left-finite, countable signature of finite arities) and total term $s^*$ replacing $\bot \mapsto c_\bot$. Replaying $(\pi_\iota, \rho_\iota)_{\iota < \lambda}$ yields $S^* : s^* \to_p^\lambda \bot$ in $\mathcal{R}'$ by transfinite induction maintaining $t_\iota \le_\bot t^*_\iota$ (preserving left-linear redex applicability at successor steps, $\liminf$ monotonicity at limit steps $\nu < \lambda$, and volatility of $\varepsilon$ at $\lambda$). The Main Theorem in $\mathcal{R}'$ gives $T^* : s^* \to_p^{\le \omega} \bot$; Fact (2) rules out finite length because $s^*$ is total in $\Sigma \uplus \{c_\bot\}$; and the term homomorphism $h : c_\bot \mapsto \bot$ projects $T^* : s^* \to_p^\omega \bot$ step-by-step at the exact same positions to an open destructive reduction $T : s \to_p^\omega \bot$ in $\mathcal{R}$. Verified airtight.
3. **Blocking 3 — Fact (5) Restriction observation (`PROOF.md` lines 32–42):**
   - Fixed both the $\iota = \theta(\xi)$ typo and the limit-gap omission for $\lambda > \omega$ by proving the $\liminf$ equivalence directly via transfinite induction on $\iota \in [\iota_0, \mu)$ ($\iota_0 = \theta(\xi_0) \in I_j$): covering $\iota \in I_j$ ($\iota = \theta(\xi)$ with $\xi \in [\xi_0, \lambda)$), non-$I_j$ successors $\iota = \delta + 1$ ($\delta \ge \iota_0$, using IH $c_\delta(j \cdot q) = t_\delta(j \cdot q) = h \implies \pi_\delta \not\le j \cdot q$), and non-$I_j$ limits $\iota \in (\iota_0, \mu)$ (via strong $p$-continuity $t_\iota = \liminf_{\delta \to \iota} c_\delta$), plus constancy of $t_\iota|_j$ across any $I_j$-free interval. Verified airtight for all limit ordinals $\lambda \le \alpha_j$, including uncountable ordinals.

### Minor Polish Fixes (All Applied & Verified)

1. Published *LMCS* **10**(2:6)2014 numbering cited throughout (**Theorem 6.15**, **Theorem 4.12**, **Corollary 6.17**, **Proposition 6.8**).
2. Lemma 1 Case 1 ($\liminf \le_\bot u$, lines 103 & 105) now states explicitly that $M_0 \ge N$ satisfies $c_i(p) = t(p) \neq \bot$ for all $i \ge M_0$ and all strict prefixes $p < y'$ (ensuring $y' \in \mathrm{Pos}(s_i)$ and $\pi_i \not< y'$).
3. `verify.py` now includes `verify_test_10_partial_collapse_and_cbot()` (`T10_PARTIAL_COLLAPSE_AND_CBOT_OK`, lines 511–548) covering closed collapsing $f(\bot) \to_\varepsilon^1 \bot$, Subcase A2 reaching $\bot$ on $g(f(\bot)) \to_\varepsilon f(\bot) \to_\varepsilon \bot$, and the $c_\bot$-homomorphism lift on $\{f(x) \to x,\ f(x) \to f(x)\}$.

---

## 3. Complete Proof Audit Summary

- **Preliminaries & Facts (1)–(5):** Verified sound, including Fact (4) and Fact (5) for arbitrary (including uncountable) ordinals.
- **Lemma 1 (Single-step pushback across $\le \omega$):** Verified sound for overlapping, collapsing ($r = x$, $V_x = \{\varepsilon\}$), erasing ($V_x = \emptyset$, $\beta < \omega$), duplicating, and right-infinite rules ($|V_x| = \aleph_0$, finite depth-plus-index slices under $\kappa(i, \xi) = (i + |\xi|, i, \xi)$).
- **Lemma 2 ($\omega + \omega$ compression via round-by-round frontier):** Verified sound in all branches (Case A Subcases A1/A2/A3, Case B, finite and infinite output lengths).
- **Main Theorem (Transfinite induction on $\alpha$):** Verified sound across $\alpha \le \omega$, successor $\alpha = \beta + 1$, and limit $\alpha > \omega$ (including uncountable cofinality $\mathrm{cf}(\alpha) > \omega$, since only the least root step $\gamma < \beta_p \le \alpha$ in Case A and unique greatest root step $\gamma < \beta_p \le \alpha$ in Case B are ever selected).
- **Corollaries 1 & 2 (Corollary 6.17 & Proposition 6.8 extensions):** Both verified sound.

---

## 4. Computational Verification

### 4.1 Author's Verifier (`verify.py`, Pass 2)
```text
$ .venv/bin/python -B -W error -u targets/bahr-1403.5644-prs-compression/verify.py
AST_CLEAN lines=590
T1_OVERLAPPING_NON_WO_OK
T2_OVERLAPPING_DUPLICATING_OK
T3_WO_COLLAPSING_OK
T4_COLLAPSING_DESTRUCTIVE_OK
T5_COLLAPSING_DEPTHS_FW_OK
T6_ERASING_FINITE_OK
T7_INFINITE_RHS_DOVETAIL_OK
T8_OMEGA_SQ_DESTRUCTIVE_OK
T9_NEGATIVE_CONTROLS_OK
T10_PARTIAL_COLLAPSE_AND_CBOT_OK
ALL_CHECKS_PASSED
```
- Exit code: `0`, zero floats/divisions, AST-clean (`590` lines).

### 4.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_bahr.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_bahr.py
INDEPENDENT_BAHR_AUDIT_DONE partial_collapse_cex=True c_bot_fix_ok=True limit_gap_cex=True pushback_ok=True elapsed=0.00s
```
- Exit code: `0`. Independently verified the partial-collapse edge case, the $c_\bot$-homomorphism construction, the $\lambda = \omega \cdot 2$ limit-gap structure in Fact (5), and Lemma 1 pushback on overlapping/collapsing/duplicating partial terms.

---

## 5. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-4`.
