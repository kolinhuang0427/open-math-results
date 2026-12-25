# Gate 1 Independent Verification — `praveen-icalp2016.117-rewb-np-complete`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:49Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (64 lines), `PROOF.md` (135 lines), and `verify.py` (720 lines, 24,957 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*praveen*` has only distinct `praveen-1106.2122-1safe-ctl-vc`; zero hits for `ICALP.2016.117` or `1603.00658` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.ICALP.2016.117.pdf` (`14` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.ICALP.2016.117`) and `arXiv:1603.00658` source tarball to `scratch/praveen16/`.
- Verbatim §4 statement (p. 117:10) matches `TARGET.md:23` word-for-word, and §5 table row `$E_i, i > 1$` lists `(?1), Σ_i upper bound`.
- Verified `PROOF.md:7`'s citation of `Lemma B.2` in `arXiv:1603.00658` (`appendix-query-evaluation.tex:91`), which bounds witness path length by `(k^2 n)^i` (used only for `uniform-XNL` in Thm. 4.4; neither paper nor appendix notices the `NP` collapse for fixed $i$).
- Definitions 2.1–2.3 and the $F_0, E_i, F_i$ grammar match the PDF exactly.

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Section 1 (Thompson $\varepsilon$-NFA, Lemma 1, Corollary $F_0 \in \mathrm{P}$):**
  - $D_G$ (edge data values $\cup\,\mathrm{ran}(\nu)$) is finite and captures every possible binding in `G`.
  - Thompson automaton $A(f)$ over top-level atoms satisfies $q_0 \neq q_{\mathrm{acc}}$, $|Q| \le 2\,\mathrm{size}_{\mathrm{top}}(f) \le 2|f|$, $|\Delta| \le 4\,\mathrm{size}_{\mathrm{top}}(f) \le 4|f|$ (and no in-edge to outer $q_0$ / out-edge from outer $q_{\mathrm{acc}}$).
  - Lemma 1: product graph $H(f, G, \nu)$ handles non-leaking valuations across top-level atoms, $\varepsilon$-transitions, and $k=0$ star paths; deleting cycles yields a simple path of length $1 \le \ell \le |Q|n - 1 < 2|f|n$.
  - Corollary: $H(f, G, \nu)$ for $f \in F_0$ has $\le 2|f|n$ vertices and $\le 4|f|(n+m)$ edges, so BFS decides reachability in deterministic polynomial time. Exact.
- **Section 2 (`NP` membership for every fixed $i \ge 1$):**
  - Witness trees (`F0`, `wrap`, `or`, `cat`, `bind`, `F`) are sound and complete by induction on $(i, |r|)$, properly scoping/restoring $\nu$ on variable shadowing at `bind` nodes.
  - **Lemma 2 induction:**
    - Base ($i=0$): $|W| = 1 = (7s^2 n)^0$. Exact.
    - Step $E_i$: $k_{\mathrm{int}} + \sum_{j=1}^p |f_j| \le |r| \le s$ (disjoint syntax subtrees), $|f_j| \ge 1 \implies k_{\mathrm{int}}+p \le s$. For $i=1$, $|W| \le s + p \le 2s$; for $i\ge 2$ ($d = 2(i-1) \ge 2$), $\sum |f_j|^d \le (\sum |f_j|)^d \le s^d$, so $|W| \le s + (7s^2 n)^{i-1} \le 2s(7s^2 n)^{i-1}$. Exact.
    - Step $F_i$: $\ell < 2sn$, $|e'_t| \le s$, so $|W| \le 1 + 2sn + 4s^2 n(7s^2 n)^{i-1} \le (3+4)s^2 n(7s^2 n)^{i-1} = (7s^2 n)^i$ (for $s,n \ge 1$). Exact.
  - Witness bit-length is $O(7^i L^{3i}\log L)$ and deterministic verification (including BFS at each `F0` leaf) runs in $\mathrm{poly}(L)$ for fixed $i \ge 1$. Exact.
- **Section 3 (`NP`-hardness for every fixed $i \ge 1$):**
  - Direct `3-SAT -> E_1` reduction: handles empty clause, `N=0, M=0`, `M=0, N>=1`, tautologies, and duplicate literals cleanly; layered DAG forces $\alpha : [N] \to \{0,1\}$ and checks each clause via $f_r = \sum c_a[x_a^=]$ (star-free $E_1$). Syntactic chain $E_1 \subseteq F_1 \subseteq E_2 \subseteq F_2 \subseteq \cdots$ completes `NP`-completeness for all fixed $i \ge 1$. Exact.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_praveen16.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `WITNESS_AND_BOUNDS_OK checks=104` (exact semantics vs Thompson `F0` BFS vs witness builder + independent verifier on `r_1, r_2, r_3`, variable shadowing, Boolean conds, nested `eps`-stars, checking node bounds), `SAT_TO_E1_OK cases=69` (corner cases + 60 random 3-SAT formulas), `CLEANROOM_PRAVEEN16_ALL_OK`.
- **Finder `verify.py` audit:**
  - Read all 720 lines. AST check: `imports: ['import ast', 'import collections', 'import random']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/praveen-icalp2016.117-rewb-np-complete/verify.py`: exit `0`, `AST_CLEAN_OK`, `ALGEBRAIC_BOUNDS_OK checks=405`, `WITNESS_SUITE_OK checks=98`, `THREESAT_REDUCTION_OK checks=128`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits
1. `TARGET.md:12`: clarify `"for every fixed i >= 1"` inside the `para-NP` parenthetical (matching `PROOF.md:94`), since unbounded $i$ yields $(7k^2 n)^k$ rather than $f(k)|x|^c$.
2. `PROOF.md:45`: `"matching the 2-step \varepsilon-path (q_0, u) -> (q_{acc}, u)"` is actually a **1-step** $\varepsilon$-path (rule 4 adds $q_0 \to q_{\mathrm{acc}}$ directly); and `"except the back-edge q_{acc,1} -> q_{0,1}"` refers to the inner sub-automaton (the outer $q_0, q_{\mathrm{acc}}$ retain zero in-/out-edges).
3. `verify.py:456`: unused local `pr_vals = [1, 2]`.

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-2`, `#1231`) pending — check post-2016 citers of `ICALP.2016.117` / `arXiv:1603.00658` (and REWB literature) for prior note of the $\Sigma_i \to \mathrm{NP}$ collapse.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`).
