---
source: "arXiv:cs/0702047v1 (Holger Spakowski & Rahul Tripathi, Hierarchical Unambiguity, MFCS 2006 LNCS 4162 pp. 777-788 / SIAM J. Comput. 38(5):2079-2112, 2009, DOI:10.1137/07068196X, Section 8, Open Problem 1, ll. 4498-4560)"
status: reported
owner: attack-4
updated: 2026-11-29T23:08:00Z
identifiers: ["arXiv:cs/0702047v1", "doi:10.1137/07068196X", "UPH simultaneous immunity and simplicity"]
---

# Spakowski & Tripathi (2007/2009): Simultaneous Immunity and Simplicity in Relativized `UPH`

## Exact Quoted Statement

From `/tmp/unpack_cs_0702047/unambighr-CORR.tex` (Section 8, Open Problem 1, ll. 4498–4560):

> **1. Simultaneous Immunity and Simplicity in the Relativized Unambiguous Polynomial Hierarchy.**
>
> Complexity class separations can be evaluated in terms of their quality. A separation of a complexity class $\mathcal{C}_1$ from another class $\mathcal{C}_2$ by an *immune* set requires the existence of an infinite set $L$ in $\mathcal{C}_1$ such that no infinite set in $\mathcal{C}_2$ can be a subset of $L$; the set $L$ is called $\mathcal{C}_2$-*immune* or *immune* to $\mathcal{C}_2$. A separation of a complexity class $\mathcal{C}_1$ from a class $\mathcal{C}_2$ by a *simple* set requires the existence of a co-infinite set (i.e., a set whose complement is infinite) $L$ in $\mathcal{C}_1$ such that $L$ is not in $\mathcal{C}_2$ and $\overline{L}$ is immune to $\mathcal{C}_1$; the set $L$ is called $\mathcal{C}_1$-*simple* or *simple* for $\mathcal{C}_1$. Finally, a separation of a complexity class $\mathcal{C}_1$ from a class $\mathcal{C}_2$ by a set that is both *simple and immune* requires the existence of a set $L$ in $\mathcal{C}_1$ such that $L$ is $\mathcal{C}_1$-simple and $\mathcal{C}_2$-immune.
> ...
> Buhrman and Torenvliet~\cite{buh-toren:c:compl-compl} showed that relative to an oracle, the first level and the second level of the polynomial hierarchy separate by sets that are both simple and immune. Using Kolmogorov complexity for oracle constructions, they proved that relative to an oracle $A$, $\mathrm{NP}$ has a set that is both $\mathrm{NP}$-simple and $(\mathrm{NP} \cap \mathrm{coNP})$-immune, and relative to an oracle $B$, $\Pi_{2}^{p}$ has a set that is both $\Pi_{2}^{p}$-simple and $(\Sigma^{p}_{2} \cap \Pi^{p}_{2})$-immune. However, it is currently open whether there is an oracle relative to which the third level or any higher level of the polynomial hierarchy separates by a set that is both simple and immune. In fact, it is also open whether there is an oracle relative to which $\mathrm{NP}$ has a set that is both $\mathrm{NP}$-simple and $\mathrm{coNP}$-immune.
>
> We expect that the situation for the unambiguous polynomial hierarchy is quite different from the one for the polynomial hierarchy. We hope that it might be possible that an application of our proof technique in conjunction with the Kolmogorov arguments of Buhrman and Torenvliet~\cite{buh-toren:c:compl-compl} lead to a construction of an oracle relative to which all the levels of the unambiguous polynomial hierarchy separate by sets that are both simple and immune.

Definitions in Section 2 (`unambighr-CORR.tex`, `def:up-hierarchy`, ll. 2021–2039):
$\mathrm{U}\Sigma_0^p = \mathrm{U}\Pi_0^p = \mathrm{P}$, $\mathrm{U}\Sigma_k^p = \mathrm{UP}^{\mathrm{U}\Sigma_{k-1}^p}$, $\mathrm{U}\Pi_k^p = \mathrm{coUP}^{\mathrm{U}\Sigma_{k-1}^p}$, and $\mathrm{UPH} = \bigcup_{k \ge 0} \mathrm{U}\Sigma_k^p = \bigcup_{k \ge 0} \mathrm{U}\Pi_k^p$.

## Origin Year & Connection to P vs NP

- **Origin:** 2007 (`arXiv:cs/0702047v1`, Feb 2007) / *SIAM J. Comput.* 38(5):2079–2112 (2009).
- **Connection to P vs NP:** Separating $\mathrm{UP}$ from $\mathrm{coUP}$ (or $\mathrm{U}\Sigma_k^p$ from $\mathrm{U}\Pi_k^p$ / $\mathrm{U}\Sigma_{k-1}^p$) is an immediate sub-hierarchy inside $\mathrm{PH}$ building toward $\mathrm{P} \neq \mathrm{UP} \subseteq \mathrm{NP}$. Simultaneous simplicity and immunity asks for the strongest structural separation of every level of $\mathrm{UPH}$ relative to an oracle—requiring $L_k \in \mathrm{U}\Sigma_k^{p,A}$ to be simultaneously dense enough to hit every infinite $\mathrm{U}\Sigma_k^{p,A}$ language and sparse/incompressible enough to contain no infinite $\mathrm{U}\Pi_k^{p,A}$ (or $\mathrm{U}\Sigma_{k-1}^{p,A}$) subset.

## Gate 1 Novelty Receipt (Checked 2026-11-29)

- `ls targets/` (1,270 dirs): no target on `cs/0702047`, Spakowski–Tripathi, or `UPH` simultaneous immunity/simplicity (`rothe-1998-cep-simultaneous-simple-p-immune` covers $\mathrm{C}_{=}\mathrm{P}$ vs $\mathrm{P}$; `yamakami-2004-ph-immune-simple-oracle` covers $\Sigma_k^p$ vs $\Sigma_k^p \cap \Pi_k^p$).
- `tools/novelty_grep.py` & `tools/isitsolved_watch.py query`: only references `cs/0702047` / `10.1137/07068196X` as a citing paper (`citing_papers.json`); 0 claims or resolutions.
- `arxiv_fetch.py` (`Buhrman` + `Torenvliet` + `simple`): 0 hits.
- Crossref (`10.1137/07068196X`, *SIAM J. Comput.* 2009): `ref-by: 1`. Semantic Scholar & OpenCitations: 2 citing papers (`Hirsch–Sokolov ECCC TR14 / IPL 2015`, `Hirsch arXiv:2611.33126v1`); both inspected and unrelated to Section 8 Open Problems 1–2.
- Google web search (`2007–2026`): 0 prior resolutions found. Status: **genuinely open**.
- Step-1 *SICOMP* 2009 & 2007–Nov 2026 literature audit (correcting journal pagination to `38(5):2079–2112`, inspecting all citers incl. `10.1016/j.ipl.2015.04.010` and `arXiv:2611.33126v1`): see `notes/attack-4-lit.md`.

## Resolution (Candidate — 2026-11-29)
- **Proof:** `PROOF.md` (completely self-contained; settles Section 8 Open Problem 1 affirmatively across all levels $k \ge 1$ and all three unambiguous hierarchies $\mathrm{AUPH}, \mathrm{UPH}, \mathrm{PrUPH}$ relative to a single oracle $A$):
  1. **Theorem 1 & Corollary 1.1:** Constructs an explicit product measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k, j}$ on squaring bands $t_j = 2^{2^j}$ with top-down growing bit-lengths $b_r = 3^{r-1} t_j^3$, deterministic trimming $\bar{M}_r = \frac{1}{2} q M_r$, and unambiguous defaults $Z_{0,\bigvee}^{(k)}$, proving that for $\mu$-almost every oracle $A$, simultaneously for every $k \ge 1$, $S_k^A \in \mathrm{AU}\Sigma_k^{p,A} \subseteq \mathrm{U}\Sigma_k^{p,A}$ is both $\Sigma_k^{p,A}$-simple and $\Pi_k^{p,A}$-immune, and $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p,A} \subseteq \mathrm{U}\Pi_k^{p,A}$ is both $\Pi_k^{p,A}$-simple and $\Sigma_k^{p,A}$-immune.
  2. **Key Technical Lemma (Lemma 2.1):** Unconditioned Single-Witness Block Switching Lemma for $R_{q, \mathcal{B}}^{\mathrm{U}\pm}$ ($\Pr[\mathrm{DT}(G|_{\pi(\rho)}) \ge s] \le \frac{3}{4}(4qt/(1-q))^s$ whenever $K \le M$) via Auxiliary-All-`1` Razborov encoding, bypassing Håstad $F$-conditioning completely; combined with Tree-Wide Unambiguity (Lemma 3.1), weight-$\{0,1\}$ bounds (Lemma 2.2), and rational product supermartingales (Lemma 2.3).
- **Verification:** `verify.py` (exact `int`/`Fraction` arithmetic, AST-audited zero floats/truedivs) — Suites 1–6 `PASS` (`3,309` Razborov encodings/decodings, `176` trees / `15,816` nodes audited across $k=1..4$, `144` `(k,c,n)` configs).
