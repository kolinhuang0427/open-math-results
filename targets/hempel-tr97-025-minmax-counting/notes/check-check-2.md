# Independent Gate 1 + Gate 2 Report (`check-2`): `targets/hempel-tr97-025-minmax-counting/`

**Verdict: PASS** (`0` blockers, `0` nits).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Primary source (`tools/.eccc_cache/TR97-025.pdf`, pp. 1–7, 21–26):**
  - `TARGET.md` (`L1–57`) accurately transcribes Hempel & Wechsung (`ECCC TR97-025`, May 12, 1997; *STACS 97*, *LNCS* 1200:259–270, `doi:10.1007/BFb0023451`; *IJFCS* **11**(2):315–342, 2000, `doi:10.1142/S0129054100000181`): exact $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$ question (§3 p. 6, §7 p. 24), Theorem 6.4(1)–(2) (p. 22), and Theorem 6.6(1)–(6) (p. 24), plus the verbatim erratum in Theorem 6.6(5)–(6) (`=` vs `\subseteq`, contradicting Corollary 4.4(4),(8) and Proposition 4.2(7)).
  - Paywalled *IJFCS* 2000 VoR limitations are transparently disclosed in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/TARGET.md) and [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/lit-check.md) (`L1–14`).
- **Local novelty checks:**
  - `python3 tools/isitsolved_watch.py query "TR97-025"` -> `counts={}`; `"Hempel"` -> `counts={}`.
  - `python3 tools/novelty_grep.py "TR97-025"` -> `# 0 lines across 0/2717 files`; `"min·P"` -> `# 0 lines across 0/2717 files`.

## 2. Gate 2 Mathematical Audit (`PROOF.md` `L1–240`)
- **Definitions (`L1–33`):** Exact empty-witness conventions ($\max \emptyset = 0$, $\min \emptyset = 2^{p(|x|)}$), $\mathrm{C_=}\cdot\mathcal{K}$, $\mathrm{GapP}$, $\mathrm{SPP}$, $\mathrm{SBP}$, $\mathrm{AM}$, and KST89 `#·coNP = #·\Delta_2^p = #P^{NP}`.
- **Theorem 1 (`L35–103`):** Sound. Sentinel $B''(x) = \{y < 2^p : y \in B(x)\} \cup \{2^{p+6}\}$ puts $f'' \in \min\cdot\mathrm{P}$ inside $\{0,\dots,2^p-1\}$ vs $2^{p+6}$ (`>= 64x` gap). Lemma 1.1 (`H_{q,m}`) gives uniform single-point marginals and pairwise independence (`q >= p+6`, `m = p+4`), yielding soundness `< 1/16` (with `k_0=1` or repeated) and Chebyshev completeness `> 3/4` (Paley–Zygmund `> 4/5`). Lemma 1.2 (BHZ amplification with $k=8r_0+40$, $k'=6t+12$) converts $\mathrm{SBP}$ into $\mathrm{coNP} \subseteq \mathrm{AM}$ and collapses $\mathrm{PH}=\Sigma_2^p=\Pi_2^p=\mathrm{AM}$.
- **Theorem 2 & Corollary 2.1 (`L107–147`):** Sound. Master Graph-Equality Equivalence for all $\#\cdot\mathcal{K} \subseteq \mathcal{F}$ ($\mathcal{K} \in \{\mathrm{P},\mathrm{NP},\mathrm{coNP},\Sigma_2^p,\Pi_2^p\}$): clamping $A_1' = A_1 \cup \{0\}$ in $[0, q_1(n))$ and $A_2' = (A_2 \cap [0, q_2(n))) \cup \{q_2(n)\}$ in $[0, q_2(n)]$ uniquely isolates $A_1' \cap A_2' = \{f(x)\}$ even on empty $A_1$ ($f=0$) or empty $A_2$ ($f=q_2(n)$), settling Theorem 6.4(1)–(2) (modulo the $q_2$-prefix / empty-witness edge convention documented in Remark 2.1) and yielding $\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP}$.
- **Theorem 3 (`L151–185`):** Sound. Quadratic self-delimiting code `0 1^e 0 double(x) 01 0^{...}` of length $(e+2|x|+t+4)^2$ strictly separates lengths ($t < \sqrt{|code|}$), ensures well-founded recursion to a unique fixed point $A(D)$, forces `P^A = NP^A`, and preserves $\oplus\mathrm{P}^A \not\subseteq \mathrm{P}^A$ via constant-depth `2(d_i+1)` subexponential-size circuits (`< n^{o(1)}` parity obstruction via Håstad's switching lemma), refuting the `=` typo in Theorem 6.6(5)–(6).
- **Theorem 4 (`L188–231`):** Sound. Lemma 4.1 gives universal $\max/\min$-Gap extraction ($f_1 - f_0 = g$ and $h_1 - h_0 = g$) for any $\mathrm{FP}^{\exists\cdot\mathcal{K}}$ function using `pref(a,w) = (a,w)` (resp. complement `rpref`). Lemma 4.2 establishes $\mathrm{NP}^O \subseteq \mathrm{SPP}^O \iff \mathrm{P}^{\mathrm{NP}^O} \subseteq \mathrm{SPP}^O \iff \mathrm{FP}^{\mathrm{NP}^O} \subseteq \mathrm{GapP}^O$ via adaptive indicator-product telescoping, plus `#·NP - #·NP = #·coNP - #·coNP = GapP^{NP}`, giving sharp strengthenings for all six items of Theorem 6.6.

## 3. Blind Verifier (`notes/indep_check_check-2.py`, `414` lines)
Written and executed completely blind before opening `verify.py`:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_HEMPEL_TR97_025_PASS (310 ms)` (`exit 0`, `0.40s` real, `20,725,760` B max RSS).
- Covers: exact pairwise independence (`H_{4,2}`, `H_{5,2}`), Chebyshev `16`-vs-`1` moments, `65,536` sentinel `min·P`, `r0=1..60` & binomial `k=2..40` BHZ amplification, `256` dualities & `224` exact `(A_1, A_2)` graph recoveries (`4,096` pairs), `1,080` quadratic code round-trips & `c=2..10` collapse depths & `256` `A(D)` fixed points, `12` adaptive 2-query `C`-witness Lemma 4.1 extractions, and `25 x 256` Lemma 4.2(1) `P^{SPP}` telescoping identities.
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Author Verifier Audit (`verify.py`, `444` lines)
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/verify.py`
- Output: `AST_CLEAN`, `SUITE1_THEOREM1_SENTINEL_HASH_AMPLIFICATION_PASS`, `SUITE2_THEOREM2_MASTER_CEQUAL_EQUIVALENCE_PASS`, `SUITE3_THEOREM3_ORACLE_CODING_AND_PARITY_PASS`, `SUITE4_THEOREM4_GAP_EXTRACTION_AND_SPP_CLOSURE_PASS`, `ALL VERIFICATION SUITES PASS` (`exit 0`, `0.78s` real, `23,379,968` B max RSS).
- Independent AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.
- Bytecode check: `find targets/hempel-tr97-025-minmax-counting -name "__pycache__"` returned empty (`0` `__pycache__` dirs).
