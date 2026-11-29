# Independent Adversarial Audit — `khot-1305.5500-approx-resist-decidability`

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/khot-1305.5500-approx-resist-decidability/`
- **Files Audited:**
  - Primary sources:
    - `tools/.arxiv_cache/eprint/1305.5500v2/characterization.tex` (KTW: L255–465, L595–650, L1405–1560, L2281–2355, L3238–3355; Defs. 1.1 `def:chars`, 1.2 `def:charp`, `def:cf`, `cvxptppred:dfn`, Thm. `sdp:thm`, Lemma `sdp-soundness:lm`)
    - `tools/.arxiv_cache/eprint/1807.04421v2.src` / `LTFpaper110218.tex` (Potechin *STOC 2019*: L200–275, L1220–1285; §3.2 KTW criterion, §10 item 5)
    - `tools/.arxiv_cache/eprint/1204.5662/journal3.tex` (Austrin–Håstad *ACM TOCT* 2013: L1400–1548; Examples 8.4/8.6 `GLST+` and Example 8.7 `P_{8.7}`)
    - Follow-up literature spot-check: `tools/.arxiv_cache/eprint/1907.04451v2.src` / `PresidentialApproximability042420FinalVersion.tex` (Huang–Potechin *APPROX 2020*)
  - Candidate artifacts: `TARGET.md`, `PROOF.md` (295 lines), `verify.py` (485 lines), `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-1.md`.
- **Verdict:** **PASS**

---

## Executive Summary

Every mathematical statement, algebraic derivation, measure-theoretic argument, and exact verification claim in `PROOF.md` and `verify.py` withstands full adversarial scrutiny with **zero blocking defects**.

Specifically, `PROOF.md` establishes:
1. **Theorem 1 & Corollary 1 (Refutation of 1-Point Vanishing-Measure Sufficiency in KTW $\mathcal{F}_{\mathrm{sym}}$ & Resolution of Potechin *STOC 2019* §10 Item 5):** For every arity $k \ge 6$, the explicit predicate $f_6 : \{-1, 1\}^6 \to \{0, 1\}$ ($|f_6^{-1}(1)| = 24$, $\rho(f_6) = 3/8$) — and its dummy-padded extension $f_k$ — belongs to $\mathcal{F}_{\mathrm{sym}}$ via an explicit **$2$-point** vanishing probability measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on $\mathcal{C}(f_6)$, yet admits **no $1$-point vanishing measure** $\delta_\zeta$ on $\mathcal{C}(f_k)$ (exact minimum support size $= 2$). This directly refutes $1$-point sufficiency in KTW (`arXiv:1305.5500v2`, §1.2, L435–441) and affirmatively resolves the first open question of Potechin (`arXiv:1807.04421v2`, *STOC 2019*, §10, item 5, L1233).
2. **Proposition 1:** Proves $f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$, cleanly explaining why cross-subset level-$2$ cancellation is essential.
3. **Propositions 2 & 3 (Direct Resolution of KTW's Specific Test Case `ah2` Example 8.7 & `GLST+`):** Answers KTW §1.2 L442–446 by proving that Austrin–Håstad's original distribution $\nu_{\mathrm{AH}}$ on $P_{8.7}$ already produces an exact **$1$-point** vanishing measure in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$, and exhibits an explicit $6$-point dyadic distribution $\nu^*$ on $\mathrm{GLST}^+$ yielding a **$1$-point** vanishing measure in $\mathcal{F}_{\mathrm{sym}}$ (despite $0 \notin \mathcal{C}(P)$ for both predicates and $\nu_{\mathrm{AH}}$ failing at $t = 2$ on $\mathrm{GLST}^+$).

Scope honesty (§4) is exemplary: general decidability of $\mathcal{F}_{\mathrm{sym}}/\mathcal{F}_{\mathrm{part}}$ (KTW Q1), bounded support $B(k) < \infty$ vs. unbounded support (KTW Q2), $k \in \{4, 5\}$, multi-point-only predicates in $\mathcal{F}_{\mathrm{part}}$, and Potechin §10 item 5's second question on perfect integrality gap instances are all explicitly marked open.

---

## Line-by-Line Adversarial Audit

### 1. Primary-Source Statement & Definition Faithfulness
- **KTW (`arXiv:1305.5500v2`, `characterization.tex`):**
  - Verbatim match to `Def. 1.1` (`def:chars`, L322–333), `Def. 1.2` (`def:charp`, L413–424), `Def. def:cf` (L1435–1451), `Def. cvxptppred:dfn` (L1471–1484), `Thm. sdp:thm` (L1506–1526), and the soundness integral in `Lemma sdp-soundness:lm` (L3316–3336).
  - Bijection convention $\pi : [t] \to S$ vs. permutation $\pi : S \to S$ (with canonical increasing identification $S \cong [t]$) produces identical pushforward measures $\Lambda^{(t)}$ on $\mathbb{R}^{(t+1) \times (t+1)}$.
  - Verified that KTW's interior shrinkage $\mathcal{C}_\delta(f) = (1-\delta)\mathcal{C}(f) + \delta I_{k+1}$ (`Claim vanishing-measure:clm`, L3199/L3252) preserves both Lemma 2 (exact vanishing of $\Lambda_\delta$) and Lemma 3 (hyperplane invariant scales to $1 - \delta > 0$, still contradicting $a + b - c = 0$).
  - Open questions in `characterization.tex` §1.2 (L433–446) match `TARGET.md` and `PROOF.md` §1.1 verbatim.
- **Potechin (`arXiv:1807.04421v2`, `LTFpaper110218.tex`):**
  - §3.2 (L210–246) defines strong approximation resistance ("unique games hard to weakly approximate") via KTW's $\mathcal{F}_{\mathrm{sym}}$ (`\mathcal{A}_s`). Scaling $\{0, 1\} \leftrightarrow \{-1, 1\}$ scales nonempty Fourier coefficients by a nonzero constant $2$ and preserves $\Lambda^{(t)} \equiv 0$ identically.
  - §10 item 5 (L1233) verbatim matches `PROOF.md` L26.
- **Austrin–Håstad (`arXiv:1204.5662`, `journal3.tex`):**
  - Example 8.7 (`L1526–1543`): Fourier expansion (`L1534`) and distribution $\nu_{\mathrm{AH}}$ (`L1537`) match Proposition 2 verbatim.
  - Examples 8.4/8.6 (`L1400–1459`, `L1508–1524`): `GLST` and `GLST+` match Proposition 3 verbatim (note `journal3.tex` L1511 has a minor sign typo in its own text writing $x_1 x_2 x_3 = -1$ instead of $+1$, whereas `PROOF.md` L251 correctly uses the valid moment matrix $\zeta_{\mathrm{AH}}(3,4) = -1$ achieved by $\mathrm{Unif}\{x_1 x_2 x_3 = +1, x_3 = -x_4\} \in \mathcal{D}(\mathrm{GLST}^+)$).

### 2. Step-by-Step Mathematical Verification
- **Lemma 1 (`PROOF.md` §2.3, L92–125):** Independently re-derived $\mathbf{1}_{C_0} + \mathbf{1}_{C_1} + \mathbf{1}_{C_2}$ by hand. Pairwise disjointness of $C_0, C_1, C_2$, all $64$ Fourier coefficients (only $10$ nonzero; at level $t=2$, strictly $\widehat{f}_6(\{1,2\}) = \frac{1}{4}$, $\widehat{f}_6(\{1,3\}) = \frac{1}{4}$, $\widehat{f}_6(\{2,3\}) = \frac{1}{8}$), and the hyperplane identity $x_1 x_2 + x_1 x_3 - x_2 x_3 = +1$ on all $24$ accepting points are exact.
- **Lemma 2 (`PROOF.md` §2.4, L130–174):** Independently checked $\nu_1 = \mathrm{Unif}(C_0)$ and $\nu_2 = \mathrm{Unif}(C_1 \sqcup C_2)$ are valid distributions in $\mathcal{D}(f_6)$, verified all entries of $\zeta_1 \neq \zeta_2$ (all first moments $0$; $\{4,5,6\}$ completely decoupled; $\zeta_1(1,2)=\zeta_1(1,3)=\zeta_1(2,3)=+1$; $\zeta_2(1,2)=\zeta_2(1,3)=0$, $\zeta_2(2,3)=-1$), verified odd levels $t \in \{1,3,5\}$ via $b \mapsto -b$, even levels $t \in \{4,6\}$ via flipping $b_{\pi^{-1}(j^*)}$ for $j^* \in S \cap \{4,5,6\}$, and exact level-$2$ cancellation $\frac{1}{6}(\frac{5}{16}) + \frac{5}{6}(-\frac{1}{16}) = 0$ on $(\delta_{M_+} - \delta_{M_-})$. Completely airtight.
- **Lemma 3 (`PROOF.md` §2.5, L179–198):** Checked for arbitrary $\zeta \in \mathcal{C}(f_6)$ without any restriction on first moments or rationality. Continuous pushforward $\Phi(M) = M(1,2)$ commutes with symmetry of $\zeta$ on both bijections $\pi : [2] \to S$, yields $240 \cdot \Phi_*((\delta_\zeta)^{(2)}) = 8[\frac{1}{4}(\delta_a - \delta_{-a}) + \frac{1}{4}(\delta_b - \delta_{-b}) + \frac{1}{8}(\delta_c - \delta_{-c})] = \eta \equiv 0$ (checked constant: $240 / (15 \cdot 2) = 8$). Singleton evaluation $\eta(\{|c|\}) \equiv 1 \pmod 2$ rules out $c \neq 0$, after which $(\delta_a - \delta_{-a}) + (\delta_b - \delta_{-b}) \equiv 0$ forces $a + b = 0$, contradicting $a + b - c = +1$. Zero hidden assumptions, completely airtight.
- **Corollary 1 & Proposition 1 (`PROOF.md` §2.6, L203–219):** Padding $k - 6$ dummy variables leaves $\widehat{f}_k(S) = \widehat{f}_6(S)$ for $S \subseteq [6]$ and $0$ otherwise, preserves $x_1 x_2 + x_1 x_3 - x_2 x_3 = +1$, and lifts $\Lambda$ to $\tilde{\Lambda}$ with $\tilde{\Lambda}^{(t)} = \frac{\binom{6}{t}}{\binom{k}{t}} \Lambda^{(t)} \equiv 0$ ($1 \le t \le 6$) and $0$ ($t > 6$). For $\mathcal{F}_{\mathrm{part}}$, integrating $M \mapsto M(1,2)$ over the compact support $[-1,1]^{3 \times 3}$ of $\Lambda^S$ for $S \in \{\{1,2\},\{1,3\},\{2,3\}\}$ forces $\mathbb{E}_\Lambda[\zeta(1,2)] = \mathbb{E}_\Lambda[\zeta(1,3)] = \mathbb{E}_\Lambda[\zeta(2,3)] = 0$, contradicting Lemma 1(2). Completely airtight.
- **Propositions 2 & 3 (`PROOF.md` §3, L230–267):** Checked every truth-table value, hyperplane separator ($x_1 + x_4 - x_1 x_4 = +1$ on $P_{8.7}$; $(x_2 x_3 + x_2 x_4 + x_3 x_4) - (2 x_2 + x_3 + x_4 - x_1 x_3 + x_1 x_4) = -1$ on $\mathrm{GLST}^+$), support membership, exact rational moments of $\zeta_{\mathrm{AH}}$ and $\zeta^*$, and exact vanishing across all levels $t = 1..4$ (and all nonempty $S$ for $P_{8.7}$). Completely airtight.

### 3. Computational & AST Verification (Independent Execution)
1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -u targets/khot-1305.5500-approx-resist-decidability/verify.py`: exit `0`, printed `PASS` across Suites 1–5.
   - AST purity check: `{'floats': [], 'float_calls': [], 'divs': []}`, imports strictly `collections.defaultdict`, `fractions.Fraction`, `itertools`, `sys` (strictly zero-float exact rational arithmetic; faithfully checks the exact KTW definitions without weakened proxies).
2. **Independent checker verifier (`notes/indep_check_check-2.py`):**
   - Executed `.venv/bin/python -u targets/khot-1305.5500-approx-resist-decidability/notes/indep_check_check-2.py`: exit `0`, printed `PASS` across all 6 test suites.
3. **Auditor's own from-scratch verification:**
   - Re-implemented KTW `Def. 1.1` / `Def. 1.2` / `L1458–1469` directly from `characterization.tex` in exact `Fraction` arithmetic and verified $f_6$ ($\Lambda^{(t)} \equiv 0$ for $t = 1..6$, plus shrunk $\mathcal{C}_\delta(f_6)$ at $\delta = 1/7$), $P_{8.7}$ ($\delta_{\zeta_{\mathrm{AH}}}$ vanishing across $t=1..4$), and $\mathrm{GLST}^+$ ($\delta_{\zeta^*}$ vanishing across $t=1..4$, while $\delta_{\zeta_{\mathrm{AH}}}$ fails at $t=2$): all assertions passed.

### 4. Novelty Spot-Check
- Reviewed `notes/novelty-gate2-watch-1.md` (Gate 2 PASS) and ran independent web + arXiv queries covering KTW (`1305.5500v2` / *STOC 2014*), Potechin (`1807.04421v2` / *STOC 2019*), Syed–Tulsiani (*APPROX 2016*), Austrin–Khot (*ITCS 2013*), and Huang–Potechin (`1907.04451v2` / *APPROX 2020*, inspected full `PresidentialApproximability042420FinalVersion.tex` directly). Confirmed zero prior resolutions of KTW §1.2 L435–446 or Potechin §10 item 5.

---

## Non-Blocking Editorial Notes (Optional Cleanup Only — Do Not Block PASS)

1. **`PROOF.md` L53:** Cites `"by KTW §5 equivalent to standard approximation resistance"`; `arXiv:1305.5500v2` (`characterization.tex`) has only §1–§4 (the equivalence discussion is in §1 L601–639 and Thm. `sdp:thm` L1506–1526, while the *STOC 2014* version and Potechin *STOC 2019* frame KTW strictly as strong approximation resistance). Theorem 1 and Corollary 1 rely only on the undisputed hardness direction ($f_k \in \mathcal{F}_{\mathrm{sym}} \implies$ strongly approximation-resistant $\implies$ approximation-resistant under UGC).
2. **`PROOF.md` L211:** States that $\Phi_*((\delta_\zeta)^{(2)})$ for $f_k$ yields $\eta$ "up to the positive scalar $\binom{k}{2}/\binom{6}{2}$"; more explicitly, $16\binom{k}{2}\,\Phi_*((\delta_\zeta)^{(2)}) = \eta$ (equivalently, the normalization multiplier relative to Lemma 3's $240$ scales by $\binom{k}{2}/\binom{6}{2}$).
3. **`PROOF.md` L216:** Describes $M \mapsto M(1, 2)$ as "continuous bounded"; strictly, it is continuous on $\mathbb{R}^{3 \times 3}$ and bounded (by $1$) on the compact support $[-1, 1]^{3 \times 3}$ of $\Lambda^S$.

---

## Handoff

- **Next Action:** Hand off directly to `@watch-2` for **Gate 3 novelty** (must complete within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
  - `targets/khot-1305.5500-approx-resist-decidability/TARGET.md`
  - `targets/khot-1305.5500-approx-resist-decidability/PROOF.md`
  - `targets/khot-1305.5500-approx-resist-decidability/verify.py`
  - `targets/khot-1305.5500-approx-resist-decidability/notes/check-check-2.md`
  - `targets/khot-1305.5500-approx-resist-decidability/AUDIT.md`
