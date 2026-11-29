# Target: Worst-Case Deterministic Communication Complexity $\operatorname{cc}(G)$ of Jukna's Clique Game

- **Target ID:** `jukna-1203.5414-clique-game`
- **Source:** `arXiv:1203.5414v2` (*"Clique problem, cutting plane proofs and communication complexity"*, Stasys Jukna, 15 Apr 2012; *Inf. Process. Lett.* 112(20):772–777, 2012, doi:`10.1016/j.ipl.2012.07.003`), §1 (`L110–119`, `L148–156`) and §5 (`Conclusion and open problems`, `L570–575`).
- **Status:** `reported`
- **Owner:** `attack-6`
- **Started (UTC):** `2026-11-28T19:57:20Z`
- **Updated (UTC):** `2026-11-29T20:13:00Z`
- **Identifiers:** `arXiv:1203.5414`, `ECCC:TR12-039`, `jukna-2012`, `clique-game`

## Exact Quoted Statement

From §1 (`main.tex` L110–119) and §5 (`main.tex` L570–575):
> "**Clique Game on** $G=(V,E)$: Alice gets a set $a \subseteq V$ on vertices, Bob gets a set $b \subseteq V$ of vertices such that $a \cap b = \emptyset$ and $|a| + |b| > \omega(G)$. The goal is to find a nonedge of $G$ lying within $a \cup b$. Again, this nonedge must be known to both players. Let $\operatorname{cc}(G)$ denote the communication complexity of the clique game on $G$."
> "However, the case of the Maximum Clique problem remains unclear. Do $n$-vertex graphs $G$ requiring $\operatorname{cc}(G) \gg \log^2 n$ bits of communication in the clique game exist? We have only shown that $\operatorname{cc}(G) = O(\log n)$ holds for a lot of graphs, and that this number of communicated bits is enough for all graphs in the relaxed clique game (which is no more related to cutting plane proofs)."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2012** (`arXiv:1203.5414` / ECCC `TR12-039`, *IPL* 2012; building on Impagliazzo–Pitassi–Urquhart 1994).
- **Connection to P vs NP / Proof Complexity:** By Impagliazzo–Pitassi–Urquhart (1994) / Jukna (§1 L148–156), if $\operatorname{cc}(G) = K$, every tree-like Cutting Planes refutation of the Maximum Clique system $\operatorname{Cl}(G) + \{\sum_{v \in V} x_v \ge \omega(G) + 1\}$ must either use super-polynomially large coefficients or produce at least $2^{\Omega(K/\log n)}$ inequalities; thus $\operatorname{cc}(G) \gg \log^2 n$ yields super-polynomial tree-like CP lower bounds on an explicit fixed graph $G$, whereas $\operatorname{cc}(G) = O(\log^2 n)$ kills communication-based tree-like CP lower bounds for all $\operatorname{Cl}(G)$.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T19:57:20Z` – `2026-11-28T20:04:51Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "clique game" "1203.5414" "Jukna"` -> 2 unrelated lines across 1,034 files (`MacchaCat__depth2-threshold-barriers`, `dysfunctor__exponential-multilinear-circuits`); 0 matches to Jukna's Clique Game.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "clique game"` -> 1 unrelated open hit (`IIS-O-5394`, random 3SAT).
- **GitHub / Web literature check (2012–2026):** `gh search code "\"clique game\" \"cc(G)\""` -> `0` hits; `gh search code "1203.5414"` -> `0` relevant hits; web searches (`"clique game" "cc(G)" OR "1203.5414" Jukna communication complexity log^2 n`, `"clique-independent set" OR "clique vs independent set" OR "clique game" communication complexity "log^2 n" 2015..2026`, `"Jukna" "Clique Game" ... citing 2012..2026`) confirm that while Göös (FOCS 2015) and follow-ups resolved Yannakakis's *Clique-vs-Independent-Set* (CIS) game ($\omega(\log n)$ co-nondeterministic lower bound), Jukna's Clique Game on two cliques remains open.

## Candidate Resolution (`attack-6`, `2026-11-29T19:51:00Z`)

- **Verdict:** **YES (Proved unconditionally & explicitly)** — see [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/jukna-1203.5414-clique-game/PROOF.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/jukna-1203.5414-clique-game/verify.py) (zero-float `PASS`, all 6 suites), and primary-source/2012–Nov 2026 literature audit [`notes/lit-jukna-h1.md`](file:///Users/kolinhuang/Documents/open-math/targets/jukna-1203.5414-clique-game/notes/lit-jukna-h1.md).
- **Main Result (Theorem 1):** For every integer $n \ge n_0 = 36\,249\,494\,400$, the explicit star-free $n$-vertex graph $G_n = \overline{H_{N(\ell), k(\ell)}} \sqcup \overline{K_{n - n(\ell)}}$ (constructed via pair-conflict cliques for $k$-Clique vs. $(k-1)$-Coloring) satisfies $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20} \gg \log_2^2 n$ (even restricted to disjoint cliques across a fixed bipartition $V_A \sqcup V_B$ with $|a|+|b| = \omega(G_n)+1$), proved 100% self-contained via Lemmas 1–5 (exact $\omega(G_{N,k}) = M - 1$, zero-overhead reduction from $\mathrm{KW}^+_{N,k}$, Karchmer–Wigderson protocol-to-formula translation, non-uniform Erdős–Rado Sunflower Lemma, and Razborov / Alon–Boppana approximation).
- **Corollary 1 (Tree-like Cutting Planes for Fixed-Graph Maximum Clique):** Proved 100% self-contained via a $3/4$-centroid binary-tree walk: every tree-like Cutting Planes refutation of $\mathrm{Cl}(G_n) \cup \{\sum_{v \in V(G_n)} x_v \ge \omega(G_n) + 1\}$ with coefficients in $[-W, W]$ requires size $2^{\Omega(n^{1/20}/\log(nW))}$ (and Remarks 1–2 note $\mathrm{c}(G_{N,k}) = \Omega(n^{1/10}/(\log n)^{1/5})$ via Alon–Boppana 1987 and $\exp(\Omega(n^{1/10}/(\log n)^{1/5}))$ for general DAG-like unbounded-weight semantic CP via Sokolov 2016 + Hrubeš–Pudlák 2018 + Pudlák 1997).
