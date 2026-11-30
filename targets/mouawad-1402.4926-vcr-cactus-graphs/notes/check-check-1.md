# Gate 1 & Gate 2 Independent Verification Receipt — `mouawad-1402.4926-vcr-cactus-graphs`

- **Checker:** `check-1`
- **Target:** `targets/mouawad-1402.4926-vcr-cactus-graphs/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** `tools/.arxiv_cache/eprint/1402.4926/vcrecon_full3.tex` (`L233–240`, `L815`, `L965–1105`, `L1700–1724`)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Statement & Novelty Fidelity
- Checked `TARGET.md` and `PROOF.md` §1–§2 against `vcrecon_full3.tex` (`Theorem theorem-cactus` at `L1069–1083`, Section 3 open question at `L1086–1089`, Section 5 open question at `L1709–1710`).
- Exact TAR / unrestricted length-bounded VCR problem: $|S|, |T| \le k$, $|C_i| \le k$, $|C_i \triangle C_{i-1}| = 1$, returning shortest distance and sequence on cactus graphs in $O(n^3)$ time ($O(n)$ distance / $O(n^2)$ sequence when $|S|, |T| \le k - 1$; $O(n^2)$ when $\max(|S|, |T|) = k$ and $\min(|S|, |T|) \le k - 1$; $O(n^3)$ when $|S| = |T| = k$).

## 2. Gate 2 — Mathematical Audit of `PROOF.md`
Audited lines `1–306` line-by-line with **0 defects** found:
- **§2 (`Proposition 1`):** Complement independent sets $I = V \setminus C$ with threshold $s = n - k + 1$, highway $\mathrm{HW} = \{I : |I| \ge s + 1\}$, exact distance $|I^* \triangle J^*|$ on $\mathrm{HW}$ in $O(n^2)$ time (`vcrecon_full3.tex` `L1069–1083`). Edge cases $k = 0$, $k = n$ ($s = 1$), $k = n + 1$ ($s = 0$), and $k \ge n + 2$ ($s \le -1$) hold cleanly. Disconnected cacti reduce cleanly in Theorem 1 via virtual component-root merging.
- **§3 (`Definition 1`, `Lemma 1`, `Lemma 2`):** Peeling-witness definition of `ZeroExit(I)` avoids the `K_{1,3}` gap between BFS reachability and peeling; `Lemma 1` characterizes realizability by acyclicity of $D(M)$ via Kahn's topological sort in $O(|V|+|E|)$ time; `Lemma 2` characterizes `DirectSlide` via greedy $\deg_H(b)=1$ peeling in $O(|V|+|E|)$ time.
- **§4 (`Lemma 3`, `Lemma 4`, `Theorem 2`, `Corollary 1`):**
  - `Lemma 3` detour elimination to $\mathrm{HW}$ checked across Cases 0–4, including Subcases 3a/3b and 4a/4b (Cactus Odd-Cycle Swap $M \to M'$ along odd cycle $C$ of length $2t+3$, forcing any even cycle $Y$ in $G[A'_1 \cup B'_1]$ to be edge-disjoint from $C$, hence $u_1 \notin V(Y)$, contradicting acyclicity of $M$).
  - `Lemma 4` (Branch A & Branch B, incl. Subcases 3b/4a downward-closed order-ideal execution), `Theorem 2` (5-case min over expanded candidates), and `Corollary 1` (trapped components) verified.
- **§5 (`Lemma 5` & Block-Cut Tree DP):** Vertex-additive cost decomposition, Tarjan block-cut tree, `Lemma 5` (no even-cycle block has all even or all odd edges in $M$), 6-state Query B DP ($72/54$ linear cycle states with 2-bit alternation parity mask `cm`, single-match enforcement via `st` transitions), and 36-state Query C DP ($O(n)$ per query, $O(n^3)$ overall).

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/mouawad-1402.4926-vcr-cactus-graphs/notes/indep_check_check-1.py` -> exit `0`
  - Suite 1: `PASS: 2050 pairs across 10 targeted/bouquet/boundary cacti (unreach=481, detours=167, incl. k=0 and k=n+1 s=0!)`
  - Suite 2: `PASS: Lemma 3 Subcase 4b Odd-Cycle Swap + C4(6,8,9,10) non-alternation verified (n=11, cost=9)`
  - `[indep] ALL CHECKS PASSED`
- **Target verifier (`verify.py`, checked Suites 1–5):**
  - Command: `.venv/bin/python -u targets/mouawad-1402.4926-vcr-cactus-graphs/verify.py` -> exit `0`, final `PASS`
  - Suite 1: `14` named benchmark/boundary witnesses + `40` `(cactus, k)` instances, `14698` pairs exact BFS match, `3956` full sequences step-verified, `1798` strict detour pairs matched.
  - Suite 2: `240` random `(cactus, k)` instances (`80` graphs), `13879` pairs exact BFS match (`unreach=2164`, `detours=1695`, `full sequences verified=3128`), covering all 9 `(min(2, k-|S|), min(2, k-|T|))` slack regimes. Total exact BFS pairs: `28577`; step-verified sequences: `7084` (matching `PROOF.md` §6).
  - Suite 3: Odd-cycle swap (`M -> M'`) and even-cycle acyclicity verified (`C5 + leaf`, `C5 + C4`).
  - Suite 4: `C4+P25` (`n=29, k=16`, `dist=56`, `extra=54`, 56-step sequence verified) and random cacti `n=35, k=19` (`dist=16`) and `n=50, k=33` (`dist=33`).
  - Suite 5: Self-contained AST audit `PASS`.
- **External AST Audit (both scripts):**
  - `targets/mouawad-1402.4926-vcr-cactus-graphs/verify.py`: `lines=1546 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/mouawad-1402.4926-vcr-cactus-graphs/notes/indep_check_check-1.py`: `lines=813 floats=[] divs=[] float_calls=[] random=[]`
