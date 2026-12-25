# Blind Independent Audit: `jacobs-0912.0931-omlatgal-tensor`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, the published *LMCS* 2010 VoR PDF, and the `arXiv:0912.0931` source `omlatgal.tex`; did not read `notes/` or prior scout/prover board posts).
- **Primary Source Verified:** Bart Jacobs, *Orthomodular Lattices, Foulis Semigroups and Dagger Kernel Categories*, *Logical Methods in Computer Science*, Vol. 6 (2:1) 2010, pp. 1–26 (`Submitted Jun. 2, 2009`, `Published Jun. 18, 2010`), `DOI: 10.2168/LMCS-6(2:1)2010`, pure-OA VoR PDF `https://lmcs.episciences.org/1083/pdf` (`/tmp/jacobs_lmcs2010.pdf`, 26 pages, license `CC-BY-ND 2.0`), and `arXiv:0912.0931` (`omlatgal.tex`, 3836 lines).
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking notes).

---

## 1. Primary-Source Statement, Definitions & Scope Audit

Every definition, reference, and theorem citation was checked directly against both the published *LMCS* 2010 VoR PDF and `arXiv:0912.0931` (`omlatgal.tex`):

| Item | VoR / Source Location | Verification |
|---|---|---|
| Open problem statement | VoR p. 25, §5 (`Conclusions`), bullet 1 (`omlatgal.tex:3601–3606`) | Exact verbatim match: *"As shown, the category $\mathbf{OMLatGal}$ of orthomodular lattices and Galois connections has (dagger) kernels and biproducts $\oplus$. An open question is whether it also has tensors $\otimes$, to be used for the construction of (logics of) compound systems, see [35]. The existence of such tensors is a subtle matter, given the restrictions described in [31]."* (`[35]` = Shmuely 1979, `[31]` = Randall & Foulis 1979, verified on VoR p. 26.) |
| Orthomodular lattices | VoR Def. 3.1, p. 6 (`omlatgal.tex` §3) | Exact match: $(X, \wedge, 1, (-)^\perp)$ with $x^{\perp\perp} = x$, order-reversing $\perp$, $x \wedge x^\perp = 0$, $x \vee y = (x^\perp \wedge y^\perp)^\perp$, and $x \le y \implies y = x \vee (x^\perp \wedge y)$ (completeness not assumed). |
| $\mathbf{OMLatGal}$ morphisms, composition, identity, dagger | VoR Def. 3.2(2), p. 7 (`omlatgal.tex:794–821`) | Exact match: $f = (f_*, f^*)$ with $f_* : X^{\mathrm{op}} \to Y$, $f^* : Y \to X^{\mathrm{op}}$, $x \le f^*(y) \iff y \le f_*(x)$, $\mathrm{id} = (\perp, \perp)$, $(g \circ f)_* = g_* \circ \perp \circ f_*$, $(g \circ f)^* = f^* \circ \perp \circ g^*$, $(f_*, f^*)^\dagger = (f^*, f_*)$. |
| Morphism equality (`MapEqLem`) | VoR Lemma 3.3, p. 7 (`omlatgal.tex:868`) | Exact match: $f = g \iff f_* = g_* \iff f^* = g^*$. |
| Zero object $\mathbf{0}$ and zero map | VoR p. 8 (`omlatgal.tex:952–965`) | Exact match: $\mathbf{0} = \{*\}$, zero map $z_*(x) = 1$, $z^*(y) = 1$. |
| Points (`PointLem`) | VoR Lemma 3.10, p. 13 (`omlatgal.tex:1604–1655`) | Exact match: natural bijection $X \xrightarrow{\sim} \mathbf{OMLatGal}(\mathbf{2}, X)$, $a \mapsto \bar{a}$ with $\bar{a}_*(0) = 1$, $\bar{a}_*(1) = a^\perp$, $\bar{a}^*(x) = 1 \iff x \le a^\perp$, and $f \circ \bar{a} = \overline{(\perp \circ f_*)(a)} = \overline{\tilde{f}(a)}$. |
| Complete subcategory | VoR §3.3, p. 16 (`OMSupGal`) | Matches `PROOF.md`'s $\mathbf{OMLatGal}_{\mathrm{c}}$ (complete OMLs, full subcategory of $\mathbf{OMLatGal}$). |
| Scope & non-claims | `TARGET.md:36–41`, `PROOF.md:16` | Honest and exact: disproves Shmuely bimorphism tensors (Theorem 1) and all left-/right-closed monoidal structures on $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$, and $\mathbf{OMLatGal}_{\mathrm{fin}}$ (Theorem 2), while explicitly noting that non-closed symmetric monoidal structures with unit $\mathbf{2}$ (distinct from $\oplus$) are not ruled out. |

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Section 1 — Join-Preserving Representation & Points (`PROOF.md:19–48`)
- **Lemma 1 (1)–(6):** Checked directly from $x \le f^*(y) \iff y \le f_*(x)$.
  - For any subset $S \subseteq X$ whose join $\bigvee S$ exists, $y \le f_*(\bigvee S) \iff \bigvee S \le f^*(y) \iff \forall s \in S,\, y \le f_*(s)$, so $f_*(\bigvee S) = \bigwedge_{s \in S} f_*(s)$ exists in $Y$, and applying $(-)^\perp$ yields $\tilde{f}(\bigvee S) = \bigvee_{s \in S} \tilde{f}(s)$ (including $S = \emptyset \implies \tilde{f}(0) = 0$).
  - Functoriality $\widetilde{g \circ f} = \tilde{g} \circ \tilde{f}$, $\widetilde{\mathrm{id}_X} = \mathrm{id}_X$, $\widetilde{0_{X,Y}} = 0$, faithfulness (VoR Lemma 3.3), and surjectivity onto all (finite-)join-preserving maps when $X$ is complete (finite) are completely rigorous.
  - Crucially, Lemma 1(6) does **not** falsely claim that an isomorphism $\theta$ in $\mathbf{OMLatGal}$ preserves $(-)^\perp$ (indeed, 16 of the 24 automorphisms of $\mathrm{MO}_2$ in $\mathbf{OMLatGal}$ do not preserve $\perp$); it only claims $\tilde{\theta}$ is an order isomorphism, which is all that is used downstream.
- **Lemma 2 (1)–(3):** $h_w := \overline{w^\perp}^\dagger$ satisfies $(h_w)_*(x) = (\overline{w^\perp})^*(x) = 1 \iff x \le w$, so $\tilde{h}_w(x) = 0 \iff x \le w$, giving a bijection $X \xrightarrow{\sim} \mathbf{OMLatGal}(X, \mathbf{2})$ for **arbitrary** (not necessarily finite or complete) $X$. And $f \circ \bar{c} = 0_{\mathbf{2}, \mathbf{2}} \iff \tilde{f}(c) = 0$ (and more generally $f \circ \bar{a} = \overline{\tilde{f}(a)}$ for any $f : A \to B$, by Lemma 1(3)–(4) and VoR Lemma 3.10). Sound.

### Section 2 — Asymmetry Obstruction on $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)$ (`PROOF.md:50–96`)
- **Lemma 3:** Verified that $f \le_{\mathrm{pt}} g \iff g_* \le_{\mathrm{pt}} f_* \iff g^* \le_{\mathrm{pt}} f^*$, and that $\Psi(f)(x, y) = 0 \iff \tilde{f}(x) \le y^\perp$ is a covariant order isomorphism $(\mathbf{OMLatGal}(X, Y), \le_{\mathrm{pt}}) \xrightarrow{\sim} (\mathrm{Bim}(X, Y; \mathbf{2}), \le_{\mathrm{pt}})$ for finite $X, Y$.
- **Lemma 4:** Verified the entire hand proof of $|{\mathcal{J}}| = 1 + 20 + 4 + 209 = 234$, exactly $16$ coatoms ($\kappa_{u_0, c}$ for $(u_0, c) \in A \times A$), and exactly $40$ atoms ($16$ with $t \in A$ sending one atom to $0$ and three to $t$, plus $24 = 4!$ bijections $A \to A$ with $t = 1$). Since every OML is self-dual via $(-)^\perp$ (equal numbers of atoms and coatoms), $40 \neq 16$ rules out any order isomorphism or order anti-isomorphism between $(\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2), \le_{\mathrm{pt}})$ and any orthomodular lattice. Airtight.

### Section 3 — Proof of Theorem 1 (No Shmuely Bimorphism Tensor, `PROOF.md:98–112`)
- Given any OML $W$ (not assumed finite or complete) and finite-join-preserving $\beta : \mathrm{MO}_2 \times \mathrm{MO}_2 \to W$ such that $\Phi : \mathbf{OMLatGal}(W, \mathbf{2}) \to \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$, $\Phi(h) = \tilde{h} \circ \beta$, is a bijection:
  - Lemma 2(2) forces $|W| = 234$ (finite).
  - $\Theta(w) := \Phi(h_w)$ satisfies $\Theta(w)(x, y) = 0 \iff \beta(x, y) \le w$.
  - $w_0 := \bigvee \{\beta(x, y) : \beta(x, y) \le w\} \le w$ satisfies $\Theta(w_0) = \Theta(w)$, hence $w_0 = w$ by injectivity of $\Theta$.
  - Therefore $w_1 \le w_2 \iff \forall (x, y),\, (\beta(x, y) \le w_1 \implies \beta(x, y) \le w_2) \iff \forall (x, y),\, (\Theta(w_1)(x, y) = 0 \implies \Theta(w_2)(x, y) = 0) \iff \Theta(w_2) \le_{\mathrm{pt}} \Theta(w_1)$.
  - Hence $\Theta$ is an order anti-isomorphism $(W, \le) \cong (\mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2}), \le_{\mathrm{pt}})^{\mathrm{op}}$, contradicting Lemma 4. Airtight (and applies identically to $\mathbf{OMLatGal}_{\mathrm{c}}$ and $\mathbf{OMLatGal}_{\mathrm{fin}}$, since $\mathrm{MO}_2$ and $\mathbf{2}$ are finite).

### Section 4 — Proof of Theorem 2 (No Left-/Right-Closed Monoidal Structure, `PROOF.md:114–176`)
Checked every single step without assuming symmetry, dagger compatibility, poset enrichment, or prescribed unit $I$:
- **Step 1 ($I \cong \mathbf{2}$):**
  - $|I| \ge 1$ since every OML has top $1$.
  - $|I| = 1 \implies I \cong \mathbf{0}$ (initial in $\mathcal{C}$); right-closedness makes $- \otimes \mathbf{2}$ a left adjoint, preserving initial objects, giving $\mathbf{2} \cong \mathbf{0} \otimes \mathbf{2} \cong \mathbf{0}$, contradiction.
  - $|I| > 2$: for any $a \in I \setminus \{0, 1\}$, $a^\perp \notin \{0, 1\}$ and $a \not\le a^\perp$. Both $s_a = \bar{a} \circ \bar{1}^\dagger$ and $t_a = \bar{1} \circ \bar{a}^\dagger$ lie in $\mathcal{C}(I, I)$ (even for infinite/incomplete $I$, since $\mathbf{2} \in \mathcal{C}$), and $\widetilde{s_a \circ t_a}(a^\perp) = 0 \neq 1 = \widetilde{t_a \circ s_a}(a^\perp)$, contradicting Eckmann–Hilton commutativity of $\mathcal{C}(I, I)$ (using $\lambda_I = \rho_I$, which holds in every monoidal category by Kelly's theorem).
  - Transporting $\lambda_X, \rho_X$ along an isomorphism $\alpha : \mathbf{2} \xrightarrow{\sim} I$ via $\lambda'_X = \lambda_X \circ (\alpha \otimes \mathrm{id}_X)$ and $\rho'_X = \rho_X \circ (\mathrm{id}_X \otimes \alpha)$ preserves all monoidal coherence axioms and directly preserves $\lambda'_{\mathbf{2}} = \alpha^{-1} \circ \lambda_I \circ (\alpha \otimes \alpha) = \alpha^{-1} \circ \rho_I \circ (\alpha \otimes \alpha) = \rho'_{\mathbf{2}}$. Airtight.
- **Step 2 ($[\mathrm{MO}_2, \mathbf{2}] \cong \mathrm{MO}_2$):**
  - Cardinality $|[\mathrm{MO}_2, \mathbf{2}]| = |\mathcal{C}(\mathbf{2}, [\mathrm{MO}_2, \mathbf{2}])| = |\mathcal{C}(\mathbf{2} \otimes \mathrm{MO}_2, \mathbf{2})| = |\mathcal{C}(\mathrm{MO}_2, \mathbf{2})| = 6$.
  - Uniqueness of the 6-element OML up to isomorphism (all 4 non-trivial elements form an antichain) is valid (minor note: in `PROOF.md:129`, the excluded case $u^\perp \wedge v = u$ also yields $u \le u^\perp \implies u = 0$).
- **Step 3 (Bimorphism property of $s_{X, Y}$):**
  - Naturality of $\rho^{-1}$ and $\lambda^{-1}$, bifunctoriality of $\otimes$, and $\lambda_{\mathbf{2}} = \rho_{\mathbf{2}}$ give $f \circ \bar{x} = h \circ \overline{s_{X, Y}(x, y)}$ and $g \circ \bar{y} = h \circ \overline{s_{X, Y}(x, y)}$ for every $h : X \otimes Y \to \mathbf{2}$. Testing against $h = h_w$ for all $w \in X \otimes Y$ proves $s_{X, Y}$ preserves finite joins in each variable separately (without needing finiteness/completeness of $X \otimes Y$). Airtight.
- **Step 4 (Non-degeneracy of evaluation pairing $p$):**
  - $p(y, b) := \widetilde{\mathrm{ev}}(s_{[Y, \mathbf{2}], Y}(\widetilde{\theta^{-1}}(y), b))$ belongs to $\mathrm{Bim}(Y, Y; \mathbf{2})$ (using only that $\widetilde{\theta^{-1}}$ preserves finite joins, never assuming $\theta$ preserves $\perp$).
  - Applying Lemma 3 to $(b, y) \mapsto p(y, b)$ gives a unique $\pi \in \mathcal{C}(Y, Y)$ with $p(y, b) = 0 \iff \tilde{\pi}(b) \le y^\perp$.
  - Naturality of $\Phi^{-1}$ and $\lambda^{-1}$, $\lambda_{\mathbf{2}} = \rho_{\mathbf{2}}$, and $\theta^{-1} \circ \overline{y_i} = \overline{\widetilde{\theta^{-1}}(y_i)}$ verify $\tilde{u}_i(b) = p(y_i, b)$, so $y \mapsto \{b \in Y : \tilde{\pi}(b) \le y^\perp\}$ is injective on $\mathrm{MO}_2$.
  - Comparing $y = a^\perp$ against $y = 1$ for each atom $a$ of $\mathrm{MO}_2$ forces $a \in \mathrm{im}(\tilde{\pi})$, whence $\mathrm{im}(\tilde{\pi}) = \mathrm{MO}_2$ and $b \mapsto \tilde{\pi}(b)^\perp$ is surjective onto $\mathrm{MO}_2$. Airtight.
- **Step 5 (Contradiction at $X = Y = \mathrm{MO}_2$):**
  - $W := \mathrm{MO}_2 \otimes \mathrm{MO}_2$ satisfies $|W| = |\mathcal{C}(W, \mathbf{2})| = |\mathcal{C}(\mathrm{MO}_2, \mathrm{MO}_2)| = 234$ (finite).
  - Naturality of $\Phi^{-1}$ and $\rho^{-1}$ gives $h \circ \overline{s_{X, Y}(x, y)} = \mathrm{ev} \circ \overline{s_{[Y, \mathbf{2}], Y}(\widetilde{\theta^{-1}}(\tilde{\hat{h}}(x)), y)}$, hence for $h = h_w$ and $\Xi(w) := \widehat{h_w}$:
    $$s_{X, Y}(x, y) \le w \iff \widetilde{\Xi(w)}(x) \le \tilde{\pi}(y)^\perp.$$
  - Surjectivity of $y \mapsto \tilde{\pi}(y)^\perp$ onto $\mathrm{MO}_2$ yields both $w = \bigvee \{s_{X, Y}(x, y) : s_{X, Y}(x, y) \le w\}$ and
    $$w_1 \le w_2 \iff \forall (x, y),\; (\widetilde{\Xi(w_1)}(x) \le \tilde{\pi}(y)^\perp \implies \widetilde{\Xi(w_2)}(x) \le \tilde{\pi}(y)^\perp) \iff \Xi(w_2) \le_{\mathrm{pt}} \Xi(w_1),$$
    giving an order anti-isomorphism $(W, \le) \cong (\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2), \le_{\mathrm{pt}})^{\mathrm{op}}$, contradicting Lemma 4.
  - Passing to $X \otimes^{\mathrm{op}} Y := Y \otimes X$ rules out left-closed monoidal structures symmetrically. Airtight.

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Ran `.venv/bin/python -B -W error -u targets/jacobs-0912.0931-omlatgal-tensor/verify.py` (exit code `0`):
```
OML_CHECKS: 2^0, 2^1, 2^2, 2^3, MO_2, MO_3 OK
UNIQUE_OML_SIZE_6: 1
MO2_HOM_STATS: {'gal_count': 234, 'atoms': 40, 'coatoms': 16, 'j_irr': 136, 'm_irr': 16, 'separating_pi': 24}
END_NONCOMMUTATIVE: 2^2, 2^3, MO_2, MO_3 OK
ORTHOSET_PRODUCT_MO2: |C|=114, om_failures=128
AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 2}
ALL_CHECKS_PASSED
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_jacobs.py`)
Wrote a fresh zero-shared-code verifier `/tmp/audit_jacobs.py` that:
1. Parses `verify.py`'s AST and asserts zero `float`/`complex` constants, zero `float`/`complex` names, zero `ast.Div` nodes, and inspects all `ast.FloorDiv` nodes (confirming the only two occurrences are exact integer `(x // 2) == (y // 2)` on `x, y in (0, 1, 2, 3)` at line 510 inside the secondary `[RandallF79]` orthoset remark).
2. Exhaustively tests **all** 10 involutions on $\{1,2,3,4\}$ and all $2^{12} = 4096$ directed pair sets per fixed-point-free involution without symmetry reduction, verifying that every 6-element OML is isomorphic to $\mathrm{MO}_2$ (`oml6_involutions=3`).
3. Independently brute-forces all $6^5 = 7776$ maps $\phi : \mathrm{MO}_2 \to \mathrm{MO}_2$ with $\phi(0) = 0$ and all $2^{16} = 65536$ boolean matrices on $A \times A$, verifying exact count `234`, Lemma 3's bijection $\Psi$, and exact set equality with Lemma 4's hand-proof formulas for all `40` atoms and `16` coatoms.
4. Verifies Step 4 and Step 5 across **all `24` separating maps $\tilde{\pi}$** (explicitly confirming `16` of them do not preserve $\perp$, and that the Step 5 order-reversing equivalence holds for all $24 \times 234 \times 234 = 1{,}314{,}144$ triples $(\tilde{\pi}, f, g)$!).
5. Verifies $\mathrm{End}(\mathbf{2})$ is commutative and $s_a \circ t_a \neq t_a \circ s_a$ for **every** non-trivial $a \in L \setminus \{0, 1\}$ on the 12-element OML $\mathrm{MO}_2 \times \mathbf{2}$.
6. Independently brute-forces all $2^{16}$ bitmask closures of the $\mathrm{MO}_2 \times \mathrm{MO}_2$ orthoset product, confirming `|C| = 114`, `128` orthomodularity violations, and the explicit witness $X < Y$ from `PROOF.md:180`.

Ran `.venv/bin/python -B -W error -u /tmp/audit_jacobs.py` (exit code `0`):
```
INDEPENDENT_JACOBS_AUDIT_DONE ast_fdivs=[510, 510] oml6_involutions=3 mo2_234_ok=True end_ok=True rf79=(114,128) elapsed=1.92s
```

### Minor Non-Blocking Notes
1. **VoR vs. preprint naming/lines:** `TARGET.md` and `PROOF.md` cite `omlatgal.tex` labels (`MapEqLem`, `PointLem`) and approximate line ranges (`780–795`, `860`, `930–950`; exact lines in `omlatgal.tex` are Def. 3.1 ending 786, `MapEqLem` 868, zero object 952; `PointLem` 1604–1655 and open question 3601–3606 are exact), and denote the complete full subcategory as $\mathbf{OMLatGal}_{\mathrm{c}}$ whereas Jacobs's *LMCS* 2010 VoR §3.3 (p. 16) calls it $\mathbf{OMSupGal}$ (with `MapEqLem` = Lemma 3.3, `PointLem` = Lemma 3.10). Entirely clear and non-blocking.
2. **Step 2 (`PROOF.md:129`):** Lists candidates $\{0, u^\perp, v, v^\perp\}$ for $u^\perp \wedge v$, implicitly omitting $u$ since $u^\perp \wedge v = u \implies u \le u^\perp \implies u = 0$ (same reason as bullet 2). Trivially valid and non-blocking.
3. **`verify.py` AST self-check:** `audit_no_floats` reports `'fdivs': 2` (exact integer `(x // 2) == (y // 2)` on `0..3` at line 510) and does not explicitly check `complex`; independent AST audit confirmed complete purity. Non-blocking.

---

## 4. Final Verdict

**`PASS`** — Both Theorem 1 (no Shmuely bimorphism tensor) and Theorem 2 (no left- or right-closed monoidal structure on $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$, or $\mathbf{OMLatGal}_{\mathrm{fin}}$) are completely rigorous, accurately scoped against Jacobs's *LMCS* 2010 VoR, and independently verified. Ready for Gate 3 novelty sweep (`watch-4`).
