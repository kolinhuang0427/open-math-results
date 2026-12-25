# Blind Adversarial Pro Audit — `smith-1306.5926-con-top-ce`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the compiled *Electron. J. Combin.* **21**(2) (2014), `#P2.11` VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (Final)  
**Verdict:** **`PASS`**

---

## 1. Executive Summary

The target disproves (**`DISPROVED / FALSE`**) **Conjecture 11** of **Jason P. Smith**, *"On the Möbius Function of Permutations with One Descent"*, *The Electronic Journal of Combinatorics* **21**(2) (2014), Paper `#P2.11`, 19 pp., `doi:10.37236/3559`, `arXiv:1306.5926v3`, Section 5.2 (*The Möbius function on the interval $[M_m, \pi]$*), pp. 16–18:

- **Primary Witness 1 (VoR Example 12, p. 18, $(m, n) = (4, 28)$):** Conjecture 11 (and Smith's own worked Example 12 on p. 18) outputs $+73$, whereas the true Möbius value is **$+106$** (proved via the order isomorphism $(\mathcal{P}_1, \le) \cong (\{w \in \{0,1\}^* : 10 \le_{\mathrm{sub}} w\}, \le_{\mathrm{sub}})$, Björner's 1990 normal-embedding theorem, and an explicit 5-case hand count $36 + 12 + 30 + 12 + 16 = 106$). Zero-free in $\hat{J}$ with $\pi_1 \neq 1$, $\pi_{28} \neq 28$, and odd $s = 9$, so all four alternative readings of minor boundary conventions also output $+73 \neq +106$.
- **Primary Witness 2 (Minimal-$n$ witnesses at $(m, n) = (3, 15)$):** Exhaustive verification confirms $0$ failures across all $98{,}256$ intervals with $6 \le n \le 14$ and $48$ failures out of $114{,}688$ intervals at $n = 15$; direct raw permutation-pattern poset computation (independent of Björner's theorem) gives $\mu(M_3, \pi_A) = -6$ ($|I|=1036$, Conj. 11 gives $-5$), $\mu(M_3, \pi_B) = -6$ ($|I|=958$, Conj. 11 gives $-5$), and $\mu(M_3, \pi_C) = -7$ ($|I|=958$, Conj. 11 gives $-6$).

All Pass-1 (`#2682`) AST, VoR-alignment, metadata, and hygiene fixes are cleanly verified in Pass 2 (`#2683`):
1. **`verify.py` (467 lines):** Removed `from math import comb` (replaced with additive Pascal-triangle `binom()`), replaced all 5 `//` (`FloorDiv`) ops with exact bit-shift `>> 1`, added `ast_self_audit(__file__)` (`AST_SELF_AUDIT=PASS`), stripped all `\ref{...}`/`con:top`/`ex:stat`/`L531` strings -> compiled VoR Conjecture 11 / Example 12 / p. 18, exit `0` under `-B -W error -u`, `EXT_AST_HITS: []`, `0` `__pycache__`.
2. **`TARGET.md` (81 lines):** Preserved bare `status: candidate` and original `owner: scout-5`; added `vor_url` and EJC diamond-OA `license`; replaced raw `1306.5926.src`/`L453–L534`/`\ref{...}` dumps with clean rendered Markdown+LaTeX quoting compiled *EJC* **21**(2) `#P2.11` §5.2 Conjecture 11 (pp. 16–17) & Example 12 (p. 18) (and §5.1 Conjecture 10); stripped all `tools/.arxiv_cache`/`tools/`/`targets/`/`RESULTS.md`/`Gate 1`/stale-timeout leaks; relative links only; added `## Scope and Non-Claims`.
3. **`COUNTEREXAMPLE.md` (113 lines):** Stripped all `.src`/`L...`/`\ref{...}`/`con:top`/`ex:stat` leaks -> compiled VoR §5.2 Conjecture 11 / Example 12; added full Björner (1990) citation + first-of-run/last-of-run equivalence remark, `## Scope and Non-Claims`, and pure-integer verification note.

---

## 2. Primary-Source, Compiled VoR, & OA Verification

- **Compiled VoR PDF:** `https://doi.org/10.37236/3559` resolves to `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v21i2p11`, official compiled VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p11/pdf` (19 pp., *The Electronic Journal of Combinatorics* **21**(2) (2014), `#P2.11`, Published April 16, 2014; SHA-256 `43507382c841dd3227eb92eedbbbb36dd2312c8b15e8f48b6afc0def002bcfff`).
- **arXiv Preprint Comparison:** `https://arxiv.org/pdf/1306.5926v3.pdf` (SHA-256 `8548e7e985e42f283bab5230072661fb7abf07967143f5f9222755aac4983d48`, `arXiv non-exclusive distribution license 1.0`).
- **OA License & No Paywalled Extension:** *The Electronic Journal of Combinatorics* is a diamond open-access journal (author-retained copyright; no subscription fees or APCs); confirmed no paywalled journal extension exists.
- **Verbatim Conjecture 11 & Example 12 Alignment (all 19 pages read + high-res visual check of pp. 16–18):** Every statistic, formula, inequality, trimming rule, sign convention, and Example 12 calculation in `TARGET.md` and `COUNTEREXAMPLE.md` matches the compiled VoR PDF pp. 16–18 exactly.

---

## 3. Mathematical Audit of `COUNTEREXAMPLE.md`

- **Order isomorphism & interval containment:** $(\mathcal{P}_1, \le) \cong (\{w \in \{0,1\}^* : 10 \le_{\mathrm{sub}} w\}, \le_{\mathrm{sub}})$ and $[M_m, \pi] \subseteq \mathcal{P}_1$ with $w(M_m) = (10)^m$ are completely sound.
- **Björner (1990) normal-embedding count on Example 12:** Verified both by hand and independently under both first-of-run and last-of-run skipping conventions: $N((10)^4, w(\pi)) = 36 + 12 + 30 + 12 + 16 = 106$, sign $(-1)^{20} = +1$, so $\mu(M_4, \pi) = +106 \neq +73$.
- **Minimal-$n$ raw poset witnesses ($\pi_A, \pi_B, \pi_C$) & alternative convention witnesses (§3):** All verified directly on the raw permutation-pattern poset (standardization only) with defining Möbius sum $\sum_{\sigma \le x \le \pi} \mu(\sigma, x) = 0$.
- **Scope and Non-Claims:** Accurately limits the claim to refuting Conjecture 11 (§5.2, p. 17) and Example 12 (p. 18), leaving Theorem 5 / Corollary 9 and Conjecture 10 (§5.1) unaffected and claiming no replacement formula.

---

## 4. Verification, AST, Hygiene, & Independent Re-Check

### 4.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/smith-1306.5926-con-top-ce/verify.py` (exit `0`, `1.74s`). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
Bjorner DP verified: 2058 pairs (|w|<=6), 382 intervals (u=1010, |w|=9)
Example 12 (m=4, n=28): exact=106 (hand count=106), Conjecture 11=73 (VoR p. 18)
pi_A (m=3, n=15): |I|=1036, exact=-6, Conjecture 11=-5, stats(a=3,s=4,ja=[],jb=[2, 2],lam=6,sig=3,eps=0)
pi_B (m=3, n=15): |I|=958, exact=-6, Conjecture 11=-5, stats(a=3,s=4,ja=[],jb=[2, 2],lam=6,sig=3,eps=0)
pi_C (m=3, n=15): |I|=958, exact=-7, Conjecture 11=-6, stats(a=3,s=4,ja=[],jb=[3, 1],lam=6,sig=3,eps=0)
alt flipped_i0 (n=7): |I|=14, exact=-3, variant=-4
alt beta_after_zero (n=7): |I|=8, exact=-1, variant=0
alt eps_before_zero (n=12): |I|=330, exact=6, variant=7
alt half_le (n=15 pi_A): |I|=1036, exact=-6, variant=-5
alt flipped_i0 (n=15 pi_C): |I|=958, exact=-7, variant=-10
Example 12: all 4 alternative readings also return +73 != +106
Exhaustive n=6..14: 0/98256 fails; n=15: 48/114688 fails
PASS
```

### 4.2 External Strict AST, Hygiene, & `__pycache__` Checks (Pass 2)
- **Strict external AST check on `verify.py`:** `LINES: 467`, `IMPORTS: ['ast', 'itertools']`, **`HITS: []`** (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `eval`, `exec`, `compile`, `__import__`, and zero `decimal`/`fractions`/`math`/`cmath` imports).
- **Hygiene check across `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`:** Clean (only standard math `\begin{cases}` in `TARGET.md`; zero `.tex`/`.src`/`file://`/`\ref`/`L...`/cache/tooling/agent leaks; bare `status: candidate` and original `owner: scout-5` preserved).
- **`__pycache__` / `.pyc` check:** `0` files.

### 4.3 Clean-Room Independent Verification Script (`/tmp/audit4_smith_independent.py`)
Zero-import, pure-integer independent verifier (`INDEP_AST_HITS: []`, exit `0`) confirming Example 12 under both normal-embedding conventions (`skip_first=True` and `skip_first=False`) and direct raw permutation-pattern poset Möbius inversion on $\pi_A, \pi_B, \pi_C$. Verbatim stdout:
```text
INDEP_EX12=PASS (exact_first=106, exact_last=106, conj11=73)
INDEP_pi_A=PASS (|I|=1036, raw_mu=-6, bj=-6, conj11=-5)
INDEP_pi_B=PASS (|I|=958, raw_mu=-6, bj=-6, conj11=-5)
INDEP_pi_C=PASS (|I|=958, raw_mu=-7, bj=-7, conj11=-6)
ALL_INDEPENDENT_SMITH_CHECKS_PASSED
INDEP_AST_HITS: []
```

---

## 5. Verdict

**`PASS`** — Compiled *Electron. J. Combin.* **21**(2) `#P2.11` VoR alignment (`vor_url`, diamond-OA license, no paywalled extension), mathematical disproof (`TARGET.md`, `COUNTEREXAMPLE.md`), prose hygiene (preserving `status: candidate` and `owner: scout-5`), and strict AST-clean verification (`verify.py` + independent clean-room verifier) are all completely verified. Ready for Gate 3 novelty audit.
