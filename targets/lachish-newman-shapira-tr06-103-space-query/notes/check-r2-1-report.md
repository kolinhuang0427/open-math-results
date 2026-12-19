# Independent Check Report (`check-r2-1`) — `targets/lachish-newman-shapira-tr06-103-space-query`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T07:05Z`
- **Verdict:** **PASS** (0 blocking mathematical defects; 1 tiny YAML frontmatter nit noted below)
- **Independence:** Written strictly from the downloaded primary-source PDF `https://eccc.weizmann.ac.il/report/2006/103/download` (`ECCC TR06-103`, pp. 1–12), `TARGET.md`, and `COUNTEREXAMPLE.md` — **without reading `verify.py` or author scratch notes (`notes/`)**.

## 1. Primary-Source Fidelity Check (`ECCC TR06-103` PDF)

- **Verbatim Conjecture 1 (`p. IV`):** *"Conjecture 1. Any language in space $s(n)$ can be tested with query complexity $2^{O(s(n))}$."* — exact match.
- **Model definitions (`pp. II–III`, footnote 6):** 2-sided error adaptive $\epsilon$-testers (`2/3` vs `1/3`, normalized Hamming distance $\ge \epsilon n$, fixed constant $\epsilon > 0$), deterministic offline TM with read-only binary input tape and read-write work tape (counting only work-tape space; cites Papadimitriou [14], where `B` is verified in `O(log log n)` space on a 2-way input tape, `p. VII`). Also satisfies the space-constructible restriction $s(n) = f(\log\log n)$ with $x \le f(x) \le 2^x$ (`f(x) = x` or `C_1 x`).
- **L15 compliance:** **PASS** — full exact unconditional refutation of Conjecture 1 across the entire nontrivial regime $\Omega(\log\log n) \le s(n) = o(\log n)$ (for $K=1$: $L_1 \in \mathrm{DSPACE}(O(\log\log n))$ with $q(1/8, N_1(d)) \ge N_1(d)^{1/2 - o(1)}$; general $K \ge 1$: $N_K(d)^{K/(K+1) - o_K(1)}$).
- **Line-by-line proof audit:**
  - Lemma 1 (strict length monotonicity $N_K(d+1) > N_K(d)$): exact.
  - Lemma 2 (DFT parity-check matrix for $\mathrm{RS}[c,t]_p$ and $\sum v_i \equiv -P(0) \pmod p$): exact.
  - Lemma 3 (tree skeleton uniqueness by induction on $d$): exact.
  - Lemma 4 (2-way read-only-input TM `M_K`, Phases 1–6): verified every register, head offset (`u[-b]` at `p-b`, `v[-b]` at `p+r+1-b`), space invariant (`B_{r-1}` binary length $r\cdot 2^r - 2 \ge 2^r$ for $r \ge 2 \implies r \le \log_2 n$ on every input), absence of `$` inside `T`, `ODD`/trailing rejection, and exact rewind via `$`.
  - Lemma 5 (primal min weight $(c-t+1)^d$, Hadamard binary distance $q/2$, every algebraic bound on $\alpha(d) < 1/4$ and $(1-(t-1)/c)^d > 3/4$ giving $> 3/20 > 1/8$): exact.
  - Lemma 6 (heavy-child witness lemma, $|H| \le t-1$, $P(X) = -\prod_{i\in H}(1-\omega^{-i}X)$, empty-$H$ case $P=-1$, exact 0-TV bijection $\Phi_\lambda(x) = x + z_\lambda$ for arbitrary randomized 2-sided error adaptive testers making $\le t^d - 1$ bit queries): exact.
  - Lemma 7 ($N_K(d) < 2^{3d+6} d^{(K+1)(d+1)}$, asymptotic exponent $\to K/(K+1)$): exact.

## 2. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/lachish-newman-shapira-tr06-103-space-query/notes/check-r2-1-verify.py` (exit `0`, pure `int`/`Fraction`; AST check: `DIVS: []`, `FLOATS: []`, `NAMES: []`):

1. **Lemmas 1, 5, 7 exact rational bounds:** `72` `(K, d)` checks (`K=1..3, d=2..25`), verifying Bertrand bounds, monotonicity, explicit `P_d` length (`d <= 6`), `alpha_1 < 1/5`, `alpha_2 <= 1/256`, `alpha < 1/4`, exact `Fraction` distance ratio `> 3/20 > 1/8`, and Lemma 7 bound.
2. **Lemma 2 DFT/RS/sum:** `4` `(p, t)` checks (`(5,2),(7,3),(11,4),(17,2)`), geometric sum, exhaustive `RS == ker(H)` & `sum == -P(0)` on small cases, plus tight primal weight `9 = (4-2+1)^2` on `(5,2,2)`.
3. **Lemma 3 skeleton uniqueness:** `8` checks incl. exhaustive brute force for `(2,1), (2,2), (3,1)`.
4. **Lemma 5 Hadamard distance:** `650` pairwise binary distances verified equal to `q/2` for `m=2..5`.
5. **Lemma 6 heavy-child witness + exact 0-TV adaptive test:** `964` witness checks (incl. **all `560/560`** subsets of size 3 on `(5,2,2)`, adversarial + random on `(5,3,2),(5,2,3),(7,3,2)`, and actual `K=1,d=2` `(17,2,2)`) + exact 0-TV distribution identity on all `3,125` codewords of `L_0(2)` vs `L_1(2)` under a non-trivial 3-query adaptive decision tree.
6. **Lemma 4 independent 2-way TM simulator `M_1`:** tested on `N_1(2) = 18,474`-bit inputs (`work_bits=68`): accepted nontrivial YES & zero codeword; rejected NO (`p6_root_sum`) and `14` adversarial malformed inputs (height-1 RS, height-2 RS preserving all height-1 blocks & root sum 0, 1-bit Hadamard flip, injected `$`, odd length, empty/`0`/`0010`, `B_1$$`, trailing bits, bad counter, bad skeleton, `val >= p`, single `$`).

## 3. Minor Non-Blocking Nit

- `TARGET.md` L1 omits the opening `---` YAML frontmatter delimiter line (L10 has the closing `---`).
