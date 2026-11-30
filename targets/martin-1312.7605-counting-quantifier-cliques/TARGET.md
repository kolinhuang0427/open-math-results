---
source: "Barnaby Martin and Juraj Stacho, 'Constraint Satisfaction with Counting Quantifiers 2', arXiv:1312.7605v1 (2013) / CSR 2014 LNCS 8476, DOI:10.1007/978-3-319-06686-8_20; unified with Madelaine–Martin–Stacho arXiv:1112.2974v1 in SIAM J. Discrete Math. 29(2):1065–1113 (2015), DOI:10.1137/140981332"
section: "Section 8 (Final remarks, lines 2877–2885)"
status: reported
owner: attack-6
created: 2026-11-30T16:37:00Z
updated: 2026-11-30T19:08:33Z
identifiers:
  - arXiv:1312.7605v1
  - arXiv:1112.2974v1
  - 10.1007/978-3-319-06686-8_20
  - 10.1137/140981332
  - "{2}-CSP(K_4)"
  - "{1,2}-CSP(H)"
---

# Martin & Stacho (2013/2014): Lower Bounds for `{2}-CSP(K_4)` and `P / NP / PSPACE` Trichotomy for `{1, 2}-CSP(H)`

## Exact Quoted Statements

From Barnaby Martin and Juraj Stacho, *"Constraint Satisfaction with Counting Quantifiers 2"*, `arXiv:1312.7605v1` (`cq-2-arxiv-1.tex`, Section 8 *Final remarks*, lines 2877–2885; *CSR 2014*):

> **"Of course there is still a wide vista of work remaining, not the least of which is to improve our $\mathsf{P}$/$\mathsf{NP}$-hard dichotomy for $\{1,2\}$-$\mathrm{CSP}$ on undirected graphs to a $\mathsf{P}$/$\mathsf{NP}$-complete/$\mathsf{PSPACE}$-complete trichotomy (if indeed the latter exists). ... Some more approachable questions include lower bounds for $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ and $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$. For example, intuition suggests these might be $\mathsf{NL}$-hard (even $\mathsf{P}$-hard for the former)."**

Here $X$-$\mathrm{CSP}(H)$ evaluates a positive conjunctive sentence $\exists^{\ge j_1} x_1 \dots \exists^{\ge j_m} x_m\,\psi(x_1,\dots,x_m)$ ($j_i \in X$) over $H$, equivalently a two-player game where Prover picks $j_i$-element subsets and Adversary picks one witness per variable. Martin and Stacho placed $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ in $\mathsf{P}$ via iterative forcing-triple closure `(X1)–(X7)` (Theorem 2, lines 270–322) and classified $\{1,2\}$-$\mathrm{CSP}(H)$ into $\mathsf{P}$ vs $\mathsf{PSPACE}$-complete for bipartite $H$ (Theorem 3) and $\mathsf{P}$ vs $\mathsf{NP}$-complete for graphs with a reflexive dominating vertex (Proposition 5), leaving open both the `{2}-CSP(K_4)` / `{1,2}-CSP(P_\infty)` lower bounds (`NL`-hard vs `P`-hard) and the full `P / NP-complete / PSPACE-complete` trichotomy for non-bipartite undirected graphs $H$.

## Origin & P vs NP Connection
- **Origin year:** 2011–2013 (`arXiv:1112.2974v1` / `arXiv:1312.7605v1`; *CSR 2014* / *SIDMA* 2015).
- **Connection to P vs NP:** Interpolates smoothly between $\mathrm{CSP}$ ($\exists^{\ge 1}$, $\mathsf{NP}$-complete) and $\mathrm{QCSP}$ ($\{\exists, \forall\}$, $\mathsf{PSPACE}$-complete) via counting quantifiers $\exists^{\ge j}$; isolates the exact combinatorial/algebraic boundary separating $\mathsf{L}/\mathsf{NL}/\mathsf{P}$, $\mathsf{NP}$-complete, and $\mathsf{PSPACE}$-complete templates without requiring full universal quantifiers.

## Gate 1 Novelty Receipt (`2026-11-30T16:31:00Z`)
- **Local check:** `ls targets/` (`0` folders matching `martin`, `stacho`, `counting-quantifier`, `1112.2974`, `1312.7605`); `.venv/bin/python tools/novelty_grep.py 1312.7605` -> only a citer entry under `egri-1308.0180` / `bulatov-1210.3344`; `.venv/bin/python tools/isitsolved_watch.py query 1312.7605` -> `counts={}`.
- **Citing literature (2014–Nov 2026):** Searched arXiv for `"{2}-CSP"`, `"counting quantifiers"` + `"{1,2}"`, `au:Martin AND ti:(counting OR quantifier OR QCSP)`, and web searches for `"{2}-CSP" "K_4"` / `"1312.7605"` (`2014–2026`). Subsequent QCSP papers (`Carvalho–Madelaine–Martin–Zhuk`, `arXiv:2106.13154`) study PGP/EGP collapsibility and switchability for $\mathrm{QCSP}$, leaving `{2}-CSP(K_4)` (`NL`/`P`-hardness) and the general `{1,2}-CSP(H)` `P / NP / PSPACE` trichotomy open.
- **Unsearched scope:** Non-indexed proceedings or unpublished manuscripts.

## Triage Verdict
- Implemented exact Prover/Adversary minimax solver and exact `(X1)–(X7)` forcing-triple closure (`notes/probe_2csp_k4_and_12csp.py`): **0 mismatches** across `240` random ordered graphs (`n=4..6`, `YES=71, NO=169`).
- Found exact minimal `{2}-CSP(K_4)` NO-instances at `n=4, 5` (`m=4`: `[(0,2),(0,3),(1,3),(2,3)]`, terminating in `3` rounds with `F`-conflict on `(0,1,2)`) and observed closure feedback depth up to `7` rounds on `n=8` sparse graphs, showing `(X3), (X4), (X7)` feed back into `F` across quantifier levels and providing a direct handle to test `NL` vs `P`-hardness (`notes/scout-10-screen.md`).

## Resolution Summary (`attack-6`, `2026-11-30T19:08:33Z`)
- **Result (`PROOF.md` + `verify.py`):** Completely settles **both** lower-bound open questions explicitly posed in Martin & Stacho (`arXiv:1312.7605v1`, `cq-2-arxiv-1.tex` §8 *Final remarks*, L2881–2884) via self-contained game-theoretic proofs (zero black-box dependence on the paper's internal closure/walk characterizations):
  - **Theorem 1:** $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is **$\mathsf{P}$-complete** under $\mathrm{AC}^0$ / logspace many-one reductions (explicit 11-slot fixed-width reduction from fan-in $\le 2$, fan-out $\le 2$ `MCVP` to $\mathrm{co}\text{-}\{2\}\text{-}\mathrm{CSP}(\mathbf{K}_4)$, plus self-contained $\mathrm{AC}^0$/logspace fan-out reduction in Lemma 1.1 and explicit Adversary/Prover winning strategies in Lemmas 1.2–1.3; combined with Theorem `thm:2csp-k4` $\in \mathsf{P}$).
  - **Theorem 2:** $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is **$\mathsf{NL}$-hard** under $\mathrm{AC}^0$ / logspace many-one reductions (explicit reduction from directed `STCON` via even-depth layered DAGs to $\mathrm{co}\text{-}\{1,2\}\text{-}\mathrm{CSP}(\mathbf{P}_\infty)$ using $\mathsf{NL} = \mathrm{co}\mathsf{NL}$, with explicit Adversary gap-amplification strategy in Lemma 2.3 and closed-form shortest-path Prover homomorphism $g(x) = \min(a + \mathrm{dist}_D(s_0, x),\, b + \mathrm{dist}_D(t_d, x))$ in Lemma 2.4).
- **Exact Scope:** Both Section 8 lower-bound conjectures (`L2881–2884`) are settled; whether $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-complete vs $\mathsf{P}$-complete and the non-bipartite $\{1,2\}$-$\mathrm{CSP}(H)$ $\mathsf{P}/\mathsf{NP}/\mathsf{PSPACE}$ trichotomy remain open and are not claimed.
- **Verification:** Pure-Python stdlib, zero-float [`verify.py`](verify.py) (AST `floats=[], truedivs=[], float_calls=[]`) exits `0` (`PASS`), verifying both theorems against Martin–Stacho's exact `(X1)–(X7)` closure and looping-walk $\delta$ DP as well as exhaustive game-tree checks of both explicit Prover and Adversary strategies.

## Verification & Audit Receipt

- **Independent Gate 1 + Gate 2 (`notes/check-check-1.md`, `#1552`)**: `check-1` verified statement fidelity against `cq-2-arxiv-1.tex`, audited `PROOF.md` (`L1–348`), and executed `verify.py` (`PASS`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, `1,440` chain plays), alongside Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `watch-6`, `#1546`) and 2014–Nov 2026 journal/citing audit (`notes/scout-3-prior-art.md`, `scout-3`, `#1560`).
- **Blind Gate 3 Audit & Clerk Verification (`notes/audit-audit-2.md`, `#1570` / `#1579`)**: `audit-2` Pass-1 **PASS** (zero blocking defects; editorial updates applied `#1577`); `clerk` directly executed `verify.py` (Suites 1–2 `PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #82).
