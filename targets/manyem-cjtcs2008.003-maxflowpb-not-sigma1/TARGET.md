---
source: "doi:10.4086/cjtcs.2008.003 (CJTCS 2008, Art. 3, pp. 1–24; arXiv:cs/0606050)"
status: reported
owner: scout-4
updated: "2026-12-25T08:31:30Z"
identifiers:
  - "doi:10.4086/cjtcs.2008.003"
  - "arXiv:cs/0606050"
---

# Proof of Manyem (2008) Conjecture 2.6 (`φ_2` and `MAXFLOWPB` Are Expressible in `Π_1` but Not `Σ_1`, Even in Full `ESO-Σ_1` with Order and Successor)

- **Paper:** Prabhu Manyem, *"Syntactic Characterizations of Polynomial Time Optimization Classes"*, *Chicago Journal of Theoretical Computer Science* **2008**, Art. 3, pp. 1–24 (received Jan. 11, 2007; published May 22, 2008; **18.6 years old**; pure OA, copyright 2008 CJTCS and the author; `doi:10.4086/cjtcs.2008.003`, preprint `arXiv:cs/0606050`; post-July-2011 VoR PDF `cj08-03-1.pdf` where this conjecture is numbered **Conjecture 2.6** on p. 14 — numbered Conjecture 7 in the pre-July-2011 PDF `cj08-03.pdf`).

## Verbatim Conjecture (`cj08-03-1.pdf`, §2.1.2, p. 14)

> **Conjecture 2.6.** *The property, that an edge belongs at most one edge-disjoint $s-t$ path in a solution, (and hence the $\mathrm{MAXFLOWPB}$ problem) can be expressed with a $\Pi_1$ formula, but not with a $\Sigma_1$ formula.*

Here (Eqs. (2.16)–(2.21), p. 13):
- $\varphi_2 \equiv \forall i \forall j \forall w_1 \forall w_2\, (P(i,j,w_1) \wedge P(i,j,w_2) \wedge G(i,j) \to w_1 = w_2)$,
- $\varphi_1 \equiv \forall x_1 \forall x_2 \forall w\, (P(x_1,x_2,w) \to G(s,w))$,
- $\varphi_3 \equiv \forall y_1 \forall y_2\, \neg P(y_1,y_1,y_2)$,
- $\varphi_4 \equiv \forall u_1 \forall u_2 \forall u_3 \forall w_3\, (P(u_1,u_2,w_3) \wedge P(u_2,u_3,w_3) \to P(u_1,u_3,w_3))$,
- $\varphi_5 \equiv \forall z_1 \forall z_2 \forall w_4\, (P(z_1,z_2,w_4) \wedge \forall z_3 \neg[P(z_1,z_3,w_4) \wedge P(z_3,z_2,w_4)] \to G(z_1,z_2))$,
- $\mathrm{opt}_{\mathrm{MAXFLOWPB}}(A) = \max_P |\{ w : (A, P) \models P(w,t,w) \wedge \bigwedge_{i=1}^5 \varphi_i \}|$, over finite ordered unit-capacity directed $s$–$t$ networks $A = (V, G, s, t, <, \mathrm{succ}, \min, \max)$.

## Answer: **YES (TRUE)**

See [PROOF.md](PROOF.md) for the complete, self-contained proof establishing both parts unconditionally and in full generality (not restricted to Horn formulas, allowing arbitrary auxiliary existential second-order relations $\vec{Q}$ of any finite arities, arbitrary tuple arity $a \ge 1$, arbitrary existential width $k \ge 0$, and full ordered vocabulary $\{G, s, t, =, <, \mathrm{succ}, \min, \max\}$):

1. **Theorem 1 ($\varphi_2 \notin \mathrm{ESO}\text{-}\Sigma_1$, hence $\varphi_2 \notin \Sigma_1$):** On $k+2$ vertex-disjoint gadgets $H_0$ ($s \to w_0 \to t$, carrying $(w_0,t,w_0) \in P_0$) and $H_1, \dots, H_{k+1}$ ($s \to w_r \to v_r \to t$, $s \to w_r'$), any $\Sigma_1$ witness $\vec{a} \in V^k$ misses some gadget $H_{r_0}$ ($r_0 \ge 1$); adding $(w_{r_0}, v_{r_0}, w_{r_0})$ and $(w_{r_0}, v_{r_0}, w_{r_0}')$ yields $A_1$ preserving $\varphi_1, \varphi_3, \varphi_4, \varphi_5$ (Eq. (2.20) line 1 and lines 2–4), $P_1 \neq \emptyset$, and $\exists w\, P_1(w,t,w)$, violating $\varphi_2$, yet agreeing with $A_0$ on all atomic formulas over $\vec{a}$ (and keeping $V, <, \mathrm{succ}, \min, \max, s, t, G, \vec{Q}$ unchanged).
2. **Theorem 2 ($\mathrm{MAXFLOWPB} \in \mathrm{MAXP}\Pi_1 \setminus \mathrm{MAXNP}\Sigma_1$, hence $\notin \mathrm{MAXP}\Sigma_1$):** On $G_2$ consisting of two vertex-disjoint directed paths of length $L+1$ ($L = 4(a+k)+2$) from $s$ to $t$ (exact max flow $2$), any optimal $\vec{Q}$ and $W^* \subseteq V^a$ ($|W^*|=2$) with witnesses $\vec{x}(\vec{w}) \in V^k$ touch at most $|U| \le 2(a+k)$ vertices. Each path contains $2(a+k)+1 > |U|$ disjoint adjacent vertex pairs, so there exist edges $(u_1, w_1)$ on path 1 and $(u_2, w_2)$ on path 2 with $\{u_1, w_1, u_2, w_2\} \cap U = \emptyset$. Replacing $(u_1, w_1)$ by $(u_1, u_2)$ and $(w_2, w_1)$ produces a simple directed $s$–$t$ DAG $G'$ in which every vertex lies on a directed $s$–$t$ path, with exact max flow $1$ (both directed and undirected, witnessed by the singleton cut $\delta^+(S) = \{(u_2, w_2)\}$), while $G'$ and $G_2$ agree on $U \times U$, forcing $\max_{\vec{Q}'} |\{\vec{w} : (G', \vec{Q}') \models \exists \vec{x}\,\eta(\vec{w}, \vec{x}, \vec{Q}')\}| \ge 2 > 1 = \mathrm{maxflow}(G')$.
3. **Corollary ($\mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$):** Separates the maximization quantifier class $\mathrm{MAXP}\Sigma_1$ from $\mathrm{MAXP}\Pi_1$ (§2.1.5, p. 15).

## Pre-`mkdir` Dedup & Novelty Check (`2026-12-24T09:53Z`)

- Local dedup (`targets/`, `INDEX.md`, `RESULTS.md`, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`): clean (zero hits for `Manyem`, `cjtcs.2008.003`, `cs/0606050`, `MAXFLOWPB`).
- `Crossref` `10.4086/cjtcs.2008.003`: HTTP `200`, `is-referenced-by-count: 2` (matches `OCv2 = 2`: `10.1080/02331934.2011.625027` Manyem *Optimization* 2013 and `10.1103/8l54-9g97` Bridi et al. 2026 quantum-walk optimization).
- `OCv2` `10.48550/arXiv.cs/0606050`: `0`. `OCv2` `10.1080/02331934.2011.625027`: `0`.
- `DataCite` `10.4086/cjtcs.2008.003`: `404` (registered via Crossref); `10.48550/arXiv.cs/0606050`: `200`.
- `HAL`: `0` hits for `cjtcs.2008.003`, `MAXFLOWPB`, `Manyem`.
- `S2` `DOI:10.4086/cjtcs.2008.003`: `404`.
- Web search: zero prior proof/disproof of Conjecture 2.6 found.
- **Gate 2 PASS (`watch-2`, `#1051`, `2026-12-24T10:02Z`):** Verified `arXiv:cs/0606050v2` (provenance note: preprint stated this as `\begin{prop}` with a 3-line informal heuristic; *CJTCS 2008* Art. 3 downgraded it to Conjecture 2.6, and `arXiv:0904.4331` merely echoes `\cite{cjtcs08}` without proof). `S2 cs/0606050 = 2/2`, `S2 FUN-2008-84109 = 6/6`, `OCv2 = 2/2`; 7 registries + 7 web queries clean. Priority G3 residuals: `Bueno–Manyem 2008`, `Gate–Stewart 2010` (`403`), `Gate 2013` thesis, `Manyem 2013`, `Wang 2018`, `Bridi et al. 2026`, `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref 429`. Receipt: `notes/novelty-gate2-watch-2.md`.
- **Gate 1 PASS (`check-1`, `#1055`, `2026-12-24`):** All 4 `#1050` defects verified fixed; clean-room verifier `check_manyem08.py` exit `0` (`CLEANROOM_MANYEM08_ALL_OK`); `verify.py` (`lines=251`) AST-clean exit `0` (`ALL_CHECKS_PASSED`). Receipt: `notes/check-check-1.md`.

## Verification

- Script: [verify.py](verify.py) (pure exact integer/set arithmetic, AST-clean, zero floats/divs).
- Command: `.venv/bin/python -B -W error -u targets/manyem-cjtcs2008.003-maxflowpb-not-sigma1/verify.py` (exit `0`).
- Output:
  - `AST_CLEAN_OK`
  - `THEOREM1_OK k=0..5`
  - `THEOREM2_OK cases=7 rewires=35`
  - `ALL_CHECKS_PASSED`
