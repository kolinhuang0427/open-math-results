# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/olschewski-1004.3246-srw-fpnp/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, independent complexity-theoretic proof audit, clean-room exact verifier, and author `verify.py` + AST audit all pass; only minor non-blocking comment/wording nits noted below).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/1004.3246.src` extracted to `scratch/src_1004/` (`main.tex` `609` lines, `appendix.tex` `135` lines; Jörg Olschewski & Michael Ummels, *MFCS 2010*, LNCS `6281`, `doi:10.1007/978-3-642-15155-2_50`, HTTP `200`).
- **Verbatim matches checked:**
  - Open problem (`main.tex` `ll. 80–84`), restatement & theorem (`ll. 528–541`), $\mathrm{FP}^{\mathrm{NP}[\log]}$ definition (`ll. 351–354`), DFA preliminaries (`ll. 95–105`), and $\mathrm{DP}$-completeness (`ll. 166–168`): exact match.
  - Search problem & $(f, g)$ reduction definition (`appendix.tex` `ll. 64–74`, `ll. 107–117`): exact match.
- **Cited DOIs checked (`curl -sSL` CSL-JSON):** `10.1109/sct.1988.5282` (`BH88`), `10.1016/0022-0000(88)90039-6` (`Kre88`), `10.1016/s0304-0208(08)73432-7` (`Pin83`), `10.1016/s0022-0000(05)80009-1` (`Sel94`) — all HTTP `200`.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `1004.3246`, `Olschewski`, and `Ummels`.
- **Full statement settled:** YES. Conditionally refutes $\mathrm{FP}^{\mathrm{NP}}$-hardness of `F-SRW` under the paper's exact $(f, g)$ search-problem reductions — and more generally under polynomial-time non-adaptive (parallel) Turing reductions $\mathrm{FP}^{\mathrm{F\text{-}SRW}_{||}}$ — showing $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$, $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$, and $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ (hence $\mathrm{FNP} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$). Adaptive Turing-reduction completeness and fixed-alphabet $|\Gamma| \ge 2$ restriction are properly scoped.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 146 lines):**
  - Lemma 1 (pair graph $H_\mathcal{A}$ reverse BFS, greedy merge bound $M(n) = n(n-1)^2/2 \in \mathbb{Z}_{\ge 0}$, $n=1$ and $\Gamma=\emptyset$ edge cases): airtight.
  - Lemma 2 (Buss–Hay census $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$): both inclusions checked (duplicate queries handled cleanly because $S \subseteq \{1,\dots,r\}$ indexes positions; $r=0$ gives $0$ queries to $C_1$ + $1$ query to $C_2$).
  - Theorem 2 (and Theorem 1 as $t=1$): rigidity $\sum_{j \in J(x)} |w_j| = S^*(x) \iff \forall j \in J(x), |w_j| = \ell^*(\mathcal{A}_j)$; $B_F \in \mathrm{NP}$ with input length $N \ge |x| + s (+ i)$ bounding witness size by $s \cdot p(|x|) = \mathrm{poly}(N)$ and $G(x, y(w))$ runtime by $\mathrm{poly}(N)$; $M(n_j) \le p(|x|)^3$; binary-search query count $\le \lceil \log_2(M_{\mathrm{tot}}(x)+1)\rceil + 1 = O(\log |x|)$ via Cook–Levin to $\mathrm{SAT}$; 1-round parallel reconstruction incl. $J=\emptyset$ and $F(x)=\varepsilon$; partial-to-total trick $F_{\mathrm{tot}}$ with `0`/`1` prefix; $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ via length-first lex-least solution $F_R \in \mathrm{FP}^{\mathrm{NP}}$. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_olschewski.py` with `.venv/bin/python -B -W error -u` -> exit `0`:
  - `CLEANROOM_LEMMA1_PASS`: `n=1` (`k=0,2`), Černý $C_2\dots C_7$, exhaustive all `16` `n=2` and all `729` `n=3` binary DFAs, exact integer $M(n) \le n^3$ for $n=1..50$.
  - `CLEANROOM_LEMMA2_PASS r=0..8`: explicit `itertools.combinations` evaluation of `C1`/`C2` on all $2^r$ oracle vectors for 4 decision functions `D`, confirming query count $\le \lceil\log_2(r+1)\rceil + 1$.
  - `CLEANROOM_THM2_PASS` / `CLEANROOM_OLSCHEWSKI_PASS`: mixed non-sync + `n=1` empty-alphabet + multi-solution DFAs, rigidity breakdown at $S^*+1$, $J=\emptyset$, empty output $F(x)=\varepsilon$, exact query count $(M_{\mathrm{tot}}+1)(1+K(1+|\Sigma|))$.

## 3. Author `verify.py` Audit & Execution

- Read `targets/olschewski-1004.3246-srw-fpnp/verify.py` (`621` lines) in full: clean, exact bitmask/integer code, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/olschewski-1004.3246-srw-fpnp/verify.py` -> exit `0`, `PASS` (`Suite 1 PASS: ... 5 edge + 6 Cerny + 426 DFAs; sync=254`, `Suite 2 PASS: ... 1630 cases, r=1..8 exhaustive + r=12 subset-uniqueness`, `Suite 3 PASS: ... 16 optimal tuples ... OK`).
- External AST audit: `IMPORTS: ["ImportFrom(module='collections', names=[alias(name='deque')], level=0)"]`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero floats, zero div/floordiv/pow/mod, zero unsafe builtins).

## 4. Non-Blocking Nits (Optional Polish)

- `PROOF.md` L125 (adaptive Turing-reduction remark): note testing synchronizability first via Lemma 1(1) (or assuming $\bot$ on non-synchronizing DFAs).
- `PROOF.md` L59: exact prefix count is $2^{\lceil c \log_2 n\rceil} - 1$ ($\le 2^{\lceil c \log_2 n\rceil}$).
- `verify.py` L341 comment says `S == (mask & 0xAA)` whereas L344 tests `(s & 1) == 1`; L318–324 shortcuts `c2` at `k == true_c` (verified via explicit `itertools.combinations` in clean-room).
