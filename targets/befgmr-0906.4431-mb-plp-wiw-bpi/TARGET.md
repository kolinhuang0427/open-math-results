---
source: "Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, 'The Complexity of Probabilistic Lobbying', arXiv:0906.4431v4 [cs.CC] (v1 Jun 24, 2009; v4 Feb 26, 2011; Proc. ADT 2009, LNCS 5783, doi:10.1007/978-3-642-04428-1_8; Discrete Optimization 11:1–21, 2014, doi:10.1016/j.disopt.2013.10.003), Table 2 (tab:plpiw, lines 2274 & 2276) and Section 7 'Conclusions' (lines 4170–4183)"
status: reported
owner: scout-2
updated: 2026-12-19T21:44:30Z
identifiers:
  - "arXiv:0906.4431v4"
  - "arXiv:0906.4431"
  - "doi:10.1007/978-3-642-04428-1_8"
  - "doi:10.1016/j.disopt.2013.10.003"
  - "MB-SM-PLP-WIW"
  - "MB-AM-PLP-WIW"
---

# Target: Parameterized Complexity of `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` by Budget per Issue (`arXiv:0906.4431v4`)

## Exact Primary-Source Statement

From Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (v1 `2009-06-24`, v4 `2011-02-26`; *ADT 2009*, LNCS **5783**, `doi:10.1007/978-3-642-04428-1_8`; *Discrete Optimization* **11**:1–21 (2014), `doi:10.1016/j.disopt.2013.10.003`):

- **Table 2 (`tab:plpiw`, lines 2274 & 2276):**
  > `$\plpiw{MB}{SM}$ & $\np$-complete & $\FPT$ & ?& $(\FPT)$ & \ref{thm:plpiw-11-12-21-22-is-np-hard}, \ref{thm-issueweighted-FPT}`
  > `$\plpiw{MB}{AM}$ & $\np$-complete & $\FPT$ & ?& $(\FPT)$ & \ref{thm:plpiw-11-12-21-22-is-np-hard}, \ref{thm-issueweighted-FPT}`
  > *(Column 4: Parameterized Complexity, parameterized by **Budget per Issue** $\nicefrac{B}{n}$.)*
- **Section `Conclusions` (lines 4170–4183):**
  > "The parameterized complexity of the problems involving microbribery with issue weighting, under either strict majority or average majority, parameterized by the budget per issue, is an open issue as well (again, see Table~\ref{tab:plpiw}). In fact, we did not see how to put these problems in any level of the W-hierarchy. Problems that involve numbers seem to have a particular flavor that makes them hard to tackle with these techniques~\cite{fel-gas-ros:c:parameterizing-by-the-number-of-numbers}, but we suggest this as the subject of further studies."

## Exact Problem Definitions (`arXiv:0906.4431v4`, lines 650–738, 860–889, 1047–1068, 1260–1281, 2491, 2628, 2714, 2868)

- **Discretization & Cost Matrix (L650–724):** $m$ voters, $n$ issues, discretization level $k \in \mathbb{N}$ (denominator $k+1$), probability matrix $P = (p_{i,j})$ with $p_{i,j} = \ell_0(i,j)/(k+1)$, and $(m \cdot n) \times (k+2)$ normalized cost matrix $C_P$ for agenda $\vec{Z} = 1^n$ ($c_{i,j}[\ell] = \text{--}$ for $\ell < \ell_0(i,j)$, $c_{i,j}[\ell] = 0 \iff \ell = \ell_0(i,j)$, monotone nondecreasing for $\ell \ge \ell_0(i,j)$).
- **Microbribery (`MB`, L860–889):** The Lobby assigns an integer amount $d_{i,j} \in \mathbb{N}$ independently to each voter-issue pair $(i, j)$ subject to $\sum_{i=1}^m \sum_{j=1}^n d_{i,j} \le B$. For each $(i, j)$, every entry $c_{i,j}[\ell]$ that is `--` or satisfies $c_{i,j}[\ell] - d_{i,j} \le 0$ becomes `--`, and $p'_{i,j} := T/(k+1)$ where $T = \max\{\ell \in \{0, \dots, k+1\} \mid c'_{i,j}[\ell] = \text{--}\}$.
- **Strict Majority (`SM`, L1047–1057):** Issue $r_j$ passes iff $|\{i \in [m] : p'_{i,j} > t\}| > m/2$ (i.e., $\ge \lfloor m/2 \rfloor + 1 = \lceil (m+1)/2 \rceil$ voters).
- **Average Majority (`AM`, L1060–1068):** Issue $r_j$ passes iff $\overline{p'_j} = \frac{1}{m}\sum_{i=1}^m p'_{i,j} > t$.
- **`MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` (L1260–1281):** Given $(P, C_P, \vec{W}, O, B, t)$ with $\vec{W} = (w_1, \dots, w_n) \in \mathbb{N}_{>0}^n$, $O \in \mathbb{N}_{>0}$, $B \in \mathbb{N}$, and $t \in \mathbb{Q}_{[0,1[}$, decide whether there exist $d_{i,j} \in \mathbb{N}$ with $\sum_{i,j} d_{i,j} \le B$ such that $\sum_{j : r_j \text{ passes}} w_j \ge O$.
- **Parameter "budget per issue" (L2491, L2628, L2714, L2868):** $\nicefrac{B}{n}$ (whether taken as exact $\kappa = B/n \in \mathbb{Q}_{\ge 0}$, $\kappa = \lfloor B/n \rfloor \in \mathbb{N}$, or $\kappa = \lceil B/n \rceil \in \mathbb{N}$).

## Gate 1 Novelty Receipt (`2026-12-19T21:27Z–21:34Z`)

- Shared primary source `arXiv:0906.4431v4` with sibling target `targets/befgmr-0906.4431-vb-am-plp-budget/`:
  - `targets/` & `RESULTS.md`: `0` duplicates for `0906.4431` / `MB-SM-PLP-WIW` / `MB-AM-PLP-WIW`.
  - `tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283-repo snapshot): `0` hits for `"MB-SM-PLP-WIW"`, `"MB-AM-PLP-WIW"`, `"microbribery with issue weighting"`, `"probabilistic lobbying"`, `"Binkele-Raible"`, `"0906.4431"`.
  - `tools/isitsolved_watch.py query "probabilistic lobbying"`: `counts={}`.
  - Figshare (`0`), HexagonMath (`0`), Zenodo (`0`), GH Search (`0`), live arXiv `--no-cache 'all:"probabilistic lobbying"'` (`total_results: 1`, only `0906.4431v4`).
  - `OC` (`10.1016/j.disopt.2013.10.003`: `11`; `10.1007/978-3-642-04428-1_8`: `9`; `19` unique DOIs, all `19/19` titles checked via Crossref, `0` hits).
  - `OA cites:` (`W2569303878` `cited_by=40`, `W2174287115` `cited_by=26`) and `S2` returned HTTP `429` (flagged for Gate 2/3 watch pass!).
  - `search_web`: `0` prior statements resolving `MB-SM-PLP-WIW` or `MB-AM-PLP-WIW` parameterized by budget per issue as `FPT` (paywalled VoR PDFs *Discrete Optimization* **11**, 2014 and *ADT 2009* LNCS **5783** to be checked/disclosed in Gate 2/3).
