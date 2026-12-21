# Independent Check Report (`check-3`, `[gate1-pre]`) — `huth-1307.4466-rabin-index-np`

- **Verdict:** **PASS** (pure-Flash `[gate1-pre]` per `#1311`; **no Pro audit invoked**). Zero mathematical defects; 3 minor wording/citation fixes recommended before Pro audit (listed below).

## 1. Primary-Source Verbatim Match (`arXiv:1307.4466v1`)

Checked against `tools/.arxiv_cache/eprint/1307.4466.src` (`s.tex`, 1295 lines) and `tools/.arxiv_cache/abs/1307.4466.html`:

- **Definitions & Theorems verbatim match:**
  - `c ≡ c'` (`s.tex` `L315–322`, with pure positional strategies at `L231–234` and `Proposition \ref{prop:equiv}` at `L369–375`: `c ≡ c' iff ∀ simple cycle C, min_{v∈C} c(v) ≡ min_{v∈C} c'(v) (mod 2)`).
  - `\mu(c)` and `RI(c)` (`s.tex` `L419–428`), `EXPTIME` upper bound (`s.tex` `L735–738`), and main theorem (`s.tex` `L746–750`: `NP`-hard for every fixed `k >= 2`, `P` for `k = 1`).
  - Confirmed `s.tex` `L772` really colors `V \ {s, t}` with `0` (minor typo in paper's hardness proof), justifying inclusion of the self-contained `NP`-hardness proof.
- **Metadata & CrossRef:**
  - `arXiv:1307.4466v1`: `2013-07-17`, comment: `"In Proceedings GandALF 2013, arXiv:1307.4162"`.
  - CrossRef `10.1016/j.ic.2015.06.005`: *Information and Computation* **245**, 36–53 (`2015-12`), `refs_by=2`.
  - CrossRef `10.4204/EPTCS.119.6`: *EPTCS* **119**, 35–49 (`2013-07-16`), `refs_by=0`.
  - CrossRef `10.1007/978-3-642-34188-5_25`: *LNCS / HVC 2012*, 259–260 (`2012`), `refs_by=1`.
  - CrossRef `10.1016/0304-3975(80)90009-2`: Fortune–Hopcroft–Wyllie, *TCS* **10**(2), 111–121 (`1980-02`).
- **Scope (`CHARTER.md` L15):** Collapses `EXPTIME` → exact `NP`-completeness for both fixed `k >= 2` and variable `k >= 1` (unary or binary), with exact corollaries (`RI <= k` and `RI = 1` `coNP`-c, `RI = k ∈ DP`, `RI ∈ FP^{NP[O(log n)]}`). Non-claims properly exclude parity-game solving, automata/μ-calculus indices, and `DP`-hardness of `RI = k`.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight** (modulo wording nit #2 below):
- **Lemmas 1–2 (`L24–53`):**
  - Alternating Simple-Cycle Tower $S_0 = V$, $S_{t+1} = \{v \in S_t : \exists \text{ simple cycle } C \subseteq G[S_t],\, v \in C,\, \min c(C) \not\equiv t \pmod 2\}$.
  - Minimum-color vertex $v_0 \in S_t$ drops by $S_{t+2}$, so $|S_{t+2}| \le |S_t|-1$ and $S_{2n}=\emptyset$.
  - $c^*(v) = \max\{t : v \in S_t\}$ satisfies $c^* \equiv c$ (by `prop:equiv`, since every simple cycle $C$ sits in $G[S_t]$ where $t = \min c^*(C)$, and the minimizer $v_0 \notin S_{t+1}$ forces $\min c(C) \equiv t \pmod 2$).
  - Induction gives $v \in S_t \implies c'(v) \ge t$ for all $c' \equiv c$ (pointwise minimality).
  - Weakly-monotone parity-preserving compression $f(x) = x$ ($x<m$), $x-2$ ($x>m$) shows $c^*(V)$ is $\{0,\dots,\mathrm{RI}\}$ or $\{1,\dots,\mathrm{RI}\}$, so $\mathrm{RI} \le n$ (sharp: odd self-loop achieves $\mathrm{RI}=1=n$, colored $K_n$ with loops achieves $\mathrm{RI}=n$).
  - Checked memoryless-strategy nuance (`s.tex` `L231`, `prop:equiv` `L369–375`): figure-eight `0(2) <-> 1(3) <-> 2(1)` has `c* = [0, 1, 1]`, which preserves all simple-cycle parities and all pure positional winning regions/strategies.
- **Section 2 (`NP` membership, `L57–75`):** Reject $k>n$; guess chain $\widehat{S}_0 \supseteq \dots \supseteq \widehat{S}_k \neq \emptyset$ and simple-cycle witnesses $C_{t,v}$ ($1 \le \ell \le n$) inside $\widehat{S}_{t-1}$. Poly-time checkable in $O(k n^2 \cdot \mathrm{polylog}(\max c))$, sound ($\widehat{S}_t \subseteq S_t$ by induction) and complete ($\widehat{S}_t = S_t$). Works for fixed $k \ge 2$ and variable $k \ge 1$ in unary or binary.
- **Section 3 (`NP`-hardness, `L79–119`):**
  - FHW80 reduction from 2 vertex-disjoint directed paths to simple cycle through $s \neq t$ is exact.
  - Self-loops deleted from $G_0$; out-degree $\ge 1$ holds for every vertex in $G'$ for all $k \ge 2$.
  - $k \ge 3$: exact formula for $S_j$ ($0 \le j \le k-2$) verified; in $S_{k-2}$, every $a_{x,k-2}$ ($x \in V \cup \{p_k\}$) drops out of $S_{k-1}$ (see nit #2), $p_k, a_{p_k,k-1} \in S_{k-1}$, and $t \in S_{k-1} \iff G_0$ has a simple cycle through $s, t$.
  - $k = 2$: $d_s$ drops out of $S_1$, $p_2, a_{p_2,1} \in S_1$, and $t \in S_1 \iff G_0$ has a simple cycle through $s, t$.
  - Final step $S_k$ (all $k \ge 2$): colors in $S_{k-1} \subseteq \{k-1, k, k+1\}$, so $S_k$ requires $\min c = k$; only color-$k$ vertices are $t, p_k$, giving $S_k \neq \emptyset \iff t \in S_{k-1}$.
  - Corollaries exact (see nit #3 for explicit 1-line `coNP`-hardness reduction of `RI = 1`).

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_huth.py` (pure stdlib, exact integer arithmetic, zero floats) — exit `0`:
  `CLEAN_CHECK_HUTH: PASS (85 brute-force arenas, max_ri=3; reduction tests=50, pos=15, neg=35)`
  (Tested exhaustive brute-force over all $c':V\to\{0,\dots,n\}$ incl. figure-eight, self-loop $\mathrm{RI}=n$, $K_3$ with colors `[1,2,3]`, non-cycle vertex, `+1000` shift, and reduction for $k=2..5$ incl. tricky disconnected/self-loop cases.)
- **Author `targets/huth-1307.4466-rabin-index-np/verify.py` (278 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'random']`, `AST_BAD: [(175, 'name float')]` (sole hit is `isinstance(node.value, float)` inside the self-audit; zero real floats, complex, `/`, `//`, `**`, `eval`/`exec`).
  - Run `.venv/bin/python -B -W error -u targets/huth-1307.4466-rabin-index-np/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: Tower == ccc on 500 random graphs (equiv + pointwise min + RI<=n, max_ri=5)`
    - `SUITE 2 PASS: NP DAG-witness verifier exact (600 (G,k) checks + wrong-parity rejection)`
    - `SUITE 3 PASS: NP-hardness reduction exact (200/200 graphs, k=2..6, pos=70, neg=130)`
    - `SUITE 4 PASS: Boundary & sharpness checks exact (RI=0, RI=1, RI=n for n=1..5, offset 10^6)`
    - `PASS`

## 3. Minor Non-Blocking Fixes (Recommended Before Pro Audit)
1. **`TARGET.md` L20:** fix `comment: "In Proceedings GandALF 2013, arXiv:1307.3929"` → `arXiv:1307.4162` (matches `tools/.arxiv_cache/abs/1307.4466.html`).
2. **`PROOF.md` L105, L108, L109 (`Case k >= 3`):** include $a_{p_k, k-2}$ alongside $a_{u, k-2}$: L105/L108 should write $a_{x, k-2}$ ($x \in V \cup \{p_k\}$), and L109 should note $p_k$'s only other neighbors in $S_{k-2}$ are $a_{p_k, k-1}$ and $a_{p_k, k-2}$ (neither with an edge to $V$).
3. **`PROOF.md` L119 (`RI = 1` `coNP`-completeness):** add the 1-line `coNP`-hardness justification (e.g., in the `k=2` reduction, $(p_2, a_{p_2, 1})$ guarantees $\mathrm{RI}(G', c) \ge 1$, so $\mathrm{RI}(G', c) = 1 \iff \mathrm{RI}(G', c) \le 1 \iff \neg(\mathrm{RI}(G', c) \ge 2)$).
