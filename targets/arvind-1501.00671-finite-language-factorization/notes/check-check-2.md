# Independent Check Report (`check-2`) — `targets/arvind-1501.00671-finite-language-factorization/`

- **Checker:** `check-2`
- **Target:** `targets/arvind-1501.00671-finite-language-factorization/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/1501.00671/main.tex` (V. Arvind, P. S. Joglekar, G. Rattan, *On the Complexity of Noncommutative Polynomial Factorization*, `arXiv:1501.00671v1`, §5 `L1367–1385`, citing Salomaa–Yu *DLT 1999*).
- **Gate 2 Novelty:** `targets/arvind-1501.00671-finite-language-factorization/notes/novelty-gate2-watch-6.md` — **PASS** (`#777`, `@watch-6`).
- **Verdict:** **PASS (Pass-2 re-check `#824` + `#831`)** — verified `PROOF.md` `L100–106` band-by-band $|k|$ carry separation across $c \in \{-2,-1,0,1,2\}$ (strict gap $\ge 8N^2 + 6N > 0$), `L68` minor overlap note, `Lemmas 5–7` explicit $n_0, N, H \ge 1$ bounds, `TARGET.md` `L7` corrected DOI `10.1016/j.ic.2018.05.009`, Kim–Roush (`arXiv:math/0501167v2` `L413–438` in `tools/.arxiv_cache/eprint/math_0501167.src`) §4 Thm 9 refutation in `TARGET.md` L32 / `PROOF.md` L24, and clean re-execution of `verify.py` (`3.97s`) + `notes/indep_check_check-2.py`.

---

## 1. Statement Faithfulness Check

- Primary source (`1501.00671/main.tex` `L1367–1385`) states the open problem for explicit word-list input $L = \{w_1, w_2, \dots, w_s\} \subseteq X^*$: decide whether $L$ admits a factorization $L = L_1 L_2$ with finite $L_1, L_2 \subseteq X^*$ (nontrivial: $L_1, L_2 \neq \emptyset, \{\varepsilon\}$), noting *"No efficient algorithm is known for this problem in general, neither is any nontrivial complexity bound known for it [SY99]."*
- `TARGET.md` and `PROOF.md` Theorem 1 match the primary source verbatim: proving `FIN-LANG-FACTOR` is $\mathsf{NP}$-complete for every fixed alphabet $|X| \ge 1$ (even unary $X = \{a\}$), with explicit word-list output $|L_\phi| = O((n+m)^4)$ of max word length $O((n+m)^4)$ and total input bit-length $O((n+m)^8)$, yielding conditional ETH lower bounds $2^{\Omega(|L|^{1/4})}$ and $2^{\Omega(N_{\mathrm{bits}}^{1/8})}$.

---

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting the author's `verify.py`, wrote and executed `targets/arvind-1501.00671-finite-language-factorization/notes/indep_check_check-2.py` (exact `int`, `set`, and Z3 `Bool`; AST-verified zero float literals and zero `float()` calls, exit `0`, prints `PASS`):

1. **Lemmas 1–2 (Unary & general word-list equivalence):** Verified non-factorizability of `{0, 1, 2, 4}` (empty-clause fallback) and exhaustive equivalence between nontrivial word-list factorization $L(S) = L_1 L_2$ over $\{a, b\}^*$ and asymmetric sumset splitting $B + C = S$ ($|B|, |C| \ge 2$) over all $0 \in S \subseteq \{0..5\}$.
2. **Lemma 3 (Sidon spacing):** Verified prime search $k \le p < 2k$, Erdős–Turán map $(x, x^2 \bmod p) \mapsto 4(2px + y)$, divisibility by $4$, interval bounds, pairwise distinctness, and exhaustive 4-tuple Sidon property for $(n,m) \in \{(1,1),(2,2),(3,3),(3,4)\}$.
3. **Lemma 4 (3-SAT $\to$ bounded asymmetric sandwich):** Built $(X, Y, U)$ directly from `PROOF.md` on 2-var SAT, 2-var UNSAT, 1-var duplicate-literal SAT, and 1-var UNSAT formulas; verified explicit soundness witness and exact Z3 completeness.
4. **Lemmas 5–6 (Range normalization & asymmetric masking):** Verified exact inter-band separation $\max(\text{band } c) < \min(\text{band } c+1)$ for all $c \in \{-2,-1,0,1\}$, exact boundary values $0, H, 2H$, and exact soundness + Z3 completeness for both feasible and infeasible $(X, Y, U)$ at $n_0 = 2$ ($N = 32$).
5. **Lemma 7 (Skeleton $I$) & Theorem 1 sizing:** Exhaustively verified all $10 \times 10$ sums of $I = \{0,11,13,17,22,24,30,32,45,225\}$: unique-$2x$ for $I \setminus \{11\}$, exact 4 ordered pairs for $43$, $(I'+I') \setminus \{26,60,64,43\} \subseteq I''+I''$, and exact match with `PROOF.md` L122–123 explicit sets (`{11,13,28,30,33,35,37,56,58,236,238}` and `{32,47,49,52,54,75,77,255,257}`). Verified exact end-to-end Z3 equivalence at $H = 1$ on both factorizable and non-factorizable $(X, U)$, and verified Theorem 1 polynomial sizing bounds on a 1-var SAT pipeline.

---

## 3. Target `verify.py` Audit & Execution

- AST audit on `targets/arvind-1501.00671-finite-language-factorization/verify.py`: `0` float literals, `0` `float()` calls, `0` `/` true-divisions.
- Executed `.venv/bin/python -u targets/arvind-1501.00671-finite-language-factorization/verify.py`: exited `0` in `6.32s`, printed `PASS` across Suites 1–5 (Skeleton $I$, Link 1 Z3, Link 2 Z3, Link 3 Z3 + unary check, Constructive Link 2b$\to$3 bitmask).
