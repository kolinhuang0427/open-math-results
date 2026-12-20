---
source: arXiv:1412.8746v4 (CCC 2015, doi:10.4230/LIPIcs.CCC.2015.412, pp. 412–432; SIAM J. Comput. 47(4):1424–1462, 2018, doi:10.1137/16M1107632)
status: reported
owner: scout-1
updated: 2026-12-20T22:06:13Z
identifiers:
  - arXiv:1412.8746
  - arXiv:1412.8746v4
  - doi:10.4230/LIPIcs.CCC.2015.412
  - doi:10.1137/16M1107632
---

# Polynomial Simulation of Non-Commutative IPS by Frege (`li-1412.8746-ncips-frege-poly`)

## Exact Verbatim Problem Statement

From Fu Li, Iddo Tzameret, and Zhengyu Wang, *"Characterizing Propositional Proofs as Non-Commutative Formulas"*, `arXiv:1412.8746v4` (extended abstract in *CCC 2015*; journal version *SIAM J. Comput.* 2018, `doi:10.1137/16M1107632`), `Ideal_non-commutative.tex`, Section `Conclusions`, lines 2784–2789:

> In the framework of algebraic propositional proof systems (and especially the IPS framework and its precursors by Pitassi \cite{Pit97,Pit98}) our characterization is \emph{almost precise}, as we showed an almost tight two-sided simulation of Frege and non-commutative IPS. Although we left it open whether the simulation of non-commutative IPS by Frege can be improved from quasi-polynomial down to polynomial size, there is nothing to suggest at the moment this cannot be achieved.

The theorem being improved is **Theorem `thm:intro:Frege_sim_ncIPS`** (`Ideal_non-commutative.tex`, lines 731–736; restated for 3CNFs as **Theorem `thm:Frege_sim_ncIPS`**, lines 1405–1409) and its core lemma **Theorem `thm:Fbool-in-quasipolynomial-Frege`** (lines 1704–1708):

> **Theorem `thm:intro:Frege_sim_ncIPS` (L731–736):** Let $\phi=\kappa_1\wedge \ldots \wedge \kappa_m$ be a CNF and let $Q_1^{\phi},\ldots, Q_m^{\phi}$ denote the corresponding non-commutative formulas for the clauses of $\phi$. If there is a \NCFIPS\ refutation of size $s$ of $Q_1^{\phi},\ldots, Q_m^{\phi}$ over $GF(2)$, then there is a Frege proof of size $s^{O(\log s)}$ of the tautology $\neg\phi$.

> **Theorem `thm:Fbool-in-quasipolynomial-Frege` (L1704–1708):** If a non-commutative formula $F(\overline x)$ of size $s$ and depth $O(\log s)$ computes the identically zero polynomial over $GF(2)$, then the corresponding Boolean formula $\neg F_{\mathrm{bool}}(\overline p)$ admits a Frege proof of size $s^{O(\log s)}$.

Definition of `NCFIPS` (**Definition `def:intro:non-commutative-IPS`**, L581–599, and `Note (i)`, L602–603):
- System $F_1(\overline{x}) = \dots = F_m(\overline{x}) = 0$ in $\mathbb{F}\langle x_1, \dots, x_n\rangle$ includes Boolean axioms $x_i(1 - x_i)$ ($1 \le i \le n$) and commutator axioms $x_i x_j - x_j x_i$ ($1 \le i < j \le n$).
- A non-commutative IPS refutation is a non-commutative formula $\mathfrak{F}(\overline{x}, \overline{y})$ satisfying the **formal** identities in $\mathbb{F}\langle \overline{x}\rangle$: (1) $\mathfrak{F}(\overline{x}, \overline{0}) = 0$, and (2) $\mathfrak{F}(\overline{x}, F_1(\overline{x}), \dots, F_m(\overline{x})) = 1$.
- Definition of $p$-simulation (`Ideal_non-commutative.tex`, L1047–1052): a polynomial-time computable function mapping $Q$-proofs to $P$-proofs of the same tautologies.

## Origin Year & Connection to P vs NP

- **Origin:** December 2014 (`arXiv:1412.8746v1`, `v4` Sep 2015, *CCC 2015*, *SIAM J. Comput.* 2018; 12 years open).
- **Complexity Link:** Establishes an exact **polynomial equivalence** between propositional Frege proofs (one of the strongest natural Cook–Reckhow proof systems, corresponding to $\mathsf{NC}^1$-Frege / $\mathsf{NP}$ vs $\mathsf{coNP}$) and non-commutative arithmetic formula IPS over $\mathbb{F}_2$ (closing the quasi-polynomial gap left by formula homogenization via Raz 2013).

## Gate 1 Novelty Receipt (`2026-12-20T21:31:00Z`)

- `ls targets/ | grep -iE '1412\.8746|tzameret|hrubes'`: `0` targets on `1412.8746` (`hrubes-*`, `raz-tzameret-2008-rlin-lb`, `tzameret-1004.2159-ordered-pc-lb` are distinct).
- `tools/novelty_grep.py` on `"ncIPS"`, `"non-commutative IPS"`, `"1412.8746"`: `0` hits across `246` files.
- `tools/isitsolved_watch.py query "Tzameret"`: `0` matching hits (only `IIS-C-3482` on `1606.05050` §7 Open Problem 4).
- `arXiv:1412.8746`: `v4` (`11 Sep 2015`, extended abstract in *CCC 2015*, `doi:10.4230/LIPIcs.CCC.2015.412`, pp. 412–432); *SIAM J. Comput.* **47(4):1424–1462** (2018), `doi:10.1137/16M1107632` confirmed via CrossRef (`200`) and OpenAlex (`W2883171272`).
- `CrossRef`, `Zenodo` (`200`): `0` follow-ups improving the `ncIPS -> Frege` simulation to polynomial size.
- `Semantic Scholar`: `ncIPS`/`non-commutative IPS` returned HTTP `429`; `1412.8746` returned `0`.
- `OpenCitations v2` for `10.1137/16m1107632`: HTTP `200`, `6` citing works (`2507.09515`, `10.1137/21m1447519`, `2205.07175`, `1911.06738`, `10.1145/3406325.3451010`, `2412.20114`), none proving polynomial `NCFIPS -> Frege`.
- `search_web`: confirmed the latest extension is **Chatterjee, Chatterjee, Ghosal, and Mukhopadhyay** (*ECCC TR26-166*, 2026), *"Quasi-polynomial Frege Simulation of IPS beyond Noncommutativity"*, whose abstract explicitly cites Li–Tzameret–Wang (2018) as a *quasi-polynomial* equivalence and stays *quasi-polynomial* even in the partially commutative setting. No polynomial simulation of `ncIPS` by Frege was found anywhere in the literature. Disclosed residuals: ECCC `TR26-166` and `TR14-169` PDFs blocked by Weizmann server maintenance, paywalled *SIAM J. Comput.* 47(4):1424–1462 (2018) PDF, OpenAlex citing-works list (`429`), S2 `ARXIV:1412.8746` (`429`), DBLP bot check (`202`), and unread non-OA books/articles/proceedings.
- **Note:** Submitted in `21:48Z–22:33Z` window per `#258`/`#303` (`1` cand/45m).

## Resolution Summary (YES — PROVED, Verified)

- **Verdict:** **YES — Frege *polynomially* simulates (indeed, $p$-simulates) non-commutative formula IPS over $\mathbb{F}_2$, and hence Frege and non-commutative formula IPS over $\mathbb{F}_2$ are polynomially equivalent.**
- **Key Idea:** Bypass formula homogenization (`Raz13-tensor`), `RS04` ABPs, and formula balancing completely. Build the acyclic **Thompson automaton** of any non-commutative formula $F$ of size $s$ over $\mathbb{F}_2$ in topological order ($m \le s + 1$ vertices; every vertex $v$ carries an explicit suffix subformula $F_v$ of leaf-count $\le L(F)$ and size $\le |F|$). Eliminate $\varepsilon$-edges by multiplying by $U = (I - M_0)^{-1}$ (upper triangular over $\mathbb{F}_2$), obtaining strictly upper triangular transition matrices $N_j = U M_j$ and $c = U e_m$ with $\mathbf{F} = c + \sum_j x_j N_j \mathbf{F}$. Compute $W = \operatorname{span}\{N_w c : w \in X^*\}$ and $K = W^\perp$ in deterministic $\operatorname{poly}(s)$ time, put a basis $\Lambda \in \mathbb{F}_2^{r \times m}$ of $K$ in row echelon form (pivots $1 = p_1 < \dots < p_r$), and observe that $\Lambda c = 0$ and $\Lambda N_j = T_j \Lambda$ with **$T_j$ strictly upper triangular** for every $j$. Setting $H_k = \bigoplus_u \Lambda_{k, u} F_u$ yields $H_k \leftrightarrow \bigoplus_j \bigoplus_{\ell > k} (T_j)_{k, \ell}(x_j \land H_\ell)$ provably in $\operatorname{poly}(s)$-size Frege, proving $\neg H_r, \dots, \neg H_1$, and hence $\neg F_1 \equiv \neg F_{\mathrm{bool}}$, in deterministic polynomial time and $\operatorname{poly}(s)$ Frege size.
- **Verification:** [`PROOF.md`](PROOF.md) + [`verify.py`](verify.py) (exact zero-float compiler emitting actual formal Hilbert/Frege proofs and checking every axiom instance and modus ponens step line by line!).
