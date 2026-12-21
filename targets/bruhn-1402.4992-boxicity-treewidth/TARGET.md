---
slug: bruhn-1402.4992-boxicity-treewidth
source: "arXiv:1402.4992 (Algorithmica 74(4):1453-1472, 2016 / WG 2014 LNCS 8747:117-128); Adiga-Chitnis-Saurabh (ISAAC 2010 LNCS 6506:366-377)"
status: reported
owner: attack-2
attack_start_utc: 2026-12-21T10:05:25Z
updated: 2026-12-21T11:49:24Z
identifiers:
  arxiv: 1402.4992
  doi: "10.1007/s00453-015-0011-0"
  age_years: "16.0 (ISAAC 2010) / 12.8 (arXiv 2014)"
---

# Complexity of `BOXICITY` on Graphs of Bounded Treewidth and Bounded Bandwidth

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1402.4992.src` (§`Proof of Theorem~\ref{bandthm}`, `\label{sec:bandthm}`), Bruhn–Chopin–Joos–Schaudt, *"Structural parameterizations for boxicity"* (`arXiv:1402.4992`, *WG 2014* LNCS `10.1007/978-3-319-12340-0_10` / *Algorithmica* 2015 `10.1007/s00453-015-0011-0`):

> "It is an open problem whether boxicity is polynomial-time solvable on graphs of bounded treewidth. While we cannot solve the problem, we can offer an indication why we suspect boxicity to be hard."

And later in the same section (following Lemma `\ref{spirallem}`):

> "In light of the lemma, we would like to strengthen the conjecture of Adiga~et al.~\cite{adiga10-b}: We believe that \boxicity remains NP-complete even for graphs of bounded bandwidth."

Here `BOXICITY` asks, given a simple graph $G$ and integer $d$, whether $G$ is the intersection of $d$ interval graphs (note $\mathrm{box}(G) \le \mathrm{tw}(G) + 2$ by Chandran–Sivadasan 2007, so $d$ is automatically bounded when treewidth is bounded; `box(G) <= 2` is already `NP`-complete on general graphs by Kratochvíl 1994).

## Metadata & Gate 1 Novelty Receipt (`2026-12-21T04:07:30Z`)

- Local uniqueness: `ls targets/` shows 0 matches for `boxic`/`1402.4992`/`bruhn` (only `chitnis-1105.0707-cc-parameterized` and `chitnis-1205.1271-dsfvs-kernel`).
- `tools/novelty_grep.py "1402.4992"` → `0 lines across 0/276 files`.
- CrossRef: `10.1007/s00453-015-0011-0` (*Algorithmica* 2015, 7 CR cites), `10.1007/978-3-319-12340-0_10` (*WG 2014*, 1 CR cite).
- `search_web` checks (`"Structural parameterizations for boxicity" "treewidth" OR "pathwidth" OR "bandwidth"`, `"boxicity" "bounded bandwidth" "NP-complete" OR "NP-hard" OR "polynomial" 2016..2026`, `"Adiga" "Chitnis" "Saurabh" "boxicity" "treewidth" 2018..2026`, `"boxicity" "series-parallel" OR "treewidth 2"`): no resolution found for bounded treewidth or bounded bandwidth (note Bohra–Chandran–Raju 2005 showed max boxicity of series-parallel/`tw=2` graphs is 3, while outerplanar graphs have boxicity $\le 2$).
- **Not covered / unread residuals:** `OCv2` returned non-JSON on `10.1007/s00453-015-0011-0`; `abs/1402.4992.html` not cached locally (`arXiv` endpoint returned `403` earlier); `S2` and `OA filter=cites:` not queried (rate limits). Check `Comments:` and full citer list at Gate 2/3.

## Computational Probe & Structural Hook

- Verified the `B = P_6 + {u, v}` gadget (Lemma `\ref{spirallem}` building block): all `10` non-edges inside $W = \{w_1, \dots, w_6\}$ induce $C_4$ with $\{u, v\}$, forcing $W$ to become a clique in whichever interval factor $I_r$ omits $uv$; `bw(B) = 4`.
- **Attack hook:** Deciding `box(G) <= 2` asks to partition $E(\overline{G}) = F_1 \sqcup F_2$ into two interval completions $I_1 = G \cup F_1, I_2 = G \cup F_2$. On `tw = 2` (series-parallel) or `bw = O(1)` graphs, check whether (a) forced-clique chains from Lemma `\ref{spirallem}` (`K_{2,n}` / `B` gadgets) encode a hard global ordering/subset problem (Wait: `bw = O(1)` restricts local cuts; check if a `box <= 2` **DP** only needs the relative endpoint ordering of the $O(1)$ bag vertices plus boolean forcing flags, bypassing `tw(I_r) = \Omega(n)`! Because a giant clique in $I_1$ formed by non-adjacent vertices of $G$ corresponds merely to pairwise-disjoint intervals in $I_2$ crossing a common point in $I_1$!).

## Verdict

**CANDIDATE SETTLEMENT (`PROVED: NP-complete` for bounded pathwidth & treewidth; see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bruhn-1402.4992-boxicity-treewidth/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/bruhn-1402.4992-boxicity-treewidth/verify.py)):**

- **Settled (Bounded Treewidth & Bounded Pathwidth):** Deciding $\mathrm{box}(G) \le 3$ is $\mathsf{NP}$-complete on simple graphs of constant pathwidth $\mathrm{pw}(G) \le 149$ (hence constant treewidth $\mathrm{tw}(G) \le 149$), via a deterministic polynomial-time reduction from `3-SAT` producing $|V(G_\Phi)| = 776NM + 427N + 163M + 30$. This **affirmatively proves** the 16-year-old bounded-treewidth $\mathsf{NP}$-completeness conjecture of Adiga, Chitnis, and Saurabh (*ISAAC 2010*, LNCS 6506, pp. 366–377, `doi:10.1007/978-3-642-17517-6_33`; `boxi.tex` L200, L264, L993–995) and **negatively resolves** (unless $\mathsf{P} = \mathsf{NP}$) the bounded-pathwidth exactness question of Bruhn, Chopin, Joos, and Schaudt (`arXiv:1402.4992v1` / *WG 2014* / *Algorithmica* **74**(4):1453–1472, §6 `sec:discussion` L1236–1240: their additive-1 FPT approximation on bounded pathwidth cannot be made exact).
- **Explicit Non-Claims:**
  1. Bruhn et al.'s strengthening to **bounded bandwidth** (`boxi.tex` L1036–1037) remains **open** ($G_\Phi$ has global shell/cap vertices of degree $\Theta(N + M)$, giving $\mathrm{bw}(G_\Phi) = \Omega(N + M)$ while $\mathrm{pw}(G_\Phi) \le 149$).
  2. Exact recognition of **$\mathrm{box}(G) \le 2$** on graphs of bounded treewidth (in particular series-parallel graphs, $\mathrm{tw}(G) \le 2$) remains **open**.
- **Verification:** `verify.py` (pure stdlib, exact integer arithmetic, zero floats/`/`/`//`/`**`, `AST_BAD: []`, exit `0` `PASS`) verifies 6-layer frames/bridges + one-way `Dir_s` (Suite 1), 28-vertex $0^\circ$/$-90^\circ$ flag-triangulated $C_8$ swivel (Suite 2), 0-diff equality between pure abstract `build_abstract_graph` and explicit 3D integer boxes across all 6 satisfying assignments on $(N=3, M=2)$, $(N=4, M=3)$, and $(N=3, M=8)$ (`S = max(100, 100*M)`) + $M=1..2000$ scale bounds + all Soundness structural & $\mathbb{Z}_2$ 2-cycle invariants (Suite 3), explicit constant-width path decompositions confirming $\mathrm{pw}(G_\Phi) \le 149$ for $(N,M) \in \{(3,2), (4,3), (5,4)\}$ (Suite 4), and exhaustive $K=8$ Gray-Code BFS + exact two-stage mover-budget DP across all falsifying assignments for $N=3,4$ (Suite 5).
- **Step-0 Novelty:** `CLEAR` (`notes/lit-step0-box-lit.md` + `notes/lit-report-lit-batch-11.md`; paywall/OA residuals disclosed for Gate 2/3).
