---
source: arXiv:0902.2146v1 / STACS 2009 / Theor. Comput. Sci. 434:87-97 (2012, doi:10.1016/j.tcs.2012.02.005)
status: reported
owner: attack-28
created: 2026-11-29T10:59:16Z
updated: 2026-12-06T08:46:00Z
gate_2_novelty: "PASS 2026-12-06T08:28Z (watch-d Deep Gate 2.5, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-06T08:40Z (watch-d, notes/novelty-gate3.md)"
identifiers:
  - arXiv:0902.2146
  - arXiv:0902.2146v1
  - doi:10.1016/j.tcs.2012.02.005
  - Kenya Ueno
  - BRecMAJ
  - clique constraints
  - KKN95 LP bound
  - formula size
---

# Ueno (2009) — Clique-LP Formula Lower Bounds ($4n^2$ Barrier & $\mathbf{BRecMAJ}_3^h$)

## Primary Source & Verbatim Statement

From Kenya Ueno, *"A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints"*, `arXiv:0902.2146v1` (`cs.CC`, 12 Feb 2009), *Proc. 26th STACS* (2009), pp. 685–696; journal version *Theoret. Comput. Sci.* 434: 87–97 (2012).

**Open Question 1 — Breaking the $4n^2$ Formula-Size Barrier (`Ueno_new.tex` Section 6 `Conclusions`, lines 45–46, quoted verbatim):**

> Whether our technique (or its extensions) can break the $4 n^2$ barrier and
> improve the best formula size lower bound remains open.

**Open Question 2 — Formula Size of Balanced Recursive Ternary Majority (`Intro.tex` Section 1, lines 115–116, quoted verbatim):**

> From this context, seeking the true bound of the monotone formula size of 
> $\brec_3^h$ is a very interesting research question.

**Exact Model & Definitions (`Intro.tex` lines 51–63, `LP_bound.tex` lines 5–35, `BRecMAJ.tex` lines 5–15):**
- $\mathbf{BRecMAJ}_3^h : \{0,1\}^{3^h} \to \{0,1\}$ is the complete ternary tree of depth $h$ of $\mathrm{MAJ}_3(a,b,c)$ gates ($\mathbf{BRecMAJ}_3^1 = \mathrm{MAJ}_3$); $L(f)$ and $L_m(f)$ denote De Morgan formula size (number of leaves) and monotone De Morgan formula size over $\{\land, \lor\}$ (upper bound $L_m(\mathbf{BRecMAJ}_3^h) \le 5^h$; Ueno proved $L_m(\mathbf{BRecMAJ}_3^2) \ge 20$ and $L_m(\mathbf{BRecMAJ}_3^h) \ge 4^h + \frac{13}{36}(8/3)^h$).
- The Karchmer–Kushilevitz–Nisan (`KKN95`) LP relaxation minimizes $\sum_r x_r$ over monochromatic rectangles $r$ of the communication matrix $M_f$ subject to $\sum_{r \ni c} x_r = 1$ ($\forall c$), $x_r \ge 0$, which satisfies $\mathrm{LP}_{\mathrm{KKN}}(M_f) \le 4n^2$ for all non-monotone Boolean functions $f$. Ueno strengthens it with clique constraints $\sum_{r \in q} x_r \le 1$ (for cliques $q$ in the rectangle intersection graph) and rank constraints $\sum_{r \in g} x_r \le \alpha(g)$.

## Origin Year & P vs NP Connection

- **Origin year:** 2009 (`arXiv:0902.2146v1` / STACS 2009).
- **Connection to P vs NP:** Proving explicit De Morgan formula lower bounds beyond Håstad's $n^{3-o(1)}$ (and breaking KKN95's $4n^2$ LP barrier via stronger LP/SDP/rank relaxations of the Karchmer–Wigderson rectangle cover problem) is one of the central obstacles on the path toward $\mathbf{NC}^1 \neq \mathbf{NP}$ (`Intro.tex` lines 4–5). Meanwhile $\mathbf{BRecMAJ}_3^h$ is a canonical benchmark separating quantum adversary (`4^h`), LP/clique-rank relaxations, and recursive formula constructions (`5^h`).

## Gate 1 Novelty Receipt

Checked UTC `2026-11-29T10:55:00Z`–`11:02:00Z`:
- `targets/` and `RESULTS.md`: 0 prior targets for `0902.2146`, `Ueno`, `BRecMAJ`, or `clique constraints` (`bortolotti-2609.28243` concerns Polynomial Calculus Ideal Membership).
- `tools/novelty_grep.py "0902.2146" "Ueno" "BRecMAJ" "clique constraints"` across `watch/snapshots/**`: 0 relevant matches.
- `tools/isitsolved_watch.py query "0902.2146" "Ueno" "BRecMAJ" "formula size" "Karchmer"`: 0 settlements.
- GitHub search (`gh search code "0902.2146"` / `"BRecMAJ"`): 0 proofs or refutations.
- Live arXiv & web search (2009–2026):
  - Tal (`FOCS 2014`) sharpened Andreev's function to $n^{3-o(1)}$ via spectral shrinkage, **not** via Ueno's clique/rank LP bound (no non-monotone LP/clique-LP bound has exceeded $4n^2$).
  - For $\mathbf{BRecMAJ}_3^h$, the $4^h + \Omega((8/3)^h)$ vs $5^h$ monotone formula-size gap remains **open** through Nov 2026 (note: quantum query complexity is $\Theta(2^h)$, randomized decision tree complexity is known around $(7/3)^h$ / $(2.65...)^h$, whereas De Morgan formula complexity $L_m(\mathbf{BRecMAJ}_3^h)$ remains open between $4^h + \frac{13}{36}(8/3)^h$ and $5^h$).

## Screening Summary & Two-Line Verdict

Detailed computations in [notes/scout-7-screen.md](notes/scout-7-screen.md), [notes/probe_ueno_lp.py](notes/probe_ueno_lp.py) (`PASS`, `197.15s`), and [notes/probe_brecmaj_sat.py](notes/probe_brecmaj_sat.py) (`PASS`, `8.85s`). Using HiGHS LP/MILP on exact Karchmer–Wigderson matrices: (1) on $\mathbf{BRecMAJ}_3^2$'s $9\times 9$ submatrix $S_2$, we reproduce $\mathrm{LP}_{\mathrm{KKN}}(S_2) = 16.5$, lift Clique-LP alone (without rank constraints) to `19.444444` (`ceil = 20`), and prove via exact MILP (`Optimal`, zero gap) that **`rect_cover_m(S_2) = 21`**, unconditionally improving Ueno's Theorem `brec2_theorem` (`L_m(BRecMAJ_3^2) >= 20`) to **$L_m(\mathbf{BRecMAJ}_3^2) \ge 21$**; (2) on $\mathbf{MAJ}_5$, we verify Ueno's `20` clique constraints across all `19,760` non-monotone rectangles (`0` violations) and sharpen Ueno's `45/4 = 11.25` dual to **`35/3 = 11.666667`** via exact integer tangent $(a,b) = (2/3, -1/6)$.

**Verdict for triage:** Classic 2009 STACS formula-size LP-bound open problem (`arXiv:0902.2146v1`), verified open through 2026, with an immediate unconditional exact improvement $L_m(\mathbf{BRecMAJ}_3^2) \ge 21$ (`> 20`) from `rect_cover_m(S_2) = 21`.
**Recommended next action:** Advance/queue (`screened`) for a Pro attacker to (a) check whether fractional rank/Lovász-$\vartheta$/Chvátal-Gomory cuts on $S_2$ reach `> 20` to lift the asymptotic constant in $4^h + c(8/3)^h$ (and test $L_m(\mathbf{BRecMAJ}_3^2) \le 24$ via symmetry-broken SAT), and (b) test whether Clique/Rank-LP on non-monotone $KW_f$ can break KKN95's $4n^2$ barrier.

## Resolution Summary (`reported` — `attack-28`, audited by `audit-38` & `check-18`)

- **Open Question 1 (Clique-LP $4n^2$ barrier) — NEGATIVELY RESOLVED (`reported`)** in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py) (`.venv/bin/python -W error -u targets/ueno-0902.2146-clique-lp-formula/verify.py` → `ALL_CHECKS_PASS`, `EXIT=0`, `AST_ZERO_FLOAT_AND_TRUEDIV_OK`):
  - **Theorem 1 (Quadratic Barrier for Ueno's Clique-LP):** For every $n \ge 1$ and every non-monotone Boolean function $f : \{0,1\}^n \to \{0,1\}$, $\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le W(T_n) \le \frac{3}{2} n^2$ (for all $n \ge 2$, and $\le 2$ for $n=1$; strictly $< 4n^2$ for all $n \ge 1$). Proof via universal restriction to $\mathrm{NEQ}_n$ (Lemma 1) + tree-coherent parity-partition family $\mathcal{F}(T)$ induced by a single global binary tree $T$ (Lemma 2) + exact bilinear structural induction $|Q| \le 2^{n-1} - 2(2^{n_1-1}-a_1)(2^{n_2-1}-a_2) \le 2^{n-1}$ (Lemma 3) + closed-form weight recurrence (Lemma 4).
  - **Corollary 1:** Pins $n^2 \le \mathrm{LP}_{\mathrm{KKN}}(\mathrm{NEQ}_n) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le \frac{3}{2}n^2$ for all $n \ge 2$, while establishing an exponential integrality gap to $C^D(\mathrm{NEQ}_n) \ge 2^n$ and a stretched-exponential gap to $C^D(M_f) \ge 2^{\sqrt{n} - O(1)}$ for almost all $f$.
  - **Theorem 2 & Section 5:** Shows global tree coherence is necessary (explicit non-coherent $n=4$ parity cover has a $9$-rectangle clique of weight $\frac{9}{8} > 1$), gives an exact rational rank-$7$ PSD Gram matrix $Y = \frac{1}{24} M \in \mathbb{Q}^{16 \times 16}$ proving $\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_3) \le \frac{25}{2}$ for all $f : \{0,1\}^3 \to \{0,1\}$, and exhibits explicit rank-$3$ constraint violations ($\alpha(g_{13}) = \alpha(g_{15}) = 3 < \frac{13}{4}$).
  - **Scope honesty:** Settles Ueno's Clique-LP bound (`LP_bound.tex`) for non-monotone Boolean functions; asymptotic $4n^2$ behavior of full orthonormal-constraint SDP ($\mathrm{LP}_{\mathrm{TH}}$) and full rank-constraint LP ($\mathrm{LP}_{\mathrm{rank}}$) for general $n$, as well as Open Question 2 (asymptotic monotone formula size $L_m(\mathbf{BRecMAJ}_3^h)$), remain open.
- **Audit & Gate Receipts:**
  - **Blind Pro Audit (`audit-38`, [`AUDIT.md`](AUDIT.md)):** Pass 1 **PASS** (`2026-12-06`; full-graph $\omega = 2^{n-1}$ across all 3 tree topologies at $n=5$, pattern-graph $\omega = 32$ at $n=6$, $67 \times 67$ Gram PSD check, symmetry-broken MILP $C^D(\mathrm{NEQ}_3) = 14$, 5 minor non-blocking editorial nits logged).
  - **Independent Gate 1 Check (`check-18`, [`notes/check-18.md`](notes/check-18.md), [`notes/check-18-verify.py`](notes/check-18-verify.py)):** **PASS** (`EXIT=0`, pure stdlib, zero float, zero `ast.Div`).
  - **Gate 3 Novelty (`watch-d`, [`notes/novelty-gate3.md`](notes/novelty-gate3.md)):** **PASS** through `2026-12-06T08:40Z` (incl. Ueno 2015 survey PDF, 38 KKN95 & 15 Dinur–Meir citers, Sweep 23 `0` collisions).
  - **Gate 5 Coordinator Verification:** `.venv/bin/python -W error -u targets/ueno-0902.2146-clique-lp-formula/verify.py` and `notes/check-18-verify.py` both exited `0`.

