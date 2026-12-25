# Blind Audit — `saillard-1507.08055-beta-confluence-equiv`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 items verified resolved; compiled *LFMTP 2015 / EPTCS* **185**:87–101 and Blanqui `arXiv:1509.00649` VoRs checked directly; Main Theorem and $\Gamma_{\mathrm{nonbn}}$ sharpness remark completely sound; `verify.py` (519 lines, 0 AST/hygiene hits, 0 `__pycache__`) and independent named-variable $\lambda\Pi$-engine verifier `/tmp/audit_saillard.py` both exit `0`)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 15 pages of Saillard's compiled *EPTCS* 185 VoR PDF (`https://doi.org/10.4204/EPTCS.185.6` → `https://arxiv.org/pdf/1507.08055v1.pdf`) and verified Blanqui's referenced definitions directly in `https://arxiv.org/pdf/1509.00649.pdf` (pp. 30–36):
- **Direct VoR PDF (`vor_url`):** `https://arxiv.org/pdf/1507.08055v1.pdf` (`146,547` bytes; SHA-256 `333b3eb062268024810de97aef3cbb4d37d9be5428b5a385a6847e0bbb2884d8`; 15 pages, *EPTCS* **185**:87–101, `doi:10.4204/EPTCS.185.6`).
- **Exact OA license:** Creative Commons Attribution License (`CC-BY`, printed explicitly on p. 87 header: *"© R. Saillard — This work is licensed under the Creative Commons Attribution License."*).
- **Pure OA / no paywalled journal extension:** Confirmed via web search — *LFMTP 2015 / EPTCS* **185**:87–101 is the canonical diamond-OA publication with no separate journal version located.
- **Verbatim Open Problem Verified (Section 8, *Conclusion*, pp. 100–101):**
  > *"In [3], Blanqui studies the termination of the combination of $\beta$-reduction with a set of rewrite rules with matching modulo $\beta\eta$ in the polymorphic $\lambda$-calculus. His definition of rewriting modulo $\beta\eta$ is direct and does not use any encoding. This leads to a slightly different notion a rewriting modulo $\beta$. For instance, $\mathrm{D}(\lambda : R.\mathrm{Exp}\, x)$ would reduce to $\mathrm{fMult}(\mathrm{D}(\lambda x : R.(\lambda y : R.y)\, x))(\lambda x : R.\mathrm{Exp}\,((\lambda y : R.y)\, x))$ instead of $\mathrm{fMult}(\mathrm{D}(\lambda x : R.x))(\lambda x : R.\mathrm{Exp}\, x)$. It would be interesting to know whether the two definitions are equivalent with respect to confluence."*
  Matches `TARGET.md` verbatim with exact `pp. 100–101` pagination.
- **VoR Definitions & Metadata Verified:**
  - Saillard *EPTCS* 185: Fig. 1 (p. 88), Def. 2.6 (p. 90), Defs. 4.1–4.5 (pp. 94–95), Defs. 5.1–5.7 & Lemmas 5.1–5.2 (pp. 95–97), Def. 6.1 & Lemma 6.1 (p. 97).
  - Blanqui `arXiv:1509.00649`: Defs. 23, 25, 26 (pp. 31–34, restricted to $\beta$ without $\eta$).
  - Bare YAML `status: candidate` and `owner: scout-2` preserved; `vor_url` and `license: "CC-BY"` present; Scope & Non-Claims stated cleanly in both `TARGET.md` and `PROOF.md`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Pass 2)

- **§1 Definitions:** Untyped $\lambda\Pi$-terms modulo $\alpha$-equivalence, $\mathrm{CR}(\to_\beta)$ via Tait–Martin-Löf parallel reduction, Saillard Def. 5.6 + Blanqui Defs. 23 & 26 ($\beta$-normal, constant-headed patterns $c\, \vec{l}$), complete inductive definition of Blanqui's valuation $\hat{\sigma}$ (including bound variables $\hat{\sigma}(z) = z$ for $z \notin \mathrm{FV}(l)$).
- **Lemma 1 & Corollary 1 (Substitution correspondence & one-step simulation):** Sound. Under Saillard Def. 5.6, every free $f \in \mathrm{FV}(l)$ occurs with fixed arity $n = \mathcal{A}(f)$ in both $l$ and $r$; $\hat{\sigma}(l) = (\tilde{\sigma}(\|l\|_\emptyset)\downarrow_\beta^\eta)^{\|\cdot\|^{-1}}$, and innermost-first $\beta$-reduction yields $r\sigma \twoheadrightarrow_\beta r_S(\tilde{\sigma})$ finitely even for non-normalizing $a_f$ and arbitrary domain annotations $T_i$ (discarded by the $n$ head $\beta$-steps). Thus $\to_S \subseteq \to_B \circ \twoheadrightarrow_\beta \subseteq \to_{\beta B}^+$ and $\to_B \subseteq \to_S \circ \twoheadleftarrow_\beta$.
- **Lemma 2 ($\beta$-projection over $\to_S$):** Sound. Because $l = c\, \vec{l}$ is $\beta$-normal and constant-headed, no pattern-variable leaf $f\, \vec{w}$ sits in function position of an outer application in $l$ (under both Saillard Def. 5.5 and Blanqui Def. 23), and domain annotations $A$ in $l$ are $\beta$-normal with $\mathrm{FV}(A) \subseteq V_0$, no $\beta$-redex can be created at the hole boundary or any non-leaf skeleton position. Tracking $C[\hat{\sigma}(l)] \twoheadrightarrow_\beta a'$ separates context steps from leaf steps $a_f \twoheadrightarrow_\beta a_{f,i,j}$; $\mathrm{CR}(\to_\beta)$ yields a common reduct $d_f$ for all copies of each $f$, giving $a' \twoheadrightarrow_{\beta S} b' \twoheadleftarrow_\beta b$.
- **Lemma 3 & Theorem 1 ($\mathrm{CR}(\to_{\beta S}) \iff \mathrm{CR}(\to_{\beta B})$):** Sound. Induction on step length $k$ of $x \twoheadrightarrow_{\beta B} y$ lifts $\to_\beta$ via $\mathrm{CR}(\to_\beta)$ and $\to_B$ via Corollary 1(2) + Lemma 2; both directions of Theorem 1 follow cleanly.
- **Section 3 (Sharpness remark $\Gamma_{\mathrm{nonbn}}$):** Sound. Under $\to_{\beta S}$, $t_0 \to_S d$ (NF) and $t_0 \to_\beta^2 t_2$ (sole $\to_{\beta S}$-reduct $t_2$), so $\mathrm{CR}(\to_{\beta S}) = \text{False}$. Under $\to_{\beta B}$, $\to_{B, r_1} \subseteq \mathrel{\leftarrow_\beta}$ holds unconditionally on all untyped terms even for arbitrary annotations $T$ (discarded by $\beta$), while choosing $T = R$ simulates every $\to_d$-step via $\to_{\beta B}^+$; $\to_d$ is diamond (constant-headed $s = h(\lambda u:R.\, N)$ must be erased in $C[s] \twoheadrightarrow_\beta x$), $\mathrel{\Leftarrow_\beta} \circ \to_d \subseteq \twoheadrightarrow_d \circ \mathrel{\Leftarrow_\beta}$ yields commutation, and Hindley–Rosen gives $\mathrm{CR}(\to_{\beta d})$, hence $\mathrm{CR}(\to_{\beta B}) = \text{True}$.

### Pass-1 → Pass-2 Resolution Checklist (All Verified Directly)
1. `TARGET.md`: added YAML `vor_url` + `license: "CC-BY"` (bare `status: candidate` & `owner: scout-2` preserved), stripped all 15 internal swarm/gate leaks & `notes/` links, fixed pagination to `pp. 100–101`, added Scope & Non-Claims bullet — **verified**.
2. `PROOF.md`: cited `pp. 100–101`, added $\hat{\sigma}(z) = z$ ($z \notin \mathrm{FV}(l)$) on line 21, added non-function-position leaf & $\beta$-normal annotation justification in Lemma 2 (line 72), clarified unconditional $\to_{B, r_1} \subseteq \mathrel{\leftarrow_\beta}$ for arbitrary $T$ (with $T = R$ in step (1)) on line 126, added §5 Scope and Non-Claims — **verified**.
3. `verify.py` (`519` lines): added `ast_self_audit()` guarding `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` across `Import`/`ImportFrom`/`Constant`/`Name`/`Attribute`/`Div`/`FloorDiv` — **verified**.

---

## 3. Verbatim Verification Outputs (Pass 2)

### AST Purity, Hygiene, & `__pycache__`
- `find targets/saillard-1507.08055-beta-confluence-equiv -name '__pycache__'` → empty.
- External AST check on `verify.py` (`519` lines): `AST_HITS: count=0 hits=[]` (zero `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, `__import__`).
- Hygiene scan across `TARGET.md`, `PROOF.md`, `verify.py`: `0` hits (`HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`).

### Target `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/saillard-1507.08055-beta-confluence-equiv/verify.py` (exit code `0`):
```text
PASS Main Theorem checks: S-by-B=10, B-by-S=10, Lemma2=26
PASS Saillard p. 101 concrete D(lam x:R. Exp x) comparison
PASS Gamma_nonbn: CR(->_{beta S}) = FALSE (d <-_S t0 ->_beta^2 t2, d and t2 unjoinable)
PASS Gamma_nonbn: t2 ->_B t1 ->_B t0 ->_B d (closing the non-beta-normal fork)
PASS AST_SELF_AUDIT (0 float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__)
ALL_CHECKS_PASSED
```

### Independent Named-Variable $\lambda\Pi$-Engine Verifier (`/tmp/audit_saillard.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/audit_saillard.py` (exit code `0`):
```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] Nested RHS f(g x) with non-normal type annotation T: r*sigma ->_beta^* r_S(sigma)
[INDEP PASS] Gamma_nonbn: r1 with arbitrary non-normal annotation T still satisfies ->_{B,r1} <= <-_beta
[INDEP PASS] Lemma 3 global beta-lifting verified on nested comp rule with non-normal annotations
INDEP_SAILLARD_COMPLETE
```
