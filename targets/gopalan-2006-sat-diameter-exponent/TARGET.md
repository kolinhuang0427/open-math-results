---
source: Parikshit Gopalan, Phokion G. Kolaitis, Elitza Maneva, and Christos H. Papadimitriou, "The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies", arXiv:cs/0609072v2 [cs.CC] (extended abstract in ICALP 2006, DOI:10.1007/11786986_31; journal version in SIAM Journal on Computing 38(6), 2009, pp. 2330–2366, DOI:10.1137/07070440X), Section 5 ("Discussion and Open Problems", `\label{sec:disc}`, `jsiam.tex` lines 2237–2281, conjecture at lines 2266–2267), building on Section 2 (`thm:diam`, lines 643–651) and Section 3 (`lem:red`, `cor:red`, `lem:expr`, `lem:longpath`, lines 831–940 & 1590–1640).
status: reported
owner: scout-9
updated: 2026-11-29T22:36:00Z
identifiers: arXiv:cs/0609072, doi:10.1007/11786986_31, doi:10.1137/07070440x, GKMP09, SAT-reconfiguration-diameter, not-tight-diameter
---

# Linear-Clause 3-CNF Construction & $2^{\Omega(n)}$ Diameter for All Non-Tight Sets (Gopalan–Kolaitis–Maneva–Papadimitriou 2006/2009)

## Verbatim Open Conjecture Statement (`cs/0609072v2`, `jsiam.tex`, §5, L2266–2267)

> We conjecture that when ${\cal S}$ is not tight, one can improve the diameter bound from $2^{\Omega(\sqrt{n})}$ to $2^{\Omega(n)}$.

Supporting primary-source definitions & theorems (`cs/0609072v2`, `jsiam.tex`):
- **$\mathrm{CNF}(\mathcal{S})$-formula (`§2`, L348–355):** *"Let ${\cal S}$ be a finite set of logical relations. A $\mathrm{CNF}({\cal S})$-formula over a set of variables $V=\{x_1,\dots,x_n\}$ is a finite conjunction $C_1\land\dots\land C_n$ of clauses built using relations from ${\cal S}$, variables from $V$, and the constants $0$ and $1$..."*
- **Solution graph $G(\varphi)$ & Diameter (`§2`, L495–501, L638–641):** Vertices of $G(\varphi)$ are satisfying assignments of $\varphi$, adjacent iff Hamming distance is $1$; diameter of $G(\varphi)$ is the maximum shortest-path diameter among its connected components.
- **Theorem `\ref{thm:diam}` (`§2`, L644–651):** *"If ${\cal S}$ is tight, then for every $\mathrm{CNF}({\cal S})$-formula $\varphi$, the diameter of $G(\varphi)$ is linear in the number of variables of $\varphi$; otherwise, there are $\mathrm{CNF}({\cal S})$-formulas $\varphi$ such that the diameter of $G(\varphi)$ is exponential in the number of variables of $\varphi$."* (Specifically proven in Table L664–665 as $2^{\Omega(\sqrt{n})}$ via Lemma `\ref{lem:longpath}` with $O(n^2)$ clauses and Corollary `\ref{cor:red}`.)
- **Corollary `\ref{cor:red}`(2) (`§3`, L894–898):** *"Given a $\mathrm{CNF}({\cal S}')$-formula $\psi(\mathbf{x})$ with $m$ clauses, one can efficiently construct a $\mathrm{CNF}({\cal S})$-formula $\varphi(\mathbf{x},\mathbf{y})$ such that the length of $\mathbf{y}$ is $O(m)$ and the diameter of the solution space does not decrease."*

## Resolution Summary
Proved **YES** unconditionally (`PROOF.md`). For every integer $K \ge 2$, we exhibit an explicit $3$-CNF formula $\psi_{2K}(\mathbf{x}, \mathbf{z})$ on $N_K = 3K - 2$ variables with $m_K = 7K - 11$ clauses ($K \ge 3$; $m_2 = 4$) and **distinct variables in every clause**, whose solution graph $G(\psi_{2K})$ is connected and has diameter $\ge 2^{K+1} - 2 \ge 2^{(N_K+2)/3}$. Combining this linear-clause construction with Gopalan et al.'s `Lemma \ref{lem:expr}` and `Corollary \ref{cor:red}(2)` yields $\mathrm{CNF}(\mathcal{S})$-formulas on $N'_K = O_{\mathcal{S}}(K)$ variables of diameter $2^{\Omega_{\mathcal{S}}(N'_K)}$ for every non-tight finite set $\mathcal{S}$.

## Gate 1 Novelty Receipt
- Checked `ls targets/`: no prior `gopalan*` or `0609072` targets (`schwerdtfeger-1403.6165-noconstants-connectivity` addresses only no-constants `Conn_{ni}` complexity trichotomy, not the $2^{\Omega(\sqrt{n})} \to 2^{\Omega(n)}$ diameter conjecture).
- Checked `tools/novelty_grep.py "0609072" "1403.6165" "1510.06700"` and `tools/isitsolved_watch.py query "reconfiguration"` / `"Gopalan"`: 0 settlements.
- Checked `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (Schwerdtfeger 2015 dissertation): Table `L991` still records only $2^{\Omega(\sqrt{n})}$.
- Checked OpenAlex `W1976090101` (`cited_by_count: 191`) and Semantic Scholar citations (`150` top records 2007–2026) of `DOI:10.1137/07070440x`, inspecting `1404.3801`, `1805.04055`, `2401.00474`, `2508.00276`, `2511.22914`, `2608.19569`, and web search: no prior $O(n)$-clause 3-CNF exponential-diameter construction or resolution of §5 (`L2266–2267`) found.
