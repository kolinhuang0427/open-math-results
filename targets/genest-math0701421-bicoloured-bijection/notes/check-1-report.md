# check-1 Report: `genest-math0701421-bicoloured-bijection`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/math_0701421.src`, `words.tex`:

- **Exact conjecture** (`words.tex`, `\section{Complementation and symmetry}`, L857–1106; 7th `\section` in `words.tex`, final unlabeled `\begin{conjecture}` at **L1103–1106**; 17th `\newtheorem`-family environment in that section, sharing the `theorem` counter):
  > Given a bicoloured graph $G$ without isolated vertices or twins, $[G]$ is in bijection with the complementation sets of $G$.
  Matches `TARGET.md` L18–23 and `PROOF.md` L7 verbatim.
- **Definitions verified verbatim:**
  - *Twins* (`words.tex` L773, Problem `\ref{prob1}`): $N(u) = N(v)$ or $\overline{N(u)} = \overline{N(v)}$.
  - *Natural colouring & bicolouring* (`words.tex` L786–791): even degree white, odd degree black; *"In the following, a bicolouring will always mean a `{black, white}`-colouring."* Does **not** require both colours to be nonempty (cf. all-white $C_4, C_5$ at L896–907).
  - *Bicoloured local complement* (`words.tex` L793–805): $E(Gu) = E(G) \triangle E(K_{N_G(u)})$; colours unchanged if $u$ is black, reversed on $N_G(u)$ if $u$ is white.
  - *Bracket notation & reduced word* (`words.tex` L108, L279): $[uv] = uvu$; reduced means disjoint-support factors each equal to a single vertex or $[u_{i1}u_{i2}]$ with $[u_{i1},u_{i2}] \in E(Gs_1\dots s_{i-1})$.
  - *Parity-closed set $W^\circ(G)$ & parity class $[G]$* (`words.tex` L807–826): rules (i) $\epsilon$, (ii) $su$ for white $u \in V(Gs)$, (iii) $s[uv], s[vu]$ for adjacent black $u,v$ in $Gs$; $[G] = \{Gs \mid s \in W^\circ(G)\}$.
  - *Complementation set* (`words.tex` L850–854, plus L861): $S \subset V(G)$ with $V(s) = S$ for some reduced $s \in W^\circ(G)$, $GS := Gs$ (well-defined by Theorem at L832–833). Note L861 confirms `\subset` includes $V(G)$; moreover, on $G_2$ there are 27 proper-subset collisions even if $V(G)$ were excluded (see below).
  - *Edge-pivot Lemma `\ref{lemme_arete}`* (`words.tex` L176–183): matches `PROOF.md` L52–54 verbatim.
- **`CHARTER.md` L15:** Complete unconditional disproof of the exact conjecture (even with added connected, regular, bipartite, naturally bicoloured hypotheses, and under both labelled and unlabelled interpretations of $[G]$). Other conjectures in `math/0701421v1` are explicitly out of scope (`PROOF.md` L99).

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_genest.py`
Command: `.venv/bin/python -B -W error -u .../check1_genest.py`
AST check: `lines=556`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['deque']), (3,['combinations'])]`. Exit status: `0`.

Checks passed:
- `LEMMA_ARETE check`: raw `lc` triple `Guvu` matches `lemme_arete` RHS on all `22` edges tested across $K_4$, $P_4$, $C_5$, and a 6-vertex test graph (preserving all-black colours when $u,v$ are black).
- `CROWN k=2..6` ($m=4,6,8,10,12$; $n=8,12,16,20,24$): connected, no isolated vertices, no twins (all 4 variants checked: open/closed and complements), all vertices degree $2k-1$ (odd, so natural colouring = all black), $H_0 = G_k = H_k$, every intermediate step of `PROOF.md` L56–77 verified explicitly (`N_{H_t}(x_a)`, `N_{H_t}(y_b)`, `V_{x_a y_b}=\emptyset`, `H'_t` neighbourhoods & induced toggle & `{x_b,y_a}` untouched, `H'_t[x_b y_a] = H_{t+1}` via raw `lc` and `lemme_arete`), reducedness & `W^\circ(G_k)` membership of $s_k$, $V(s_k)=V(G_k)$, and exact equality $G_k s_k = G_k$.
- `Q3 ISOMORPHISM check`: explicit bijection in `PROOF.md` L88 matches Hamming-distance-1 edges on $\{0,1\}^3$ identically across all pairs.
- `G2 EXHAUSTIVE check`:
  - Full BFS over **all** parity words $W^\circ(G_2)$ (all ordered adjacent black pairs `(u,v)` and white vertices `u`): `|[G_2]| = 28` labelled bicoloured graphs.
  - Exhaustive search over **all** reduced parity words (without assuming greediness or confluence): exactly `56` complementation sets, each mapping to a unique bicoloured graph `GS`, matching `{S ⊆ V(G_2) : det_{F_2}(A[S,S]) = 1}` identically across all `256` subsets.
  - Every one of the `28` fibers has exact size `2` with `S ^ S' = 0xff` (i.e. $S \leftrightarrow V \setminus S$), giving `27` proper-subset collisions as well (e.g., `0x21 = {0, 5}` and `0xde = {1, 2, 3, 4, 6, 7}` both map to the same graph).
- `POSITIVE CONTROLS`: `C4` (white, twins: `|[C4]|=3`, `|C|=12`, $C_4^{-1}=C_4$), `C5` (white, twin-free: `|[C5]|=22`, `|C|=22`), `P4` (natural, twin-free: `|[P4]|=8`, `|C|=8`).
- `EXHAUSTIVE n=4`: all `12` labelled twin-free graphs without isolated vertices × all `16` bicolourings = `192` instances, zero collisions. (The exploratory `n in {5,6}` remark at `PROOF.md` L95 was not re-run.)

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/genest-math0701421-bicoloured-bijection/verify.py`
AST audit: `lines=332`, `floats=[]`, `divs=[]`, `imports=[(19,['ast']), (20,['sys'])]`, `bad_names=[24]` (benign `open(path, ...)` inside `ast_self_audit(__file__)`). Exit status: `0`.

Output summary:
- `AST self-audit: PASS`
- `G_2 = K_{4,4}-M ~= Q_3: |comp_sets|=56, |[G_2]|=28, exact 2-to-1 S<->V\S verified`
- `G_2..G_8` (`n=8..32`): all pass `deg=m-1 (all black), twin-free, H_t induction OK, G_k s_k = G_k`.
- `ALL SUITES PASSED`

## 4. Minor Non-Blocking Notes

1. `verify.py` L284 iterates unordered pairs `v in range(u+1, n)` in the parity-class BFS (valid since `G[uv] = G[vu]` by `(R3)`), and `reduce_subset` (L193–219) uses a greedy reduction (valid by Genest's equivalence theorem at `words.tex` L832–833). Both assumptions were bypassed in `check1_genest.py`, yielding identical counts (`56` and `28`).
2. `verify.py` L21 (`import sys`) is unused.
3. `words.tex` L778 refers to `Complementation and symmetry` as "section 6", whereas it is the 7th `\section` in `words.tex` (counting `\section{Abstract}` at L36); `TARGET.md` L16 states this accurately.
4. `PROOF.md` L95 notes an exploratory check on `n in {4,5,6}`; `check-1` independently verified `n=4` (`192` instances) and did not re-run `n=5,6` (non-load-bearing).
