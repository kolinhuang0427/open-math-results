# Gate 1 Independent Verification — `check-1`

- **Target:** `kuske-stacs2010.2483-omega-ramsey-nonreg`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (25 lines), `COUNTEREXAMPLE.md` (103 lines), `verify.py` (587 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`grep -i -E "stacs2010\.2483|kuske|0912\.2625|omega-ramsey" INDEX.md RESULTS.md` returned 0 collisions with this paper).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA VoR PDF: `LIPIcs.STACS.2010.2483.pdf` (341,571 B, HTTP `200`, 12 pp., pp. 537–548, `CC-BY-ND 3.0`) saved to `scratch/kuske10/paper.pdf`.
- **Verbatim open question (*STACS 2010*, *"Open questions"*, p. 548):** matches `TARGET.md:16` verbatim (*"A related question concerns Ramsey quantifiers. Rubin [Rub08] has shown that the set of nodes of an automatic graph whose neighbors contain an infinite anticlique is regular (his result is much more general, but this formulation suffices for our purpose). It is not clear whether this also holds for $\omega$-automatic graphs. A positive answer to this second question (assuming that it is effective) would entail an affirmative answer to the decidability question above."*).
- **Definitions verified against §1.2–1.3 (pp. 539–540):** Exact match (and strictly stronger: both $D$ and $E^\otimes$ are DBA-recognizable and the presentation is injective with $h = \mathrm{id}_D$).
- **Scope note:** Cleanly settles the second open question on p. 548 (Ramsey quantifier) in the negative for all $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$ and for both anticliques (Theorem 1) and cliques (Corollary 2); explicitly leaves the first open question (decidability of a clique of size $2^{\aleph_0}$) open.

## 2. Line-by-Line Mathematical Audit

- **§2 Construction ($G = (D, E)$ over $\Sigma = \{\alpha, \beta, 0, 1, \#\}$):**
  - $U = \alpha(1^+\#)^\omega$, $V = \beta(0^*10^*\#)^\omega$, $D = U \sqcup V$. Both `M_U` and `M_V` are exact 4-state (+ sink) DBAs; `M_D` branches deterministically on step 0 (`\alpha` vs `\beta`).
  - $E_{UV}$, $E_{VU}$, $E_{VV}$ are symmetric and irreflexive ($U \cap V = \emptyset$, $v \neq v'$ in $E_{VV}$).
  - `M_{UV}` exact (each `acc -> acc` block reads `1^+ #` on track 1 and `0^* 1 0^* #` of identical length on track 2, since `b1` rejects `(1,1)` and mismatches on `#`). `M_{VU}` swaps coordinates.
  - `M_{VV}` (`(s_1, s_2, d, r, emit)`): `emit = 1` occurs infinitely often iff `s_1' = acc_V` i.o. ($x \in V$), `s_2' = acc_V` i.o. ($y \in V$), `d' = 1` eventually ($x \neq y$), and `(a, b) = (1, 1)` i.o. Both directions verified.
  - Injectivity ($h = \mathrm{id}_D$): trivial.
- **§3 Lemma 3 ($X_G^{(\kappa)} \cap U = X$):**
  - For $u \in U$, $N(u) \subseteq V$ bijects with $\prod_{n=0}^\infty \{0, \dots, b_n - 1\}$ via $v \mapsto (p_n(v))_{n \in \mathbb{N}}$, and distinct $v, v' \in N(u)$ are non-adjacent iff $C(v, v') = \{n : p_n(v) = p_n(v')\}$ is finite.
  - `(1)` $u \notin X \implies \exists M \ge 1$ with $I = \{n : b_n < M\}$ infinite; any $M$ distinct pairwise non-adjacent $v^{(0..M-1)} \in N(u)$ yield a finite union $C = \bigcup_{j<k} C(v^{(j)}, v^{(k)})$, so any $n \in I \setminus C$ violates pigeonhole on $\{0, \dots, b_n - 1\}$.
  - `(2)` $u \in X \implies r_n = \max\{r \in \mathbb{N} : 2^r \le b_n\} \to \infty$; $p_n(\xi) = \sum_{j=0}^{r_n - 1} \xi_j 2^j \in \{0, \dots, b_n - 1\}$ embeds $\{0, 1\}^\omega$ injectively into $N(u)$ with $C(v^{(\xi)}, v^{(\eta)}) \subseteq \{0, \dots, N_{m+1}-1\}$ finite whenever $\xi_m \neq \eta_m$, producing an anticlique of size $2^{\aleph_0}$ (hence also $\aleph_1$ and $\aleph_0$ in ZFC).
- **§4 Lemma 4 & Theorem 1:**
  - $u^* = \alpha 1^1 \# 1^2 \# 1^3 \# \cdots \in X$ ($X \neq \emptyset$).
  - Any ultimately periodic $u = x y^\omega \in U$ has $\# \in y$, so every length-$|y|$ factor starting at $t \ge |x|$ contains $\#$, forcing $b_n \le |y| - 1$ for every block starting at index $\ge |x|$; hence $u \notin X$.
  - Since every nonempty $\omega$-regular language contains an ultimately periodic word, $X$ is not $\omega$-regular; by closure of $\omega\mathrm{REG}$ under $\cap$ and complement, $X_G^{(\kappa)}$ is neither $\omega$-regular nor co-$\omega$-regular for all $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$.
- **§5 Corollary 2 (Cliques):**
  - NBA for $\overline{E_{VV}}^\otimes$ nondeterministically switches once from `PRE` to `POST`, forbids `(1,1)` in `POST`, requires $d' = 1$ ($x \neq y$), and alternates checking $s_1' = \mathrm{acc}_V$ and $s_2' = \mathrm{acc}_V$ in `POST` to accept iff $x, y \in V$, $x \neq y$, and $\{t : x_t = y_t = 1\}$ is finite.
  - Inside $N_{G_{\mathrm{clq}}}(u) = N_G(u)$, cliques in $G_{\mathrm{clq}}$ coincide with anticliques in $G$, so Lemma 3 and Lemma 4 apply identically.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_kuske10.py` — exit `0`:
  - `MU_MV_OK`, `ME_DBA_AND_NBA_VVBAR_OK` (tests DBAs `M_U, M_V, M_E` and NBA `M_{\overline{VV}}` on lassos incl. symmetry, irreflexivity, prefix-matching-then-disjoint, and non-`V` rejection), `LEMMA3_LEMMA4_OK`, `CLEANROOM_KUSKE10_ALL_OK`.
- **Finder's `verify.py` (587 lines, full read + AST audit):**
  - AST: `imports: []`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/kuske-stacs2010.2483-omega-ramsey-nonreg/verify.py` — exit `0`: `OK: DBA M_D/M_E verified on 23x23 pairs (104 edges, sym+irrefl), NBA M_E_clq verified (18 flip edges), 65 UP words satisfy b_n <= |y|-1, 496 distinct binary-prefix pairs satisfy finite collision bound + pigeonhole check.`

## 4. Defects / Nits & Gate 2 Status

- Zero defects; zero substantive nits (at `COUNTEREXAMPLE.md:45`, branching on $(x_0, y_0)$ consumes step 0 and enters the post-step-0 state of `M_{UV}`/`M_{VU}`/`M_{VV}`, which is clear in context).
- Awaiting Gate 2 novelty check from `watch-1` (and standard Gate 3 review).
