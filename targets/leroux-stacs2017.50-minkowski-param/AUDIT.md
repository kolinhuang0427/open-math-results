# Independent Pro Audit (R1) — `leroux-stacs2017.50-minkowski-param`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects, 2 non-blocking nits (`N1`–`N2`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/leroux-stacs2017.50-minkowski-param/verify.py` (exit `0`, empty stderr, `ALL_OK`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/leroux-stacs2017.50-minkowski-param/TARGET.md`: `aec1a8f7a0518794b66c1ed35ab26d112582748b39116992de2f98ac732372b3` (`aec1a8f7`, 53 lines, 5,501 bytes, trailing NL)
  - `targets/leroux-stacs2017.50-minkowski-param/PROOF.md`: `c89ff20b8ad056bff0463c64911840840d21fb990fe67f9a1097adce6df3990e` (`c89ff20b`, 178 lines, 21,670 bytes, trailing NL)
  - `targets/leroux-stacs2017.50-minkowski-param/verify.py`: `9656b73daf4f8060823c113c7436e5dc33cab808320d5e243afe0a12af6a9e33` (`9656b73d`, 586 lines, 23,110 bytes, trailing NL)
  - Primary source PDF `LIPIcs.STACS.2017.50.pdf` (fetched directly from Dagstuhl DROPS diamond-OA VoR): `eae10b2178d61caabafed5b104fe1659a763db7ca68304eedd2eff18945f103c` (`eae10b21`, 13 pages, 595,147 bytes)

---

## 1. Primary-Source Statement & Definition Fidelity

Verified verbatim against `LIPIcs.STACS.2017.50.pdf`:
- **Open question (§6 Open questions, p. 50:12, paragraph 1):** Matches `TARGET.md:L20` word-for-word: *"By comparing the results from Section 4 on linear constraints and fixed dimension, we see that while deciding the winner in a boundedness Minkowski game is coNP-complete in general, it becomes polynomial-time if the dimension of the ambient space is fixed. Thus, it makes a good candidate for an investigation in the setting of parameterized complexity [6]. Is the problem fixed-parameter tractable? Is it hard for some W[n]-class?"*
- **Definitions & Theorem 5 (§2–§4, pp. 50:3–50:6):** Boundedness Minkowski games (Def. 2), one-sided/single-sided games ($\mathcal{B} = \{\{0\}\}$), closed bounded rational polytopes in H- and V-representations, determinacy and the convex-hull characterization of winning strategies (Theorem 5, p. 50:5) all match `PROOF.md` exactly. (Note that for finite tuples $(a_1, \dots, a_m)$ and $B = \{0\}$, $\mathrm{CH}(\{a_1, \dots, a_m\})$ is already compact, so the topological closure in Theorem 5 is redundant.)
- **Complexity-class precision:** `TARGET.md` and `PROOF.md` accurately distinguish $\mathrm{W}[1]$/$\mathrm{W}[2]$-hardness of **BMG-B** under $\le_{\mathrm{fpt}}$, $\mathrm{co\text{-}W}[1]$/$\mathrm{co\text{-}W}[2]$-hardness of **BMG-A** under $\le_{\mathrm{fpt}}$, and $\mathrm{W}[1]$/$\mathrm{W}[2]$-hardness of **BMG-A** under $\le_{\mathrm{fpt}}^{\mathrm{T}}$ (ruling out $\mathrm{FPT}$ for both unless $\mathrm{FPT} = \mathrm{W}[1]$ / $\mathrm{FPT} = \mathrm{W}[2]$), and explicitly note that exact W-hierarchy completeness is left open.

---

## 2. Section-by-Section Mathematical Verification

- **Section 1 — Lemma 1 (`PROOF.md:L14–36`):** **PASS.**
  - ($\Rightarrow$) Minimum-norm projection $w \in K = \mathrm{CH}(\{a_1,\dots,a_m\})$ ($0 \notin K$ compact convex) satisfies $\langle w, x \rangle \ge \|w\|^2 > 0$ for all $x \in K$, hence $\max_{v \in V_t} \langle w, v \rangle \ge \langle w, a_t \rangle > 0$.
  - ($\Leftarrow$) Playing $v_t \in V_t$ with $\langle w, v_t \rangle \ge \delta > 0$ ensures $0 \notin \mathrm{CH}(\{v_1, \dots, v_m\})$ and unbounded play $\langle w, a_r \rangle \ge \langle w, a_0 \rangle + r\delta \to +\infty$.
- **Section 2 — Theorem 1 (`PROOF.md:L40–109`, $k$-Clique $\le_{\mathrm{fpt}}$ one-sided H/V-rep BMG-B in $\mathbb{R}^{k+1}$):** **PASS.**
  - Standard $\mathrm{W}[1]$-complete source problem ($k$-Clique, Downey–Fellows 1999, cited as `[6]` in `STACS.2017.50`).
  - Edge cases ($k = 0$, $k = 1$ with $N = 0$ or $N \ge 1$, $k \ge 2$ with $N < k$) all exact.
  - **Claim 1 ($A_{i,j,u,v} = H_{i,j,u,v}$):** Verified both inclusions algebraically — every $a_1, a_2, a_3, a_4$ satisfies $2x_0 + (2u-1)x_i + (2v-1)x_j = -1$ and $|x_i| + |x_j| = 1$, and conversely the explicit nonnegative barycentric weights $(t_1, t_2, t_3, t_4)$ reproduce any $x \in H_{i,j,u,v}$ verbatim; boundedness $|x_0| \le N$, $|x_i|, |x_j| \le 1$, move count $\le 1 + 2k + \binom{k}{2}N^2$, inequality count $2d$, coordinate bounds $[-N, N]$ (V-rep) and $[-(2N-1), 2N-1]$ (H-rep), and pairwise move distinctness all verified.
  - **Correctness ($\Rightarrow$ and $\Leftarrow$):** Forward witness $w = (2, 2u_1-1, \dots, 2u_k-1)$ gives $\langle w, a \rangle \ge 1$ on every move; backward rescaling $w_0 = 1$ gives $0 < w_j < N$, $u_j = \lceil w_j \rceil \in \{1, \dots, N\}$ with $u_j - 1 < w_j \le u_j$, where even integer boundary values $w_j = u_j$ yield $\langle w, a_q \rangle \le 0$ for all four generators of $A_{i,j,u_i,u_j}$, forcing $\{u_1, \dots, u_k\}$ to be a $k$-clique.
- **Section 3 — Theorem 2 (`PROOF.md:L113–178`, $k$-Hitting Set $\le_{\mathrm{fpt}}$ one-sided V-rep BMG-B in $\mathbb{R}^{2k+1}$):** **PASS.**
  - Standard $\mathrm{W}[2]$-complete source problem ($k$-Hitting Set, Downey–Fellows 1999, `[6]`).
  - Edge cases ($\emptyset \in \mathcal{S}$, $\mathcal{S} = \emptyset$, $k = 0$, including $N = 0$) all exact; deduplication ensures distinctness of $A_S$, and strict concavity of $1 - \frac{1}{8}t^2$ + disjoint $z_i = -2$ slots confirm all $a_{i, u}$ are distinct extreme points of $A_S$.
  - Coordinate bounds $[-(2N^2+3), 2N^2+3]$ verified for all $N \ge 1$ ($2(N-1)^2 \ge 0 \implies 4N+1 \le 2N^2+3$); move count $1 + k(2N+1) + |\mathcal{S}|$ and max vertices per move $kN$ exact.
  - **Correctness ($\Rightarrow$ and $\Leftarrow$):** Forward witness $w_0 = 4, w_i = 4u_i, z_i = 4u_i^2 + 1$ satisfies every move strictly ($\ge 1$); backward rescaling $w_0 = 1$ confines each $w_i$ to $(u_i - \frac{1}{4}, u_i + \frac{1}{4})$ for a unique $u_i \in \{1, \dots, N\}$ (including $N = 1$), and the parabola-tangent separation $L_{u_i}(w_i) - L_u(w_i) = \Delta^2 + 2\Delta(w_i - u_i) > \Delta^2 - \frac{|\Delta|}{2} \ge \frac{1}{2}$ for $\Delta = u_i - u \neq 0$ forces $\langle w, a_{i,u} \rangle = 2L_u(w_i) - 2z_i + 1 < 0$ whenever $u \neq u_i$, so $H = \{u_1, \dots, u_k\}$ hits every $S \in \mathcal{S}$.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`PROOF.md:L84, L148`) — Sparse vs. dense construction runtime big-O:**
  `L84` quotes $O(k^3 N^2)$ (sparse encoding; dense $d$-entry inequalities use $O(k^4 N^2)$ entries times $O(\log N)$ bits), and `L148` quotes $O(k^2 N(N + |\mathcal{S}|))$ (sparse encoding; dense $(2k+1)$-entry vectors use $O(k^3 N(|\mathcal{S}|+1))$ entries times $O(\log N)$ bits). Both are polynomial in the input size; zero impact on $\le_{\mathrm{fpt}}$.
- **`N2` (`TARGET.md:L45`) — Minor verifier description slip:**
  `TARGET.md:L45` mentions *"exact 3D extreme-ray emptiness certificates"*, whereas `verify.py` verifies no-instances via exact half-open box coverage (`verify_clique_unsat_exact`) and exact integer Farkas certificates (`verify_hs_unsat_exact`) plus 3D boundary evaluations (`L572–576`).

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/leroux-stacs2017.50-minkowski-param/verify.py`
   - Output: exit `0`, empty stderr, `CLIQUE_OK: edge=5, suite_yes=8, suite_no=4, k4_yes_no=2, max_d=5`, `HS_OK: edge=5, suite_yes=9, suite_no=7, max_d=7`, `ALL_OK`.
   - External AST check: `nodes=5494`, stdlib-only imports `['itertools']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=2` (even-parity assertions before bitshifts `>> 1` and `>> 2`), `asserts=56`, trailing NL verified.
2. **Independent clean-room verification (exit `0`):**
   - Solved all $\binom{2d}{d}$ tight linear subsystems via exact `Fraction` Gaussian elimination across $16$ diamond H-representations $H_{i,j,u,v}$ in $d = 3$ ($k = 2$, $20$ bases each) and $d = 4$ ($k = 3$, $70$ bases each): confirmed the exact vertex set of $H_{i,j,u,v}$ equals $\{a_1, a_2, a_3, a_4\}$ identically in every case.
   - Independently verified Theorem 2's strict parabola separation ($L_{u_i}(w_i) - L_u(w_i) > 1/2$ and $\langle w, a_{i,u} \rangle < 0$) at extreme near-boundary rationals $w_i = u_i \pm 249/1000$ and gap-boundary exclusion at $u_i \pm 1/4$ for all $1 \le N \le 6$.

---

## 5. Gate 3 Novelty Caveats (For Gate 3 Watcher)

1. **Journal VoR check:** Inspect *ACM Trans. Comput. Log.* 19(3):21 (2018, `doi:10.1145/3230741`) and `arXiv:1609.07048` directly to confirm whether §6's parameterized-complexity open question remained unchanged in the journal VoR.
2. **2017–2026 citation & literature sweep:** Run full citation/literature checks (S2/OpenAlex/OpenCitations/arXiv — Gate 1 only logged local dedup + web search) for `10.4230/LIPIcs.STACS.2017.50`, `10.1145/3230741`, `1609.07048`, and 2017–2026 papers on Minkowski games, boundedness games, positive-halfspace hitting of polytopes, or parameterized polytope games (Le Roux, Pauly, Raskin, Bruyère, Filiot, Randour, Brihaye, Geeraerts, Perez, et al.).
