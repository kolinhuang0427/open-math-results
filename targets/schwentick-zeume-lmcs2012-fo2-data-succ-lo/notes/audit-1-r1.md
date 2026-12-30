# Blind Pro R1 Audit: `schwentick-zeume-lmcs2012-fo2-data-succ-lo`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/`
- **Verdict:** **`R1 PASS`** (`0` blocking flaws; `0` proof gaps; `2` tiny non-blocking exposition/scope notes `N1`–`N2`, plus SHA receipt clarification `N3`)
- **Label:** `written proof, internally audited` *(not external peer review; not Lean 4)*
- **Blindness:** Audited strictly against the primary VoR PDF (`lmcs715.pdf`, `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`, *LMCS* **8**(1:15), 2012, pp. 1–27), `TARGET.md`, `notes/attack-2-proof.md`, and `notes/attack-2-verify.py`. Did not inspect any `watch-*` or scout notes.

## 1. Audited Artifact SHA-256 Receipts

| File | SHA-256 |
|---|---|
| [TARGET.md](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/TARGET.md) | `2869d7e97c5f49fc56b441804bd2f3c28b51c71cd8b3fdf4cba07689a43125a7` |
| [notes/attack-2-proof.md](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/attack-2-proof.md) | `693b1157558b979a707f467b04355f928237e8d55373c0dee896c860f4ee367c` |
| [notes/attack-2-verify.py](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/attack-2-verify.py) | `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9` |
| Primary VoR PDF (`lmcs715.pdf`) | `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04` |

## 2. Primary-Source Statement, Model Fidelity, and Scope Boundary

- **Exact verbatim statement checked in `lmcs715.pdf` (Section 5, p. 26):**
  > *"The lower bound for finite satisfiability of $\mathrm{FO}^2(\le_1; \preceq_2)$ from Theorem 4.1 does not immediately carry over to $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ as the translation of a $\mathrm{FO}^2(\le; \preceq)$ formula $\phi$ into a $\mathrm{FO}^2(\Sigma, \le, \preceq)$ formula might yield an alphabet of exponential size in $|\phi|$. Thus, there remains a gap between the $\mathrm{EXPSPACE}$ upper bound from Corollary 3.2 and the $\mathrm{NEXPTIME}$ lower bound from `[BMS+06]`."*
- **Exact data-word semantics verified (`lmcs715.pdf` §2 pp. 4–6, Corollary 3.2 p. 6, Theorem 3.9 p. 18):**
  - A finite data word over a non-empty finite alphabet $\Sigma$ is a non-empty sequence $(\sigma_1, d_1)\cdots(\sigma_m, d_m) \in (\Sigma \times \mathbb{N})^+$, inducing linear order $\le_1$ on positions $\{1, \dots, m\}$, total preorder $\preceq_2$ ($i \preceq_2 j \iff d_i \le d_j$; explicitly allowing non-singleton $\sim_2$-equivalence classes, p. 5), optional partial successor $S_2$ ($(i, j) \in S_2 \iff d_i + 1 = d_j$), and partitioning unary predicates $\{\sigma(x) : \sigma \in \Sigma\}$.
  - Upper bound: $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2]) \in \mathrm{EXPSPACE}$ (Corollary 3.2 p. 6, Theorem 3.9 p. 18).
  - Note on Schwentick–Zeume Theorem 4.1 (pp. 18–21): Theorem 4.1 proved `EXPSPACE`-hardness of $\mathrm{FO}^2(\le_1, \preceq_2)$ with overlapping unary predicates, *not* $\mathrm{FO}^2(\le_1, \le_2)$ (two linear orders). Crucially, `attack-2-proof.md` does **not** misattribute $\mathrm{FO}^2(\le_1, \le_2)$ hardness to Theorem 4.1; instead, Section 3 gives a **completely self-contained** proof of `EXPSPACE`-hardness of equality-free $\mathrm{FO}^2(\le_1, \le_2)$ with overlapping unary predicates (crediting Bednarczyk–Kojelis–Szymański `arXiv:2610.20937v2`, Kieroński 2006, Benaim et al. 2016, Dietz 1982, and Chandra–Kozen–Stockmeyer 1981).
- **Strict L15 scope boundary (`N1`):** As `attack-2-proof.md` §1.3 explicitly records, this resolves **completely** the Section 5 p. 26 explicit-alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ gap for $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ (for every non-empty $\Sigma$, even fixed $|\Sigma| = 1$, without $S_2$ and without equality `=`). The separate `Table 1` Row 2 Col. 1 cell $\mathrm{FO}^2(\Sigma, +1_l, \preceq_p)$ (position successor + data linear order) and single-occurrence explicit-alphabet $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ are distinct open questions explicitly excluded from this claim.

## 3. Section-by-Section Independent Proof Audit

1. **Section 2 (Theorem 1 — Elimination of Overlapping Unary Predicates over $(\le_1, \preceq_2)$):**
   - **Syntax, variable discipline, and AST size bounds (§2.2):** Verified every helper formula ($\mathrm{top}_v$, $\mathrm{ge}_{r, v}$, $\mathrm{after}_{r, v}$, $\mathrm{slot}_{i, v}$, $\theta_{i, v}$, $M_v$) and bound-variable shadowing between $(x, y)$ and $(y, x)$. Every helper has exactly one free variable ($\mathrm{fv} = \{v\}$), uses strictly $\{x, y\}$, contains zero unary predicates, and preserves equality-freeness ($u <_1 v := u \le_1 v \wedge \neg(v \le_1 u)$). Verified exact AST node counts ($|\mathrm{top}_v| = 6$, $|M_v| = 18$, $|\mathrm{ge}_{r, v}| = 10r + 1$, $|\mathrm{after}_{r, v}| = 10r + 4$, $|\mathrm{slot}_{i, v}| = 20i + 20$, $|\theta_{i, v}| = 20i + 25$) and global bound $|\widehat{\phi}| \le (20k + 25)|\phi| + 20 = O(|\phi|^2)$ (including $k = 0$), computable in deterministic logspace.
   - **Lemma 2.1 (Helper semantics):** Verified all 5 items on arbitrary finite non-empty $(\le_1, \preceq_2)$-structures. In particular, $E_{\max}(\mathfrak{B})$ is always non-empty ($L \ge 1$) and $M^{\mathfrak{B}}$ picks the unique $\le_1$-minimal element of each non-top $\sim_2$-class, so $\sim_2$ collapses to equality on $M^{\mathfrak{B}}$.
   - **Lemma 2.2 (Soundness):** Clean and unconditional — requires **no** assumption on the ruler length $L = |E_{\max}(\mathfrak{B})|$ (works verbatim even when $L = 1$, $L \le k$, or $L > k + 1$, or when multiple bit-points share a slot, or when $\sim_2$-classes contain arbitrary extra points). The conjunct $\exists x\, M_x(x)$ guarantees $A := M^{\mathfrak{B}} \ne \emptyset$; Lemma 2.1(5) guarantees $\preceq_2^{\mathfrak{B}} \upharpoonright A$ is antisymmetric (a genuine linear order); setting $U_i^{\mathfrak{A}} := \{a \in A : \mathfrak{B} \models \theta_{i, x}[a]\}$ makes the structural induction $\mathfrak{A}(\mathfrak{B}), \nu \models \psi \iff \mathfrak{B}, \nu \models \mathrm{rel}(\psi)$ hold for every subformula $\psi$ of $\phi$ (including deep variable shadowing inside $\forall x \forall y$).
   - **Lemma 2.3 (Completeness):** Euclidean division $x = q(N + 1) + t$ ($0 \le t \le N$) guarantees strictly distinct $x$-coordinates across main points $m(a) = (r_1(a), r_2(a))$, ruler points $s_j = (j(N + 1), N + 1)$ ($1 \le j \le k + 1$), and bit points $b_i(a) = (i(N + 1) + r_1(a), r_2(a))$ (works for $k = 0$ and $N = 1$ too). Total size $\le (k + 1)(N + 1)$, $y$-ranks are gap-free $\{1, \dots, N + 1\}$, $s_{i+1}$ lies at height $N + 1$ so it never interferes with $E_a$ ($y \le N$), and $m : \mathfrak{A} \xrightarrow{\sim} \mathfrak{A}(\widehat{\mathfrak{A}})$ is an exact isomorphism.
   - **Proposition 2.4 (Linear-size variant for $|\Sigma| = k + 1$):** Verified soundness, completeness (Euclidean division by $k + 1$ separates $M$ and $B_1, \dots, B_k$), unique-symbol partitioning, and $O(|\phi|)$ size bound. **Sound.**

2. **Section 3 (Self-Contained `EXPSPACE`-Hardness of Equality-Free $\mathrm{FO}^2(\le_1, \le_2)$):**
   - **ATM normal form & $\mathcal{A}_N$ (§3.1):** Since every computation path halts in strictly fewer than $2^N$ steps, every non-halting configuration occurs at depth $\le 2^N - 2$, so its head position is $p \le 2^N - 2 < 2^N - 1$; hence every valid $+1$ move stays in $[0, 2^N - 1]$ (satisfying $\neg(C(y) = 2^N - 1)$) and every valid $-1$ move has $p \ge 1$ (satisfying $\neg(C(y) = 0)$).
   - **Bit formulas, $\varphi_{\mathrm{tree}}$, and $\varphi_{M, u}$ (§3.2):** Verified MSB-first `bit_eq`, `bit_ge_const` (even for $n = 0$), and `bit_plus1` (no wrap-around at $2^N - 1$). Verified $\Phi_1$–$\Phi_8$, $\psi_{(q', a', \pm 1)}$ (cell-$0$ transition handled cleanly in both directions), $\Phi^\exists_{q, a}$, and $\Phi^\forall_{q, a}$. Checked every occurrence of $\downarrow^+$ in $\varphi_{M, u}$: $\varphi_{M, u}$ is strictly universal, equality-free, and $\downarrow^+$-negative in NNF.
   - **Lemmas 3.2, 3.3, 3.4 & Proposition 3.5 (§3.3):** Verified `junk`-branch interactions (accepting parents and existential right children) against $\Phi_2, \Phi_3, \Phi_7, \Phi^\exists, \Phi^\forall$; verified the non-injective pullback homomorphism $h : A_N \to B'$ preserves/reflects all unary predicates of $\sigma_{\mathrm{enc}} \cup \sigma_{\mathrm{aux}}$ and reflects negative $\downarrow^+$-literals via transitivity of $\downarrow^+_{\mathfrak{B}'}$; verified Dietz pre-order/post-order equivalence $a \downarrow^+_{\mathcal{A}_N} b \iff (a <_1 b \wedge b <_2 a)$ and transitivity of $(x <_1 y \wedge y <_2 x)$ on arbitrary $(\le_1, \le_2)$-structures. **Sound.**

3. **Section 4 (Theorem 2 — Main Result):**
   - Composing Proposition 3.5 with Theorem 1 gives a polynomial-time reduction to pure equality-free $\mathrm{FO}^2(\le_1, \preceq_2)$ with zero unary predicates, size $O(N^3) = \mathrm{poly}(n)$. For any non-empty finite alphabet $\Sigma$ (even fixed $|\Sigma| = 1$), labeling every element with a fixed $\sigma_0 \in \Sigma$ gives a gap-free finite data word $w \in (\Sigma \times \mathbb{N})^+$ satisfying $\widehat{\psi}_u$ (and $\widehat{\psi}_u \wedge \forall x\, \sigma_0(x)$ if explicit mention of $\Sigma$ is required) in both $\mathrm{FinOrd}(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FinOrd}(\Sigma, \le_1, [\preceq_2, S_2])$. Together with Schwentick–Zeume Corollary 3.2 / Theorem 3.9, this establishes `EXPSPACE`-completeness. **Sound.**

## 4. Verification Execution & Independent Checks

1. **Author verifier executed verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/attack-2-verify.py
   ```
   Exit code `0` (`<2s`):
   ```text
   PASS [Exact Size Identities]: top=6, M=18, ge_r=10r+1, after_r=10r+4, slot_i=20i+20, theta_i=20i+25
   PASS [Reduction Tests]: completeness=300, exhaustive_soundness=3165 (all 633 preorders x 5 sentences), random_soundness=525
   PASS [End-to-End ATM Tests]: N=1 pure |Sigma|=1 model (|B|=38, |phi_pure|=18122), 3 adversarial mutations rejected, rejecting exhaustive check=256, N=2 60-cell tree pure |Sigma|=1 recovery (|B|=321, 14 preds) and explicit |Sigma|=15 full AST eval OK
   ALL CHECKS PASSED
   ```
2. **Independent AST audit of `attack-2-verify.py`:** `imports = ['__future__', 'dataclasses', 'itertools', 'random', 'typing']`, `floats = []`, `binops = ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'RShift', 'Sub']` (zero floats, zero `Div`, zero `FloorDiv`, zero `Mod`).
3. **Independent adversarial edge-case tests (`exit 0`):**
   - Verified empty $M^{\mathfrak{B}}$ (single $\sim_2$-class) falsifies $\widehat{\phi}$ even for tautology $\forall x\, (x \le_1 x)$;
   - Verified soundness on adversarial ruler lengths $L = 1$, $L = 2 < k + 1$, $L = 6 > k + 1$, and multiple bit-points per slot;
   - Verified gap-free $y$-ranks $\{1, \dots, N + 1\}$ on `encode_model_pure`, exact $k = 0$ size bound ($|\phi| = 3, |\widehat{\phi}| = 62 \le 95$, equality-free, 0 unary preds), and empty-input ($n = 0$) ATM end-to-end compilation.

## 5. Minor Non-Blocking Notes (`N1`–`N3`)

- **`N1` (Strict L15 scope note for publication):** Only the Section 5 p. 26 explicit-alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ gap for $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ (and $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$) is resolved; `TARGET.md`'s separate Table 1 cell $\mathrm{FO}^2(\Sigma, +1_l, \preceq_p)$ and single-occurrence $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ remain explicitly outside the claim (already transparently stated in `attack-2-proof.md` §1.3).
- **`N2` (Tiny syntactic wording polish):** In §2.2 (l. 118), $1 + 2 + 18 = 21$ is the total replacement node count of a $\forall v$ node ($+20$ net overhead; final inequality $|\widehat{\phi}| \le (20k + 25)|\phi| + 20$ is exact); in §3.2, $\leftrightarrow$ is standard shorthand for $(\alpha \to \beta) \wedge (\beta \to \alpha)$ applied exclusively to unary predicates.
- **`N3` (SHA-256 transcription note):** Exact on-disk SHA-256 of `notes/attack-2-verify.py` is `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9`.

## 6. Final Verdict

**`R1 PASS`** (`written proof, internally audited`, `0` blocking flaws, `0` proof gaps, `2` minor scope/wording notes `N1`–`N2`). Verification command:
```bash
.venv/bin/python -B -W error -u targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/attack-2-verify.py
```
