---
source: "Xiaoxue Piao and Kai Salomaa, \"Operational State Complexity of Deterministic Unranked Tree Automata\", arXiv:1008.1657v1 (DCFS 2010, EPTCS 31, pp. 149–158, doi:10.4204/EPTCS.31.17), §3.2 Lemma 3.1 and Open problem 1 (pp. 152–153)"
status: reported
owner: scout-2
started: "2026-12-20T23:11:53Z"
updated: "2026-12-20T23:37:13Z"
identifiers:
  - "arXiv:1008.1657"
  - "doi:10.4204/EPTCS.31.17"
---

# `piao-salomaa-1008.1657-wdta-horiz-tight`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/pdf/1008.1657.pdf` (pp. 152–153; matching `tools/.arxiv_cache/eprint/1008.1657.src`, `oc.tex` L668–693 and L719–728), **§3.2 Weakly deterministic automata**:

> **Lemma 3.1** Given two WDTAs $A_i = (Q_i, \Sigma, \delta_i, F_i)$, $i = 1, 2$, each horizontal language $\delta_i(q, \sigma)$ is represented by a DFA $D_{q,\sigma}^{A_i} = (C_{q,\sigma}^i, Q_i \cup \Sigma, \gamma_{q,\sigma}^i, c_{q,\sigma,0}^i, E_{q,\sigma}^i)$.
>
> The language $L(A_1) \cup L(A_2)$ can be recognized by a WDTA $B_\cup$ with
> $$\mathrm{size}(B_\cup) \le \Big[\, (|Q_1|+1)\times(|Q_2|+1)-1 \,;\, |\Sigma|\times\Big(\sum_{q\in Q_1,p\in Q_2} |D_{q,\sigma}^{A_1}|\times|D_{p,\sigma}^{A_2}| + \sum_{q\in Q_1} |D_{q,\sigma}^{A_1}|\times\prod_{p\in Q_2} |D_{p,\sigma}^{A_2}| + \sum_{p\in Q_2} |D_{p,\sigma}^{A_2}|\times\prod_{q\in Q_1} |D_{q,\sigma}^{A_1}|\Big)\,\Big].$$
>
> The language $L(A_1) \cap L(A_2)$ can be recognized by a WDTA $B_\cap$ with
> $$\mathrm{size}(B_\cap) \le \Big[\, |Q_1|\times|Q_2| \,;\, |\Sigma|\times\sum_{q\in Q_1,p\in Q_2} |D_{q,\sigma}^{A_1}|\times|D_{p,\sigma}^{A_2}|\,\Big].$$
>
> **Open problem 1** Are the upper bounds for the numbers of horizontal states given in Lemma 3.1 tight?
>
> In the case of WDTAs we do not have a general method to establish lower bounds on the number of the horizontal states. It remains an open question to give (reasonably) tight lower bounds on the number of horizontal states needed to recognize the union or intersection of tree languages recognized by two WDTA's.

*(Notation note: in Lemma 3.1, $|\Sigma|\times(\cdots_\sigma)$ is the authors' shorthand for summing over $\sigma \in \Sigma$, matching Theorem 3.1; our disproof holds per symbol $\sigma \in \Sigma$ individually, hence under both $\sum_{\sigma\in\Sigma}$ and $|\Sigma|\cdot\max_\sigma$.)*

## Answer

**NO.** The union horizontal-state upper bound in Lemma 3.1 is **not tight** — neither exactly nor asymptotically:

1. **Complete DFAs (the standard model of Lemma 3.1):** By pairwise disjointness of $\{\delta_i(x,\sigma)\}_{x\in Q_i}$, no reachable tuple in the product $\prod_{p\in Q_2} C^2_{p,\sigma}$ can have two or more accepting components. This yields an explicit complete WDTA $B_\cup$ recognizing $L(A_1)\cup L(A_2)$ that strictly beats Lemma 3.1's union horizontal upper bound for **every** pair of WDTAs with $|Q_1|=m \ge 3$, $|Q_2|=n \ge 3$, and all horizontal DFA sizes $d^1_{q,\sigma}, d^2_{p,\sigma} \ge 2$ — even including the dedicated sentinel states for $(x,\mathrm{dead})$ and $(\mathrm{dead},y)$ omitted from Lemma 3.1's proof — saving at least $\frac{7}{3}mn > 0$ states per symbol $\sigma$. Asymptotically, when $m=n$ and all $d^i_{x,\sigma}=d \ge 2$ are fixed, our bound is $\Theta(n^2 (d-1)^{n-1})$ per symbol versus Lemma 3.1's $\Theta(n d^{n+1})$ (an **exponential** gap; e.g., $\Theta(n^2)$ vs $\Theta(n 2^n)$ at $d=2$). Even when $d=n \to \infty$, the ratio is $\le \frac{2}{e} + o(1) < 0.74$. We also give an explicit non-vacuous witness family of minimal complete WDTAs attaining all $m,n \ge 3$ and $d \ge 2$.
2. **Incomplete DFAs:** If horizontal DFAs omit their dead state, Lemma 3.1's union bound does not even hold ($m=n=1$, $|D^1|=1$, $|D^2|=2$ gives $L_1\setminus L_2 = \{b\}^*\setminus\{b\}$, requiring $3 > 1\cdot 2 = 2$ states).

*(The follow-on question of tight lower bounds for union and intersection remains open; see `PROOF.md` §5 for a brief remark on the intersection product construction.)*

## Gate 1 Novelty Receipt (`2026-12-20T23:11Z–23:17Z`)

- Local repo & `targets/` grep (`1008.1657`, `unranked tree`): 0 collisions.
- `tools/novelty_grep.py "1008.1657" "horizontal states" "weakly deterministic" "WDTA"`: 0 lines across 0/254 files.
- `tools/isitsolved_watch.py query "1008.1657"` and `"WDTA"`: `{}`.
- Semantic Scholar citations of `ARXIV:1008.1657` (6 total): `PiaoS12` *TCS* (`10.1016/j.tcs.2011.12.048`, concatenation), `PiaoS12` *birthday* (`10.1007/978-3-642-27654-5_30`, Kleene-star), `PiaoS11` *DCFS 2011* (`10.1007/978-3-642-22600-7_21`, state trade-offs), `Acta Cybernetica 2017` (`10.14232/actacyb.23.1.2017.21`, top-down minimization), Queen's TR `2011-577` (star & quotient), and 2010 combined-operations thesis. None settle Open problem 1.
- OpenCitations v2: `10.4204/EPTCS.31.17` (2 citers), `10.4204/EPTCS.31.18` (2 citers), `10.1016/j.tcs.2011.12.048` (7 citers), `10.1007/978-3-642-22600-7_21` (4 citers), `10.1007/978-3-642-27654-5_30` (4 citers), `10.14232/actacyb.23.1.2017.21` (3 citers). Checked S2 titles/abstracts of all 9 distinct follow-ups (`10.1007/978-3-642-31623-4_22`, `10.1007/978-3-319-09704-6_22`, `10.1142/s0129054116500398`, `10.1142/s0129054116500246`, `10.1142/s0129054119400240`, etc.) — all study different operations/models (projection, quotient, tree matching, subtree-free, accepting state complexity).
- `tools/arxiv_fetch.py query` (4 queries: `Piao` + `unranked tree`, `weakly deterministic` + `unranked`, `disjoint` + `state complexity` + `union`, `horizontal states` + `tree automata`): returned only `1008.1657v1` and `1008.1658v1`. **Important companion-paper prior art:** Piao & Salomaa's companion *DCFS 2010* paper `arXiv:1008.1658v1` (*Transformations Between Different Types of Unranked Bottom-Up Tree Automata*, EPTCS 31:159–168, `doi:10.4204/EPTCS.31.18`; Queen's TR `2010-567` Lemma 5 pp. 7–8; *Fund. Inform.* 109(4):405–424, 2011, `doi:10.3233/fi-2011-519`) **already proves** the exact pairwise-disjoint reachable-tuple count $\prod_{q\in Q}(|S_{q,\sigma}|-|F_{q,\sigma}|) + \sum_{q\in Q}|F_{q,\sigma}|\prod_{p\ne q}(|S_{p,\sigma}|-|F_{p,\sigma}|)$ in `Lemma \ref{mcu}` (`transformTA.tex` L698–716, L1462–1527; with `Proposition \ref{cltunion}` L1529–1533 noting union when $\lambda_\sigma$ is dropped, and a commented line `%Worst case is when F=1` at L729) for DTA(DFA)$\to$SDTA conversion. Likewise, Jirásková & Okhotin (*DCFS 2018* `doi:10.1007/978-3-319-94631-3_16`; *TCS* 798:52–64, 2019, `doi:10.1016/j.tcs.2019.04.008`) establish the exact binary ($r=2$) disjoint-union state complexity $mn-1=\Phi(m,n)$ for string DFAs. Neither work settles `1008.1657` Open problem 1: `1008.1658` applies `Lemma \ref{mcu}` solely to DTA(DFA)$\to$SDTA conversion, never cross-applies it to WDTA union (`1008.1657` Lemma 3.1), does not prove the extremal bound $f(\mathbf{e},\mathbf{r})\le \Phi(d_1,\dots,d_r)$ or handle the `(x,dead)`/`(dead,y)` sentinel states and empty-language cases $r_i\in\{0,\dots,n\}$, and does not establish universal strict non-tightness ($\ge \frac{7}{3}mn$ savings per $\sigma$) or the exponential gap vs Lemma 3.1.
- `search_web` (6 queries covering Piao–Salomaa thesis/follow-ups, `EPTCS.31.17`, and state complexity of union of pairwise-disjoint DFAs): no settlement of Open problem 1 found.
- **Not covered / unread residuals:** (i) Xiaoxue Piao's 2012 Queen's University PhD thesis (*State Complexity of Tree Automata*, `hdl.handle.net/1974/6937`), gated by Anubis v1.28.2 PoW bot challenge on `queensu.scholaris.ca` (not bypassed; high-priority residual in case it updates DCFS 2010); (ii) journal-version disambiguation & unread paywalled bodies: `10.1016/j.tcs.2011.12.048` (*TCS* 429, 2012 — concatenation journal version of `1008.1657`), `10.1016/j.tcs.2012.03.043` (*TCS* 454, 2012 — lower bounds), `10.3233/fi-2011-519` (*Fund. Inform.* 2011 — journal version of `1008.1658`, mitigated via TR `2010-567`), `10.1007/978-3-642-22600-7_21` (*DCFS 2011*), `10.1007/978-3-642-27654-5_30` (*WTCS 2012*), `10.1007/978-3-642-31623-4_22` (*DCFS 2012*), `hal-01905641` / `10.1016/j.tcs.2019.04.008` (Jirásková–Okhotin 2018/2019, Anubis/paywalled), and `10.3103/s0278641925700219` (2025-12 citer of *Acta Cybern.* 2017).
- Verification script: `verify.py` (exact integer arithmetic, zero floats, zero `/`).
