# Blind Adversarial Audit: `targets/hyvernat-lmcs2011-fincoh-diff-exp`

- **Target:** `targets/hyvernat-lmcs2011-fincoh-diff-exp/` ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py))
- **Primary source inspected:** Pierre Hyvernat, *From Coherent to Finiteness Spaces*, *LMCS* **7**(3:15), 2011, pp. 1–7 (`arXiv:0905.4059v5`, `lmcs-coherence.tex`, 653 lines, fetched via `tools/arxiv_fetch.py eprint 0905.4059v5`)
- **Date:** `2027-01-01`
- **Audit mode:** Strictly blind (inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and `arXiv:0905.4059v5`; did not open `notes/` or `scratch/`)
- **Verdict:** **`PASS`**

---

## 1. Explicit Validity and Non-Triviality Statement

- **Validity:** **Valid.** Every main claim in [PROOF.md](PROOF.md) — Lemma 1, Theorem 1, Corollary 1, the categorical subsumption of **(A1)–(A6)**, Theorem 2 (including Properties (1)–(5), Case 1, Splitting Lemma **(S1)–(S3)**, and Case 2), Theorem 3, and Theorem 4 — is mathematically sound, complete, and self-contained. No hidden assumption, edge-case failure (including empty webs/sets, non-trivial $|!0|$, or the qualitative rig $\mathbb{B}$ with $1 + 1 = 1$), or unstated axiom breaks any step.
- **Non-triviality & resolution of Hyvernat's question:** **Genuinely non-trivial and genuinely settles the open problem.** Hyvernat (2011, pp. 6–7) only ruled out clique-restricted set and multiset exponentials (using the finite isomorphism $K_n \simeq K_n^\perp$) and the four non-uniform coherent-space variants. Showing that Ehrhard's unrestricted multiset exponential $\mathcal{F}_!$ already fails to be coherent at $C = (K_\omega^\perp \otimes K_\omega)^\perp$ requires a genuine Ramsey/fat-tree rank-peeling argument (Theorem 1 & Corollary 1), and ruling out *every* **(A1)–(A6)** exponential on $\mathbf{FinCoh}$ with arbitrary countable webs and no monotonicity or $\mathbf{Rel}$-lifting assumption (Theorem 2), supplemented by the Seely-free locally monotone impossibility (Theorem 3) and the sharp uncountable counterexample $J \circ \mathcal{F}$ on $\mathbf{FinCoh}_{\mathrm{all}}$ (Theorem 4), decisively settles Hyvernat's open question (`lmcs-coherence.tex`, lines 640–642) for all standard categorical models of the algebraic and differential $\lambda$-calculi over $\mathbf{FinCoh}$. Web searches for citing literature show no prior published resolution of this question.

---

## 2. Primary-Source & Definition Verification (`arXiv:0905.4059v5`)

All citations, metadata, and verbatim quotes against `lmcs-coherence.tex` (653 lines) were verified directly:
- **Title, dates, pagination:** `\title{From Coherent to Finiteness Spaces}` (L66), pp. `1--7` (L55), submitted `Feb. 3, 2011` (L58), published `Sep. 22, 2011` (L59), DOI `7 (3:15) 2011` (L52).
- **Countable webs:** L99 (*"the basic objects are countable reflexive non-oriented graphs"*), L132–133 (*"a finiteness space is given by a countable set $|\mathcal{F}|$, called its web"*), and Hyvernat's usage of "countable" includes finite graphs (L480 explicitly writes *"infinite countable"*; L568–570 uses finite $K_n$).
- **Qualitative rig & core lemmas:** L129 ($\{0, 1\}$ with $1 + 1 = 1$), L220 (`l:easy`), L278 (`l:neg`), L318 (`l:tensor`), L518–522 & L571–573 (isomorphisms in $\mathbf{Fin}$ / $\mathbf{FinCoh}$ are bijections on webs), L555–562 (definition of $\mathbf{FinCoh}$ as full linear subcategory of $\mathbf{Fin}$ with $\mathbf{FinCoh}[C, D] = \mathcal{F}((C \otimes D^\perp)^\perp)$), L565–586 (clique-restricted set and multiset obstructions), L589–637 (four non-uniform variants).
- **Open problem verbatim (L640–642):** Exact match (*"Finding an appropriate notion of exponential to extend this category to a model of the algebraic $\lambda$-calculus, or better yet, of the differential $\lambda$-calculus is thus left open at this point."*).
- **Preliminaries (§2):** Morphism test $|r \cap (U \times V)| < \infty$ (checked including empty $U$ or $V$), direct/inverse images preserving $\mathcal{F}$ and $\mathcal{F}^\perp$, $X \mathbin{\&} Y$ as categorical product/biproduct, zero object $0 = (\emptyset, \emptyset)$, tensor unit $1$, points $f_S^D$, and all isomorphisms for $K_\omega$, $A = K_\omega^\perp$ ($A \cong A \mathbin{\&} A$ and $A \cong 1 \mathbin{\&} A_{\neq a}$ as finiteness spaces, though not as graphs), and $C = (K_\omega^\perp \otimes K_\omega)^\perp$ ($C \cong C \mathbin{\&} C$, $C_{\ge k} \cong C$, $\psi_k : C_{\ge k} \xrightarrow{\sim} A \mathbin{\&} C_{\ge k+1}$) are all verified correct.

---

## 3. Line-by-Line Mathematical Verification

### 3.1 Lemma 1, Theorem 1, and Corollary 1 (§3)
- **Lemma 1 (Partition regularity of fat sets):** Transfinite decreasing peeling $(B_\alpha)$ terminates below the Hartogs number $\omega_1$ using a fixed bijection $\mathrm{enum} : \mathbb{N} \xrightarrow{\sim} \mathbb{N}^{<\omega}$ (pure ZF, since $B_\alpha \setminus B_{\alpha+1}$ are pairwise disjoint). Nonempty $B_\theta$ is directly fat; when $B_\theta = \emptyset$, $\gamma_x = \min\{\beta \le \theta : x \notin B_\beta\}$ is a successor $\mathrm{rk}(x) + 1$, giving $M(x) \in \mathbb{N}$ enforcing strict ordinal drop $\mathrm{rk}(y) < \mathrm{rk}(x)$ for every $y \in B$ with $x \sqsubset y \land y(|x|) > M(x)$. Selecting an $\mathrm{rk}$-minimal $y \in Y \subseteq B$ and extending to $z \in T$ with $z(|y|) > M(y)$ preserves $z(|x|) = y(|x|) > M$ (since $|x| < |y|$), giving a contradiction and proving that $T \setminus B$ is itself fat (not merely fat-containing). Induction on $m \ge 1$ handles finite covers (noting $B_0 \subseteq T$ automatically when $T = \bigcup B_j$).
- **Theorem 1:** Greedy clique construction $F_k = \{z_0, \dots, z_{m_k - 1}\}$ halts at finite $m_k \ge 1$ (else $\{z_t\}$ is an infinite clique with unbounded coordinate $i_k$, contradicting `(C)`). Branch restriction $S_k = (T_k)_{\sqsupseteq s_k}$ with $s_k(i_k) > m_k$ is fat and covered by the $m_k$ non-neighborhoods $\{y \in S_k : y \not\sim z\}$. Lemma 1 produces $x_k \in F_k$ and fat $T'_{k+1}$, and cone restriction yields $r_{k+1} \in T_{k+1}$ with $|r_{k+1}| > |r_k|$. Pairwise non-adjacency holds for $j < k$ via $x_k \in T_k \subseteq T_{j+1}$, and $|r_k| \ge k$ gives $r_{i+1} \sqsubseteq r_k \sqsubseteq x_k$ for all $k \ge i + 1$, so $x_k(i) = r_{i+1}(i)$ for all $k \ge i + 1$. Thus $F_i^*$ has at most $(i + 1) + 1 = i + 2$ elements (nonempty via $x_{i+1}(i)$) and $I \subseteq B_f$ with $f(i) = \max(F_i^* \cup \{0\})$.
- **Corollary 1:** Injective embedding $\iota(s) = [(i, s(i)) : 0 \le i < |s|] \in \mathcal{M}_f(\mathbb{N}^2)$ (and $s \mapsto (s(0)+1, \dots, s(|s|-1)+1, 0, \dots)$ for $\mathbb{N}^{<\omega}_{\mathrm{pad}}$) cleanly pulls back $\smile_G$ to a graph violating Theorem 1. The uniqueness derivation $\mathcal{F}(!C) = \mathcal{F}_!(C)$ for any lift of $\mathbf{Rel}$'s multiset exponential works correctly (including $k = 0$ empty multiset sum in $g_S^! = \{[]\} \times \mathcal{M}_f(S)$ and finite $\{[]\} \in \mathcal{F}(!1)$). The contrast with Hyvernat p. 6 is exact.

### 3.2 Axioms (A1)–(A6) and Theorem 2 (§4)
- **Categorical coverage:**
  - *Bierman LECs with binary Seely isos:* **(A1)–(A4)** hold by definition; **(A5)** holds via $\mathrm{e}_0 = !0_{1,0} \circ \mathrm{m}_0$ (verified using naturality and monoidality of $\mathrm{weak}$ and $\mathrm{contr}$). The co-Kleisli Yoneda derivation of **(A6)** under standard Girard evaluation was independently checked: letting $h = \langle g \circ !\pi_1, \mathrm{der}_Y \circ !\pi_2 \rangle$, one gets $\nu_{!Y \multimap W, Y} \circ h^! = ((g \circ !\pi_1)^! \otimes (\mathrm{der}_Y \circ !\pi_2)^!) \circ \mathrm{contr} = (g^! \otimes \mathrm{id}_{!Y}) \circ \nu_{X, Y}$, and composing with $\mathrm{der}_{!Y \multimap W} \otimes \mathrm{id}_{!Y}$ yields $(g \otimes \mathrm{id}_{!Y}) \circ \nu_{X, Y}$; postcomposing with linear evaluation gives $\tilde{g} \circ \nu_{X, Y}$. Since precomposition by $\nu_{X, Y}$ is automatically natural in $W$ and yields a bijection for every $W$, Yoneda gives $\nu_{X, Y}$ invertible.
  - *New-Seely, Benton LNL, Lafont, and differential storage categories (with monoidal coalgebra modality):* All verified; in particular $\mathrm{e}_0 = \mathrm{weak}_0^{-1}$ satisfies **(A5)**, LNL adjunctions give **(A1)–(A6)** via strong symmetric monoidality of $F$ and product preservation of $G$, Lafont's cofree commutative comonoid is a special case with $\mathbf{Comon}(\mathbf{FinCoh})$, and the differential storage hypothesis carefully specifies a monoidal coalgebra modality with Seely isomorphisms.
- **Step 1 (Properties 1–5):** Checked verbatim, including $S = \emptyset$ and empty projections; requires only **(A1)–(A5)**. Finiteness of $M_D = K_D \cap Z_D$ follows from $K_D \in \mathcal{F}(!D)^\bot$ and $Z_D \in \mathcal{F}(!D)$, nonemptiness from Property (3) at $S = \emptyset$, and isomorphism invariance from bijectivity of $!\phi$.
- **Step 2 (Case 1, $K_1 \cap Z_1 \cap E = \emptyset$):** Choosing $y_S \in K_{K_\omega} \cap P_S^{K_\omega}$ and projecting along $\pi_n = \{(n, *)\}$ for $n \in S \setminus S'$ yields a sound injection $\mathcal{P}(\mathbb{N}) \hookrightarrow |!K_\omega|$, contradicting countability of $|!K_\omega|$.
- **Step 3 (Splitting Lemma (S1)–(S3)):** Checked verbatim. In **(S3)**, expanding canonical associators confirms $(\Delta \otimes \Delta) \circ \Delta = (\mathrm{id} \otimes \Delta \otimes \mathrm{id}) \circ (\Delta \otimes \mathrm{id}) \circ \Delta$, which is fixed by $\sigma_{23} = \mathrm{id} \otimes \sigma \otimes \mathrm{id}$ via cocommutativity, yielding $\mathrm{contr}_D \circ \theta = (\theta \otimes \theta) \circ \sigma_{23} \circ (\mathrm{contr}_X \otimes \mathrm{contr}_Y)$ and the pointwise equivalence (since $\theta$ is a bijection).
- **Step 4 (Case 2, $K_1 \cap Z_1 \cap E \neq \emptyset$):**
  - $|M_A| = |M_A|^2$ and $|M_C| = |M_C|^2$ with $1 \le |M_A|, |M_C| < \infty$ force $|M_A| = |M_C| = 1$, and $A \cong 1 \mathbin{\&} A$ forces $|M_1| = 1$ (no division by zero, and never assumes $|!0| = 1$!).
  - For $M_1 = \{b_0\}$ and any $D$ with $M_D = \{z_D\}$, naturality $\mathrm{weak}_D \circ !f_T^D = \mathrm{weak}_1$ yields $z \in K_D$ with $(b_0, z) \in !f_T^D$; $b_0 \in Z_1$ forces $z \in Z_D$ hence $z = z_D$; $b_0 \in E$ then forces $z_D \in P_T^D$ (verified even for $T = \emptyset$).
  - $u_a = \theta_a(e_1, z_{A_{\neq a}})$ cleanly satisfies $u_a \in P_F^A$ for finite $F \ni a$ (including $F = \{a\}$) and $(u_a, a) \in \mathrm{der}_A$ via **(S1)** and naturality of $\mathrm{der}$.
  - Recursive $w_s^{(k)}$ satisfies **(i)** and **(ii)** ($\mathrm{Supp}_{C_{\ge k}}(w_s^{(k)}) = S_s^{(k)}$) by simultaneous induction on $|s|$; head and tail derivations via counits, **(S3)**, **(S1)**, and naturality of $\mathrm{der}$ are completely exact.
  - Injectivity of $s \mapsto w_s = w_s^{(0)}$, Property (5) verifying `(C)` on the pulled-back graph $G$, and Theorem 1 giving an infinite anticlique inside $P_{S_f}^C \in \mathcal{F}(!C)$ close the contradiction cleanly. (Sanity-checked where the proof rightly fails in $\mathbf{Coh}$, $\mathbf{Fin}$, $\mathbf{Rel}$, and $\mathbf{FinCoh}_{\mathrm{fin}}$.)

### 3.3 Theorem 3 (§5) & Theorem 4 (§6)
- **Theorem 3:** Extension of `l:neg`, `l:tensor`, `l:plus`, and morphism composition to $\mathbf{FinCoh}_{\mathrm{all}}$ holds (using countable subsets + infinite Ramsey). Inductive construction of $y_1, \dots, y_k \in P_{S_s}^C$ uses only Property (2), Property (3) ($\mathrm{contr}_C(P_{S_s}^C) = P_{S_s}^C \times P_{S_s}^C$), right counit, cocommutativity, coassociativity, and Property (5). Point-monotonicity embeds $w_s \in P_{S_f}^C$ for $s \in B_f$, contradicting Theorem 1 without using **(A6)** or countability.
- **Theorem 4:** Part 1 holds because Steps 1, 3, 4 of Theorem 2 never invoke countability of $|!D|$. Part 2 constructs $J \dashv G$ cleanly: $J(S)$ is edgeless ($\mathcal{F}(J(S)) = \mathcal{P}_{\mathrm{fin}}(S)$), $J$ is strong symmetric monoidal, $G(X) = \mathcal{F}(X)$ satisfies $\mathbf{FinCoh}_{\mathrm{all}}[J(S), X] \cong \mathbf{Set}[S, G(X)]$ naturally, inducing a Benton LNL adjunction (via doctrinal adjunction) and hence a new-Seely comonad $! = J \circ G$ satisfying **(A1)–(A6)**, with $K_1 \cap Z_1 \cap E = \emptyset$ and left-additive CCC co-Kleisli category (also checked that pairing and projections preserve coordinatewise union/zero). Totality of $\mathrm{weak}_1$ on $|!1|$ cleanly rules out any codereliction $c : 1 \to !1$.
- **Scope boundaries (§7) & `1 ⊕ X` remark:** All four scope boundaries are completely honest and accurate; the parenthetical remark on countably cofinal $\mathcal{F}(X)$ (with $\mu \sim \nu \iff r(\mu) = r(\nu)$ for $r(\mu) = \min\{n : \mathrm{supp}(\mu) \subseteq S_n\}$) holds.

---

## 4. Independent Verification of `verify.py` and Hygiene

- **Execution:** `shasum -a 256` = `3a761fff162fd0ba346b6b7cc9eed47a37185211b97f285befbe19fc3ec5805c`. Direct run of `timeout 25 .venv/bin/python -u -B -W error targets/hyvernat-lmcs2011-fincoh-diff-exp/verify.py` exited with code **`0`**:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7021`
  - `SUITE1_FINCOH_BASE=PASS kn_2_5=OK p4_dual=OK nonunif_2v=OK c22_grid=OK`
  - `SUITE2_FAT_PEELING_THM1=PASS peeled_b=1 peeled_comp=4 graphs=4 neg_KS=OK`
  - `SUITE3_THM2_SPLIT_WITNESS=PASS case1_jp=OK case2_relset=OK split_S123=OK fail_A4=OK`
  - `SUITE4_THM3_THM4=PASS thm3_c32=OK j_tensor=OK jp_func=OK adj_256=OK left_add_only=OK no_coder=OK`
  - `ALL_CHECKS_PASSED`
- **Soundness:** Strictly pure-integer arithmetic (`+`, `-`, `*`), zero floats/complex, `signal.alarm(30)`, self-audited AST, and matches [PROOF.md](PROOF.md) §7 and [TARGET.md](TARGET.md) (explicitly framed as finite sanity checks and negative controls, not exhaustive verification of the infinitary theorems).
- **Hygiene & KaTeX:**
  - `PROOF.md`: `254` lines, `53,858` B, EOF newline `True`, `$$` count `40` (even), single `$` count `1816` (even), `0` per-line odd `$`, `0` KaTeX hazards, `0` file-URI / worker / `#seq` / `notes/` / `scratch/` / absolute-path leaks, `2/2` relative links valid (`TARGET.md`, `verify.py`).
  - `TARGET.md`: `62` lines, `8,277` B, EOF newline `True`, `$$` count `0`, single `$` count `142` (even), `0` per-line odd `$`, `0` leaks (only standard YAML frontmatter `owner: scout-1`), `6/6` relative links valid, no invented untested stdout.
  - `verify.py`: `802` lines, `32,089` B, EOF newline `True`.

---

## 5. Minor Non-Blocking Observations (No Respin Required)

1. **Subscript notation (`PROOF.md` §4, Bierman LEC bullet):** `\mathrm{ev}^{\mathrm{lin}}_{Y, W}` denotes linear evaluation $(!Y \multimap W) \otimes !Y \to W$; writing `\mathrm{ev}^{\mathrm{lin}}_{!Y, W}` is slightly cleaner, though unambiguous in context.
2. **Pure-ZF explicitness (`TARGET.md` L39 vs. `PROOF.md` §3):** The claim that Theorem 1 & Corollary 1 hold in pure ZF is true because Lemma 1's peeling core is canonical (taking the least $j$ with nonempty canonical core and $\mathrm{enum}$-least $r_{k+1}$ in Theorem 1 Step 3 avoids Dependent Choice); `PROOF.md` only writes $\mathrm{enum}$ explicitly in Lemma 1 and Theorem 1 Step 1.
3. **Left-additive CCC & doctrinal adjunction (`PROOF.md` §6, Theorem 4(2)):** Could optionally add one clause noting $G$ inherits its lax symmetric monoidal structure from strong symmetric monoidal $J$ by doctrinal adjunction, and projections/pairing preserve coordinatewise union/zero (both immediate).
4. **`verify.py` minor cosmetics:** Line 15 docstring says `"depth-3 trees"` while the script checks depth-2 (3-level) branch-3 and depth-1 branch-5 trees; lines 608–613 check the `1 ⊕ X` failure of **(A4)** via `dig_0(bot) = {inr(bot)}` (failing the `weak` clause of **(A4)**) whereas `PROOF.md`'s §6 remark checks the comonadic `dig_0(*_0) = {*_0, *_1}` (failing the `contr` clause of **(A4)** — both valid refutations of **(A4)**); lines 585–605 insert the known finite `Rel`-set values `u_a = {a}` and `w_s = s_set` directly rather than computing them recursively via `theta_a, theta_k` (still checking `der`, `supp_set`, and `promoted_point`).

---

PASS
