# Gate 1 Independent Verification — `mary-1712.03714-unary-2coord-mem`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:19Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (60 lines), `PROOF.md` (174 lines), and `verify.py` (557 lines, 20,336 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*mary*` contains only `mary-1712.03714-unary-2coord-mem`; no `*strozecki*` targets; zero hits for `1712.03714` or `DMTCS-21-3-22` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded `arXiv:1712.03714v1` PDF (`30` pp., `CC-BY 4.0` on p. 1) and e-print source tarball (`increm2.tex`) to `scratch/mary17/`.
- Verified verbatim closure definition (`increm2.tex:211–216`) and Section 5 open problem (`increm2.tex:944–952`, `\begin{openproblem}` at lines 949–951) match `TARGET.md:29–31` word-for-word:
  > **Open problem:** Is the membership problem hard for unary operators acting on $2$ coefficients ?
- Both natural readings of the question are cleanly addressed (general 2-coordinate unary operators in Thm. 1; exact analog $O_{i,j}:(0,0)\mapsto(1,1)$ in Thm. 2), plus inflationary extensions $\{M,I,\uparrow\}$ and $\{M,C,\uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$ in Thm. 3.

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Theorem 1 (`NP`-completeness of $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$, `NP`-hardness & `PSPACE` upper bound for general unary 2-coord):**
  - `PSPACE` upper bound: shortest path $\le 2^n-1$, step counter + current vector + operator index takes $O(n + \log|\mathcal{F}|)$ space, `NPSPACE = PSPACE`. Exact (including $\mathcal{S}=\emptyset$ and $n=0$).
  - `NP` membership of $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$: $[n]=P\sqcup U\sqcup C$ checkable in polytime. Along any non-stuttering sequence from $\mathbf{0}$, every $u\in U$ flips $0\to 1$ at most once (never $1\to 0$); every $p\in P$ flips $0\to 1$ at most once (only jointly with its unique $g_A$-partner $u$) and hence $1\to 0$ at most once; every $c\in C$ flips $0\to 1$ at most once (never $1\to 0$). Charging each step to $u$ ($0\to 1$), $p$ ($1\to 0$), or $c$ ($0\to 1$) gives $L \le |U|+|P|+|C| = n$ (and on reduction instances, $L \le 2N+M$ since $p_a, q_a$ share $u_a$). Exact.
  - `3-SAT` reduction: tautology removal + literal deduplication; empty clause maps to trivial NO-instance $(1,(1),\emptyset)$ (vacuously in subclass with $P=U=\emptyset, C=\{1\}$); otherwise $n=3N+M$, pairwise distinct unordered pairs, $|\mathcal{F}| \le 2N+3M$. Both directions ($\Longrightarrow$ 3-phase schedule; $\Longleftarrow$ unique $0\to 1$ transition $k_a$ of $u_a$ forces $\alpha(a) \in \{0,1\}$ so $v^{(k)}_{z(\ell)}=1 \implies \alpha\models\ell$, and $0\to 1$ transition of $c_r$ forces a satisfied literal in $C_r$) are airtight, including corner cases $N=0,M=0$ and all-tautology CNFs.
  - Remark (idempotent single-pattern split $\mathrm{Choose}/\mathrm{Clear}/S$): all three templates are idempotent and differ from identity on exactly one pair in $\{0,1\}^2$; the same proof applies verbatim (dropping pairwise-distinctness of pairs, as disclosed). Exact.
- **Theorem 2 (exact $O_{i,j}:(0,0)\mapsto(1,1)$, permitting $O_{i,i}$, in `P`):**
  - Claim 2.1: inflationarity forces all non-stuttering steps to partition $U=\{k:s_k=0,t_k=1\}$ into pairs in $E(G_U)$ and singletons in $L$; conversely any matching covering $U\setminus L$ executes disjointly. Exact.
  - Claim 2.2: $H_U$ on $U \sqcup L' \sqcup D$ ($|D| = (|U|-|L|)\bmod 2$) with edges $E(G_U)$, $\{k,k'\}$ ($k\in L$), and clique on $L'\cup D$ has a PM iff $G_U$ has a matching covering $U\setminus L$. Parity check $|L_{\mathrm{used}}| = |L|-|L_{\mathrm{solo}}| \equiv |L|-|U| \equiv |D|\pmod 2$ and vertex coverage verified exact (`|V(H_U)| <= 2n+1`, polytime via Edmonds' blossom algorithm, repeated over $s\in\mathcal{S}$).
- **Theorem 3 ($\{M,I,\uparrow\}$ and $\{M,C,\uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$ in `P`):**
  - Claim 3.1: source SCCs $K_1,\dots,K_r$ of $G_I$ disjoint from $U_1$ must each be hit by a matching $\mu \subseteq E_M$; sufficiency follows from condensation-DAG reachability, necessity from first step turning any $w\in K_a$ to $1$. Exact (including $r=0$ and $n=0$).
  - Restricted matching matroid $\mathcal{M}$ on $W = \bigsqcup K_a$: hereditary + augmentation axioms verified exact (see minor nit 1 below); intersection with partition matroid $\mathcal{P}$ of size $r$ matches Claim 3.1; $J_T$ clique-completion PM oracle verified exact (including $n$ odd and $R=\emptyset$). Polytime via Tarjan SCC + Edmonds' matroid intersection + Edmonds' blossom oracle.
  - Part 2 duality ($\{M,C,\uparrow\} \leftrightarrow \{M,I,\uparrow\}$): bitwise-complement reversal checked on all 3 operator templates ($M_{i,j}, C_{i,j}\leftrightarrow I_{j,i}, \uparrow_i$) for all 4 input pairs in $\{0,1\}^2$. Exact.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_mary17.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `THM1_OK cases=175` (corner cases, all 1-/2-clause `N=2` formulas, 60 random `N=3` formulas, both non-split and idempotent single-pattern split, checking distinct pairs, subclass, `L<=2N+M`, idempotence/single-pattern), `THM2_OK checks=4473` (exhaustive `n=0,1,2,3` over all pair/loop/`s`/`t` combos + 240 random `n=4,5` multi-start `S`), `THM3_OK checks=395` (exhaustive `n=0,1,2` + 360 random `n=3,4,5`, `J_T` PM oracle, matroid augmentation checks on `n=4`, and exact `{M,C,up} <-> {M,I,up}` duality), `CLEANROOM_MARY17_ALL_OK`.
- **Finder `verify.py` audit:**
  - Read all 557 lines. AST check: `imports: ['import ast', 'import collections', 'import itertools', 'import random']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/mary-1712.03714-unary-2coord-mem/verify.py`: exit `0`, `AST_CLEAN_OK`, `THEOREM1_OK checks=244`, `THEOREM2_OK checks=914`, `THEOREM3_OK checks=869`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits
1. `PROOF.md:140` (Thm. 3, matching-matroid augmentation): writes "either $w \notin S_1$, or $w \in S_1 \cap V(\mu_2)$ (in which case the edge of $P_v$ incident to $w$ lies in $\mu_2$)". Since $S_1 \subseteq V(\mu_1)$ and the path endpoint $w$ cannot lie in $V(\mu_1)\cap V(\mu_2)$, the second disjunct is actually vacuous, so $w \notin S_1$ holds unconditionally (logically valid as written, just slightly cleaner simplified).
2. `verify.py:182,367`: unused locals `all_lits_3` and `r_set`.
3. `TARGET.md:27`: cites `v1` lines `946–952`; in `1712.03714v1` `increm2.tex`, the paragraph begins at line `944` (`\begin{openproblem}` at `949–951`).

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-1`, `#1204`) pending.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`); `S2` citations (`31` on `DMTCS-21-3-22`, truncated in scout log) and `OCv2` citers remain for Gate 2/3.
- Non-claim note: combined inflationary family $\{M, I, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$ is explicitly left unaddressed (outside the paper's open problem statement).
