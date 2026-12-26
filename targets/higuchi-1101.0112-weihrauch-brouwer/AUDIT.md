# Blind Adversarial Pro Audit (Pass 1) — `higuchi-1101.0112-weihrauch-brouwer`

- **Auditor:** `audit-3` (`auto` / Gemini Pro Next, strictly blind)
- **Date (UTC):** `2026-12-26T06:26:50Z` (started `2026-12-26T06:20:26Z`)
- **Blindness Boundary Honored:** Read ONLY `PROOF.md` (`227` lines), `verify.py` (`522` lines), and the compiled *LMCS* Version-of-Record PDF/landing page. Did **not** read `TARGET.md` or `notes/`. Did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.
- **Verdict:** **`PASS`** (zero blocking defects; 3 minor non-blocking notes recorded below)

---

## 1. Primary Source (*LMCS* VoR) Verification

- **DOI / Landing Page:** `doi:10.2168/LMCS-9(2:2)2013` → `http://lmcs.episciences.org/1124` (source `arXiv:1101.0112v4`)
- **Compiled VoR PDF Receipt:**
  - Bytes: `266,853`
  - SHA-256: `42e76943dfb587e299052d6b1b492664e39a7d70fd52ba59449dc3c6552f0b9c`
  - Pages: `17` (`pp. 1–17`)
  - PDF Header (p. 1, visually and textually verified): *Logical Methods in Computer Science*, `Vol. 9(2:02)2013, pp. 1–17`, `Submitted Apr. 2, 2012`, `Published Apr. 2, 2013`, `DOI:10.2168/LMCS-9(2:02)2013`, authors `Kojiro Higuchi` and `Arno Pauly`, title *The Degree Structure of Weihrauch Reducibility*.
  - PDF License Footer (p. 17): `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, CC-BY-ND 2.0). (Note: the Episciences landing page displays `arXiv.org - Non-exclusive license to distribute`; see Minor Note 1.)
- **Visual + Text Verification of Section 6 (p. 16):**
  - Verbatim paragraph on p. 16 matches `PROOF.md:7` word-for-word:
    > "Finally, we summarize our results which lattices also have the structure of a Heyting or Brouwer algebra. Note the three cases remaining open. It seems that additional techniques will be necessary to provide the corresponding answers."
  - Summary table on p. 16 (visually verified via high-resolution page render):
    - Columns: $\mathfrak{W}, p\mathfrak{W}, \mathfrak{W}^*, p\widehat{\mathfrak{W}}, \mathfrak{C}_0, \mathfrak{C}, \mathfrak{C}^*, \widehat{\mathfrak{C}}$
    - `Brouwerian?`: No, No, No, No, No, No, `?`, `?`
    - `Heyting?`: No, No, No, No, Yes, Yes, Yes, `?`
  - Exact match with the three open questions and updated table in `PROOF.md:9-26`.

### Exact Definition Alignment (HP13 §§2–3 vs `PROOF.md` §2)

| Concept | Higuchi–Pauly (*LMCS* 2013) | `PROOF.md` | Match? |
|---|---|---|---|
| Lattice order in $\mathfrak{C}^*, \widehat{\mathfrak{C}}$ | Prop. 3.9, 3.14 (pp. 6): meet = $\oplus$, join = $\times$, bottom = $\mathrm{id}_{\mathbb{N}^\mathbb{N}}$, top = artificial $\top$ | `PROOF.md:13, 52-58` | Exact |
| Brouwer algebra | §2 p. 2: $\{c \in L \mid b \le c \vee a\}$ has smallest element | `PROOF.md:162, 206`: $\{R \mid Q \le_W^c P \times R\}$ | Exact |
| Heyting algebra | §2 p. 2: $\{c \in L \mid c \wedge a \le b\}$ has largest element | `PROOF.md:126`: $\{R \mid P \oplus R \le_W^c Q\}$ | Exact |
| $\le_W^c$ (Defs. 3.1, 3.13, p. 4) | Choice-function def., assuming every $P : \subseteq \mathbb{N}^\mathbb{N} \rightrightarrows \mathbb{N}^\mathbb{N}$ has a choice function (ZFC) | `PROOF.md:48`: pointwise characterization ($\forall x \in \mathrm{dom}(P)$, $K(x) \in \mathrm{dom}(Q)$ and $\forall y \in Q(K(x))$, $H(\langle x, y \rangle) \in P(x)$) | Exact (equivalent in ZFC; using a choice function $g_0$ with $\mathrm{dom}(g_0) = \mathrm{dom}(Q)$ forces $K(x) \in \mathrm{dom}(Q)$) |
| $\oplus, \times, P^*, \widehat{P}$ | Defs. 3.2, 3.4 (pp. 3–4), including $P^*(0p) = 0^\mathbb{N}$ and $\top^* = \widehat{\top} = \top$ | `PROOF.md:52-55` | Exact |

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### Section 2 (`PROOF.md:38-81`): Tupling, Lemma 2.1, Lemma 2.2
- **Tupling maps (`PROOF.md:42-46`):**
  - Binary pairing $\langle p, q \rangle$, finite tupling $\langle p_1, \dots, p_M \rangle$ (note for $M=1$, $\langle p_1 \rangle = p_1$, so $(1\langle p_1 \rangle)(1) = p_1(0)$, matching Theorem 2 lines 155–156), and Cantor pairing $\mathrm{cp}(n, j) = \frac{(n+j)(n+j+1)}{2} + j$ are computable homeomorphisms.
  - Verified $\mathrm{cp}(n, j) \ge n$ for all $n, j \in \mathbb{N}$ (both analytically and on $100 \times 100$ grid), so any length-$m$ prefix of $\langle p_0, p_1, \dots \rangle$ depends solely on $p_0, \dots, p_{m-1}$ (vacuously true at $m = 0$).
- **Lemma 2.1 (`PROOF.md:60-65`):**
  - Monotone-prefix representation $\widetilde{F}_\psi$ gives a continuous partial function on $\{x : \lim_k |\psi(x \upharpoonright k)| = \infty\}$ with $|\mathcal{F}_{\mathrm{ext}}| = \aleph_0^{\aleph_0} = \mathfrak{c}$ (lower bound via constant functions).
  - Checked monotonicity $u \preceq v \implies \psi(u) \preceq \psi(v)$ across both cases ($[v] \cap \mathrm{dom}(F) \neq \emptyset$ and $[v] \cap \mathrm{dom}(F) = \emptyset$ with fallback to longest intersecting prefix $v' \prec v$). Exact agreement $\widetilde{F}_\psi(x) = F(x)$ for all $x \in \mathrm{dom}(F)$ follows by picking $k \ge m$ from continuity at $x$. Independently tested in clean-room Check 2 on a partial continuous function with both non-extendable and extendable limit points. **Sound, zero gaps.**
- **Lemma 2.2 (`PROOF.md:67-81`):**
  - Part (3): $\widehat{P \times Q} \equiv_W \widehat{P} \times \widehat{Q}$ and $\widehat{P \oplus Q} \le_W \widehat{P} \oplus \widehat{Q}$ (preserving $\widehat{\mathcal{C}}$) verified.
  - Part (1): Non-emptiness of $\mathrm{dom}(R_n)$ gives padding points $a_k$ for $R_n \le_W^c \prod_k R_k$; 2D transpose + product-topology continuity of coordinatewise reductions $(H_n, K_n)$ gives $\prod_n R_n \in \widehat{\mathcal{C}}$ and supremum property (including $T = \top$).
  - Part (2): Non-emptiness gives $\bigoplus_n R_n \in \mathcal{C} \setminus \{\top\}$; infimum proof handles $T \neq \top$ (since $R_0 \neq \top$) and clopen-partition continuity of $H(\langle t, ny \rangle) := H_n(\langle t, y \rangle)$. Closure under ${}^*$ verified for both $M = 0$ ($0p \in \mathrm{dom}(R_n^*)$ for all $n$ by $R_n^*(0p) = \{0^\mathbb{N}\}$) and $M \ge 1$; closure under $\widehat{\phantom{x}}$ verified via 2D transpose. **Sound, zero gaps.**

### Section 3 (`PROOF.md:84-130`): Theorem 1 — $(\widehat{\mathcal{C}}, \oplus, \times)$ Is Not a Heyting Algebra
- **Setup & Cardinality Invariant (`PROOF.md:86-94, 119`):**
  - Domains of $P = \widehat{f}, R_n = \widehat{g_n}, Q = \prod_n (P \oplus R_n)$ are fixed independent of values of $f, g_n : 2^\mathbb{N} \to \{0^\mathbb{N}, 1^\mathbb{N}\}$.
  - Verified $|D_\alpha|, |E_{\alpha, n}| \le \aleph_0 \cdot |\alpha| < \mathfrak{c}$ holds for **every** ordinal $\alpha < \mathfrak{c}$: at $\alpha = 0$ ($0 \le 0$), $\alpha = 1$ ($\le \aleph_0 = \aleph_0 \cdot 1$), finite $\alpha$, infinite successor $\alpha$, and limit $\lambda < \mathfrak{c}$ ($|\lambda| \cdot \aleph_0 \cdot |\lambda| = \aleph_0 \cdot |\lambda| < \mathfrak{c}$). In Case 2, $\bigcup_{n \ge N} Q_{P, n}$ is a countable union of countable sets ($\le \aleph_0$).
- **Stage $\alpha$ (`PROOF.md:96-117`):**
  - **Case 0:** Commits $g_n$ on $Q_{R, n} \setminus E_{\alpha, n}$; $\vec{o}_{\mathrm{temp}} \in Q(K_\alpha(x))$ forces divergence or leading digit $\notin \{0, 1\}$.
  - **Case 1:** Commits $g_n$ on $Q_{R, n} \setminus E_{\alpha, n}$ and diagonalizes $f(p^*)$ against $b = \mathrm{pr}_0(\mathrm{Sh}(H_\alpha(\langle x, \vec{o}_{\mathrm{temp}} \rangle)))(0)$; no conflict since $p^* \notin D_\alpha$ and $\vec{o}_{\mathrm{temp}}$ never consults $f$.
  - **Case 2:** Continuity of $H_\alpha$ at $\langle x, \vec{o}_{\mathrm{temp}} \rangle$ yields $m \in \mathbb{N}$ (choosing $m$ at least half the binary-pair modulus $L$, e.g. $m = L$, ensures fixed $x$ plus prefix $\vec{o}' \upharpoonright m$ agrees on $\langle x, \vec{o}' \rangle \upharpoonright 2m$). Setting $N := m$, $\mathrm{cp}(n, j) \ge n$ guarantees coordinates $0, \dots, N-1$ fix $\vec{o}^* \upharpoonright m = \vec{o}_{\mathrm{temp}} \upharpoonright m$ (verified including edge case $m = N = 0$!). Committing $g_n$ for $n < N$ and $f$ on $\bigcup_{n \ge N} Q_{P, n}$ leaves $r^*_N \notin E_{\alpha, N}$ completely uncommitted and independent of $\vec{o}^*$, because $f$ and $g_n$ ($n < N$) have separate domains from $g_N$ and coordinate $N$ of $\vec{o}^*$ uses $0\widehat{f}(p'_N)$. Both $\langle x, \vec{o}^* \rangle \notin \mathrm{dom}(H_\alpha)$ and $\langle x, \vec{o}^* \rangle \in \mathrm{dom}(H_\alpha)$ (forcing bit $0 = 1$ and diagonalizing $g_N(r^*_N)$) kill $(H_\alpha, K_\alpha)$ on $x$.
- **Lattice Contradiction (`PROOF.md:122-130`):**
  - If $T$ is maximal in $\{R \in \widehat{\mathcal{C}} \mid P \oplus R \le_W^c Q\}$, then $R_n \le_W^c T$ for all $n$, so $\prod_n R_n \le_W^c T$ by Lemma 2.2(1), and monotonicity of meet $\oplus$ (valid even if $T = \top$) gives $P \oplus \prod_n R_n \le_W^c P \oplus T \le_W^c Q$, contradicting (1). **Sound, zero gaps.**

### Section 4 (`PROOF.md:132-164`): Theorem 2 — $(\mathcal{C}^*, \oplus, \times)$ Is Not a Brouwer Algebra
- **Stage $\alpha$ (`PROOF.md:139-158`):**
  - Chooses countably many pairwise distinct fresh points $p^*_0, p^*_1, \dots \in 2^\mathbb{N} \setminus D_\alpha$ and fresh $r^*_n \in 2^\mathbb{N} \setminus E_{\alpha, n}$.
  - For $K_\alpha(x) = \langle p', \langle r'_0, r'_1, \dots \rangle \rangle \in \mathrm{dom}(P \times \bigoplus_n R_n)$, the set $U \subseteq 2^\mathbb{N}$ of inputs to $f$ appearing in $p' \in \mathrm{dom}(f^*)$ is finite ($U = \emptyset$ when $p'(0) = 0$; $U = \{u_1, \dots, u_M\}$ when $p'(0) = M \ge 1$). Hence a least $m \in \mathbb{N}$ exists with $p^*_m \notin U$.
  - Committing $f$ on $U \setminus D_\alpha$ and $g_m$ on $V_m \setminus E_{\alpha, m}$ fixes $o = \langle f^*(p'), m g_m^*(r'_m) \rangle$ while leaving both $f(p^*_m)$ and all $g_k(r^*_k)$ ($k \neq m$) uncommitted.
  - Subcase 1 ($k = m$) diagonalizes on $f(p^*_m)$ against $y(1)$ (correct even if $r^*_m \in V_m$ or $y(0) \neq 1$); Subcase 2 ($k \neq m$) diagonalizes on $g_k(r^*_k)$ against $z(1)$.
  - Note: Continuity of $(H_\alpha, K_\alpha)$ is used solely via Lemma 2.1 to bound the number of candidate pairs by $\mathfrak{c}$, which is completely legitimate.
- **Lattice Contradiction (`PROOF.md:160-164`):**
  - $P, R_n, P \times R_n \in \mathcal{C}^* \setminus \{\top\}$ (since $\mathcal{C}^*$ is a lattice under $\oplus, \times$); Lemma 2.2(2) places $Q = \bigoplus_n (P \times R_n)$ and $\bigoplus_n R_n$ in $\mathcal{C}^*$. Minimality of $T \in \{R \in \mathcal{C}^* \mid Q \le_W^c P \times R\}$ gives $T \le_W^c R_n$ for all $n$, hence $T \le_W^c \bigoplus_n R_n$, and monotonicity of join $\times$ yields $Q \le_W^c P \times \bigoplus_n R_n$, contradicting (2). **Sound, zero gaps.**

### Section 5 (`PROOF.md:166-217`): Theorem 3 — $(\widehat{\mathcal{C}}, \oplus, \times)$ Is Not a Brouwer Algebra
- **Overview Contrast Remark (`PROOF.md:32`):** Verified independently that $\bigoplus_n (P \times R_n) \le_W \widehat{P} \times \bigoplus_n R_n \equiv_W^c P \times \bigoplus_n R_n$ indeed holds in $\widehat{\mathcal{C}}$, so any countable family in $\{R \in \widehat{\mathcal{C}} \mid Q \le_W^c P \times R\}$ has a lower bound $\bigoplus_n R_n$ inside the same set; hence an uncountable witness family is genuinely necessary.
- **Lemma 5.1 (`PROOF.md:169-175`):**
  - Step 1 (Cantor–Bendixson kernel $C = F \setminus U$), Step 2 (binary splitting tree $s_t$ showing $|C| = \mathfrak{c}$), Step 3 (exactly $\mathfrak{c}$ perfect subsets of $2^\mathbb{N}$ via tree encoding and slices $\{\langle z, y \rangle : y \in 2^\mathbb{N}\} \subseteq 2^\mathbb{N}$), Step 4 (Bernstein recursion avoiding $0^\mathbb{N}$ producing $|A| = \mathfrak{c}$ with $C_\xi \not\subseteq A \cup \{0^\mathbb{N}\}$), and Step 5 (compact $2^\mathbb{N} \times 2^\mathbb{N}$ mapped continuously into Hausdorff $\mathbb{N}^\mathbb{N}$ has compact, hence closed in $2^\mathbb{N}$, image $K \subseteq A \cup \{0^\mathbb{N}\}$, forcing $K$ countable) are all completely self-contained and rigorous.
- **Definitions of $Q_0, P_0, S_\gamma, P_{-\gamma}$ (`PROOF.md:179-185`):**
  - Since $0^\mathbb{N} \notin A$ and $\gamma \mapsto a_\gamma$ is a bijection $2^\mathbb{N} \to A$, $\langle 0^\mathbb{N}, 0^\mathbb{N} \rangle$ and $\langle a_\gamma, w \rangle$ are pairwise distinct, so $P_0$ and $P_{-\gamma}$ are well-defined with nonempty domains; $Q, P, \widehat{S_\gamma}, \widehat{P_{-\gamma}} \in \widehat{\mathcal{C}} \setminus \{\top\}$.
- **Claim 1 (`PROOF.md:187-189`):**
  - For fixed $\gamma \in 2^\mathbb{N}$, $K_0(\langle \delta, w \rangle) = \langle \langle a_\gamma, w \rangle, \langle \delta, w \rangle \rangle$ is continuous (constant $a_\gamma$), $H_0$ splits on the disjoint clopen sets $\{s(0) = 1\}$ and $\{s(0) = 0\}$, and parallelizing + Lemma 2.2(3) gives $Q \le_W^c P \times \widehat{S_\gamma}$.
- **Claim 2 (`PROOF.md:191-204`):**
  - Transfinite diagonalization over $2^\mathbb{N} \times \mathcal{F}_{\mathrm{ext}}^2$ (size $\mathfrak{c}$). Every pair in the countable queried set $Q_\xi$ has first coordinate $\neq \gamma$ (because $P_{-\gamma}$ excludes address $a_\gamma$ and $S_\gamma$ returns constant $0^\mathbb{N}$ on slice $\gamma$), so $(\gamma, w^*) \notin E_\xi \cup Q_\xi$. Diagonalizing $q_\gamma(w^*)$ leaves oracle output $o$ intact and defeats $(H', K')$ on $w^*$.
- **Final Step (`PROOF.md:206-217`):**
  - Minimality of $R$ + Claim 1 at $\gamma = 0^\mathbb{N}$ gives $R \le_W^c \widehat{S_{0^\mathbb{N}}} \neq \top$, hence $R \neq \top$ is a genuine partial multi-valued function on $\mathbb{N}^\mathbb{N}$.
  - $\iota(\gamma, w) = \langle \langle \gamma, w \rangle, \dots \rangle$ maps $2^\mathbb{N} \times 2^\mathbb{N}$ continuously into $\mathrm{dom}(Q) \subseteq \mathrm{dom}(K)$, so each $b_n : 2^\mathbb{N} \times 2^\mathbb{N} \to A \cup \{0^\mathbb{N}\}$ is total and continuous, hence has countable image by Lemma 5.1.
  - Countable union $B_K = \bigcup_n b_n(2^\mathbb{N} \times 2^\mathbb{N})$ misses some $a_{\gamma^*} \in A$. For all $w \in 2^\mathbb{N}$, $\pi_1(K(\iota(\gamma^*, w))) \in \mathrm{dom}(\widehat{P_{-\gamma^*}})$ where $\widehat{P_{-\gamma^*}} = P$ pointwise. Crucially, this preserves the full set equality $(\widehat{P_{-\gamma^*}} \times R)(K(\iota(\gamma^*, w))) = (P \times R)(K(\iota(\gamma^*, w)))$ **even when $R$ is arbitrarily multi-valued and partial**, giving $q_{\gamma^*} \le_W^c \widehat{P_{-\gamma^*}} \times R$.
  - Minimality of $R$ at $\gamma^*$ gives $R \le_W^c \widehat{S_{\gamma^*}}$; monotonicity of $\times$ and transitivity of $\le_W^c$ yield $q_{\gamma^*} \le_W^c \widehat{P_{-\gamma^*}} \times \widehat{S_{\gamma^*}}$, contradicting Claim 2. **Sound, zero gaps.**

### Section 6 (`PROOF.md:221-227`): Scope and Non-Claims
- Accurately discloses ZFC (well-ordering of $2^\mathbb{N}$ of size $\mathfrak{c}$, consistent with HP13), absence of peer review and Lean 4 formalization, non-claim of ZF/Borel witnesses, and finite-model scope of `verify.py`.

---

## 3. Execution, External AST Audit, Hygiene, and Clean-Room Verification

### Exact Execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/higuchi-1101.0112-weihrauch-brouwer/verify.py
```
Exit code: `0`

Verbatim stdout:
```text
PASS: higuchi-1101.0112-weihrauch-brouwer (AST pure exact-int +-*; Cantor locality verified; Thm1 C-hat-not-Heyting sims=100 [C0=34,C1=33,C2=33]; Thm2 C*-not-Brouwer sims=100 [Sub1=50,Sub2=50,rm_hits=100]; Thm3 C-hat-not-Brouwer Claim1+Claim2 sims=100+CB-kernel verified)
```

### Independent External AST Audit of `verify.py`
- `AST_NODES=4168`
- `AST_IMPORTS=['ast', 'builtins', 'random']`
- `AST_BINOPS=['Add', 'Mult', 'Sub']`
- `AST_AUGOPS=[]`
- `AST_UNOPS=['Not', 'USub']`
- `AST_CONST_TYPES=['NoneType', 'bool', 'int', 'str']`
- `AST_BANNED_NAMES_HIT=[]`
- `AST_FLOAT_OR_COMPLEX_NAMES=['complex', 'float']` (exclusively inside `check_ast_purity` at `verify.py:59`: `assert not isinstance(node.value, (float, complex))`; zero float/complex literals or calls anywhere)
- `PYCACHE_HITS=[]` (zero `__pycache__` or `.pyc` files)

### `PROOF.md` Hygiene Check
- Lines: `227`, bytes: `45,425`
- Display math `$$` count (outside code spans / `\$`): `50` (`even=True`)
- Inline math `$` count (outside code spans / `\$` / `$$`): `1610` (`even=True`)
- Leak scan (`file://`, `notes/`, `## Literature Check`, `\newcommand`, `\def\`, `\DeclareMathOperator`, `http://`, `https://`, `swarm`, `coordinator`, `audit-`, `watch-`, `TARGET.md`): `[]` (zero hits)

### Independent Zero-Shared-Code Clean-Room Checks
Executed independently from scratch in memory under `.venv/bin/python -B -W error -u` (exit `0`), covering edge cases beyond `verify.py`:
- `CR_TOKEN_1=CANTOR_BINARY_LOCALITY_PASS_100x100_M0_TO_39` — exact Cantor pairing bijection + $\mathrm{cp}(n,j) \ge n$ on $100 \times 100$ grid and binary-pair modulus bound for all $L \in [0, 39]$ (including $m = 0$).
- `CR_TOKEN_2=LEMMA21_MONOTONE_EXTENSION_PASS` — explicit Lemma 2.1 monotone-prefix map $\psi$ on a non-closed domain with both non-extendable limit points ($0^\mathbb{N}$, $10^\mathbb{N}$) and a continuously extendable limit point ($2^\mathbb{N} \mapsto 5^\mathbb{N}$): verified monotonicity on all tested prefix pairs (including off-domain branches), exact recovery on $\mathrm{dom}(F)$, non-extension at non-extendable limits, and continuous extension at $2^\mathbb{N}$.
- `CR_TOKEN_3=THM1_EDGES_PASS_M0=30_DIV=30_C1=30_C2=30` — Theorem 1 diagonalization including edge cases $m = N = 0$ and Case 2 where $H_\alpha$ converges on $\vec{o}_{\mathrm{temp}}$ (bit 0 = 1) but diverges on switched $\vec{o}^*$.
- `CR_TOKEN_4=THM2_EDGES_PASS_M0=30_DIV=30_S1=60_S2=30` — Theorem 2 diagonalization including $M = 0$ ($U = \emptyset$, $m = 0$), $H_\alpha$ divergence, and malformed leading digit $y(0) \neq 1$ / $z(0) \neq 1$.
- `CR_TOKEN_5=THM3_MULTIVALUED_FINAL_STEP_PASS` — Theorem 3 Final Step verified with genuinely multi-valued $R$ ($|R(r)| = 2$).
- `CR_TOKEN_6=LATTICE_ADJUNCTION_ORIENTATION_PASS` — independent verification of Heyting and Brouwer adjunction definitions on finite test lattices ($M_3$ and $2^3$).

---

## 4. Blocking Defects vs. Minor Non-Blocking Notes

### Blocking Defects
- **None.**

### Minor Non-Blocking Notes
1. **VoR Metadata Discrepancy (External Source Note):** The Episciences landing page (`http://lmcs.episciences.org/1124`) lists the license as `arXiv.org - Non-exclusive license to distribute`, whereas the compiled *LMCS* VoR PDF p. 17 explicitly states `Creative Commons Attribution-NoDerivs License` (CC-BY-ND 2.0), and the PDF header formats the issue number with a leading zero (`Vol. 9(2:02)2013` / `DOI:10.2168/LMCS-9(2:02)2013`). `PROOF.md`'s citation `9(2:2):1–17, 2013` is standard shorthand and resolves identically via DOI.
2. **Standard Domain/Singleton Shorthand (`PROOF.md:52-53, 149, 200`):** `PROOF.md` writes `on dom(P) × dom(Q)` for `{\langle p, q \rangle : p \in dom(P), q \in dom(Q)}` and identifies singleton outputs of single-valued functions with their unique elements (e.g., $o := \langle f^*(p'), m g_m^*(r'_m) \rangle$), following Higuchi–Pauly's own convention throughout HP13.
3. **Self-AST Checker `Name` Reference (`verify.py:59`):** `check_ast_purity` uses `isinstance(node.value, (float, complex))`, introducing `ast.Name` nodes `float` and `complex` inside the checker itself (never called; zero float/complex literals or arithmetic exist).

---

## 5. Final Verdict

**`PASS`** — All three open questions from Higuchi–Pauly (*LMCS* **9**(2:02):1–17, 2013, Section 6, p. 16) are resolved in the negative with complete, self-contained, ZFC-rigorous proofs and a verified pure exact-integer finite-model companion script.
