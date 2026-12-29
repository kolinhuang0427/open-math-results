# Gate 1 Independent Verification — `leroux-stacs2017.50-minkowski-param`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:29Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (53 lines), `PROOF.md` (178 lines), and `verify.py` (586 lines, 23,092 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*leroux*` / `targets/*minkowski*` contain only `leroux-stacs2017.50-minkowski-param`; `INDEX.md:1981` lists only this target (`candidate`).

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.STACS.2017.50.pdf` (`13` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.STACS.2017.50`) to `scratch/leroux17/paper.pdf` and read pp. 1–6 and 11–13.
- Verbatim §6 open question (p. 50:12) matches `TARGET.md:19` word-for-word:
  > By comparing the results from Section 4 on linear constraints and fixed dimension, we see that while deciding the winner in a boundedness Minkowski game is coNP-complete in general, it becomes polynomial-time if the dimension of the ambient space is fixed. Thus, it makes a good candidate for an investigation in the setting of parameterized complexity [6]. Is the problem fixed-parameter tractable? Is it hard for some W[n]-class?
- Disclosed `arXiv:1609.07048` (cited as ref. `[16]` in `STACS.2017.50`) and journal version *ACM TOCL* 19(3):21, 2018 (`doi:10.1145/3230741`); `STACS.2017.50` itself is diamond-OA `CC-BY`.
- Definitions & Theorem 5 (p. 50:5) match `PROOF.md` §1 exactly (including Player B winning iff $\exists (a_1,\dots,a_m)\in\prod A_t$ with $0\notin\mathrm{CH}(\{a_1,\dots,a_m\})$ for closed moves and $\mathcal{B}=\{\{0\}\}$).

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Lemma 1 (Hyperplane characterization):** Compact convex $K = \mathrm{CH}(\{a_1,\dots,a_m\}) \not\ni 0$ has a minimum-norm point $w \in K$ with $\|w\| > 0$ satisfying $\langle w, x\rangle \ge \|w\|^2 > 0$ on $K$, hence some vertex $v\in V_t$ satisfies $\langle w, v\rangle > 0$; conversely $\delta = \min_t \langle w, v_t\rangle > 0$ forces $\langle w, x\rangle \ge \delta > 0$ on $\mathrm{CH}(\{v_1,\dots,v_m\})$ (and unbounded play $\langle w, a_r\rangle \ge \langle w, a_0\rangle + r\delta \to +\infty$). Exact.
- **Theorem 1 ($k$-Clique $\le_{\mathrm{fpt}}$ one-sided H/V-rep BMG-B in $\mathbb{R}^{k+1}$):**
  - Edge cases ($k=0$; $k=1,N\ge 1$; $k=1,N=0$; $k\ge 2,N<k$) mapped correctly to $\{\{e_0\}\}$ or $\{\{e_0\},\{-e_0\}\}$ in $\mathbb{R}^1$ (see minor nit 1 on $N=0$ bound).
  - Main case ($k\ge 2, N\ge k\ge 2$): $A_{i,j,u,v} = \mathrm{CH}(\{a_1,a_2,a_3,a_4\}) = H_{i,j,u,v}$ (Claim 1): exact count $2(d-3)+2+4 = 2d$ non-strict integer inequalities, entries in $[-(2N-1),2N-1]$, vertices in $[-N,N]^d$, closed & bounded ($|x_i|,|x_j|\le 1$, $|x_0|\le N$). Verified the explicit barycentric decomposition $t_1,t_2,t_3,t_4 \ge 0$, $\sum t_q = 1$, $y_i=x_i, y_j=x_j, y_0=x_0$.
  - Moves are pairwise distinct; size $O(k^2 N^2)$; time $O(k^3 N^2)$; parameter $d=k+1$.
  - Correctness: ($\Rightarrow$) $w_0=2, w_j=2u_j-1$ hits every move with inner product $\ge 1$; ($\Leftarrow$) rescale $w_0=1$, $0<w_j<N$, $u_j=\lceil w_j\rceil \in \{1,\dots,N\}$ gives $u_j-1<w_j\le u_j$, which forces all 4 vertices of $A_{i,j,u_i,u_j}$ to be $\le 0$ if $u_i=u_j$ or $\{u_i,u_j\}\notin E$ (even at integer $w_j=u_j$).
  - Complexity direction: $k$-Clique $\le_{\mathrm{fpt}}$ BMG-B $\implies$ BMG-B is $\mathrm{W}[1]$-hard ($\le_{\mathrm{fpt}}$), BMG-A is $\mathrm{co\text{-}W}[1]$-hard ($\le_{\mathrm{fpt}}$) and $\mathrm{W}[1]$-hard ($\le_{\mathrm{fpt}}^{\mathrm{T}}$), ruling out FPT unless $\mathrm{FPT}=\mathrm{W}[1]$. Exact.
- **Theorem 2 ($k$-Hitting Set $\le_{\mathrm{fpt}}$ one-sided V-rep BMG-B in $\mathbb{R}^{2k+1}$):**
  - Edge cases ($\emptyset\in\mathcal{S}$, $\mathcal{S}=\emptyset$, $k=0$) correct (see minor nit 2 on $kN=0$ bound).
  - Main case ($k\ge 1, \mathcal{S}\neq\emptyset, \emptyset\notin\mathcal{S} \implies N\ge 1$): moves $A_0, A_{i,\mathrm{low}}, A_{i,\mathrm{high}}, A_{i,\mathrm{gap},u}, A_{i,\mathrm{par},u}, A_S$ are pairwise distinct (in fact every $a_{i_0,u_0}$ is the unique strict maximizer of $\langle w^*, x\rangle$ over $A_S$ for $w^*_0=4, w^*_{w_{i_0}}=4u_0, w^*_{z_{i_0}}=4u_0^2+1$, so all $a_{i,u}$ are genuine vertices of $A_S$), entries lie in $[-(2N^2+3), 2N^2+3]$ (since $4N+1 \le 2N^2+3 \iff 2(N-1)^2 \ge 0$), move count $1+k(2N+1)+|\mathcal{S}|$, $\le kN$ vertices/move, parameter $d=2k+1$.
  - Correctness: ($\Rightarrow$) $w_0=4, w_i=4u_i, z_i=4u_i^2+1$ hits every move with inner product $\ge 1$ ($\ge 2$ on $A_S$); ($\Leftarrow$) rescale $w_0=1$, range + gap moves isolate $w_i \in (u_i-\frac{1}{4}, u_i+\frac{1}{4})$ for unique $u_i\in\{1,\dots,N\}$, parabola tangents give $z_i > L_{u'}(w_i)$, and for $u\neq u_i$ ($\Delta=u_i-u$, $\Delta^2\ge|\Delta|\ge 1$): $L_{u_i}(w_i)-L_u(w_i)=\Delta^2+2\Delta(w_i-u_i) > \Delta^2 - |\Delta|/2 \ge \Delta^2/2 \ge \frac{1}{2}$, hence $\langle w, a_{i,u}\rangle = 2L_u(w_i)-2z_i+1 < 0$, forcing $u=u_i\in S$ for every $S\in\mathcal{S}$. Exact.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_leroux17.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `THM1_OK checks=80`, `THM2_OK checks=223`, `CLEANROOM_LEROUX17_ALL_OK`.
  - Independently verified exact H=V vertex equality for `A_{i,j,u,v}` in `d=3,4` via Bareiss/Cramer rational vertex enumeration from `H_{i,j,u,v}`, exact 2D Fourier–Motzkin strict-feasibility refutation for ALL `k=2` NO-instances on `N=3,4` and ALL `k=1` hitting-set NO-instances on `N=1,2,3` (all `128` families on `N=3`), strict extreme-point property of every `a_{i,u}` in `A_S`, edge cases, bounds, move distinctness, and `80` random `N=4, k=2` hitting-set instances.
- **Finder `verify.py` audit:**
  - Read all 586 lines. AST check: `imports: ['from itertools import combinations']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/leroux-stacs2017.50-minkowski-param/verify.py`: exit `0`, `CLIQUE_OK: edge=5, suite_yes=8, suite_no=4, k4_yes_no=2, max_d=5`, `HS_OK: edge=5, suite_yes=9, suite_no=7, max_d=7`, `ALL_OK`.

## 5. Minor Non-Blocking Nits
1. `PROOF.md:39` (Thm. 1 statement): entry bounds `[-N, N]` and `[-(2N-1), 2N-1]` apply to the main case ($k\ge 2, N\ge k$; the edge case $k=1, N=0$ uses `e_0=(1)`).
2. `PROOF.md:113` (Thm. 2 statement): vertex count `<= kN` applies to the main case ($k\ge 1, N\ge 1$; edge cases have `1` vertex while `kN=0`).
3. `verify.py:473` comment: says `w=(10,9,20,29)` hits `A_{2,3,2,2}`; in fact it hits `A_{2,3,3,3}` (`a_1 = 2e_0 - e_2` gives `0`, others `< 0`).

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-2`, `#1210`) pending — in particular check `ACM TOCL 2018` (`doi:10.1145/3230741`) and `arXiv:1609.07048` plus any 2018–2026 citers for prior parameterized-complexity proofs.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`).
- Note: exact W-class completeness (e.g., $\mathrm{co\text{-}W}[1]$ vs $\mathrm{co\text{-}W}[2]$ vs higher) is explicitly left open in `TARGET.md:40`.
