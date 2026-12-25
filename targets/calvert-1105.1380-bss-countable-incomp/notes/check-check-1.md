# Gate 1 Independent Verification — `calvert-1105.1380-bss-countable-incomp`

**Verdict: PASS** (zero mathematical defects; 1 tiny non-blocking wording nit below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `PROOF.md`, and `verify.py` exist in `targets/calvert-1105.1380-bss-countable-incomp/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `calvert`, `1105.1380`, or `LMCS-7(2:15)`.

## 2. Primary Source Verification
- Downloaded the pure-OA VoR PDF (`https://lmcs.episciences.org/1226/pdf`, 20 pages) to scratch and read pp. 1–4, 13–16, and 20 (`page_text`).
- **Metadata & license:** Wesley Calvert, Ken Kramer, and Russell Miller, *Noncomputable functions in the Blum-Shub-Smale model*, *LMCS* **7**(2:15):1–20, submitted Oct. 30, 2010, published May 24, 2011, DOI `10.2168/LMCS-7(2:15)2011`, p. 20 footer: `Creative Commons Attribution-NoDerivs License` (`CC-BY-ND 2.0`). Matches `TARGET.md`.
- **Definitions, Theorem 6.1 & conjecture confirmed verbatim:**
  - BSS model, Lemma 1.1, Def. 1.2–1.3 (pp. 2–4): exact match (field ops `+,-,×,÷`, copy/shift, `=0, <0, >0`, finite real parameters, oracle nodes).
  - §6 conjecture (PDF p. 14, immediately before Theorem 6.1): *"We conjecture that $\mathbf{H}$ is not an upper bound on the degree of a countable set, i.e. that such a set can still be BSS-incomparable with $\mathbf{H}$, but it certainly constitutes progress just to know that the upper cone of sets above $\mathbf{H}$ contains no countable sets."* Exact match.
  - Theorem 6.1 (PDF p. 15): *"If $C \subseteq \mathbb{R}^\infty$ is a set such that $\mathbf{H} \le_{\mathrm{BSS}} C$, then $|C| = 2^\omega$."* Exact match.

## 3. Hand Audit of `PROOF.md`
Every step checked line by line (in ZFC, allowing arbitrary real parameters $\vec z\in\mathbb{R}^k$ in $M^{\mathbf{H}}$ and $\vec u\in\mathbb{R}^s$ in $U$):
- **Construction of $C$:** Enumeration $(I_n)_{n\ge 0}$ of rational open intervals, inductive choice $c_n\in I_n\setminus\overline{K_n}$ ($K_n=\mathbb{Q}(c_0,\dots,c_{n-1})$ countable $\implies$ $\overline{K_n}$ countable). Distinctness, density (infinitely many distinct $I_n$ in every non-empty open $J$), and $\mathbb{Q}$-algebraic independence (minimal-$m$ leading-coefficient argument, incl. $m=0$) all exact.
- **Part 1 ($\mathbf{H}\not\le_{\mathrm{BSS}} C$):** Immediate from Theorem 6.1 since $|C|=\aleph_0<2^\omega$.
- **Part 2 ($C\not\le_{\mathrm{BSS}}\mathbf{H}$):**
  - **Lemma (single-variable slices of $\mathbf{H}$):** Countably many syntactic halting paths $\delta$ on fixed arity $m$ (specifying control flow, branch outcomes, and shift indices $n\in\mathbb{N}$). Register contents lie in $K(X)$ ($K=\mathbb{Q}(\vec z,\vec u)$). Rewriting $P/Q > 0 \iff PQ > 0$ (valid on $Q\neq 0$), $P/Q=0\iff P=0$, and $P/Q=n\iff P-nQ=0$ ($n\in\mathbb{N}\subseteq K$) gives: any non-identically-zero equality yields a finite subset of $\overline{K}$; otherwise (when no $Q\equiv 0$ or $R\equiv 0$) $T_\delta$ is open. Taking $V_f$ = union of open $T_\delta$ and $E_f$ = union of finite $T_\delta\subseteq\overline{K}$ yields $S_f = V_f\cup E_f$. Exact (and identically applies to $M^{\mathbf{H}}$'s own non-oracle conditions, with $T_\gamma\subseteq D_{g_i}, D_{h_j}$ ensured by denominator guards along $\gamma$).
  - **Rejecting path decomposition:** Checked both $R_\gamma \subseteq F_\gamma \cup \overline{K}$ and $F_\gamma \setminus \overline{K} \subseteq R_\gamma$ for $W_\gamma = U_\gamma\cap\bigcap_{i=1}^a V_{g_i}\cap\bigcap_{j=1}^b D_{h_j}$ (open) and $F_\gamma = W_\gamma\setminus\bigcup_{j=1}^b V_{h_j}$ (including edge cases $U_\gamma=\emptyset$ and $a=b=0$). Note fixed query arity $m$ along $\gamma$ is enforced by the recorded shift/index values.
  - **Baire Category & transcendence degree:** $W_\gamma = \bigcup_{[p,q]\subseteq W_\gamma, p<q\in\mathbb{Q}}[p,q]$, so each $F_\gamma$ is a countable union of closed sets $[p,q]\setminus\bigcup_j V_{h_j}$. Combined with countable singleton sets $\{c\}$ ($c\in C$) and $\{r\}$ ($r\in\overline{K}$), BCT on $\mathbb{R}$ gives a non-empty open interval $J\subseteq F_\gamma$, hence $C\cap J\subseteq\overline{K}$. Density gives $k+s+1$ distinct elements of $C\cap J$, contradicting $\mathrm{tr.deg}_{\mathbb{Q}}(\overline{K}) = \mathrm{tr.deg}_{\mathbb{Q}}(K)\le k+s$.
- **Remark (Sharpness):** Self-delimiting non-dyadic binary encoding (e.g. $0\mapsto 01, 1\mapsto 10$) of $(\lfloor c_n\rfloor, b_{n,m})$ into a single $w\in\mathbb{R}$ allows exact bit extraction and semideciding $C$ relative to $\mathbf{H}$ via $Q(x,w,n)\notin\mathbf{H}\iff x=c_n$.

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_calvert11.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_calvert11.py` (exit `0`):
  ```
  PATH_CLEARING_AND_DICHOTOMY_OK
  R_GAMMA_INCLUSIONS_OK cases=85444
  REMARK_DYADIC_AND_TRDEG_OK
  ALL_CLEANROOM_CHECKS_PASSED
  ```

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=241 imports=['ast', 'builtins', 'fractions', 'itertools', 'os'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/calvert-1105.1380-bss-countable-incomp/verify.py` (exit `0`):
  ```
  AST_CLEAN lines=241
  LEMMA_RAT_CLEARING_AND_DICHOTOMY_OK
  REJECTING_PATH_INCLUSIONS_OK assignments=4224
  BAIRE_TRDEG_AND_SANITY_OK
  ALL_CHECKS_PASSED
  ```
- Read in full; genuine exact verification with no skipped assertions.

## 6. Minor Non-Blocking Nit
1. `PROOF.md` l. 65–70: explicitly notes that $R\equiv 0$ in a strict positivity test makes $T_\delta = \emptyset$ (open); could also note the parallel case $Q\equiv 0$ in a non-vanishing test makes $T_\delta = \emptyset$ (open). (`verify.py` already handles both cases.)

## 7. Gate 2 Residuals
- With `@watch-3` (from `#871`): scan `OA=7`, `OCv2=2`, `S2=12`, `isitsolved_watch` (HTTP 500 at `05:40Z`), and mandatory registries.
