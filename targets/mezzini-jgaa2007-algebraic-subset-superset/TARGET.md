# Algebraic Superset with Loops and Maximum Algebraic Subset (Mezzini 2007)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:05:40Z`
- **Outcome:** `proved`
- **Source:** Mauro Mezzini, *"Finding a Nonempty Algebraic Subset of an Edge Set in Linear Time"*, *Journal of Graph Algorithms and Applications* (JGAA) **11**(1):239–257, 2007 (§6 *Closing remarks*, p. 255 / PDF p. 17)
- **Owner:** `scout-1`
- **Updated:** `2026-12-27T15:51:18Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00144`
  - `jgaa:paper144`
  - `Zbl 1161.68687`
  - `ISSN 1526-1719`

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper144/2825` (`19` pp., `page_count == pp. 239–257`, `220,004` B, SHA-256 `20476e4ee1e272a89cf8a3548cf71587e3606bc1901254c278894a9f61e93de1`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper144`.
- **Dates:** PDF p. 1 prints `Submitted November 2005; Revised January 2007`; landing metadata gives submitted `2005-11-01`, published `2007-01-01` (age `19.99` yr / `7,300` days as of `2026-12-27`), and OJS modified `2024-03-16`.
- **License discrepancy:** Landing metadata lists `Copyright (c) 2007 Mauro Mezzini` and `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0`); Crossref lists `license: None`; the VoR PDF itself prints no license or copyright footer on p. 1 or p. 19.
- **Errata:** None found on the journal landing page or Crossref (`update-to: None`).
- **Citation & novelty audit:** Crossref and OpenCitations v2 both record **`1`** citing paper (`doi:10.1016/j.tcs.2007.07.004`, F. M. Malvestuto, M. Mezzini & M. Moscarini, *TCS* **385**(1–3):264–285, 2007), which is already cited inside Mezzini (2007) as reference `[19]` ("to appear in Theoretical Computer Science"). All `3` secondary citers of `TCS 2007` are resolved (`Malvestuto PSD 2008` mixed SUM/MAX/MIN auditing, `Niemi et al. 2014` OLAP summarizability, `Baumann 2024` Earth data). Adjacent closed residuals: *TCS* 2007, *PSD* 2008, *DKE* 2014, *EMS* 2024, *TCS* 2006 (`362:140–161`), and *ACM TISSEC* 2006 (`9(1):31–60`). Zero prior resolutions of either §6 open problem were found across zbMATH, arXiv, DataCite, Zenodo, HAL, Figshare, `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`, and web searches.

## Source Definitions & Verbatim Open Problems

Mezzini considers finite undirected graphs $G = (V(G), E(G))$ **without parallel edges where loops may exist** (§2, p. 241). Let $M$ be the binary $|V(G)| \times |E(G)|$ node–edge incidence matrix with $m_{v,e} = 1 \iff v \in e$ (a loop $\{v\}$ has a single entry $1$ in row $v$, giving $a((v,v)) = c_v$, and a link $uv$ gives $a((u,v)) = c_u + c_v$; pp. 240, 243). A subset $A \subseteq E(G)$ is **algebraic** if its characteristic vector $\chi_A$ lies in the real row space of $M$, i.e., there exists $c \in \mathbb{R}^{V(G)}$ such that $\chi_A = \sum_{v \in V(G)} c_v m_v$ (§1, p. 240).

From §6 (*Closing remarks*), p. 255 (PDF p. 17):

> "If the edge set of the graph is algebraic, we can use the same algorithm to find a proper subset of $E(G)$ (if any) that is algebraic and contains a given edge set $F$. In fact if we find an algebraic subset $A$ of $E(G) - F$ then it is not difficult to check that $E(G) - A$ is an algebraic superset of $F$ when $E(G)$ is algebraic. Note that the edge set of every loopless graph is algebraic. At this point it is an open problem how to find an algebraic superset of a given edge set when the graph contains loops. Another open question is that of determining if there exists a polynomial time algorithm to solve the problem of finding a maximum algebraic subset of an edge set."

## Resolution Summary (`PROOF.md`)

1. **Open Problem 1 (Algebraic superset with loops) — Strongly polynomial time via exact 2-SAT:**
   - Every connected component $C$ containing a loop forces any witness $c \in \mathbb{R}^{V(C)}$ to be integral ($c \in \mathbb{Z}^{V(C)}$).
   - Two elementary shrinking maps $\mathrm{sh}, \mathrm{sh}_2 : \mathbb{Z} \to \mathbb{Z}$ reduce feasibility of a proper algebraic superset $F_C \subseteq B_C \subsetneq E_C$ to $c \in \{-1, 0, 1, 2\}^{V(C)}$ (in fact $\{0, 1\}^{V(C)}$ if the omitted edge $e_0$ is a loop or a $(0, 0)$ link, and $\{-1, 0, 1, 2\}^{V(C)}$ if $e_0 = u_0 v_0$ satisfies $\{c_{u_0}, c_{v_0}\} = \{1, -1\}$), while preserving every edge equal to $1$.
   - Encoding $c_v \in \{-1, 0, 1, 2\}$ via three monotone Boolean bits $p_k(v) = [c_v \ge k - 1]$ ($k = 1, 2, 3$) yields an exact $3|V(C)|$-variable, $O(|E_C|)$-clause **2-SAT** instance for each choice of $e_0 \in E_C \setminus F_C$.
   - Combined across components (with Mezzini's linear-time `FIND ALGEBRAIC SUBSET` plus a linear-time whole-set check on loopless components), all four variants are solved (with explicit witnesses) in strongly polynomial time: $O(|V| + |E|)$ for $F \subseteq B \subseteq E$, $O(|V| + |E|^2)$ for $F \subseteq B \subsetneq E$, $O(|V| + |E|^2)$ for $F \subsetneq B \subseteq E$, and $O(|V| + |E|^3)$ for $F \subsetneq B \subsetneq E$.
2. **Open Problem 2 (Maximum algebraic subset of an edge set) — NP-complete and polynomial-factor inapproximable:**
   - `MAX-ALG-SUBSET` is in NP via the linear-time-verifiable certificate $d = 2c \in \mathbb{Z}^V$ with $|d_v| \le 3|V|$.
   - From any simple graph $G_0 = (V_0, E_0)$ ($|V_0| \ge 1$), setting $\Delta = \max_{v \in V_0} \deg_{G_0}(v)$, $L = \Delta + 1$, and $k_v = L - \deg_{G_0}(v) \ge 1$, adding a triangle $(x, y, z)$ and $k_v$ fresh vertices $u_{v,i}$ per $v \in V_0$ with $E \setminus F = \{xy, yz, zx\} \cup \{x u_{v,i}\}$ and $F = E_0 \cup \{v u_{v,i}\}$ builds a simple, loopless, connected graph $G$ whose algebraic subsets $A \subseteq F$ correspond bijectively to independent sets $I \subseteq V_0$ with exact cardinality $|A| = L \cdot |I|$ (and $A_I \subsetneq F$ whenever $E_0 \ne \emptyset$, since some $w \in V_0 \setminus I$ gives $w u_{w,1} \in F \setminus A_I$).
   - Since $|V| \le 2n_0^2$ ($n_0 \ge 3$) and $|E| \le 3n_0^2$ ($n_0 \ge 2$), Zuckerman (2007) rules out polynomial-time $|V|^{1/2 - \varepsilon}$- and $|E|^{1/2 - \varepsilon}$-approximations unless $\mathrm{P} = \mathrm{NP}$.
   - **Corollary (even $F = E(G)$ with loops):** Taking any simple cubic graph $G_0$ and adding a loop at every vertex yields $|A| = 4|S|$ for independent sets $S \subseteq V_0$ (with $A_S \subsetneq E(G)$), proving NP-completeness (Garey–Johnson–Stockmeyer 1976) and APX-hardness (Alimonti–Kann 2000) even when $F = E(G)$ on looped graphs of maximum degree $4$ (including loops).

## Scope Notes

- On loopless graphs with $F = E(G)$, the entire edge set $E(G)$ is itself algebraic ($c_v = 1/2$), so only proper subsets $A \subsetneq E(G)$ are non-trivial there.
- The OP1 algorithm handles arbitrary $F \subseteq E(G)$, including $F = \emptyset$, $F = E(G)$, isolated vertices, and disconnected mixes of loopless and looped components.

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/mezzini-jgaa2007-algebraic-subset-superset/verify.py` (exit `0`, runtime `0.852s`, pure arbitrary-precision integers).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
MEZZINI07_VERIFY_OK op1_hit12=[-1, 0, 2, 1, 2] op1_300x4_sat={'nonstrict': 240, 'proper': 184, 'strict_nonproper': 183, 'strict': 130} op2_exact=K1=1,K2=2,P3=6,C3=3,P4=6,C4=6,C5=6,K4=4,diamond=8,K13=12,disconnected=9 cubic_k4=4 cubic_k33=12 ALL_CHECKS_PASSED
```

Static keyword-hit disclosure for `verify.py`: `{'float': 1, 'complex': 1, 'random': 1, 'eval': 3, 'exec': 3, 'compile': 2, 'subprocess': 1, 'socket': 1, 'urllib': 1, 'http': 1, 'open': 2, 'pow': 3, 'sqrt': 1, 'import': 2}` — every hit belongs to `ast_self_audit`'s own blocklist/check logic (plus the two top-level `import ast` / `import sys` statements).

## Disclaimer

All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.
