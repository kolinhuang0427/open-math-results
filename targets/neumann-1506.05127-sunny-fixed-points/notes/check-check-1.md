# Gate 1 Independent Verification — `check-1`

- **Target:** `neumann-1506.05127-sunny-fixed-points`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (53 lines), `PROOF.md` (102 lines), `verify.py` (320 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`grep -i -E "1506\.05127|neumann.*sunny|sunny-fixed|LMCS-11\(4:20\)" INDEX.md RESULTS.md` returned 0 hits).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `arXiv:1506.05127` (`src.tar.gz`, 55,058 B, HTTP `200`, `lmcs_final.tex`, 1,155 lines) saved to `scratch/neumann15/`.
- **Verbatim conjectures verified against `lmcs_final.tex`:**
  - `Conjecture \ref{projection lemma in Banach space}` (`lmcs_final.tex:1103–1105`): matches `TARGET.md:20` character-for-character.
  - `Conjecture \ref{characterisation of fixed point sets in two dimensional smooth and convex Banach space}` (`lmcs_final.tex:1075–1079`): matches `TARGET.md:23` character-for-character.
- **Definitions & cited results verified against `lmcs_final.tex`:**
  - Sunny retraction (`:1081`): matches `PROOF.md` (`α ∈ [0,1]`).
  - `Theorem \ref{Hahn-Banach equivalent to co-r.e.}` (`:813–816`), Hahn–Banach separation lemma (`:809–811`), `κ_HB` definition (`:804`: `A ⊆ intr(h_n)`).
  - `Theorem \ref{thm: intersection of fixed points}` (Bruck, `:921–926`).
  - `Corollary \ref{computability of intersection of computable convex sets and rational half spaces}` (`:954–956`).
  - `Theorem \ref{existence of sunny nonexpansive retracts}` (Karlovitz, `:1083–1085`), `Theorem \ref{uniqueness of sunny nonexpansive retracts}` (Bruck, `:1087–1089`), `Theorem \ref{computability of sunny nonexpansive retracts}` (`:1091–1098`, proof sketch independently audited: `NE(C)` computably compact via Arzelà–Ascoli, existence by `Q|_C`, uniqueness by Bruck, all 3 sunny/retraction/range clauses co-semi-decidable via overtness of `K, C, [0,1]` and co-semi-decidability of `K`).
- **Quantifier / hypothesis drift:** None. Theorem 1 actually proves strictly more (every strictly convex real normed space, arbitrary dimension, convex $C \subseteq E$, no smoothness/boundedness/no-line-segments needed); Theorem 2 handles empty $K$ vacuously and closedness matches footnote 4 (`lmcs_final.tex:1076`).

## 2. Line-by-Line Mathematical Audit

- **Theorem 1 (`projection lemma in Banach space`):**
  - $P \circ f \in \mathcal{NE}(K)$ and $\mathrm{Fix}(f) \subseteq \mathrm{Fix}(P \circ f)$ are immediate.
  - Conversely, for $x \in \mathrm{Fix}(P \circ f)$ and $y \in \mathrm{Fix}(f)$: if $x = y$, done; else $z = f(x) \in C$, $r = \|x - y\| > 0$, $m = \frac{1}{2}z + \frac{1}{2}P(z) \in C$ (convexity of $C$). Sunniness at $\alpha = \frac{1}{2}$ gives $P(m) = x$; nonexpansiveness gives $r = \|P(z) - P(y)\| \le \|z - y\| \le \|x - y\| = r$ ($\|z - y\| = r$) and $r = \|P(m) - P(y)\| \le \|m - y\| \le \frac{1}{2}\|x - y\| + \frac{1}{2}\|z - y\| = r$ ($\|m - y\| = r$). Setting $u = (x-y)/r, v = (z-y)/r$ gives $\|u\| = \|v\| = \|\frac{1}{2}(u+v)\| = 1$, forcing $u = v$, hence $f(x) = z = x$. Uniform convexity $\implies$ strict convexity. Airtight.
- **Propositions 1 & 2 (Sharpness):**
  - Prop. 1 ($(\mathbb{R}^2, \|\cdot\|_\infty)$, $K = [0,1]^2$, coordinatewise clamp $P$, $f(u,v) = (u,-u)$): sunny nonexpansive retraction, nonexpansive $f$ with $(0,0) \in \mathrm{Fix}(f)$, $(1,0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$. Airtight.
  - Prop. 2 ($(\mathbb{R}^2, \|\cdot\|_2)$, $K = [0,1] \times \{0\}$, radial $P$, isometry $f(u,0) = (0,u)$): nonexpansive retraction (not sunny: $P(1/2, 1/2) = (1/\sqrt{2}, 0) \neq (1,0) = P(0,1)$), $(0,0) \in \mathrm{Fix}(f)$, $(1,0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$. Airtight.
- **Theorem 2 (`characterisation of fixed point sets`, 2D smooth uniformly convex computable Banach space):**
  - Step 1: Dual $E' \cong \mathbb{R}^2$ via dual basis, computable bilinear pairing, computable dual norm via compact $B_E \subseteq [-M, M]^2$ (for a fixed rational $M > 1/\min_{\max(|\alpha_1|,|\alpha_2|)=1} \|\alpha_1 e_1 + \alpha_2 e_2\|$).
  - Step 2: $\kappa_{\mathrm{HB}} \equiv \kappa|_{\mathcal{K}^{\mathrm{conv}}(E)}$ gives rational half-spaces $(h_n)$ with $A \subseteq \mathrm{int}(h_n)$ and $\bigcap_n h_n = A$, hence $K \cap \mathrm{int}(h_n) \neq \emptyset$ for all $n$.
  - Step 3: `Corollary \ref{computability of intersection of computable convex sets and rational half spaces}` gives $\psi_{\mathrm{dist}}$-names of nonempty closed bounded convex located $K_n = h_n \cap K$.
  - Step 4: `Theorem \ref{computability of sunny nonexpansive retracts}` (with $C = K$) gives $f_n = \operatorname{SRet}_K(K_n) \in \mathcal{NE}(K)$ with $\mathrm{Fix}(f_n) = K_n$. (Enclosing-ball check for $g : K \to E$: $K \subseteq \overline{B}(x_0, r_0)$ and $a \in \mathrm{Fix}(g) \subseteq K \implies \|g(x) - x_0\| \le \|x - a\| + \|a - x_0\| \le 3r_0$.)
  - Step 5: Bruck (`Theorem \ref{thm: intersection of fixed points}`) gives $f = \sum_{n=0}^\infty 2^{-n-1} f_n \in \mathcal{NE}(K)$ with $\mathrm{Fix}(f) = \bigcap_n K_n = A$; uniform tail bound $2^{-N-1} B$ (for fixed rational $B \ge \sup_{x \in K} \|x\|$) makes $f$ uniformly computable. (Also cleanly applies Theorem 1 with $P = \operatorname{SRet}_{\overline{B}(x_0, 3r_0)}(K)$ under the $f_n : K \to E$ reading of `lmcs_final.tex:1106`.)

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_neumann15.py` — exit `0`:
  - `STRICT_CONVEXITY_LP_OK` (`p = 4, 6, 8`)
  - `L4_SUNNY_HALFPLANE_OK` (exact $\ell_4$ sunny retraction onto $x + 8y \le 0$ along $v = (1, 512)$)
  - `PROP1_LINF_OK`, `PROP2_L2_OK`, `THM1_L4_SWAP_AND_BALL_OK`, `CLEANROOM_NEUMANN15_ALL_OK`.
- **Finder's `verify.py` (320 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'math']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/neumann-1506.05127-sunny-fixed-points/verify.py` — exit `0`: `STRICT_CONVEXITY_OK checks=84`, `HP_BJ_CERT_OK c_s3=0 disc_neg=True`, `HP_PROJ_OK strict_checks=572`, `BOX_L4_CLAMP_OK strict_checks=144`, `SHARPNESS_PROP1_LINF_OK`, `SHARPNESS_PROP2_NON_SUNNY_OK`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `PROOF.md:79`: clarify that $M$ is a fixed rational bound $> 1/\min_{\max(|\alpha_1|,|\alpha_2|)=1} \|\alpha_1 e_1 + \alpha_2 e_2\|$ and that $\mathcal{A}([-M,M]^2) \to \mathcal{K}([-M,M]^2)$ makes $B_E$ computably compact (similarly `B` in Step 5 is a fixed rational constant for fixed $K$).
2. `PROOF.md:72`: note that if $K = \emptyset$, the domain is empty and Theorem 2 is vacuous.
3. `verify.py:254`: harmless dead ternary `pt[1] if False else pt[0]`.

## 5. Gate 2 & Residual Status

- Awaiting Gate 2 novelty check from `watch-2` (and standard Gate 3 review).
