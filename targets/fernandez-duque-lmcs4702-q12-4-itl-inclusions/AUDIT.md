# Blind Independent Audit — `fernandez-duque-lmcs4702-q12-4-itl-inclusions`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T16:24:42Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *LMCS* VoR PDF, and *LMCS*/Crossref metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/fernandez-duque-lmcs4702-q12-4-itl-inclusions/` (`owner: audit-4`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Logical Methods in Computer Science* Version of Record PDF (downloaded from `https://lmcs.episciences.org/4702/pdf`, 35 pages, SHA-256 `ccb2265f8357b31b67d66f75672999bd87c635a538c431f5ff6e7e1614f7addb`), the *LMCS* landing page `https://lmcs.episciences.org/4702` (`HTTP/2 200`), and Crossref `10.23638/LMCS-14(3:3)2018`:

- **Citation & metadata:** David Fernández-Duque (Department of Mathematics, Ghent University, Belgium), *"The intuitionistic temporal logic of dynamical systems"*, *Logical Methods in Computer Science* **14**(3:3) (2018), pp. 1–35, DOI `10.23638/LMCS-14(3:3)2018`, arXiv `1611.06929v7` (linked directly from the *LMCS* landing page). Exact match in `TARGET.md`.
- **Exact dates:** VoR PDF p. 1 header reads `Submitted Apr. 24, 2017` and `Published Jul. 20, 2018` (*LMCS* landing page also records `Accepted on: July 11, 2018`, `Submitted on: April 24, 2017`, `Published on: July 20, 2018`; Crossref `published`: `2018-07-20`). Exact match in `TARGET.md`.
- **Exact license colophon & no paywalled extension:** VoR PDF p. 35 colophon verbatim reads: `This work is licensed under the Creative Commons Attribution License. To view a copy of this license, visit https://creativecommons.org/licenses/by/4.0/` (`CC BY 4.0`). *LMCS* is the final peer-reviewed diamond OA journal VoR; Crossref confirms zero paywalled journal extension.
- **Exact definitions (PDF pp. 6–11, 27–33):**
  - Languages $\mathcal{L}^\mathrm{I}$ and $\mathcal{L}^\mathrm{I}_\diamond = \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \forall\}$ (p. 6, Table 1 p. 11); $\exists$-elimination $\llbracket \exists \phi \rrbracket = \llbracket \sim \forall \sim \phi \rrbracket$ (Lemma 3.7, p. 8).
  - Dynamical topological models (Definition 3.1, p. 7), validity (Definition 3.3, p. 7), Alexandroff / expanding frames $\mathrm{ITL}^e, \mathrm{ITL}^e_\diamond$ (Definition 2.3 & Lemma 2.5 p. 6; §4 p. 10), Poincaré recurrent systems $\mathrm{ITL}^r, \mathrm{ITL}^r_\diamond$ (§11.2 p. 30), and minimal systems $\mathrm{ITL}^m, \mathrm{ITL}^m_\diamond$ (Definition 11.1 & Proposition 11.3, pp. 27–28). All verified exact.
- **Verbatim Question 12.4 (Section 12, p. 32):** Verified character-for-character against PDF p. 32:
  > *Only the following questions are left open by this analysis:*
  >
  > ***Question 12.4.** Do the inclusions $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$ or $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$ hold?*
  >
  > *Other than Question 12.4, Figure 9 is complete (in the sense that all inclusions are shown), and remains complete if we replace the logics by the respective $\mathcal{L}^\mathrm{I}_\diamond$ fragments.*

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### Part 1: $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$ (and hence $\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$)
1. **Validity of $\varphi_{3.6} := \forall(\sim p \lor \diamond p) \Rightarrow (\sim \diamond p \lor \diamond p)$ in $\mathrm{ITL}^e_\diamond$ (§2.1):** Matches Example 3.6 (p. 8); self-contained proof over arbitrary Alexandroff models $(|A|, \mathcal{D}_\preceq, f_A)$ verified airtight ($\varphi_{3.6} \in \mathcal{L}^\mathrm{I}_\diamond \subseteq \mathcal{L}^\mathrm{I}$).
2. **Countermodel $(X, f_X)$ (§2.2, Claims 2.1–2.3):**
   - **Claim 2.1:** $|X| = \{(0, 0)\} \cup \{p_{k, j} : k \ge 1, 0 \le j < 2k\} \subset \mathbb{R}^2$ with $\ell_\infty$ subspace topology. All points are pairwise distinct, and every $p_{k, j}$ is isolated with exact $\ell_\infty$-gap $\ge \frac{1}{k(k+1)}$ (checked both $k' > k$ and $k' < k$, opposite-$y$, same-$y$, and origin). Airtight.
   - **Claim 2.2:** $f_X(0, 0) = (0, 0)$, $f_X(p_{k, j}) = p_{k, (j+1) \bmod 2k}$ is a bijection; both $f_X$ and $f_X^{-1}$ satisfy $\|f_X^{\pm 1}(z)\|_\infty \le 2\|z\|_\infty$ across all cases (including $k = 1$ and $j \in \{0, k, k+1, 2k-1\}$), giving continuity at $(0, 0)$ and hence a homeomorphism. Every point is periodic ($2k \ge 2$ on cycles, $1$ at $(0, 0)$), so $X$ is Poincaré recurrent, and $\pi(\{(0, 0)\}) = 1/2$, $\pi(\{p_{k, j}\}) = \frac{1}{k \cdot 2^{k+2}}$ is an invariant strictly-positive probability measure (Definition 11.11, p. 29). Airtight.
   - **Claim 2.3:** With open $U = \{p_{k, k} = (1, 1/k) : k \ge 1\}$: $\llbracket \diamond p \rrbracket^X = |X| \setminus \{(0, 0)\}$; $B_{1/2}(0, 0) \cap U = \emptyset \implies (0, 0) \in \llbracket \sim p \rrbracket^X \implies \llbracket \forall(\sim p \lor \diamond p) \rrbracket^X = |X|$; $p_{k, 0} = (0, 1/k) \to (0, 0) \implies \llbracket \sim \diamond p \rrbracket^X = \{(0, 0)\}^\circ = \emptyset$; hence $(0, 0) \notin \llbracket \varphi_{3.6} \rrbracket^X = |X| \setminus \{(0, 0)\}$. Airtight.

### Part 2: $\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$ (and hence $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$)
1. **Lemma 3.1 ($\exists$-elimination):** Follows directly from Lemma 3.7 (p. 8) in all dynamical models. Airtight.
2. **Lemma 3.2 (Minimal $\Box$-Dichotomy, Local Fixed-Point, Density):**
   - Part 1: If $V = \llbracket \Box \alpha \rrbracket^X \neq \emptyset$ and $x \in \bigcap_{n < \omega} f_X^{-n}(U)$, minimality (Prop. 11.3) gives $m < \omega$ with $f_X^m(x) \in V$; the finite open intersection $N = f_X^{-m}(V) \cap \bigcap_{0 \le n < m} f_X^{-n}(U)$ contains $x$ and lies inside $\bigcap_{n < \omega} f_X^{-n}(U)$, forcing $x \in V$. Uses only continuity of $f_X$ and minimality (no Hausdorff/compactness/open-map assumptions).
   - Part 2: $V = U \cap f_X^{-1}(V)$ and $f_X(V) \subseteq V$ hold both when $V = \emptyset$ and when $V \neq \emptyset$ (via Part 1).
   - Part 3: For $V \neq \emptyset$, $f_X(\overline{V}) \subseteq \overline{f_X(V)} \subseteq \overline{V}$, so minimality (Def. 11.1) gives $\overline{V} = |X|$. Airtight.
3. **Lemma 3.3 ($\Box$-extended finite $\Sigma$-quasimodel $Q = X/\Sigma$):**
   - Verified every cited lemma of Sections 5 and 7–10 (Def. 5.1, Lemma 5.2, Lemmas 7.4/7.6/7.9, Lemmas 8.2/8.4/8.5, Lemmas 9.2/9.4/9.6/9.7/9.10/9.12, Lemmas 10.1/10.2, Props. 10.3/10.4) directly against PDF pp. 12–26.
   - Continuity of $\ell_X$ holds for $\Box \psi \in \Sigma$ because $\llbracket \Box \psi \rrbracket^X$ is open; extended sensibility clause (4) for $(x, f_X(x))$ holds by **Lemma 3.2(2)** (bypassing Example 5.4's non-minimal obstruction); every step of $M_\Sigma$, $I_\Sigma$, $\chi^*$, and $\chi_0^* = \chi^* \upharpoonright I_\Sigma$ depends only on finite $\Sigma$, continuity/honesty of $\ell_X$, continuity of $f_X$, and the abstract binary sensibility predicate.
   - Forward confluence of $S_Q$ and openness of $|Q| = I_\Sigma \cap \mathrm{dom}(\chi^*)$ in $M_\Sigma$ (making $Q$ a finite $\Sigma$-labelled space) verified exact. Airtight.
4. **Lemma 3.4 (Maximal-type leaf $m_{\max}$, universal reachability, witness loops):**
   - $\Phi_{\max}$ $\subseteq$-maximal in $\{\ell_X(z) : z \in |X|\}$ gives nonempty open $W_1 = \bigcap_{\psi \in \Phi_{\max}} \llbracket \psi \rrbracket^X$ with constant type $\Phi_{\max}$ (Part 1), zero implication defects $\partial \Phi_{\max} = \emptyset$, single-node leaf $m_{\max} = \begin{bmatrix}\Phi_{\max}\\\emptyset\end{bmatrix} \in |Q|$ with $\downarrow_Q m_{\max} = \{m_{\max}\}$ and $W_1 \subseteq \chi_0^*(m_{\max})$ (Part 2).
   - Leaf collapse (Part 3): any $v \in |Q|$ with $v \chi_0^* z \in W_1$ has every subtree $v[u] \in (\chi^*)^{-1}(W_1)$, forcing $\ell_v(u) = \Phi_{\max} = \ell_v(r_v)$ for all $u \in |v|$; Lemma 9.7 (p. 23) forces $|v| = \{r_v\}$, hence $v = m_{\max}$ (under canonical tree representation, Def. 7.7).
   - Universal reachability & nontrivial loop (Part 4), $\Box$-trichotomy/dichotomy at $m_{\max}$ (Part 5, using Lemma 3.2(3) density when $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$ and non-containment of $W_1$ when $\llbracket \Box \alpha \rrbracket^X = \emptyset$), and $\diamond$-witness loops (Part 6) all verified airtight.
5. **Lemma 3.5 (Countable Alexandroff unwinding $A$ and Truth Lemma):**
   - Ultimately $L$-periodic $S_Q$-paths $|A|$ with coordinatewise order $\preceq_A$, down-set topology $\mathcal{D}_{\preceq_A}$, and shift $g_A$: well-defined (including $r = 0$ and $P = 1$), monotone/continuous, surjective onto $|Q|$ (Part 1).
   - Down-Shadow Lemma (Part 2): forward confluence of $S_Q$ up to the index $r$ where $w_r = m_{\max}$ forces $v_r \preceq_Q m_{\max} \implies v_r = m_{\max} = w_r$, allowing exact tail-splicing $v_{r+j} := w_{r+j} = \ell_{j \bmod P}$.
   - Truth Lemma (Part 3): every inductive case ($\bot, p, \land, \lor, \Rightarrow, \circ, \diamond, \Box, \forall$) verified airtight — in particular $\Box \alpha$ ($\Rightarrow$) cleanly handles both Subcase A ($\llbracket \Box \alpha \rrbracket^X = \emptyset$, refuted along $L$) and Subcase B ($\llbracket \Box \alpha \rrbracket^X \neq \emptyset$, where $\Box \alpha \in \ell_Q(w_r)$ forces $\alpha \notin \ell_Q(w_k)$ for some $k < r$ via backward induction using the reverse direction of $\Box$-sensibility!).
   - Strictness: $\exists p \Rightarrow \diamond p \in \mathrm{ITL}^m_\diamond \setminus \mathrm{ITL}^e_\diamond$ (Theorem 11.9, p. 29; falsified on 2-point discrete identity system). Airtight.

---

## 3. Computational Verification & Packaging Hygiene

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/fernandez-duque-lmcs4702-q12-4-itl-inclusions/verify.py` (exit `0`, `0.07s` real):

```text
[OK] AST self-audit passed
[OK] Suite 1: Countermodel (X, f_X) verified for k=1..30 (930 cycle points)
[OK] Suite 2: phi_3.6 verified valid on all 1254 finite Alexandroff models (n=1..3)
[OK] Suite 3: Minimal Box-Fixed-Point & Density verified on 157 minimal models (n=1..3) and Fig. 7 system m (12 opens)
[OK] Suite 4: Irrational-rotation quasimodel Q (9 unwound paths) m_max leaf collapse & Example 5.6 non-minimal contrast verified
ALL VERIFICATION CHECKS PASSED.
```

### Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_lmcs4702.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_lmcs4702.py` (exit `0`, `0.04s` real):

```text
EXT_AST_OK imports=['ast', 'itertools']
HYGIENE_OK entries=['PROOF.md', 'TARGET.md', 'notes', 'verify.py']
CLEANROOM_COUNTERMODEL_OK pts_k50=2550
CLEANROOM_PREORDERS_OK phi36_models=1730 minimal_models=324
CLEANROOM_UNWINDING_BOX_SUBCASE_B_OK sigma_size=10
CLEANROOM_ALL_PASSED
```

Independent checks beyond `verify.py`:
- External AST scan: imports `['ast', 'itertools']` only; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`%`/`**`/`pow`/`divmod`/`eval`/`exec`/`compile`/`__import__` and zero `math`/`cmath`/`decimal`/`fractions`.
- Countermodel $(X, f_X)$ checked up to $k = 50$ (`2,550` cycle points).
- Exhaustive $\varphi_{3.6}$ validity and Lemma 3.2 checked over **all preorders** (not just posets) on $n \in \{1, 2, 3\}$ (`1,730` models, `324` minimal models).
- End-to-end unwinding test on Figure 7 minimal system $\mathfrak{m}$ with a $10$-formula $\Sigma$ simultaneously exercising an implication defect (`p => q` at `x`), empty `Box q` (Subcase A), and nonempty proper dense `Box p` (`{w, z, y}`, Subcase B backward induction at `v -> x -> w -> z`), confirming Down-Shadow leaf collapse and all Truth Lemma clauses.
- Packaging hygiene: `status: candidate` and `owner: audit-4` preserved; no `## Literature Check`; no internal-pipeline/agent/gate/rate-limit/novelty/path/LaTeX leaks; `0` `__pycache__`; no `CONTESTED.md`; complete `## Scope and Non-Claims` sections.

---

## 4. Verdict

**`PASS`** (Pass 1) — Primary-source verification, mathematical proof (both Part 1 separation and Part 2 $\Box$-extended quasimodel / countable Alexandroff unwinding), computational verification, and packaging hygiene are all clean with zero defects. Ready for independent Gate 3 novelty audit by `watch-1` (`watch-3` excluded).
