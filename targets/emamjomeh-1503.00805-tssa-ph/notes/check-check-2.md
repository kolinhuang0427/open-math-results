# Gate 1 Independent Check — `targets/emamjomeh-1503.00805-tssa-ph/`

- **Checker:** `check-2` (Flash independent check lane, pure-Flash Gate 1 pre-check per `#1354`)
- **Timestamp:** `2026-12-21T15:37:51Z`
- **Verdict:** **PASS** (zero blocking defects in the theorem or reduction/strategy; 3 concrete wording/numbering fixes to apply before Pro audit; **NO Pro audit invoked**)

## 1. Primary-Source Statement Match (`arXiv:1503.00805v3`)

- **Metadata verified** via `tools/.arxiv_cache/abs/1503.00805.html`:
  - Title: *Deterministic and Probabilistic Binary Search in Graphs* (Ehsan Emamjomeh-Zadeh, David Kempe, Vikrant Singhal)
  - Version: `v1` `3 Mar 2015`, `v2` `13 May 2016`, `v3` `29 Jul 2017`; `Subjects: Data Structures and Algorithms (cs.DS)`.
- **LaTeX source verified** (`tools/.arxiv_cache/eprint/1503.00805.src` extracted to `scratch/ref_1503/resources/`):
  - `pro:non-adaptive` (`4_hardness-results.tex` `L71–83`), `thm:directed-weak` (`L93–105`), and `5_conclusion.tex` (`L42–46`): **verbatim match** with `TARGET.md` L20–26.
  - Membership reference `A_hardness-proofs.tex` `L85–112`: exact match.
  - **Numbering nit (`5_conclusion.tex` `L22–47`):** the semi-adaptive $\Sigma_{2k-5}$ vs $\Sigma_{2k-1}$ gap is **Conclusion open problem 4** (NOT 3! Item 1 = approx optimal strategy, Item 2 = `MAXCYCLE` directed, Item 3 = adaptive undirected `NP`/`coNP`, Item 4 = semi-adaptive). Both `TARGET.md` L26, L45 and `PROOF.md` L11 say "open problem 3" (and `TARGET.md` L45 shifts items 2/3 to 1/2).
- **`CHARTER.md` L15 compliance & non-claims:** **PASS.** Completely closes the $\Sigma_{2k-5}^{\mathrm{P}}$ vs $\Sigma_{2k-1}^{\mathrm{P}}$ gap for every constant $k \ge 1$ (even on connected unweighted undirected graphs), with explicit non-claims on the other conclusion open problems.

## 2. Proof Audit (`PROOF.md`, `L1–181`)

- **Section 1 ($\Sigma_{2k-1}^{\mathrm{P}}$ membership, `L17–23`):** Sound. Alternating $2k-1$ quantifier blocks of $O(r \log |V|)$ bits, final $\forall \{t_1, t_2\}$ check in poly-time via APSP; handles $|Q_i| = r$ padding, $r \ge |V|$, $K_1$, and $k = 1$ ($\mathrm{NP} = \Sigma_1^{\mathrm{P}}$).
- **Section 2 (`GQBF_{2k-1}` normalization, `L27–37`):** Sound. Drops tautologies/empty clauses, eliminates same-index $(x_{i,j}, y_{i,j})$ collisions via fresh $z \in \mathbf{x}_k$, guarantees a $V_{\mathrm{rest}}$ literal in every clause via $(\neg z)$ unit clause, pads blocks to common $r \ge 1$. Properties 1–2 are preserved by Steps 3–4.
- **Section 3 (Graph construction, `L41–65`):** Sound. $f_r(d) = 2(r+1)^d - 1$, $L_i = 2 f_r(k-i) = 4(r+1)^{k-i} - 2 \ge 2$ even, $|V| = O(r^k + kr + m)$ (polynomial for fixed $k$). Connected, unweighted, undirected.
- **Section 4 (Lemma 1, `L69–94`):** Sound.
  - (1) Half-path $H$ distances strictly beat leaving $H$ ($b - a \le f_r(d)-1 < f_r(d)+2$); $r$ queries split $H$ into $r+1$ subpaths of size $f_r(d-1)$.
  - (2) Subclaim ($|B| = f_r(m)+1 \le L_i/2$): unique shortest paths inside $B$ for $q \in Q \cap B$, at most $1$ antipodal cut for $q \in C_{i,j,g} \setminus B$, at most $1$ midpoint cut for $q \notin C_{i,j,g}$; remaining $\ge (r+1)f_r(m-1)+1$ vertices across $\le r+1$ subpaths.
  - Initial round $i+1$: $r'=0$ gives $\le 2s+1 \le 2r+1$ subpaths, $r' \ge 1$ gives $\le 2s+2 \le 2r < 2r+1$ subpaths; $(L_i - r) - (2r+1)f_r(d-1) = 2(r+1)^{d-1} + r - 1 \ge 2 > 0$; $f_r(d-1)+1 = 2(r+1)^{d-1} \le 2(r+1)^d - 1 = L_i/2$.
- **Section 5 ($\Rightarrow$ & $\Leftarrow$ directions, `L98–165`):** Core strategy and soundness are **airtight** (including $k=1$, Case 1 half-path, Case 2 canonical $y$-replies, Case 3 cheat-killer hubs + `Q_{i+1}=\{h^*_j\}, Q_{i+2}=\{a_\ell\}`, round $k$, Claim (1)–(2), and $z \in V_{\mathrm{rest}} \cap C_\ell$ forcing satisfaction).
  - **2 real wording/quantifier nits in Case 3 (`L121`, `L125`):**
    1. `L121`: add 1 line explaining why $\ell \notin U_{i-1}$ cannot revive $h_\mu$ ($i' > i$): if $\ell \notin U_{i-1}$ and $\mu \in C_\ell$, then $C_\ell$ was satisfied in some round $i_0 < i$ (via $q_{i_0, j_0} \in C_\ell$ or $\neg w_{i_0, j_0} \in C_\ell$), which gave $\mathrm{dist}(q_{i_0, j_0}, h_\mu) = 3 < 4$ via $a_\ell$ and already eliminated $h_\mu$ from $S_{i_0}$ (hence $h_\mu \notin S_{i-1}$).
    2. `L125`: change `\{h_\mu : \mu \in \{u_{i', j'}, \neg u_{i', j'}\},\; i' > i,\; \exists \ell \text{ as above with } \mu \in C_\ell\}` to `\{h_\mu : \mu \in \{u_{i', j'}, \neg u_{i', j'}\},\; i' > i,\; \forall j \in J_{\mathrm{ch}}\; \exists \ell \in U_{i-1} \text{ with } \lambda^*_j, \mu \in C_\ell\}` (when $|J_{\mathrm{ch}}| \ge 2$, $h_\mu$ can survive via distinct clauses $\ell_1 \ne \ell_2$ — verified in clean-room `TEST 4`! The strategy `Q_{i+1}=\{h^*_j\}`, `Q_{i+2}=\{a_\ell\}` still wins verbatim using the clause $\ell$ returned by any fixed $j \in J_{\mathrm{ch}}$).
  - **3 tiny doc nits:**
    - `PROOF.md` L117: clarify $i' < k$ (since $i' = k$ is in $V_{\mathrm{rest}}$, already handled in `L115`).
    - `PROOF.md` L122: also note when $q_{i,j} \in C_\ell$ and $\lambda^*_j = \neg q_{i,j} \notin C_\ell$, $\mathrm{dist}(q_{i,j}, a_\ell) = 2 < 3 \le 1 + \mathrm{dist}(\neg q_{i,j}, a_\ell)$.
    - `PROOF.md` L173: says "50+" formulas; `verify.py` L258 runs `44` (`44/44, T=14, F=30`).

## 3. Mechanical Verification (Zero-Float Exact Arithmetic)

- **Clean-room script** (`scratch/cleanroom_1503_00805.py`, written and run **before** reading author's `verify.py`):
  - AST: `floats: [] divs/pows: []` (imports: `collections.deque`, `itertools.combinations`, `itertools.product`).
  - Command: `.venv/bin/python -B -W error -u .../scratch/cleanroom_1503_00805.py` → exit `0`:
    - `TEST 1 PASS: Lemma 1 exact arithmetic (r=1..10, d=1..5) + game-tree checks.`
    - `TEST 2 PASS: k=1 (r=2 SAT/UNSAT) & k=2, r=1 (10 formulas) exact GQBF == TSSA.`
    - `TEST 3 PASS: k=2, r=2 all mixed cheats beaten in round 2 by {h*_j}.`
    - `TEST 4 PASS: k=4 round-1 elimination of h_{u_{3,1}} + k=3,r=2 ell_1!=ell_2 cross-clause cheat beaten in rounds 2-3.`
    - `CLEANROOM_1503_PASS`
- **Author `verify.py`** (`targets/emamjomeh-1503.00805-tssa-ph/verify.py`):
  - AST: `lines: 409 floats: [] divs/pows/mods: [] imports: ['import ast', 'import itertools', 'import random', 'from collections import deque']`.
  - Command: `.venv/bin/python -B -W error -u targets/emamjomeh-1503.00805-tssa-ph/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: k=1 (NP=Sigma_1^P) exact over ALL Q subsets of V (4/4 SAT & UNSAT)`
    - `SUITE 2 PASS: k=2, r=1 (Sigma_3^P) exact over ALL Q1,replies,Q2 (44/44, T=14, F=30)`
    - `SUITE 3 PASS: k=2, r=2 (Sigma_3^P) normalization, honest y-replies, ALL mixed cheats & Q_bad exact`
    - `SUITE 4 PASS: k=3 (Sigma_5^P) exact (TRUE/FALSE, cross-clause h_mu crushed in 2 rounds) & Lemma 1 (50 (r,d) pairs)`
    - `PASS`
  - Clean: zero floats, divisions, powers, modulo, cheating, or tautologies.
