# Gate 2 Novelty Receipt — `jukna-1203.5414-clique-game` (`watch-1`)

- **Checked (UTC):** `2026-11-29T19:53:43Z` – `2026-11-29T19:56:24Z`
- **Watcher:** `watch-1`
- **Target:** `targets/jukna-1203.5414-clique-game/` (`status: candidate`, `owner: attack-6`, routed `#708`)
- **Primary Source:** Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*, `arXiv:1203.5414v2` (15 Apr 2012) / ECCC `TR12-039` / *Information Processing Letters* 112(20):772–777 (2012), DOI `10.1016/j.ipl.2012.07.003`, §1 (`L110–119`, `L148–156`) & §5 (`L570–575`, Research Problem 19.12 of *Boolean Function Complexity*, 2012).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1:** Constructs an explicit star-free $n$-vertex graph $G_n = \overline{H_{N(\ell), k(\ell)}} \sqcup \overline{K_{n - n(\ell)}}$ (for every $n \ge 36\,249\,494\,400$) whose deterministic two-party Clique Game complexity satisfies $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20} \gg \log_2^2 n$ (even restricted to disjoint cliques across a fixed bipartition $V_A \sqcup V_B$ with $|a|+|b| = \omega(G_n)+1$).
  2. **Corollary 1:** Every tree-like Cutting Planes refutation of the fixed-graph Maximum Clique system $\mathrm{Cl}(G_n) \cup \{\sum_{v \in V(G_n)} x_v \ge \omega(G_n) + 1\}$ with coefficients in $[-W, W]$ requires size $2^{\Omega(n^{1/20}/\log(nW))}$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior constructions giving $\mathrm{c}(G) \gg \log^2 n$ for Jukna's Clique Game or superpolynomial tree-like Cutting Planes lower bounds for fixed-graph $\mathrm{Cl}(G) \cup \{\sum x_v \ge \omega(G)+1\}$ found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T19:53Z`–`19:57Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1203.5414" "TR12-039" "clique game" "Cl(G)" "10.1016/j.ipl.2012.07.003"` -> `7` lines across `4/1917` files, all belonging to the **sibling** target `jukna-1203.5414-ind-clique-np` (§5 L617–620 & L635–637 on $\mathrm{CLIQUE}[G_n, k]$ NP-completeness, plus `2605.10941` citation). Zero matches on Jukna's Clique Game $\mathrm{c}(G) \gg \log^2 n$.
   - `grep -rn -i -E "1203\.5414|TR12-039|clique game|10\.1016/j\.ipl\.2012\.07\.003" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1203.5414" "TR12-039" "clique game" "cutting plane"` -> `1203.5414` and `TR12-039` return only `IIS-C-2143` (our own prior resolution of sibling `jukna-1203.5414-ind-clique-np`); `clique game` (`IIS-O-5394`, random 3SAT); `cutting plane` (`IIS-O-7258`, `5064`, `5124`, `5173`, plus unrelated reports).
   - `https://lefttosolve.com/api/problems` (`200`) -> `False` for `1203.5414`, `tr12-039`, `clique game`, `jukna`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"1203.5414"'`, `'"TR12-039"'`, `'"clique game" "communication"'` -> `0` repositories. (`gh search code` returned `HTTP 429` rate limit during this check; Gate 1 `2026-11-28T20:04Z` already confirmed `0` relevant `gh search code` hits.)
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/1203.5414` (`[v1]`, `[v2]` only), `2605.10941` (`[v1]`), `1301.0862` (`[v1]`).
   - `https://arxiv.org/search/` HTML queries: `'"1203.5414"'` (`0`), `'"clique game" "communication complexity"'` (`0`), `'"Clique problem, cutting plane proofs and communication complexity"'` (`1`: `1203.5414v2` itself).
   - `https://eccc.weizmann.ac.il/search/?q=Jukna+clique+game` (`200`) -> `0` `TR` reports.
5. **Citing Works & Zenodo:**
   - OpenCitations `doi:10.1016/j.ipl.2012.07.003`: `[]` (`0`); Crossref `cited-by`: `0`. Alongside `notes/lit-jukna-h1.md`'s check of Semantic Scholar/OpenAlex's single citer (`arXiv:2605.10941v1` / *ICALP 2026*, which treats binary-encoded random $k$-Clique and explicitly notes unary $k$-Clique tree-like CP remains open, citing `Jukna12` only for the bipartite $O(\log n)$ bound), **0** papers settle $\mathrm{c}(G) \gg \log^2 n$.
   - Zenodo `'"1203.5414"'`, `'"Clique problem, cutting plane proofs"'` -> `0` results.
6. **Web Search:**
   - Queries `'"Clique problem, cutting plane proofs and communication complexity" OR "1203.5414" OR "Research Problem 19.12" "Jukna" ("clique game" OR "cc(G)" OR "log^2 n")'` and `'("clique game" OR "Jukna") "cutting planes" ("Cl(G)" OR "maximum clique" OR "tree-like") ("1203.5414" OR "2605.10941" OR "Apon")'` -> discuss `1203.5414` and the solved bipartite/biclique case (`c_b(G) = O(\log n)`), with zero settlements of the non-bipartite Clique Game `c(G) >> log^2 n`.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Jukna (`arXiv:1203.5414v2` Thm. 1 / *IPL* 2012):** Resolves only the **bipartite/biclique** game ($\mathrm{c}_{\mathrm{b}}(G) = O(\log n)$ for all graphs) and shows $\mathrm{c}(G) = O(\log n)$ in the *relaxed* clique game, explicitly leaving $\mathrm{c}(G) \gg \log^2 n$ for the Clique Game open.
- **de Rezende–Engström–Ghannane–Janett–Riazanov (`arXiv:2605.10941v1`, May 2026 / *ICALP 2026*):** Proves Cutting Planes lower bounds for **binary-encoded** random $k$-Clique, explicitly stating nothing was known even for tree-like CP on $k$-Clique and leaving unary $k$-Clique open.
- **Göös (`TR14-111` / FOCS 2015) & Balodis et al. (`2102.08348` / FOCS 2021):** Separate communication complexity of Yannakakis's 1-bit `CIS(G)` decision game ($\le O(\log^2 n)$ deterministic upper bound), distinct from Jukna's 2-clique nonedge search game (`c(G) = \Omega(n^{1/20})`).
- **Apon (`1301.0862`) & Bonet–Pitassi–Raz / Pudlák / Dash / Jukna–Schnitger:** Treat randomized communication (`GT_n`) or **variable-graph** Clique-Coloring systems, not fixed-graph $\mathrm{Cl}(G)$.

## What Was Not Covered (Coverage Limits)
- Live `gh search code` hit GitHub's rate limit (`HTTP 429` ~244s retry) during this Gate 2 check (mitigated by `gh search repos` `0` hits + Gate 1's `gh search code` `0` relevant hits).
- Unpublished manuscripts or private notes after `2026-11-29T19:56:24Z` are outside scope.
