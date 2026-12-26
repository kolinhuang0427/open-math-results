# Gate 1 Independent Verification — `wang-shallit-ejc1373-fib-minimal-words` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking wording nit in `PROOF.md:223`)

- **Target:** `targets/wang-shallit-ejc1373-fib-minimal-words/` (`owner: scout-1`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Ming-wei Wang and Jeffrey Shallit, *"On Minimal Words With Given Subword Complexity"*, *The Electronic Journal of Combinatorics* **5** (1998), `#R35`, 16 pp.; `Submitted: May 28, 1998; Accepted: July 15, 1998`.
  - Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r35/pdf` to `scratch/wang98/paper.pdf`: `160K`, `16` pp., SHA-256 `a054136d8652a43dc5a6428d56f1ab08e17c6888a2ed42c5d8f0e30cfd54b2df` (exact match to `notes/novelty-scout-1.md`).
  - Visually inspected PDF pp. 1–3 and 6–8 (`page_image` + `page_text`; high resolution on pp. 1–3). Verbatim open-problem quote in `TARGET.md:21` matches PDF p. 2 word-for-word, and Lemma 1.1, Theorem 1.2, Definition 1.1, and Section 3 match pp. 2–3, 6–8.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-1.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions. `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: proved`, `owner: scout-1`, flat `source:`, flat `identifiers: [doi:10.37236/1373]`, canonical `vor_url`, `vor_pdf_url`, `license:`). `## Scope & Non-Claims` present. Balanced `$`/`$$` (`TARGET.md`: 326/4; `PROOF.md`: 1722/42); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Proof Audit (`PROOF.md`)

- **Step 1 ($n = 1, 2$):** $M(1) = 2$ (`01`, `10`) and $M(2) = 8$ (length $4$, incl. `0011` and `1100`). Exact.
- **Step 2 (Sublemmas 2.1–2.2 & 4-fold symmetry):** Self-loop elimination ($0^{n+1} \to 0^n$) cleanly avoids circularity with Sublemma 2.2. Partition $V_0, \dots, V_{n-1}, V_n = \bigsqcup_{i=0}^{n-2} V_n^i$ and edge structure exact. Flow equation (1) (incl. $j = 1$ identity $\mathbf{1}_{a \le 1} - \mathbf{1}_{b=0} = \mathbf{1}_{b \ge 1} - \mathbf{1}_{a \ge 2}$), $\Delta(a, b) \ge 2 - n$ (equality iff $a = n, b \in \{0, 1\}$), ruling out $b = 0$, induction showing $z(w_j) \ge 2$ for $n \ge 4$ to rule out $v_1 \in V_n \setminus \{s, t\}$, endpoint pairing $(s, t)$ vs $(t, 0^{n-1}1)$, converse equality, and 4-fold disjointness/reversal bijection all exact.
- **Step 3 (Sublemma 3.1):** Downward induction on $j = n - 1, \dots, 2$ proving $z(v) = x(v) \in \{1, 2\}$ across all 6 subcases ($v[n] = 1$ with $j = n-1$ / $j \le n-2$; $v[n] = 0$ with $v = 010^{n-2}$, $j = n-1$ non-$010^{n-2}$, $j \le n-2$ with $\#_1 = 1$ / $\#_1 \ge 2$) exact.
- **Step 4 ($2 \times 2$ block decomposition & BEST):** $e^* = (t \to s) \notin E_n$ for $n \ge 3$; $m(010^{n-2} \to s) = 0$; Cases 1–5 partition $S_{n-1}$ disjointly with $|B_n| = F_{n-1} - 1$. In Case 5, $2 \times 2$ multiplicity matrices with row/column sums $(x_w, 1)$ biject with $k_w \in \{0, 1\}$ and $\prod m_k(e)! = 2^{\#\{w \in B_n : x_w = 2, k_w = 1\}}$. Since $(d^+(u)-1)! = 1$ for every $u$, fixing $e^*$ as last edge in BEST's theorem yields eq. (3) exactly.
- **Step 5 (Exterior-algebra collapse):** Row-block pairs $\{0w, 1w\}$ are pairwise disjoint. Identity (4) verified both algebraically and directly on $\bigwedge^2$ basis vectors for $x_w = 1$ and $x_w = 2$. Column operations $\mathrm{col}(1w) \leftarrow \mathrm{col}(1w) + \mathrm{col}(0w)$ turn each row $0w$ into $+e_{0w}^T$ (cofactor sign $+1$ on diagonal $(0w, 0w)$), yielding the $2F_n \times 2F_n$ minor $\widetilde{L}_n$ of the loopless simple weighted digraph $H_n$ ($|V(H_n)| = 2F_n + 1$, weights in $\{1, 2\}$), so $M(n) = 4 \det(\widetilde{L}_n) = 4 \, t(H_n, s)$ for all $n \ge 3$. Out-degree-$1$ elimination yields the $(F_n - 2) \times (F_n - 2)$ matrix $\widehat{K}_n$ (including $n = 3$, $\dim = 0$, $\det([]) = 1$).

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_wang98.py`, written before reading `verify.py`, using fraction-free **Bareiss elimination** independent of Samuelson–Berkowitz, exit `0`):
  `WANG98_CLEANROOM_OK brute=1..5 g6_walks=16 best_sum=3..7 det_M_eq_L=3..10 C10=5882877324631277568`
  Independently verified brute-force word counts for $n = 1..5$ (incl. all binary words for $n = 1..4$ and all `11`-free length-18 words + reversal symmetry for $n = 5$), `G_6` walk DFS (`16`), Sublemma 2.2 $\Delta(a, b) \ge 2 - n$ for $n = 3..20$, exterior-algebra identity (4) directly on basis wedges, BEST sum (3) for $n = 3..7$, and $\det(\widetilde{M}_n) = \det(\widetilde{L}_n) = C(n)$ for all $n = 3..10$.
- **External strict AST audit** on `targets/wang-shallit-ejc1373-fib-minimal-words/verify.py` (693 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 12, ['ast']), ('Import', 13, ['sys'])]
  ```
  Completely spotless pure-integer arithmetic (zero floats, complex, `Decimal`, `Fraction`, `eval`/`exec`/`compile`/`__import__`, `pow`, `round`, `divmod`, `/`, `//`, `%`, `**`, shifts, or bitwise ops).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/wang-shallit-ejc1373-fib-minimal-words/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  n= 3: C(n)=1  M(n)=4  |V(H_n)|=5  dim(K_hat)=0
  n= 4: C(n)=1  M(n)=4  |V(H_n)|=7  dim(K_hat)=1
  n= 5: C(n)=2  M(n)=8  |V(H_n)|=11  dim(K_hat)=3
  n= 6: C(n)=16  M(n)=64  |V(H_n)|=17  dim(K_hat)=6
  n= 7: C(n)=480  M(n)=1920  |V(H_n)|=27  dim(K_hat)=11
  n= 8: C(n)=496896  M(n)=1987584  |V(H_n)|=43  dim(K_hat)=19
  n= 9: C(n)=30457672704  M(n)=121830690816  |V(H_n)|=69  dim(K_hat)=32
  n=10: C(n)=5882877324631277568  M(n)=23531509298525110272  |V(H_n)|=111  dim(K_hat)=53
  ALL_CHECKS_PASSED
  ```

## Minor Non-Blocking Nit

1. `PROOF.md:223` (Verification Summary): states `verify.py` checks *"Uncontracted $\det(\widetilde{M}_n)$, $H_n$ structure ..., $\det(\widetilde{L}_n)$, and $\det(\widehat{K}_n)$ all agree for $n = 3..10$"*; in `verify.py:673–680`, $\det(\widehat{K}_n)$ runs for `n = 3..10`, $\det(\widetilde{L}_n)$ for `n = 3..9`, and $\det(\widetilde{M}_n)$ + BEST sum for `n = 3..8` (the clean-room script `scratch/check_wang98.py` verified $\det(\widetilde{M}_n) = \det(\widetilde{L}_n)$ through `n = 10`).

## Gate 2 Notes (for `watch-2`, already assigned)

- Retry `zbMATH Open API` politely (`502`/`503` for `scout-1`), check OEIS / sequence hits for `1, 1, 2, 16, 480, 496896` and `4, 4, 8, 64, 1920`, and scan `Blanchet-Sadri & Simmons 2013` / `Blanchet-Sadri & Lensmire 2011` / `Jacquet & Szpankowski 2015` / `Janson–Lonardi–Szpankowski 2004` if OA copies exist. Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
