# Blind Adversarial Audit — Pass 2 (Final)

- **Target:** Alexis Bès and Christian Choffrut, *Theories of real addition with and without a predicate for integers*, *Logical Methods in Computer Science* (**LMCS**) **17**(2:18), pp. 18:1–18:27 (2021); `doi:10.23638/LMCS-17(2:18)2021`, Section 9 (Conclusion), p. 18:25
- **Verdict:** **`PASS`** (**0 Blockers, 0 Nits**)
- **Audited Pass-2 revisions (SHA-256 prefix / size):**
  - [TARGET.md](TARGET.md): `ccc1133e` (`51` lines, `6404` B)
  - [PROOF.md](PROOF.md): `8a31d899` (`264` lines, `48419` B)
  - [verify.py](verify.py): `4115b8d0` (`817` lines, `27009` B, `6236` AST nodes)
  - Primary published VoR PDF (`lmcs.episciences.org/7512/pdf`, `doi:10.23638/LMCS-17(2:18)2021`): `f01eaeac` (`27` pages, `492578` B; full SHA-256 `f01eaeac121e4353bfad4c171f670c89ee90121a21002c9f6c7256ff97e8aa99`, matching `TARGET.md:L16`)
- **Prior Pass-1 revisions:** `TARGET.md` `9c49c0e1`, `PROOF.md` `60b0ef45`, `verify.py` `0b7b590a` (Pass-1 verdict: `NEEDS_REVISION`, 1 Blocker, 2 Nits — all resolved below).

---

## Executive Summary

All Pass-1 findings (`B1`, `N1`, `N2`) have been completely and cleanly resolved with zero regressions:

1. **B1 (`verify.py` `4115b8d0`) — RESOLVED:** Removed the `is_periodic_def(..., has_one=True)` stub, unused `pred_*` helpers, unused `cases` list, and trivial `0 == 0` / `0 == 1` origin check. Replaced `suite4_thm3_tricky_examples()` with genuine, executable, lambda-free decision-procedure testers (`decide_full_dim`, `decide_zero_dim`, `decide_slice_peel`) that iterate and evaluate **all 21** $n = 1, 2, 3$ cases for both `has_one=True` and `has_one=False` (`42` runs), explicitly exercising 5 order-dependent rejections (via $\mathrm{rec}$-dim-$n$ cell-residue disagreement $S_\alpha \neq S_\beta$ or residual dimension $\dim(X \triangle X_d) \ge d$), 6 $\mathcal{L}_1$/$\mathcal{L}_0$ separations (via $0 \notin H_i$, nonzero base-case elements, or $(\mathbb{Z}/m\mathbb{Z})^\times$-invariance failure), 10 both-signature positives (including 2D and 3D multi-stage peeling), and exact algebraic $D_W$-pullback and scaling checks. Updated SHA8 and line/byte/AST-node/`0` `//` disclosures match verbatim in both [TARGET.md](TARGET.md) (`L46`) and [PROOF.md](PROOF.md) (`L21`).
2. **N1 (`PROOF.md:L259`) — RESOLVED:** Fixed `[BBL09]` to B. Boigelot, J. Brusten, and J. Leroux, *"A generalization of Semenov's theorem to automata over real numbers"*, *Automated Deduction – CADE-22*, Springer Berlin Heidelberg, 2009 (distinct from `[BB09]`, matching VoR PDF p. 18:26).
3. **N2 (`PROOF.md:L169`) — RESOLVED:** Replaced the terse ball-counting parenthetical in Theorem 2 completeness ($s = 0$) with an explicit, rigorous open-convex-cone construction yielding an $r'$-dimensional integer linear set $u + \mathbb{N}(M' b_1) + \dots + \mathbb{N}(M' b_{r'}) \subseteq E_r$, proving $\dim(E_r) = \dim(W_r) \le d$ directly from the definition of $\dim$.

---

## 1. Verbatim Statement, VoR PDF Verification, and Citations

Verified directly against the published LMCS VoR PDF (`f01eaeac`, visual page images on pp. 1, 25, 27; extracted text on pp. 1–8 and 24–27):

- **Bibliographic metadata & license (`TARGET.md:L1–17`):** Authors (Alexis Bès and Christian Choffrut), title, venue (*LMCS* **17**(2:18), pp. 18:1–18:27, 2021), DOI (`10.23638/LMCS-17(2:18)2021`), VoR PDF SHA-256 (`f01eaeac...`), and printed CC BY 4.0 license footer on p. 18:27 match verbatim.
- **Verbatim §9 p. 18:25 quote (`TARGET.md:L24`, `PROOF.md:L7`):** Exact word-for-word match to p. 18:25:
  - *"Another question is the following. In Presburger arithmetic it is decidable whether or not a formula is equivalent to a formula in the structure without $<$, cf. [CF10]. What about the case of the structure $\langle\mathbb{R},+,<,\mathbb{Z}\rangle$ ?"*
- **Footnote 2 exclusion (`TARGET.md:L26`):** Accurately excludes the separate §9 question about removing $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definability in Theorem 6.1 (solved in `arXiv:2102.06160`, noted in Footnote 2 on p. 18:25).
- **Signature coverage (`TARGET.md:L28–33`, `PROOF.md:L9–19`):** Correctly addresses both $\mathcal{L}_0 = (+, 0, =, \mathbb{Z})$ and $\mathcal{L}_1 = (+, 0, 1, =, \mathbb{Z})$ for every arity $n \ge 1$.
- **References (`PROOF.md:L259–263`):** `[BBL09]`, `[BC21]`, `[BFL08]`, `[CF10]`, and `[Wei99]` all match VoR PDF pp. 18:25–27 accurately.

---

## 2. Mathematical Rigor Audit (`PROOF.md` `8a31d899`)

- **Lemma 1 (Section 2, `L25–47`):** Sound. Prime-power annihilator reduction ($M = \prod q_j^{e_j}$), minimal $q$-adic valuation $r = v_q(s_i) < e$, witness tests $s'_\ell e_i - \alpha e_\ell$, $q^{e-r} e_i$, and $q^{e-r-1} e_i$ ($e - r - 1 \ge 0$), and CRT lift to $(\mathbb{Z}/M\mathbb{Z})^\times$ are airtight (including $M = 1$ and $s = 0$).
- **Theorem 1, Corollary 1, Remark 1 (Section 3, `L51–101`):** Sound. Exact Case 1 substitution ($\alpha \neq 0$, both signs), uncountability Subcase 2a ($K = \emptyset$), Bézout identity over $\mathbb{R}$ and iterated LCM ($K \neq \emptyset$), period-$Q$ negative congruence elimination, and $\mathcal{L}_0'$ homogeneity split over $L' \subseteq L$ via Lemma 1 (verified that $r' = (u r) \bmod Q$ works for $\gcd(u, N) = 1$ without requiring $\gcd(u, Q) = 1$). Corollary 1 (QE for $\langle \mathbb{Z}, +, s \rangle$) and Remark 1 ($\{1, -1\}$ is $\mathrm{Aut}$-invariant yet not $\mathcal{L}_0$-definable) are exact.
- **Theorem 2 (`Decide_Z`, Section 4, `L103–175`):** Sound. Minkowski–Weyl characterization $\dim(Z) = \max_i \dim(\mathrm{rec}(\mathcal{P}_i))$, base cases $d = -1, 0$, full-dimensional hyperplane-arrangement cell-residue extraction ($d = k$) with large-ball counting ($\Omega(R^k)$ vs. $O(R^{k-1})$) and surjectivity $(\mathbb{Z}/L\mathbb{Z})^\times \twoheadrightarrow (\mathbb{Z}/M\mathbb{Z})^\times$, intermediate-dimensional flat cover $H_1, \dots, H_q$ with Smith Normal Form unimodular bijection $\iota_i$ and simultaneous peeling $Z \triangle Z_d$, and the Pass-2 open-convex-cone linear-set proof (`L169`) showing $\dim(E_r) = \dim(W_r) \le d$ and forcing $0 \in H_i$ when $s = 0$ are all verified (with $r' = 0 \implies E_r = \{0\}$ trivial).
- **Theorem 3 (`Decide_R`, Section 5, `L177–254`):** Sound. Effective Bès–Choffrut Theorem 2.3 decomposition (`[Wei99]`, `[BFL08]`), continuous dimension $\dim(X) = \max_k \dim(X_k^{(F)})$, base cases $d = -1, 0$ ($D$-scaling), inductive step $1 \le d \le n$ with direction set $\mathcal{W}$, complement projection $E_W \iota_U^{-1}(u) = L_W(u + w)$, explicit first-order $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definition of $X_{d, W}$, $Y_W = \iota_U^{-1}(X_{d, W} \cap U)$, $D_W$-scaling + `Decide_Z`, soundness pullback formula preserving homogeneity for $s = 0$, completeness equation (4) $X_{d, W} = \bigcup_{\dim(W_r) = d,\, W_r = W} E_r^+$, $\dim(Y_W) \le 0$, Cramer's-rule bound $Y_W \subseteq \frac{1}{D^*}\mathbb{Z}^{n-d}$, and $X \triangle X_d$ dimension drop are all completely rigorous across all tested boundary cases (`[0, 1)^n`, `{0} \times \mathbb{R}`, `x = 2y`, `x + y \in \mathbb{Z} \land x \ge 0`, `2x + 3y \in 1 + 5\mathbb{Z}`, `\{1\} \times \mathbb{R}`).

---

## 3. Pass-2 Verifier Audit (`verify.py` `4115b8d0`)

- **Deterministic execution:** `.venv/bin/python -u -B -W error targets/bes-choffrut-lmcs2021-real-add-z-no-order-dec/verify.py` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, zero warnings, byte-identical stdout (`DET=True`), zero `__pycache__`:
    - `SUITE1_BEZOUT_QE=PASS cases=8 neg=4 case1=OK`
    - `SUITE2_LEMMA1_HOMOG=PASS k1_m=1..12 k2_m=2..6 surj=OK mixed_N=12 l_prime=OK`
    - `SUITE3_THM2_SNF_REMARK1=PASS snf=OK shifted_cap=<=1 unit_inv=OK`
    - `SUITE4_THM3_EXAMPLES=PASS executed=21 rej_order=5 rej_origin_or_unit=6 dw_scale=OK`
    - `AST_SELF_AUDIT=PASS imports=ast,signal ast_nodes=6236 fdivs=0`
    - `ALL_CHECKS_PASSED`
- **Independent AST audit:** `6236` AST nodes; imports strictly `ast`, `signal`; zero `ImportFrom`, zero aliases, zero `/` (`Div`), zero `//` (`FloorDiv`), zero `**` (`Pow`), zero `Lambda`, zero `float`/`complex` literals, single `open(__file__, ...)` at `L47`, `signal.alarm(30)` enforced and invoked at `L806`.
- **Zero tautological stubs:** Verified line-by-line across `SUITE1–SUITE4`; every one of the 21 cases in `SUITE4` (`L461–776`) runs an actual decision-procedure helper (`decide_full_dim`, `decide_zero_dim`, or `decide_slice_peel`) for both `has_one=True` and `has_one=False`, exercising order-dependent rejection (`x >= 0`, `x in Z and y >= 0`, `x > y`, `x in [0, 1]`, `x + y in Z and x >= 0`), origin/unit-invariance rejection (`2x + 3y in 1 + 5Z`, `x in 1/3 + Z`, `x = 1/2`, `{x=0} u {(1,0)}`, `{x=0} u {x=1}`, `x + y + z in 1 + 3Z`), multi-stage 2D/3D peeling, and exact algebraic $D_W$ pullback on $\frac{1}{4}\mathbb{Z}^2$.

---

## 4. Hygiene & Prior-Art Check

- **Hygiene:** Clean across [TARGET.md](TARGET.md) (`ccc1133e`), [PROOF.md](PROOF.md) (`8a31d899`), and [verify.py](verify.py) (`4115b8d0`): relative links only, zero absolute local paths or URI links, zero worker handles outside exempt `TARGET.md` YAML `owner:` (`L3`), zero body `candidate` echoes (YAML `status: candidate` at `L2` is exempt; the docstring word `"candidate"` at `verify.py:L371` refers to a mathematical candidate flat), zero pipeline metadata / telemetry / HTTP codes / raw LaTeX labels, balanced `$`/`$$` (`TARGET.md`: `$$=0, $=134`; `PROOF.md`: `$$=58, $=2110`), and zero `__pycache__`.
- **Prior art:** Web screening surfaced no published solution to Bès–Choffrut's §9 p. 18:25 order-elimination decidability question for $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$ (2021–2026); [TARGET.md](TARGET.md) (`L51`) transparently records two uninspected adjacent references (Fujita 2023, Semenov–Soprunov 2021).
