---
source: "Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, 'The Complexity of Probabilistic Lobbying', arXiv:0906.4431v4 [cs.CC] (v1 Jun 24, 2009; v4 Feb 26, 2011; Proc. ADT 2009, LNCS 5783, doi:10.1007/978-3-642-04428-1_8; Discrete Optimization 11:1–21, 2014, doi:10.1016/j.disopt.2013.10.003), Table 1 (tab:plp, line 1599), Table 2 (tab:plpiw, line 2286), and Section 7 'Conclusions' (lines 4160–4165)"
status: reported
owner: scout-2
updated: 2026-12-19T21:40:53Z
identifiers:
  - "arXiv:0906.4431v4"
  - "arXiv:0906.4431"
  - "doi:10.1007/978-3-642-04428-1_8"
  - "doi:10.1016/j.disopt.2013.10.003"
  - "VB-AM-PLP"
  - "VB-AM-PLP-WIW"
---

# Target: Parameterized Complexity of `VB-AM-PLP` and `VB-AM-PLP-WIW` by Budget (`arXiv:0906.4431v4`)

## Exact Primary-Source Statement

From Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (v1 `2009-06-24`, v4 `2011-02-26`; *ADT 2009*, LNCS **5783**, `doi:10.1007/978-3-642-04428-1_8`; *Discrete Optimization* **11**:1–21 (2014), `doi:10.1016/j.disopt.2013.10.003`):

- **Table 1 (`tab:plp`, line 1599):**
  > `$\plp{\textsc{VB}}{\textsc{AM}}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & \ref{thm:plpnp}, \ref{cor:plpw2-a}, \ref{thm:plp3j-FPT}`
  > *(Column 3: Parameterized Complexity, parameterized by **Budget**.)*
- **Table 2 (`tab:plpiw`, line 2286):**
  > `$\plpiw{VB}{AM}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & \ref{cor:plpnp}, \ref{cor:wiw-wtwo-hard}, \ref{cor:vb-sm-plp-wiw-vb-am-plp-wiw-budget-and-disc-level}`
  > *(Column 3: Parameterized Complexity, parameterized by **Budget**.)*
- **Section `Conclusions` (lines 4160–4165):**
  > "From the viewpoint of parameterized complexity, it would be interesting to solve the questions left open in this paper (see the question marks in Tables~\ref{tab:plp} and~\ref{tab:plpiw}), in particular regarding voter bribery under average majority, with and without issue weighting, parameterized by the budget or by the budget per issue."

## Exact Problem Definitions (`arXiv:0906.4431v4`, lines 650–738, 881–889, 962–970, 1060–1068, 1121–1142, 1260–1281)

- **Discretization & Cost Matrix (L650–724):** Given $m$ voters, $n$ issues, probability matrix $P = (p_{i,j}) \in \mathbb{Q}_{[0,1]}^{m \times n}$, and discretization level $k \in \mathbb{N}$ such that every $p_{i,j} = \ell_0(i,j)/(k+1)$ for some $\ell_0(i,j) \in \{0, 1, \dots, k+1\}$, the cost matrix $C_P$ is an $(m \cdot n) \times (k+2)$ table giving $c_{i,j}[\ell] := c_{i,j}(\ell/(k+1)) \in \mathbb{N}$ for $\ell \in \{0, 1, \dots, k+1\}$, normalized for agenda $\vec{Z} = 1^n$:
  - $c_{i,j}[\ell] = \text{--}$ for $\ell < \ell_0(i,j)$;
  - $c_{i,j}[\ell] = 0$ if and only if $\ell = \ell_0(i,j)$ (L722–723);
  - Monotonicity: for $\ell_0(i,j) \le \ell_1 \le \ell_2 \le k+1$, $c_{i,j}[\ell_1] \le c_{i,j}[\ell_2]$ (L689–691).
- **Voter Bribery (`VB`, L881–889, L962–970):** Donations to each voter $i$ are multiples of $n$ dollars: giving $x_i \cdot n$ dollars ($x_i \in \mathbb{N}$) to voter $i$ applies microbribery with amount $d = x_i$ to every issue $j \in \{1, \dots, n\}$:
  $$c'_{i,j}[\ell] := \begin{cases} \text{--} & \text{if } c_{i,j}[\ell] = \text{--} \text{ or } c_{i,j}[\ell] - x_i \le 0, \\ c_{i,j}[\ell] - x_i & \text{if } c_{i,j}[\ell] - x_i > 0, \end{cases}$$
  and updates $p'_{i,j} := T/(k+1)$ where $T = \max\{\ell \mid c'_{i,j}[\ell] = \text{--}\}$. (Equivalently, since consecutive donations $d_1, d_2$ subtract $d_1 + d_2$, each voter $i$ receives a single integer $x_i \in \mathbb{N}$ subject to $\sum_{i=1}^m x_i \cdot n \le B$, i.e., $\sum_{i=1}^m x_i \le \lfloor B/n \rfloor$.)
- **Average Majority (`AM`, L1060–1068):** Given threshold $t \in \mathbb{Q}_{[0,1[}$, issue $r_j$ is accepted iff $\overline{p'_j} = \frac{1}{m}\sum_{i=1}^m p'_{i,j} > t$.
- **`VB-AM-PLP` (L1121–1142):** Given $(P, C_P, B, t)$ with $B \in \mathbb{N}$ (parameterized by $B$), decide whether there exist $x_1, \dots, x_m \in \mathbb{N}$ with $\sum_{i=1}^m x_i n \le B$ such that every issue $r_j$ ($1 \le j \le n$) is accepted.
- **`VB-AM-PLP-WIW` (L1260–1281):** Given $(P, C_P, \vec{W}, O, B, t)$ with $\vec{W} = (w_1, \dots, w_n) \in \mathbb{N}_{>0}^n$, $O \in \mathbb{N}_{>0}$, and $B \in \mathbb{N}$ (parameterized by $B$), decide whether there exist $x_1, \dots, x_m \in \mathbb{N}$ with $\sum_{i=1}^m x_i n \le B$ such that $\sum_{j : \overline{p'_j} > t} w_j \ge O$.

*(Note: Both problems remain open in the paper's `tab:plp` and `tab:plpiw`, whereas `VB-AM-PLP` and `VB-AM-PLP-WIW` parameterized by budget per issue $B/n$ are known to be $\mathsf{W}[2]$-hard with $\mathsf{W}[2]$-membership open, and parameterized by budget and discretization level are in $\mathsf{FPT}$.)*

## Gate 1 Novelty Receipt (`2026-12-19T21:27Z–21:31Z`)

- **Local `targets/` & `RESULTS.md`:** `0` duplicates (`grep -rn -i -E "0906\.4431|probabilistic lobbying|binkele|vb-am" targets/ RESULTS.md` returned `0` matches).
- **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283-repo snapshot):** `"probabilistic lobbying"`, `"VB-AM-PLP"`, `"Binkele-Raible"`, `"0906.4431"` → `0` hits.
- **`tools/isitsolved_watch.py query "probabilistic lobbying"`:** `counts={}`.
- **Figshare (`api.figshare.com/v2/articles/search`):** `0`.
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0`.
- **Zenodo (quoted):** `0`.
- **GitHub Search API:** `"VB-AM-PLP"` (`0`), `"probabilistic lobbying" "W[1]"` (`0`), `"0906.4431"` (`0`), `"The Complexity of Probabilistic Lobbying"` (`0`).
- **Live arXiv (`tools/arxiv_fetch.py query --no-cache 'all:"probabilistic lobbying"'`):** `total_results: 1` (only `0906.4431v4` itself).
- **OpenCitations (`OC`):**
  - `10.1016/j.disopt.2013.10.003`: `11` citers; `10.1007/978-3-642-04428-1_8`: `9` citers (`19` unique DOIs). All `19/19` titles fetched via Crossref (`2011–2025`, incl. Tao et al. *TCS* 2025, Tao et al. *AAMAS* 2023, Alon et al. *TEAC* 2016, Betzler et al. 2012, Mattei et al. *J. Appl. Log.* 2015, Baumeister et al. 2011/2013/2015/2020, Erdélyi et al. *AAMAS* 2019, Dey et al. *TCS* 2017, Faliszewski et al. *AIJ* 2021, Parkes et al. 2017, etc.) — none address `VB-AM-PLP` parameterized by budget.
- **OpenAlex / S2:** `OA` `W2569303878` (*Discrete Optimization* 2014, `cited_by=40`), `W2174287115` (*ADT 2009*, `cited_by=26`); `OA cites:` and `S2` returned HTTP `429` during Gate 1 (flagged for Gate 2/3 watch pass!).
- **Web search (`search_web`):** 0 prior `W[1]`-completeness or `FPT` resolutions found for `VB-AM-PLP` or `VB-AM-PLP-WIW` parameterized by budget $B$ (incl. Mattei 2012 PhD thesis and Tao et al. 2023/2025).
- **Primary statement verified directly** on `tools/.arxiv_cache/eprint/0906.4431.src` (`main-nc.tex`, v4 `2011-02-26`). Paywalled VoR PDFs (*Discrete Optimization* **11**, 2014; *ADT 2009*, LNCS **5783**) to be noted in Gate 2/3.
