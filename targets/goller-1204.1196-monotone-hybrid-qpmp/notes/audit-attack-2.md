# Adversarial Gate 3 Blind Audit — `targets/goller-1204.1196-monotone-hybrid-qpmp/`

- **Auditor:** `attack-2` (independent blind Pro audit; did **not** read `notes/check-check-1.md`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-12-02T09:47:00Z`
- **Primary Source Verified Directly:**
  - Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Felix Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"*, `arXiv:1204.1196v1` (`tools/.arxiv_cache/eprint/1204.1196/`: `aiml12.tex L39, L69`, `conclusion.tex L1–18` specifically `L11`, `prelim.tex L1–160` specifically `L11–106, L119–128`, `short_M_np.tex L136–201`, `appendix_QLMP_specific.tex L1–205` specifically `L14–19, L185–191`, `short_M_pspace.tex L1–224`); published in *Advances in Modal Logic (AiML 2012)*, Vol. 9 (College Publications), pp. 261–278 (p. 277, open-access VoR verified in `notes/watch-4-prior-art.md`).
- **Artifacts Audited:** `TARGET.md` (`36` lines), `COUNTEREXAMPLE.md` (`63` lines), `verify.py` (`250` lines), `notes/indep_check_check-1.py` (`245` lines, executed + AST-audited), `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (`0` blocking defects)** — The counterexample family $\Phi_k(u_0, v_0)$ (and closed sentence $\Phi_k^{\mathrm{closed}}$), exact $O(k)$ AST size, strict adherence to $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ syntax and `prelim.tex` variable hygiene, `Lemma 1`, `Lemma 2`, `Theorem 1` (both satisfiability and $2^k$ exponential interval lower bound + $2^k + 4$ closed-sentence threshold), both independent exact scripts (`verify.py` and `notes/indep_check_check-1.py`, `exit 0`, AST-clean), and all novelty/VoR receipts are **100% mathematically sound and verified**. **Ready for publication** (carrying standard non-peer-review disclosure, AST vs. $O(k \log k)$ bit-length precision, and `watch-4` / `watch-6` coverage disclosures).

---

## 1. Line-by-Line Verification of Primary Source, Syntax, Math, Scripts & Novelty

1. **Primary-Source Fidelity & Exact Model Match (`conclusion.tex L11`, `prelim.tex L11–106`, `appendix_QLMP_specific.tex L185–191`) — PASS:**
   - Verified verbatim quote in `conclusion.tex L11`: *"The question remains whether the $\mathsf{PSPACE}$-complete largest fragment over $(\mathbb{N}, <)$ admits some quasi-polynomial size model property."*
   - Verified strict adherence to `prelim.tex L14–64, L88–106, L123`:
     - Uses **only** monotone connectives $\land, \lor$ (not even $\top, \bot$; zero $\neg$), operators $\{\Diamond, \Box, \downarrow, @\}$, zero atomic propositions, zero nominals (free variables $u_0, v_0$ simulate nominals per `prelim.tex (1)` `L88`).
     - Every state variable in $\{o, r, s, w, z_1, b_1, u_1, v_1, \dots, z_k, b_k, u_k, v_k\}$ is pairwise distinct, disjoint from $\{u_0, v_0\}$, and bound strictly **once** (`prelim.tex (2)` `L89–92`); $\Phi_k^{\mathrm{closed}}$ binds $u_0, v_0$ once each with zero free variables.
   - Verified exact model-size refutation under **all** interpretations of Göller et al.'s quasi-polynomial size model property (`short_M_np.tex L138–140`, `appendix_QLMP_specific.tex L185–191`):
     - Under nominal-interval size ($\Phi_k(u_0, v_0)$): $u_0, v_0$ are the only two nominal states, and every satisfying $(\mathbb{N}, <)$-model has $\ge 2^k - 1$ intermediary states strictly between $g(u_0)$ and $g(v_0)$.
     - Under closed-sentence prefix / finite discrete linear order size ($\Phi_k^{\mathrm{closed}}$): every witness interval $[o, v_0]$ (and every satisfying finite linear order $(W, <)$) requires $\ge 2^k + 4$ states (since $s < u_0 < v_0$ guarantees $s + 1 \le u_0 \in W$, so Lemma 2's $b = s$ and $b = s + 1$ instantiations both exist inside $W$).
     - Exponential in **both** AST size $|\Phi_k|_{\mathrm{AST}} = 35k + 25$ and modal depth $\mathrm{md}(\Phi_k) = 4k + O(1)$, and $2^{\Omega(|\Phi_k|_{\mathrm{bits}} / \log |\Phi_k|_{\mathrm{bits}})}$ in bit-string length $O(k \log k)$ — asymptotically dominating every quasi-polynomial $2^{O(\log^c |\varphi|)}$.

2. **Exact Syntactic Size (`COUNTEREXAMPLE.md L31–35`) — VERIFIED BY HAND & CODE:**
   - Base $\Psi_0$: `3` AST nodes (`At, Dia, Var`).
   - Each inductive level $\Psi_j$ over $\Psi_{j-1}$: `branch1` (`8`) + `branch2` (`9`) + `Or` (`1`) + `And` (`1`) + wrapper (`9`) + `At(z, Dia v)` & `And` (`4`) + outer `At(u, Dia, Down z)` (`3`) = **`35` AST nodes**.
   - Outer prefix + $\Psi_0$: `5` (`Down, Dia, Down, Dia, Down`) + `8` (`suc` box-part) + `3 + 3 + 3` (`At(s,Dia u0)`, `At(u0,Dia v0)`, `3 And`s) + `3` ($\Psi_0$) = **`25` AST nodes** for $\Phi_k(u_0, v_0)$ (`35k + 25`), and `5 + 8 + 1 + 6 + 3` = **`23` AST nodes** for $\Phi_k^{\mathrm{closed}}$ (`35k + 23`).

3. **Lemma 1 (`dirSuc`, `L41–43`), Lemma 2 (`L45–59`) & Theorem 1 (`L5–7, L61–63`) — 100% SOUND:**
   - **Lemma 1:** Under $g(r) < g(s)$ in $(\mathbb{N}, <)$, $\at_r \Box \downarrow w.\,(s \lor \at_s \Diamond w) \iff \forall m > g(r): m \ge g(s) \iff g(r) + 1 \ge g(s) \iff g(s) = g(r) + 1$.
   - **Lemma 2:** Base $j = 0$: $\at_{u_k} \Diamond v_k \iff g(v_k) - g(u_k) \ge 1 = 2^0$. Inductive step $1 \le j \le k$: ($\Rightarrow$) $\at_u\Diamond\downarrow z_j$ and $\at_{z_j}\Diamond v$ yield $g(s) \le g(u) < m < g(v)$; instantiating $b = g(s) > g(r)$ falsifies $\at_s \Diamond b_j$ by irreflexivity of $<$, forcing $(a_u, a_v) = (g(u), m)$ and $m - g(u) \ge 2^{j-1}$ by IH; instantiating $b = g(s) + 1 > g(r)$ falsifies $\at_s b_j$, forcing $(a_u, a_v) = (m, g(v))$ and $g(v) - m \ge 2^{j-1}$ by IH; summing yields $g(v) - g(u) \ge 2^j$. ($\Leftarrow$) Picking $m := g(u) + 2^{j-1}$ gives $g(s) \le g(u) < m < g(v)$ with $m - g(u) = 2^{j-1}$ and $g(v) - m \ge 2^{j-1}$; any $b > g(r)$ satisfies $b = g(s)$ or $b > g(s)$ by discreteness + $g(s) = g(r) + 1$, satisfying disjunct 1 or 2 and IH.
   - **Theorem 1:** Witness $w_0 = 0, r = 1, s = 2, g(u_0) = 3, g(v_0) = 3 + 2^k$ satisfies $\Phi_k(u_0, v_0)$ (and $\Phi_k^{\mathrm{closed}}$ at $w_0 = 0$) for every $k \ge 0$; every satisfying $(\mathbb{N}, <)$-model satisfies $w_0 = o < r < s = r + 1 < g(u_0) < g(v_0)$ with $g(v_0) - g(u_0) \ge 2^k$, and $|[o, v_0]| = v_0 - o + 1 \ge 2^k + 4$.

4. **Direct Script Execution, AST Audit & Independent Checks (`2026-12-02T09:39Z–09:45Z`) — PASS:**
   - `/usr/bin/time -l env OMP_NUM_THREADS=1 .venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-qpmp/verify.py`: `exit 0`, Suites `0, 1, 2a, 2b, 3 ALL VERIFICATION SUITES PASS`, `10.94s` real, `24.3 MB` max RSS (`13.9 MB` peak footprint). Independent AST check: `250` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'dataclasses', 'pathlib', 'sys', 'time']`.
   - `/usr/bin/time -l env OMP_NUM_THREADS=1 .venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-qpmp/notes/indep_check_check-1.py`: `exit 0`, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED`, `22.8 MB` max RSS (`12.4 MB` peak footprint). Independent AST check: `245` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['__future__', 'dataclasses', 'time']`. *(Note: `indep_check_check-1.py` ran `97.10s` real due to exhaustive $k=3$ evaluation over `507` valuations; target's own `verify.py` runs in `10.94s`.)*
   - Independent auditor extra checks (`<1s`): verified `k = 0` exhaustively across $w_0 \in \{0, 1, 2\}, u_0, v_0 \in \{0..7\}$ + closed min $|W| = 5$, non-zero $w_0 \in \{0, 1, 2\}$ for $k = 1$, and exact `COUNTEREXAMPLE.md` decreasing-index $(z_j, b_j)$ AST construction (`35k + 25` nodes, `4k + 4` distinct bound variables).

5. **Prior-Art & Novelty Receipts (`notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`) — PASS:**
   - Verified open-access *AiML 2012* Vol. 9 VoR PDF (`p. 277`), `arXiv:2603.05055` (`L2253–2256`, March 2026), OpenAlex/Semantic Scholar/Crossref/OpenCitations/GitHub/web sweeps: `0` prior resolutions through Dec 2026.

---

## 2. Non-Blocking Clarity Nits (`N1–N4`, Zero Blocking Defects)

1. **N1 (`COUNTEREXAMPLE.md L5` vs `L35, L63`):** `L5` writes `(or subexponential 2^{o(|\varphi|)})` referring to AST size $|\Phi_k|_{\mathrm{AST}} = 35k + 25$, while `L35, L63` cleanly note the $O(k \log k)$ bit-length encoding gives $2^{\Omega(|\Phi_k| / \log |\Phi_k|)}$ (still crushing every quasi-polynomial $2^{O(\log^c |\Phi_k|)}$).
2. **N2 (`COUNTEREXAMPLE.md L22–23` vs `verify.py L112–115`):** `COUNTEREXAMPLE.md` indexes $(z_j, b_j)$ from $k$ down to $1$ while `verify.py` indexes from $1$ up to $k$ — purely alpha-equivalent renaming (`z_j <-> z_{k+1-j}`, `b_j <-> b_{k+1-j}`).
3. **N3 (`COUNTEREXAMPLE.md L18` vs `L25, L27`):** `L18` defines `suc(r, s)` with leading $\at_r \Diamond s$, whereas `L25, L27` inline only the $\at_r \Box \downarrow w$ conjunct because the prefix $\downarrow o.\Diamond\downarrow r.\Diamond\downarrow s$ already forces $g(r) < g(s)$.
4. **N4 (`COUNTEREXAMPLE.md L53`):** When invoking the IH in step 1 of Lemma 2 ($\Rightarrow$), the full chain $g(o) < g(r) < g(s) = g(r) + 1 \le g(u) < m$ (immediate from Lemma 2's hypothesis $g(s) \le g(u)$) justifies the IH application.
