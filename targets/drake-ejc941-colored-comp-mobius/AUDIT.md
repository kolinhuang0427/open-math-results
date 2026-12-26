# Blind Pass-1 Adversarial Audit: `drake-ejc941-colored-comp-mobius`

**Auditor:** `audit-2` (independent blind Pass-1 audit)
**Date:** 2026-12-26 UTC
**Verdict:** `PASS`

---

## 1. Primary Version-of-Record (VoR) & Target Fidelity

- **Canonical VoR fetched directly via DOI:** `https://doi.org/10.37236/941` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r23` → PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r23/pdf`.
- **VoR PDF verified:** `144,782` bytes, `14` pages, SHA-256 `498f197da526a964f0ae3d71b0d8338e8666d7a0329d325cc6e07ea01b816088` (matches `TARGET.md:8` bit-for-bit).
- **Errata / corrigenda check:** Inspected canonical *E-JC* landing page HTML directly; `0` errata, corrigenda, retractions, or addenda.
- **Exact statement and definitions verified against VoR (pp. 1–14):**
  - Definition of $\mathcal{C}^{(m)}$ (`PROOF.md:11-15`) matches VoR p. 2 verbatim.
  - Cover relations (1), (2), (3), (3') (`PROOF.md:17-22`) and the source-text remark (`PROOF.md:24`): verified against VoR p. 2 (which omits terminal insertion (3')) and VoR p. 6 (proof of Theorem 2.1, case $s = k$, explicitly appending $\omega^j 1$ when $\omega^j \ne \varepsilon_k$), Corollary 2.4 ($m(n+1)$ covers), and Section 4 p. 9 (Type 1 removal of the final urn). Accurate and transparent.
  - Urn model and lexicographic label order (`PROOF.md:62-68`) match VoR p. 9 verbatim.
  - Theorem 4.1 (p. 10), Proposition 4.2 (p. 10), Proposition 4.3 (p. 11), and Section 5 (pp. 12–14) match VoR verbatim; the two minor slips in Drake–Petersen's Section 5 noted in `PROOF.md:114` (omitting constant-color runs of $1$'s in Lemma 5.1 p. 13 and mentioning only Type 2 at the bottom of p. 14) were directly confirmed in the VoR PDF.
  - Verbatim open question (`TARGET.md:20`) matches VoR Section 4, p. 11 word-for-word.

---

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

- **Lemma 1 (Urn-move bijection and label uniqueness, `PROOF.md:70-100`):**
  - Part (b) (weight decreases by $1$ and monochromaticity preserved) is immediate and exact.
  - Part (a) soundness (`PROOF.md:77-81`): every legal Type 1, Type 2, and Type 3 move maps cleanly onto an inverse of rule (1), (2), (3), or (3') (or $\emptyset \prec (c_1 1)$).
  - Part (a) surjectivity (`PROOF.md:83-86`): all inverses of (1), (2), (3), (3') are covered; for $h = 0$ deletions of $(c_a, 1)$ with $a > 1$ and $c_{a-1} = c_a$, the minimal run-head $r < a$ satisfies ($s_r \ge 2 \implies$ Type 3 at $p_r$) or ($s_r = 1$ with $r = 1$ or $c_{r-1} \ne c_r \implies$ Type 1 at $p_r$), both deleting one $(c_a, 1)$ from the run.
  - Part (a) injectivity (`PROOF.md:88-100`): all pairs of legal moves at $a \le b$ separated by part-count drop ($-2$, $0$, or $-1$), with every $-1$ subcase (Type 1/Type 1, Type 3/Type 3, Type 1/Type 3 for $e < d$ and $d < e$, plus disjointness at $a = b$) verified completely gap-free.
- **CL-shellability reduction (`PROOF.md:104-114`):** Eq. (1) $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta) = (-1)^{|\beta|-|\alpha|} D(\alpha, \beta)$ follows directly from Drake–Petersen Theorem 4.1 (p. 10) and the standard CL-shellability Möbius formula (Björner–Garsia–Stanley 1982).
- **Lemma 2 (Length-2 monotonicity, `PROOF.md:116-143`):**
  - Checked all Case 1 ($j = i$, $t_1 > t_2$: $(i,2),(i,1)$ and $(i,3),(i,1)$) and Case 2 ($j < i$: $t_2 \in \{1, 2, 3\}$, all non-commuting pairs) exhaustively. Every replacement chain starts with a strictly smaller label and reaches the exact same composition.
  - *(Minor non-blocking remark on `PROOF.md:123`: in Case 1 for $(i,3),(i,1)$ with $s_i = 2$ and $s_h = 1$, the parenthetical says "leaving $U_i$ nonempty with count $2$ and a same-color left neighbor". When the preceding constant-color run of $1$'s has length $1$ ($r = h$ with $s_r = 1$), $\rho(i) = (h, 1)$ empties $U_h$, leaving $U_i$ with no same-color left neighbor; however, the subsequent $(i, 1)$ remains legal unconditionally because $s_i = 2 \ge 2$ and still yields the exact same composition, so the proof step itself is 100% valid.)*
- **Lemma 3 (Decreasing-chain bijection and block polynomial, `PROOF.md:147-197`):**
  - *Step 1 (`PROOF.md:153-163`):* Local move sequences at urn $i$ lie in $\{\emptyset, (1), (2), (2,1), (3), (3,1)\}$ (plus $X$ if emptied by a Type 2 move at $i + 1$). Downward induction from $k$ to $1$ cleanly establishes left-neighbor invariance (no move at $m > i + 1$ can touch $U_i$).
  - *Step 2 (`PROOF.md:165-187`):* Classification into deleted singletons, bridges, and sources (including $\sigma_i = X$) induces an exact partition of sources into valid block embeddings $\mathcal{B} = (B_1, \dots, B_\ell)$ satisfying conditions (1)–(4) of Theorem 1:
    - Adjacent pair ($i_s + 1 = i_{s+1}$): cannot be a bridge, forces $\sigma_{i_s} \in \{(3),(3,1)\}$ and hence $b_{i_s} \ge 2$ (loss $L_s \in \{1, 2\}$).
    - Gapped pair ($i_s + 1 < i_{s+1}$): every $p \in (i_s + 1, i_{s+1})$ has $p - 1 \notin \bigcup B_r$ (hence $\sigma_{p-1} \ne X$, cannot be a bridge), forcing $\sigma_p = (1)$; at $m = i_s + 1$ (deletable), either bridge ($\sigma_m \in \{(2),(2,1)\}$, $\sigma_{i_s} = X$, loss $L_s \in \{0, 1\}$) or non-bridge ($\sigma_m = (1)$, $\sigma_{i_s} \in \{(3),(3,1)\}$ iff $b_{i_s} \ge 2$, loss $L_s \in \{1, 2\}$).
    - Outside/between blocks (item 5): cannot be bridges, forced to be deleted singletons.
    - Converse & positivity (`PROOF.md:183-187`): every intermediate and final urn count remains $\ge 1$, every local move is legal, and Lemma 1(a) guarantees distinct traces yield distinct strictly decreasing chains.
  - *Step 3 (`PROOF.md:189-197`):* Block loss generating polynomial $(1+y)^{\mathbf{1}_{b_{i_t}\ge 2}} \prod_{\text{adj}} y(1+y) \prod_{\text{gap}} (1+y)^{1+\mathbf{1}_{b_{i_s}\ge 2}} = y^{w(B_r)}(1+y)^{u(B_r)+v(B_r)}$ extracts exact coefficient $\binom{u(B_r)+v(B_r)}{S(B_r)-w(B_r)}$.
- **Boundary cases & Corollaries (`PROOF.md:201-225`):**
  - $\alpha = \emptyset$ ($\ell = 0$): empty tuple $\mathcal{B} = ()$ with empty product $1$ recovers Proposition 4.2 (Corollary 1) including $\beta = \emptyset$ ($\mu(\emptyset, \emptyset) = 1$).
  - $\alpha = \beta$: forces unique embedding $B_r = \{r\}$ with $u = w = S = 0$, giving $(-1)^0 \prod \binom{v}{0} = 1$.
  - $\alpha \not\le \beta$: Lemma 3's converse shows any nonzero term would build a legal downward chain from $\beta$ to $\alpha$, contradicting $\alpha \not\le \beta$; hence RHS $= 0$.
  - Corollary 2 ($\omega_n$ generalization of Proposition 4.3): $w = v = 0$, $u = t - 1$, $S = t - a$, sign $(-1)^{(2n-1)-a} = (-1)^{a-1}$, recovering $2^n - 1$ at $a = 1$ and $-((n-2)2^{n-1} + 1)$ at $a = 2$.
  - Case $m = 1$ (binary subword order): $u(B_r) = 0$, contiguous blocks, exact spot-check values verified.

---

## 3. Verifier & Clean-Room Computational Audit

- **Target verifier execution:** `.venv/bin/python -B -W error -u targets/drake-ejc941-colored-comp-mobius/verify.py` exited `0` with verbatim stdout:
  ```text
  COVER_LABELS_OK tops=560
  CL_AXIOMS_OK intervals=6255 stress=1144 lexmin_m2=3125
  THM1_DIRECT_OK exact=7713 dec=7713 bigger=452 noncomp=9689
  COROLLARIES_OK cor1=563 cor2=28 m1_spots=8
  NEG_MUTATIONS_OK no_adj=1 no_del=5 no_subw=1
  ALL_CHECKS_PASSED
  ```
- **AST audit of `verify.py`:**
  - Exact imports: `['sys']`.
  - Banned ops/names (`float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **0 hits**.
  - Disclosed ops (`divmod`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`): **0 hits**.
- **Independent zero-shared-code clean-room verification:** Built $\mathcal{C}^{(m)}$ directly from the upward cover relations (1)–(3') (without calling any urn moves), computed $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta)$ via direct upward Möbius recursion, and evaluated Theorem 1 via an independent backtracking enumeration of valid block embeddings over ALL ordered pairs $(\alpha, \beta)$ (both comparable and non-comparable) for $(m=1, |\beta| \le 5)$, $(m=2, |\beta| \le 4)$, and $(m=3, |\beta| \le 3)$, plus explicit boundary checks ($\emptyset$, $\alpha = \beta$, same-rank non-comparable, and $\omega_4$ for $a = 1..4$). Exact verbatim stdout:
  ```text
  CLEANROOM_DRAKE_OK m1=(32, 243, 781) m2=(81, 625, 5936) m3=(64, 343, 3753) w4_a1_4=[15, -17, 7, -1]
  ```

---

## 4. Packaging, Hygiene, and Dedup Checks

- **`tools/gen_index.parse_target_md`:** Parses `TARGET.md` cleanly (`slug='drake-ejc941-colored-comp-mobius'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.37236/941', 'arxiv:math/0512369v1', 'ejc:v14i1r23']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` siblings (only `targets/drake-ejc941-colored-comp-mobius/TARGET.md` matches).
- **Hygiene & leaks (`TARGET.md` and `PROOF.md`):** Zero `file://`, `notes/`, `## Literature Check`, `OpenAlex`, or `429` telemetry leaks.
- **LaTeX delimiter balance:** `TARGET.md` (`$$`: 2, `$`: 196, 0 odd lines); `PROOF.md` (`$$`: 32, `$`: 1888, 0 odd lines).
- **Scope and Non-Claims:** Present in both `TARGET.md:59-64` (`## Scope and Non-Claims`) and `PROOF.md:229-234` (`## 7. Scope and Non-Claims`), explicitly noting reliance on Drake–Petersen Theorem 4.1 for uniqueness of weakly increasing chains and stating that the proof has not undergone external peer review and is not formalized in Lean 4, Coq, or Isabelle.

---

## 5. Summary of Residuals

Zero blocking defects. One purely minor non-blocking remark:
1. `PROOF.md:123` (Lemma 2, Case 1 $(i,3),(i,1)$, $s_i = 2, s_h = 1$): the parenthetical `and a same-color left neighbor` fails when the preceding constant-color run of $1$'s has length $1$ ($r = h$, $s_r = 1$), though the subsequent move $(i, 1)$ remains legal unconditionally because $s_i = 2 \ge 2$ and the proof step is completely valid.

**Final Verdict: `PASS`**
