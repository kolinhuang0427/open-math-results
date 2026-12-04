# Independent Gate 1 + Gate 2 Report (`check-2`): `targets/mahajan-tr06-100-elt-rigidity/`

**Verdict: PASS** (`0` blockers, `1` minor cosmetic nit `N1`).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Primary source (`/tmp/TR06-100.pdf`, Mahajan & Sarma, *ECCC TR06-100*, July 17, 2006, pp. 1–23):**
  - Verified verbatim against `TARGET.md` (`L1–51`):
    - p. 4 (§2 & footnote 1): $R_M(r) \stackrel{\mathrm{def}}{=} \inf_N \{\mathrm{support}(N) : \mathrm{rank}(M+N) < r\}$, matching $R_{EL_n}(r+1) = \min_B \{\mathrm{support}(B) : \mathrm{rank}(EL_n+B) \le r\}$.
    - p. 14 (§6, Theorem 18): exact definitions of $EL_m$, $k, \delta, \Gamma, \ell$, items (1) $n \le 3r \implies R_{EL_n}(r+1) = n - r - 1$ and (2) $n \ge 3r+1 \implies \Gamma \le R_{EL_n}(r+1) \le \Gamma + \ell - 1$, plus `"While our upper and lower bounds do not match, they differ only by a small additive factor."` and the minor upper-bound subscript slip (`R_M(r)` vs `R_{EL_n}(r+1)`, resolved on p. 15).
  - Checked `tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex` (`L1209–1211`, `L3101–3105`): confirms `MR2436904` (*IPL* 2008) is only cited in passing in the bibliography list (`Additional references for matrix rigidity are ...`).
  - Paywalled *IPL* **107**(5):149–153 (2008) VoR and API rate limits are transparently disclosed in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/TARGET.md) (`L43–51`).
- **Local novelty checks:**
  - `tools/isitsolved_watch.py query "TR06-100"` -> `counts={}`; `"Mahajan"` -> only unrelated `cd-index of the Boolean lattice`.
  - `tools/novelty_grep.py "TR06-100"` -> `# 0 lines across 0/2717 files`; `"EL_n"` / `"R_EL"` -> no overlapping target (`0` matches in `targets/`, distinct from `targets/ms10-2009-rigid-q-decidability/`).

## 2. Gate 2 Mathematical Audit (`PROOF.md` `L1–169`)
- **Lemma 1 (`L30–48`):** Sound. Exact match $f(n,r) = \Gamma_{n,r} + \ell_{n,r} - 1$, base case $f(3r+1, r) = 2r+1$, and recurrence $f(n,r) - f(n-1,r) = \ell_{n,r} + 1$ for $n \ge 3r+2$ across both $\tau \ge 1$ and $\tau = 0$.
- **Lemma 2 (`L54–74`):** Sound over every field $\mathbb{F}$. Case (1) (`r+2 <= n <= 3r`) places $r$ preserved rows with gap $\le 2$ (using $\rho_n = \rho_{n-1}$ at 0 cost) for support $n-r-1$. Case (2) (`n >= 3r+1`) packs $2r+1$ blocks of sizes $\ell$ and $\ell+1$ with $n_0 = \ell$ (`2r - \tau \ge 0`), summing to $\frac{\ell+1}{2}(n-r+\tau) + \ell - 1 = f(n,r)$.
- **Lemma 3 (`L80–90`):** Sound. Deleting row $i^* \in \{1,\dots,n-1\}$ and column $i^*+1$ (equiv. row $j^*-1$ and column $j^* \in \{2,\dots,n\}$) leaves $EL_{n-1}$ in all 4 coordinate quadrants.
- **Part (1) & Lemma 4 (`L96–107`):** Sound. $\mathrm{rank}_{\mathbb{F}}(EL_n) = n - 1$ over every field gives $R_{EL_n}(r+1) = n-r-1$ for $n \le 3r$. Lemma 4 (`S = \{k + t(2k+1) : 0 \le t \le r\} \subseteq \{1,\dots,n-1\}`) forces $\ge k+1 = \ell_{n,r}+1$ nonzeros in some row $i^* \in \{1,\dots,n-1\}$ when $n - r \not\equiv 0 \pmod{2r+1}$.
- **Lemma 5 (`L111–149`):** Sound over every field $\mathbb{F}$. At boundary multiples $n = (2r+1)\ell + r$, $c_{t,s} = (2t-1)\ell + t + 1 + s$ defines $\ell+1$ pairwise disjoint chains $C_0,\dots,C_\ell \subseteq \{\ell+2, \dots, n-\ell+1\}$ where $(EL_n)_{\ell, c_{t,s}} = 0$. If row $\ell$ of $B$ has $\le \ell$ nonzeros, Step 1 gives $\dim_{\mathbb{F}}(V_0) \le r-1$, Step 2 finds a chain $C_{s^*}$ entirely in $V_0$, and Step 3 obtains a contradiction via alternating-band sizes ($|I_j| \ge 2\ell+1$ for $j<m$, $|I_m| \ge \ell+1$) in both $m$ parities.
- **Section 5 Induction (`L153–169`):** Sound. Base case $n = 3r+1$ via Lemma 5 + Lemma 3 + Part (1) yields $2r+1 = f(3r+1, r)$; inductive step $n \ge 3r+2$ via Lemma 4 or Lemma 5 + Lemma 3 + Lemma 1(3) yields $f(n,r)$.
- **Cosmetic nit `N1` (`PROOF.md L106`):** Lemma 4's even-$s$ paragraph preserves two informal self-check sentences (`"if $1 \notin \mathcal{A}$? Check carefully: ... wait — what if $1 \in \mathcal{A}$?"`). Mathematically valid (`>= m` nonzero blocks of size `2k+1` in $\{2,\dots,s\}$ regardless), non-blocking.

## 3. Blind Verifier (`notes/indep_check_check-2.py`, `448` lines)
Written and executed completely blind before opening `verify.py`:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/mahajan-tr06-100-elt-rigidity/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_MAHAJAN_TR06_100_PASS (167 ms)` (`exit 0`, `0.25s` real, `18,874,368` B max RSS).
- Covers: `2,640` Lemma 1 `(n,r)` tuples (`r=1..15`, `n<=200`); `141` explicit Lemma 2 witness matrices (`r=1..6`, `n<=28`) verified for exact support and exact rank `r` over $\mathbb{Q}$ (`bareiss_rank_q`), $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$; `17` exhaustive global optimal rigidity checks over $\mathbb{F}_2$ ($r=1, n=3..9$; $r=2, n=4..8$) and $\mathbb{F}_3$ ($r=1, n=3..7$); `91` Lemma 3 deletions, `12` Lemma 5 boundaries, plus the sharp $(7,1)$ row-sparse rank-1 perturbation showing column $6 = c_{1,2}$ reaches `3 >= ell+1` nonzeros while every row has `<= 2 = ell`.
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Author Verifier Audit (`verify.py`, `368` lines)
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/mahajan-tr06-100-elt-rigidity/verify.py`
- Output: `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=461)` (`exit 0`, `0.57s` real, `22,921,216` B max RSS).
- Covers AST cleanliness, `suite_1_algebraic_recurrence`, `suite_2_upper_bounds_and_ranks` (`Q, F_2, F_3, F_5`), `suite_3_deletion_and_el_rank`, and `suite_4_exhaustive_rigidity` (`F_2 r=1 n=3..11`, `F_3 r=1 n=3..7`, `verify_lemma5_f2` at `(4,1,1), (7,1,2), (10,1,3), (7,2,1)`).
- Independent AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.
- Bytecode check: `find targets/mahajan-tr06-100-elt-rigidity -name "__pycache__"` returned empty (`0` `__pycache__` dirs).
