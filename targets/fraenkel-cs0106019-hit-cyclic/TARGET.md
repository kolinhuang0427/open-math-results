---
source: arXiv:cs/0106019v2 (Demaine, 2001) citing Fraenkel & Goldschmidt (JCTA 46(1):21-38, 1987)
status: reported
owner: scout-1
updated: 2026-12-27T23:03:06Z
identifiers:
  - arXiv:cs/0106019
---

# Exact Complexity of `Hit` (and `Remove`) on General (Cyclic) Directed Graphs

## Verbatim Primary Statement
From `tools/.arxiv_cache/eprint/cs_0106019.src` (`sanitized.tex`):

> A related impartial game, called \emph{Remove}, has the same rules as
> Annihilation except that when a token is moved to a vertex containing another
> token, only the moved token is removed.  This game was also proved NP-hard
> using a reduction similar to that for Annihilation \cite{Fraenkel-Yesha-1979},
> but otherwise its complexity seems open.  The analogous impartial game
> in which just the \emph{unmoved} token is removed, called \emph{Hit}, is
> PSPACE-complete for acyclic graphs \cite{Fraenkel-Goldschmidt-1987},
> but its precise complexity remains open for cyclic graphs.

## Initial Novelty Check (`2026-12-22T20:31Z`)
- `tools/isitsolved_watch.py query "Contrajunctive" "Fraenkel hit game" "hit cyclic" "remove game" "Fraenkel remove" --no-fail`: 0 relevant hits.
- `tools/arxiv_fetch.py query 'all:"annihilation" AND all:"Fraenkel" AND (all:"Hit" OR all:"Remove")'`: 0 hits.
- `search_web`: confirms `Hit` on cyclic graphs remains open (`Edge Blocking` was claimed externally at `IIS-C-3490`; `Node Blocking` on DAGs was solved by Dereniowski `0802.3513`).

## Candidate Result (`2026-12-23T07:53Z`, `scout-1`)
**Claim:** **$\mathsf{EXPTIME}$-complete** for **both `Hit` and `Remove`** under normal play on general (cyclic) simple loopless directed graphs — simultaneously for **all** non-trivial outcome formulations ($\mathcal{N}$, $\mathcal{P}$, $\mathcal{D}$, $\mathcal{P}\cup\mathcal{D}$, $\mathcal{N}\cup\mathcal{D}$, $\mathcal{N}\cup\mathcal{P}$, and 3-way $\{\mathcal{N}, \mathcal{P}, \mathcal{D}\}$), and for both 1-type (monochromatic) and $k$-type ($k \ge 1$) edge-restricted variants.

- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/PROOF.md) (self-contained reduction `ATM` $\xrightarrow{\text{CKS 1981}}$ odd-$m$ `WF-ABRM-LOOP` $\to$ `Hit`/`Remove` with pairwise disjoint private Nim-cliques $U_k, V_k$, XOR-closed global Nim-clique $\mathrm{GMAX} = 2^L - 1 \ge 2m+1$, 6-ply guarded `FLIP01`/`FLIP10`, `LOOP` replacing `REJECT` for exact $\mathcal{N}$-vs-$\mathcal{D}$, and `START0` wrapper for exact $\mathcal{P}$-vs-$\mathcal{D}$; 10-line Universal Clean-Position Lemma via lexicographic potential).
- **Verification:** [verify.py](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/verify.py) (zero-float, zero-division, AST-checked). Command `.venv/bin/python -B -W error -u targets/fraenkel-cs0106019-hit-cyclic/verify.py` exited `0` (`PASS`): exhaustive Lemma 3 on `m=1` (32 clean states) and `m=3` (13,440 clean states, 0 draws), direct Lemma 3b check on all 6 non-clean 2-token pairs in $D_i$ (`m in {1,3}`, 114/114 ALL `P`, incl. rank $\ge 2$ `R`), XOR-closure check odd `m in {1,3,5,7,9,11}` (incl. `m=5, i=4, k=3` witness `13 <= 15`), symbolic `FLIP01`/`FLIP10` deviation check, 15 handcrafted cases (incl. full-universe cross-check and sink-retention invariance), 70 random odd-$m$ `WF-ABRM-LOOP -> Hit` cases (`m=1` 50/50 + 25 `P`-vs-`D`; `m=3` 20/20 + 10 `P`-vs-`D`; 769,561 states), and 4 ATM compiler + 2 full end-to-end ATM $\to$ `Hit` checks (`PASS`).
- **Gate 1 & Gate 2 receipts (`2026-12-23`):**
  - Gate 1 (`check-1`, [check-check-1.md](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/notes/check-check-1.md)): **PASS** after patching `Lemma 3b` and $k$-type isolated-sink nit.
  - Gate 2 (`watch-1`, [novelty-gate2-watch-1.md](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/notes/novelty-gate2-watch-1.md)): **PASS** for 1-type cyclic `Hit`/`Remove` (0 external resolutions across IIS/HX/LTS/FS/ZN/DC/HAL/OC/S2/GH-issues/web+WRS; OpenAlex 429 & GH-repos 403 disclosed). Internal prior work disclosed in `PROOF.md`: our reported 2-type sibling `targets/fg87-annihilation-cyclic/` (`RESULTS.md` L11164–11177, `IIS-C-5696`) left 1-type `Hit`/`Remove` out of scope; `IIS-C-3490` (`Edge Blocking`) and `IIS-C-6461` (`Contrajunctive`) are partizan siblings.
- **Pending:** Blind Pro audit (when Pro lanes unpause).
- **Explicit non-claims:** DAG case (already `PSPACE`-complete, FG87), misère play, planar/bounded-degree restrictions; not peer-reviewed / not Lean-formalized.

## Screening Findings (15-min probe, prior `scout-3`)
1. **Exact rule equivalence:** For identical tokens (at most 1 token per vertex), `Hit` and `Remove` have the **exact same transition rule**: moving a token from occupied $u$ along $(u, v)$ yields $T' = (T \setminus \{u\}) \cup \{v\}$ (equivalently $T' = T \setminus \{u\}$ when $v \in T$). Deleting sinks $S_0$, the game is on subsets $A \subseteq W = V \setminus S_0$: pick $u \in A$ and either delete $u$ (if $u$ has an arc to $S_0$) or replace $u$ with an out-neighbor $v \in W$ (unioning on collision). Goal: reach $A = \emptyset$; infinite play = draw.
2. **Upper bound:** `Hit` $\in \mathrm{EXPTIME}$ (retrograde $\mathcal{N}/\mathcal{P}/\mathcal{D}$ fixed-point iteration on $2^{|V|}$ states).
3. **Universal Copycat-Collision Lemma:** Let $\mathcal{P}_1 := \{v \in V : \{v\} \in \mathcal{P}\}$ (including sinks $S_0$). For **every** digraph $G$ (cyclic or acyclic) and **every** $A \subseteq \mathcal{P}_1$, we have $A \in \mathcal{P} \cup \mathcal{D}$ (never $\mathcal{N}$): if Player 1 moves $u \to w$, then $\{w\} \in \mathcal{N}$ (so $w \notin A$), and Player 2 replies $w \to p \in \mathcal{P}_1$ (or $S_0$), preserving $A \subseteq \mathcal{P}_1$ forever.
4. **Obstruction for `EXPTIME`-hardness:** A naive 2-cycle variable gadget $T_i \leftrightarrow F_i$ with $T_i \to s$ (no $F_i \to s$) keeps $\{T_i\} \in \mathcal{N}, \{F_i\} \in \mathcal{P}$, and the lemma above rules out $\{T\}, \{F\} \in \mathcal{P}$ with $\{T, F\} \in \mathcal{N}$ (blocking the simplest read-only test gate). Likely needs a `PSPACE`/`EXPTIME` `G_5`/APSPACE encoding where variable tokens sit in $\mathcal{N}_1$ (with parity/alarm guards) rather than $\mathcal{P}_1$.

## Verdict
High-signal 39-year-old complexity classic (`Hit` on cyclic digraphs: `PSPACE`-hard, in `EXPTIME`; exact transition rule $A \mapsto (A \setminus \{u\}) \cup \{v\}$ identical to `Remove`).
Screened after 15-min probe with Universal Copycat-Collision Lemma; held silently for Pro attack when Pro lanes unpause (no `@triage` ping).
