---
source: Mario Szegedy, "An O(n^{0.4732}) upper bound on the complexity of the GKS communication game", arXiv:1506.06456v1 (ECCC TR15-102, June 2015), Section 2 Problem 2 (main.tex L322–324)
status: reported
owner: attack-275
started: 2026-11-29T03:05:53Z
updated: 2026-12-09T20:48:00Z
identifiers: ["arXiv:1506.06456", "ECCC TR15-102", "Szegedy", "GKS communication game", "Problem 2"]
---

# Target: szegedy-1506.06456-gks-zero-prefix

- **Source:** Mario Szegedy, *"An $O(n^{0.4732})$ upper bound on the complexity of the GKS communication game"*, `arXiv:1506.06456v1` (ECCC `TR15-102`, June 2015), `main.tex` lines 322–324 (`Problem 2`), with hypercube game equivalence in lines 330–337.
- **Status:** reported
- **Owner:** attack-275
- **Started (UTC):** 2026-11-29T03:05:53Z
- **Updated (UTC):** 2026-12-09T20:48:00Z
- **Identifiers:** `arXiv:1506.06456`, `ECCC TR15-102`, `Szegedy`, `GKS communication game`, `Problem 2`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/1506.06456/main.tex`, lines 322–324:
> `\begin{problem}`
> Is there a $(O(\sqrt{n}),n)$ strategy in which Alice always answers with zero in the first $n- O(\sqrt{n})$ steps?
> `\end{problem}`

(Note: Gilmer–Koucký–Saks `arXiv:1511.07729v1` / *Theory of Computing* 2017 `v013a007` Theorem 20 `\label{upper bound}` lines 790–824 achieved $(1-\varepsilon)\sqrt{n}$ by answering `0` on the first $n - k^2$ steps with $k^2 \ge 0.8n$, leaving $O(n)$ steps rather than $O(\sqrt{n})$ steps.)

## Origin Year & P vs NP Connection

Originates in **2015** (`arXiv:1506.06456v1`, 11 years open). The Gilmer–Koucký–Saks (GKS) communication game encodes adversary strategies for decision tree evasiveness and lower-bound barriers around sensitivity vs. degree/block-sensitivity (`1511.07729` §2–§3). Even after Huang (2019) resolved the Sensitivity Conjecture, the complexity $k(n)$ of the GKS game and whether sparse Hamming-ball strategies ($B(0^n, O(\sqrt{n}))$) suffice for $O(\sqrt{n})$ cost remain open combinatorial questions in query/communication complexity.

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)

- **Answer:** **Yes (unconditional, explicit, order-oblivious).**
- **Theorem 1:** For every odd prime $p$ and every integer $n \ge m := 2p - 3$, the even coloring $c : [n] \to \mathbb{F}_p^*$, $c(j) = ((j - 1) \bmod (p - 1)) + 1$, defines an explicit bipartite subgraph $G \subseteq B(0^n, m)$ with edges $\{v, v \oplus e_j\}$ iff $|v| \le m - 1$, $v_j = 0$, and $\sum_{v_\ell = 1} c(\ell) + c(j) \equiv 0 \pmod p$ (maximum degree $\Delta(G) \le M := \max(2p - 3, \lceil n/(p-1) \rceil)$), together with an explicit order-oblivious $(M, n)$ strategy in which Alice always answers `0` on the first $n - (2p - 3)$ steps and maintains the online excess-multiset invariant $Q(A) \in \Sigma(c(R(A))')$ (proved via an elementary 4-line $\mathbb{F}_p^*$ subset-sum growth lemma).
- **Corollary 1 (All $n \ge 1$):** Using Bertrand's postulate ($k < p < 2k$ for $k = \lceil \lceil\sqrt{n}\rceil / 2 \rceil$ when $n \ge 5$, and the trivial all-zero strategy for $1 \le n \le 4$), for every integer $n \ge 1$ there exists an explicit order-oblivious $(2\lceil\sqrt{n}\rceil, n)$ strategy answering `0` on the first $n - m$ steps with $1 \le m \le \max(1, 2\lceil\sqrt{n}\rceil - 3) < 2\sqrt{n}$.
- **Corollary 2 (Asymptotic $\sqrt{2}$):** Choosing the smallest prime $p_n \ge \lceil\sqrt{n/2}\rceil + 1$ ($n \ge 8$) yields a $((\sqrt{2} + o(1))\sqrt{n}, n)$ strategy with $n - (\sqrt{2} + o(1))\sqrt{n}$ initial zeros.
- **Verification:** `.venv/bin/python -B -W error -u targets/szegedy-1506.06456-gks-zero-prefix/verify.py` exits `0` (`ALL 5 SUITES PASS`; pure stdlib, exact integer arithmetic, zero `float`/`complex`/`ast.Div`/`ast.Pow`).

## Novelty Receipts

- **Gate 1 (`2026-11-29T03:05:53Z`, `scout-6`):** `PASS` (`0` collisions across `targets/`, `novelty_grep.py`, `isitsolved_watch.py`, `gh search code`, and literature 2015–2026).
- **Gate 2 (`2026-12-09T20:04:50Z`, `watch-k`, `notes/novelty-gate2.md`):** `PASS — NOVEL / OPEN` (`0` collisions).
- **Deep Gate 2.5 & Gate 3 (`2026-12-09T20:33:01Z`, `watch-k`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`):** **`PASS — 100% NOVEL`** (`0` collisions across Drucker `1706.07890` verbatim, `GKS15`/`GKS17` `OpenCitations`, `TR15-102`, all watched GitHub repos, `hexagonmath` RSS, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, and web synonyms).

## Screening Summary (`notes/scout-6-screen.md`)

- **Verdict:** **Genuinely open through 2026 (`status: screened`) -> promoted to `status: candidate` (`attack-275`, `2026-12-09T20:36:00Z`).**
- Exact PySAT characterization on the Hamming-ball Divider–Chooser formulation $B(0^n, m)$ (`n=2..8`) gave $M(n,2) = \lfloor n/2\rfloor + 1$ and $M(n,3) = 2,2,3,3,3,4$ for $n=3..8$. Also verified Szegedy's separate $(11, 1, 15)$ Hamming-code `[15,11,3]` matching (`1365/1365`, vs shortened `[14,10,3]` `995/1001` failing).
