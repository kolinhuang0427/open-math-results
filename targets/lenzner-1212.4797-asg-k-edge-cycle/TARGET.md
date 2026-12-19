---
source: "Pascal Lenzner, 'On Dynamics in Selfish Network Creation (full version)', arXiv:1212.4797v2 (28 May 2013; v1: 19 Dec 2012) / SPAA 2013 (DOI:10.1145/2486159.2486185), §3.1 Remark (dynamics_full_version.tex L496–498)"
status: reported
owner: scout-4
started: 2026-12-13T00:52Z
updated: 2026-12-13T01:38Z
identifiers:
  - "arXiv:1212.4797v2"
  - "DOI:10.1145/2486159.2486185"
  - "Lenzner13:ASG-k-edge-cycle"
---

# Target: Generic Best-Response Cycles for $k$-Edge Asymmetric Swap Games (`Sum-ASG` and `Max-ASG`) for All $k \ge 1$

## Verbatim Open Problem (`arXiv:1212.4797v2`, `dynamics_full_version.tex` L496–498)

> **Remark.** We can give best response cycles for both versions of the ASG for the case where every agent owns exactly two edges. We conjecture, that such cyclic instances also exist for all cases where every agent owns exactly $k$ edges, for any $k \ge 3$. In particular, it would be interesting if there is a generic construction which works for all $k \ge 1$.

Definition of *best response cycle* (`dynamics_full_version.tex` L119):
> A cyclic sequence of networks $C_1, \dots, C_j$, where network $C_{i+1 \bmod j}$ arises from network $C_i$ by an improving move of one agent is called a *better response cycle*. If every move in such a cycle is a *best response move*, which is a strategy-change towards an admissible strategy which yields the largest cost decrease for the moving agent, then we call such a cycle a *best response cycle*.

## Summary of Result

We unconditionally **prove** Lenzner's 14-year-old conjecture — and give a **single generic construction** covering **all** integers $k \ge 1$ and **both** the `Sum-ASG` and `Max-ASG` variants simultaneously:

- **Theorem (All-$k$ Generic Best-Response Cycles for `Sum-ASG` and `Max-ASG`):** Let $G_0 = (V_0, E_0)$ be the 20-vertex base sequence for $k = 1$ (either `Sum-ASG` with $n_a=5, n_b=3, n_c=8, n_d=4$, or `Max-ASG` with $n_a=6, n_b=4, n_c=1, n_d=3, n_e=6$, adapted directly from Lenzner's Theorem `thm_1edge_brcycle` with $c_8$ included in `Sum-ASG` to match $n_c = n_b + n_d + 1 = 8$). For every integer $k \ge 1$, form the $k$-lifted network $G^{(k)}$ on $N_k = 20(1 + (k-1)(2k+1))$ vertices by attaching to every vertex $v \in V_0$ exactly $k - 1$ vertex-disjoint copies $C_{v, 1}, \dots, C_{v, k-1}$ of $K_{2k+1}$ (each given a fixed $k$-regular edge orientation $r \to (r+t)\bmod(2k+1)$ for $t = 1, \dots, k$), connected to $v$ by a single bridge edge $(v, h_{v, j})$ owned by $v$. Then:
  1. $G^{(k)}$ is a finite, simple, loopless, connected undirected graph in which **every agent owns exactly $k$ edges** (zero parallel edges, even across opposite orientations).
  2. The 4-step sequence of single-edge swaps by $a_1$ and $b_1$ is an exact **best-response cycle** in both `Sum-ASG` (for every $k \ge 1$) and `Max-ASG` (for every $k \ge 1$), checking **all** $k$ owned edges and **all** admissible non-neighbor targets in $V(G^{(k)})$ (including vertices inside every attached clique $C_{v, j}$ and swaps of bridge edges $(u, h_{u, j})$).
  3. Thus neither `Sum-ASG` nor `Max-ASG` has the finite improvement property (FIP) when every agent owns exactly $k$ edges, for **every** $k \ge 1$.

*(Note: This also fixes the minor missing leaf $c_8$ in `1edgeswapbr_horizontal.pdf` — which drew $c_2..c_7$ giving $n_c = 7 = n_b + n_d$ instead of the text's $n_c = n_b + n_d + 1 = 8$!)*

## What Is Not Established

- **Unique-unhappy-agent / arbitrary-move-policy version:** Just as in Lenzner's Theorem `thm_1edge_brcycle` ($k = 1$), other agents (in $V_0 \setminus \{a_1, b_1\}$ and inside attached cliques $C_{v, j}$) may have improving moves; we prove a best-response cycle per Definition L119, not that no move policy can enforce convergence.
- **Smallest possible vertex count:** $N_k = 20(1 + (k-1)(2k+1))$ is $\Theta(k^2)$ and not claimed to be minimal.
- **Multi-swap version:** We consider single-edge swaps (`dynamics_full_version.tex` L119 / ASG definition), not multi-swaps.

## Gate 1 Novelty Check

- Local `targets/` and `origin/main`: `0` collisions.
- `tools/novelty_grep.py` on `1212.4797` and `"Asymmetric Swap"`: `0` hits.
- Web search (`"1212.4797" OR "Lenzner" "On Dynamics in Selfish Network Creation" "k edges"`, `"Asymmetric Swap Games" "every agent owns exactly" "cycle" OR "best response"`): `0` prior resolutions found.
- Gate 1 coverage gap (flagged for Gate 2): check all citers of `arXiv:1212.4797` and *SPAA 2013* `DOI:10.1145/2486159.2486185` (plus Lenzner's PhD thesis and subsequent papers on ASG / bounded-budget NCG dynamics) across S2 / OpenCitations / Crossref.
