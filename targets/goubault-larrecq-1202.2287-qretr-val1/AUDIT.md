# Blind Adversarial Audit: `goubault-larrecq-1202.2287-qretr-val1`

**Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1202.2287v2`)  
**Verdict:** **`PASS`**

---

## 1. Primary-Source Statement & Definitions Verification

Fetched `https://arxiv.org/e-print/1202.2287` (`qrb-lmcs-5.tex`, 3,241 lines; *LMCS* **8**(1:14):1–33, 2012, `doi:10.2168/LMCS-8(1:14)2012`) and verified verbatim:

- **Open Problem (2) (`qrb-lmcs-5.tex:3201–3206`):** Matches `TARGET.md` word-for-word:
  > If $Y$ is a quasi-retract of $X$, $X$ is stably compact, and $Y$ is $T_0$, then is $\mathbf{V}_{1\;wk}(Y)$ a quasi-retract of $\mathbf{V}_{1\;wk}(X)$? This would be the analog of Theorem 6.5, only with quasi-retractions instead of quasi-projections.
- **Definitions & cited internal results verified against `qrb-lmcs-5.tex`:**
  - Definition 4.1 (`\label{defn:qretr}`, `qrb-lmcs-5.tex:1150`): $r : X \to Y$ is a quasi-retraction with matching quasi-section $\varsigma : Y \to \mathcal{Q}_{\mathcal{V}}(X)$ iff both are continuous and $\mathcal{Q}r(\varsigma(y)) = {\uparrow}y$ for all $y \in Y$.
  - Lemma 4.2 (`\label{lemma:qretr:surj}`, `qrb-lmcs-5.tex:1196`): for $T_0$ space $Y$, every $y \in Y$ admits $x \in \varsigma(y)$ with $r(x) = y$.
  - Proposition 4.7 (`\label{prop:qretr:scomp}`, `qrb-lmcs-5.tex:1307`): a $T_0$ quasi-retract $Y$ of a stably compact space $X$ is stably compact.
  - Lemma 4.10 (`\label{lemma:qproj:unique}`, `qrb-lmcs-5.tex:1548`): quasi-projections $\iff$ proper surjective maps, with unique $\varsigma(y) = r^{-1}({\uparrow}y)$.
  - Lemma 6.1 (`\label{lemma:Vf:dagger}`, `qrb-lmcs-5.tex:2548`): for proper surjective $r$ between stably compact spaces, $\mathbf{V}_{1\;wk}(r)(\mu)^\dagger(Q) = \mu^\dagger(r^{-1}(Q))$.
  - Proposition 6.4 (`\label{prop:qretr:surj}`, `qrb-lmcs-5.tex:2666`) and Theorem 6.5 (`\label{thm:qretr:V}`, `qrb-lmcs-5.tex:2767`): the quasi-projection predecessor theorem that Open Problem (2) asks to generalize.
  - Notation $\mathbf{V}_{1\;wk}(Z)$, $\nu^\dagger(Q)$, $\langle Q \geq a \rangle$, $\varsigma^\dagger(R)$, and $\mathcal{Q}_{\mathcal{V}}(Z)$ all match `qrb-lmcs-5.tex` exactly without quantifier drift or weakened hypotheses.

---

## 2. Adversarial Step-by-Step Proof Audit (`PROOF.md`)

1. **Empty-space edge case (`PROOF.md:20`):** If $Y = \emptyset$, no $\nu : \mathcal{O}(\emptyset) \to [0,1]$ satisfies $\nu(\emptyset) = 0$ and $\nu(\emptyset) = 1$, so $\mathbf{V}_{1\;wk}(Y) = \emptyset$, and the empty map $\emptyset \to \mathcal{Q}_{\mathcal{V}}(\mathbf{V}_{1\;wk}(X))$ is vacuously a continuous quasi-section for $\mathbf{V}_{1\;wk}(r)$. Sound.
2. **Kleisli extension $\varsigma^\dagger(R) \in \mathcal{Q}(X)$ (`PROOF.md:14`):** Self-contained check of non-emptiness, saturation, and compactness via $\varsigma^{-1}(\Box \bigcup \mathcal{C}_y)$ and compactness of $R$. Sound.
3. **Helper Lemma (`PROOF.md:27–38`):** Closedness of $\langle Q \geq a \rangle$ in $\mathbf{V}_{1\;wk}(X)^{\mathrm{patch}}$ and compact saturation in $\mathbf{V}_{1\;wk}(X)$. Both cited from `qrb-lmcs-5.tex:2538–2545` (`[Gou10, Prop. 6.8]`) and proved self-containedly via $\mathbf{V}_{1\;wk}(X) \cong \mathcal{M}_1^\uparrow(X^{\mathrm{patch}})$ (`[AMJK04, Thms. 31 & 36]`), closedness of ${\downarrow}(X \setminus W)$ in the compact pospace $(X^{\mathrm{patch}}, \leq)$ giving $Q \subseteq U = X \setminus {\downarrow}(X \setminus W) \subseteq W$ with $U \in \mathcal{O}(X)$, outer regularity of Radon measures, and Urysohn's lemma on compact Hausdorff $X^{\mathrm{patch}}$. Checked for hidden assumptions: none; $\mu^\dagger(Q) = \tilde{\mu}(Q)$ is exact and vague-USC. Sound.
4. **Claim 1: $A(\nu) = B(\nu) = C(\nu)$ (`PROOF.md:49–65`):**
   - $A(\nu) \subseteq B(\nu)$: immediate from $V \subseteq R \implies \nu^\dagger(R) \geq \nu(V)$.
   - $B(\nu) \subseteq C(\nu)$: handles $W = \varsigma^{-1}(\Box U) = \emptyset$ explicitly; for $W \neq \emptyset$, uses local compactness of stably compact $Y$ (Prop. 4.7) to write $W = \bigcup^\uparrow \{\mathrm{int}(R) \mid R \in \mathcal{Q}(Y),\, R \subseteq W\}$, applies Scott-continuity of $\nu$ and $\varsigma^\dagger(R) \subseteq U$ to get $\mu(U) \geq \mu^\dagger(\varsigma^\dagger(R)) \geq \nu(\mathrm{int}(R))$, then takes $\sup$. Sound.
   - $C(\nu) \subseteq A(\nu)$: $\varsigma^\dagger(R) \subseteq U \implies R \subseteq \varsigma^{-1}(\Box U)$, then $\inf$ over $U \supseteq \varsigma^\dagger(R)$. Sound.
5. **Claim 2: Preimage $\mu \in \widehat{\varsigma}(\nu)$ with $\mathbf{V}_{1\;wk}(r)(\mu) = \nu$ (`PROOF.md:71–116`):**
   - Key insight generalizing Prop. 6.4 (`qrb-lmcs-5.tex:2681–2763`): $C = [X \to \overline{\mathbb{R}}_+]$ is a continuous lattice (hence topological cone) because $X$ is stably compact (locally compact); $h_*(Q) = \min_{x \in Q} h(x)$ is attained by compactness of $Q$; $h \mapsto h_* \circ \varsigma$ is Scott-continuous, positive-homogeneous, and superadditive, making $q(h) := \int_Y h_*(\varsigma(y))\,d\nu$ Scott-continuous and superlinear.
   - $p(h) := \inf\{\int_Y h'\,d\nu \mid h' \in [Y \to \overline{\mathbb{R}}_+],\, h \leq h' \circ r\}$ is sublinear (handles $a = 0$ and $+\infty$ cases explicitly).
   - **Critical check ($q \leq p$ without quasi-projection axiom):** Uses ONLY Lemma 4.2 ($T_0$-ness of $Y$ gives $x \in \varsigma(y)$ with $r(x) = y$), giving $h_*(\varsigma(y)) \leq h(x) \leq h'(r(x)) = h'(y)$ for every $y \in Y$. Does NOT use $x \in \varsigma(r(x))$. Sound.
   - Keimel's Sandwich Theorem (`[Kei06, Thm. 8.2]`, cited in `qrb-lmcs-5.tex:2660–2665`) yields Scott-continuous linear $\Lambda : C \to \overline{\mathbb{R}}_+$ with $q \leq \Lambda \leq p$.
   - $\mu(U) := \Lambda(\chi_U)$ is checked directly for strictness, monotonicity, modularity, and Scott-continuity.
   - **Critical check (Step 5 pushforward):** For $V \in \mathcal{O}(Y)$, $(\chi_{r^{-1}(V)})_*(\varsigma(y)) = 1 \iff \varsigma(y) \subseteq r^{-1}(V) \iff \mathcal{Q}r(\varsigma(y)) \subseteq V \iff {\uparrow}y \subseteq V \iff y \in V$ (uses upward-closedness of $V$ and $\mathcal{Q}r(\varsigma(y)) = {\uparrow}y$; does NOT need $\varsigma(y) = r^{-1}({\uparrow}y)$). Combined with $h' = \chi_V$ in $p$, this squeezes $\nu(V) = q(\chi_{r^{-1}(V)}) \leq \mu(r^{-1}(V)) \leq p(\chi_{r^{-1}(V)}) \leq \nu(V)$, giving $\mathbf{V}_{1\;wk}(r)(\mu) = \nu$ and (for $V = Y$) $\mu(X) = 1$.
   - **Critical check (Step 6 membership in $\widehat{\varsigma}(\nu)$):** $(\chi_U)_* \circ \varsigma = \chi_{\varsigma^{-1}(\Box U)}$ yields $\mu(U) \geq q(\chi_U) = \nu(\varsigma^{-1}(\Box U))$, hence $\mu \in C(\nu) = \widehat{\varsigma}(\nu)$. Completely airtight.
6. **Claim 3 (`PROOF.md:118–123`):** $\widehat{\varsigma}(\nu) \neq \emptyset$ by Claim 2; $\widehat{\varsigma}(\nu) = A(\nu) = \bigcap_{R \in \mathcal{Q}(Y)} \langle \varsigma^\dagger(R) \geq \nu^\dagger(R) \rangle$ is saturated and closed in the compact Hausdorff space $\mathbf{V}_{1\;wk}(X)^{\mathrm{patch}}$ by the Helper Lemma, hence compact saturated in $\mathbf{V}_{1\;wk}(X)$. Sound.
7. **Claim 4 (`PROOF.md:127–135`):** $\supseteq$ from Claim 2 ($\mathbf{V}_{1\;wk}(r)(\mu) = \nu$); $\subseteq$ from taking $U = r^{-1}(V)$ in $C(\nu)$ and $\varsigma^{-1}(\Box r^{-1}(V)) = V$. Sound.
8. **Claim 5: Continuity of $\widehat{\varsigma}$ (`PROOF.md:139–156`):**
   - Handles $\mathcal{U} = \mathbf{V}_{1\;wk}(X)$ separately; for $\mathcal{U} \subsetneq \mathbf{V}_{1\;wk}(X)$ and $\nu \in \widehat{\varsigma}^{-1}(\Box \mathcal{U})$, sets $I_\nu = \{(V, R, a) \mid V \in \mathcal{O}(Y),\, R \in \mathcal{Q}(Y),\, V \subseteq R,\, 0 \leq a < \nu(V)\}$.
   - Verifies $I_\nu \neq \emptyset$ via $(Y, Y, 0)$ (valid since $Y$ is stably compact, hence $Y \in \mathcal{Q}(Y)$ when $Y \neq \emptyset$) and $\widehat{\varsigma}(\nu) = B(\nu) = \bigcap_{(V, R, a) \in I_\nu} \langle \varsigma^\dagger(R) \geq a \rangle$ (handling $\nu(V) = 0$ cleanly).
   - Patch-compactness of $K = \mathbf{V}_{1\;wk}(X) \setminus \mathcal{U}$ and patch-closedness of $\langle \varsigma^\dagger(R) \geq a \rangle$ (Helper Lemma) yield a finite subcover $(V_1, R_1, a_1), \dots, (V_n, R_n, a_n) \in I_\nu$ with $\bigcap_{k=1}^n \langle \varsigma^\dagger(R_k) \geq a_k \rangle \subseteq \mathcal{U}$.
   - Setting $\mathcal{W} := \bigcap_{k=1}^n [V_k > a_k]$ gives a weakly open neighborhood of $\nu$ with $\mathcal{W} \subseteq \widehat{\varsigma}^{-1}(\Box \mathcal{U})$, because any $\nu' \in \mathcal{W}$ and $\mu \in B(\nu')$ satisfy $\mu^\dagger(\varsigma^\dagger(R_k)) \geq \nu'(V_k) > a_k$. Completely airtight.
9. **Section 6 Remarks (`PROOF.md:162–168`):** Both special-case recoveries (retractions and Theorem 6.5 quasi-projections), the non-proper example on $[0,1]_{\mathrm{Scott}} \to \mathbb{S}$, and the counterexample showing why $C(\nu)$ cannot directly replace $B(\nu)$ in Claim 5 ($\delta_{1/2 + 1/n} \to \delta_{1/2}$ in the patch topology) are all mathematically correct.

---

## 3. Computational & Independent Verification

1. **Target `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/goubault-larrecq-1202.2287-qretr-val1/verify.py`
   - Result: Exit `0`, stdout `ALL_CHECKS_PASSED`.
   - Inspected all 575 lines of `verify.py`: exact `fractions.Fraction` arithmetic throughout (zero floats); tests finite stably compact posets (including non-proper non-retraction quasi-retractions), `A(nu) = B(nu) = C(nu)`, preimage existence via exact rational simplex LP / pushforward, quasi-section identity, Claim 5 finite subcover & continuity witnesses, special-case recovery, and the non-proper $[0,1]_{\mathrm{Scott}} \to \mathbb{S}$ example.
2. **Independent zero-shared-code check (`/tmp/audit2_goubault_check.py`):**
   - Command: `.venv/bin/python -B -W error -u /tmp/audit2_goubault_check.py`
   - Result: Exit `0`:
     - `[EXHAUSTIVE FINITE QRETRS] total=30 strict_non_qp_non_retr=6 tested=16 claim5_nonbasic_witnesses=55 PASS` — independently enumerated all monotone maps $r$ and continuous quasi-sections $\varsigma$ from the 4-element poset $\{0 < 1, 0 < 2, 0 < 3\}$ onto the 3-element fork $\{0 < 1, 0 < 2\}$, isolated all 6 strict quasi-retractions that are neither quasi-projections nor retractions, verified $A(\nu) = B(\nu) = C(\nu)$, Lemma 4.2 preimage pushforward, $\mathcal{Q}(\mathbf{V}_{1\;wk}(r))(\widehat{\varsigma}(\nu)) = {\uparrow}\nu$, and 55 explicit Claim 5 finite-subcover witnesses on a non-basic union open $[U_1 > 1/3] \cup [U_2 > 1/3]$.
     - `[CONTINUOUS NON-QP NON-RETR [0,1]_Scott x {0,1,2}] inside=3 outside=3 PASS` — independently verified an infinite continuous non-quasi-projection, non-retraction quasi-retraction $X = [0,1]_{\mathrm{Scott}} \times \{0,1,2\}_{\mathrm{disc}} \to Y = [0,1]_{\mathrm{Scott}}$ ($r(x,0) = \min(2x,1)$, $r(x,1) = r(x,2) = x$, $\varsigma(y) = ([y/2, 1]\times\{0\}) \cup ([y,1]\times\{1\})$) with the non-atomic Lebesgue valuation $\nu = \lambda$, verifying exact pushforward preimages $\mu_\alpha$, exact equivalence $A(\lambda) = B(\lambda) = C(\lambda)$ across 6 continuous/atomic valuations (3 inside, 3 outside including one with mass on excluded branch 2 whose pushforward equals $\lambda$), and $\mathbf{V}_{1\;wk}(r)(\mu) \geq \lambda$ on all members of $\widehat{\varsigma}(\lambda)$.

---

## 4. Minor Non-Blocking Notes

- `PROOF.md:83` mentions `[Heckmann, Theorem 7.1(3)]` inline alongside `[Tix95, Satz 4.4]` and a direct Choquet-integral justification, while the short bottom `References` section (`PROOF.md:170–177`) lists `[AMJK04]`, `[Gou10]`, `[Kei06]`, and `[Tix95]` without repeating Heckmann. Non-blocking because `[Tix95, Satz 4.4]` is listed and the claim is standard/self-contained.
- `verify.py:345` uses `nus[len(nus) // 2]` purely as an integer index into a list of rational valuations (exact arithmetic is preserved everywhere).

---

## 5. Verdict

**`PASS`** — The statement matches Open Problem (2) of Goubault-Larrecq (*LMCS* **8**(1:14), 2012, `arXiv:1202.2287v2`, `qrb-lmcs-5.tex:3201–3206`) verbatim, the proof in `PROOF.md` is complete, rigorous, and gap-free across all hypotheses and edge cases, and both `verify.py` and independent zero-shared-code checks pass cleanly.
