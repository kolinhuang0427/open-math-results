---
source: Leslie G. Valiant, "Why is Boolean Complexity Theory Difficult?", LMS Lecture Notes 169:84–94 (1992), Conjectures 1 & 1'; as restated in Søren Riis, Electron. J. Combin. 14(1), #R44 (2007), pp. 8–10, and Afshani–Freksen–Kamma–Larsen, arXiv:1902.10935v1 (2019), Conjecture 1 (con:v1)
status: reported
owner: attack-4
updated: 2026-11-29T06:07:00Z
identifiers: ["valiant-1992-depth3-cyclic-shifts", "Why is Boolean Complexity Theory Difficult", "Valiant Conjecture 1", "1902.10935", "cyclic shifts", "depth-3 circuits", "guessing number", "Riis 2007"]
---

# Depth-3 Bounded-Degree Circuits for Permutations & Cyclic Shifts (Valiant 1992 Conjectures 1 & $1'$ / `arXiv:1902.10935` Conjecture 1)

## Exact Quoted Statement

From Afshani, Freksen, Kamma, and Larsen, *"Lower Bounds for Multiplication via Network Coding"* (`arXiv:1902.10935v1`, `clb.tex` L178–189, restating Valiant 1992):

> "Let $\Gamma$ be a bipartite graph on two independent sets $X$ and $Y$ such that $X = \{x_1, \dots, x_n\}$ denotes a set of inputs and $Y = \{y_1, \dots, y_n\}$ denotes a set of outputs. Furthermore, let $f_1, \dots, f_{\varepsilon n}$ be $\varepsilon n$ extra nodes and connect them by edges to all the nodes in $\Gamma$. Denoting the resulting graph by $G$, consider all possible boolean circuits with arbitrary gates whose underlying topology is $G$...
> **Conjecture 1 (`con:v1`):** If $\Gamma$ has maximum degree at most $3$ and if $\varepsilon \le 1/2$, then there exists a permutation $\pi$ such that no circuit that has $G$ as its underlying topology can compute the permutation $\pi$. Moreover, there exists such $\pi$ that is a cyclic shift."

*(Note from Riis 2007 §7, p. 9: Valiant 1992 originally stated the general-permutation form as Conjecture 1 and the cyclic-shift form separately as Conjecture $1'$.)*

## Origin Year & P vs. NP Connection

- **Origin year:** 1992 (Leslie G. Valiant, *Boolean Function Complexity*, LMS Lecture Notes 169, pp. 84–94; rooted in Valiant 1977 depth reduction).
- **Connection to P vs. NP:** By Valiant's 1977 depth reduction, every linear-size $O(\log n)$-depth fan-in-2 Boolean circuit reduces to depth-$3$ circuits with $\varepsilon n$ middle nodes and $O(n^\varepsilon)$ direct input-output degree. Proving lower bounds for explicit permutations/shifts on these depth-$3$ graph topologies is a primary combinatorial bottleneck toward superlinear Boolean circuit lower bounds ($\mathrm{P}$ vs. $\mathrm{NP}$ / $\mathrm{NC}^1$).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-28T20:36:00Z` – `2026-11-28T20:45:00Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"Why is Boolean Complexity"`, `"1902.10935"`, `"2610.09367"`, `"cyclic shifts"` across `1,035` files -> `0` resolutions of Conjecture 1 (for general $\pi$) or unconditional cyclic-shift bounds at $\varepsilon \ge 1/4$.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"Valiant"`, `"Why is Boolean Complexity"`, `"network coding"` -> `0` entries covering Conjecture 1 / $1'$.
- **GitHub (`gh search code`):** Queried `"Why is Boolean Complexity Theory Difficult"` -> bibliography citations only.
- **Primary literature & arXiv (1992–2026):**
  - **Søren Riis (2007)** (*Electron. J. Combin.* 14(1), #R44, `riis07.pdf` Lemma 5): Already **refuted** Valiant's Conjecture $1'$ (the *"cyclic shift"* clause at $\varepsilon = 1/2$) for **odd** $n \ge 5$ via $G_{n,3,1}$ using $(n-3)/2 < n/2$ common bits (overlooked by `1902.10935` L205, which noted only Riis's refutation of Conjecture 2).
  - **Afshani–Freksen–Kamma–Larsen (`arXiv:1902.10935v1`, 2019, Theorem 3):** Proved the cyclic-shift bound for $\varepsilon \le 1/300$ *conditioned* on the Li–Li Undirected $k$-Pairs Conjecture (2004).
  - **Zhang–Li–Li (`arXiv:2610.09367`, Oct 2026) & Braverman–He (`arXiv:2610.10108`, Oct 2026):** Both **disproved** the Li–Li conjecture, invalidating the conditional proof of `arXiv:1902.10935` Theorem 3 and leaving even $\varepsilon \le 1/300$ unproved.
  - **General-permutation Conjecture 1** ($\deg \le 3$, $\varepsilon \le 1/2$, $\pi \in S_n$): Reduced by Riis (2007, Prop. 9) to open Statement S2 on guessing numbers of simple loop-free degree-$\le 3$ digraphs; still **open** through `arXiv:2601.16614v2` (Riis 2026).
- **Not covered:** Unpublished papers after Nov 28, 2026.

## Candidate Settlement Summary (`PROOF.md`, `verify.py`)

**Candidate — status: `candidate` (`PROOF.md`, `verify.py` -> `PASS`, `notes/prior-art-audit.md`, `notes/h1-dreyer-lit.md`).** Unconditionally **proves Valiant (1992) Conjecture 1** (general permutations $\rho \in S_n$ at $m \le n/2$ common bits for degree-$\le 3$ bipartite graphs / digraphs of in-degree or out-degree $\le 3$, over every finite alphabet of size $s \ge 2$), bypassing Riis's (2007) Statement $S_2$ (which is refuted by disjoint copies of the 7-vertex Paley tournament $T_7$, $k_{\mathrm{guess}}(T_7, 2) = 4 > 7/2$):
1. **Main Theorem (`PROOF.md` Theorem 1 — Valiant 1992 Conjecture 1):** Random $M$-bucket ordering + reverse-greedy ordering-excess extraction produces a $k \times k$ strictly upper triangular zero-submatrix of $\Gamma$ (hence a permutation $\pi$ with a loop-free acyclic induced subdigraph of size $k > n/2$, guessing number $\le n - k < n/2$, and information defect / common symbols $\ge k > n/2$) for all $n \ge 1108$ (pen-and-paper closed form $n \ge 2223$), asymptotically achieving $(1 - \frac{2}{3\sqrt{3}} - o(1))n \approx 0.6151 n > n/2$.
2. **Strengthenings (`PROOF.md` Theorems 2–4):** Extends unconditionally to $\Delta(Y) \le 4$ or $\Delta(X) \le 4$ ($n \ge 41352$, rate $1 - \frac{3}{4\cdot 4^{1/3}} \approx 0.5275 n > n/2$), to arbitrary-degree graphs with only $|E(\Gamma)| \le 3n$ ($n \ge 29061$) or $|E(\Gamma)| \le 4n$ ($n \ge 3972645$), and to all $d \ge 2$ with rate $\alpha_d = 1 - (d-1)d^{-\frac{d}{d-1}} = \Omega(\frac{\ln d}{d})$.
3. **Scope & companion statements:** (a) Valiant (1992) / Riis (2007) explicitly quantify *"for sufficiently large $n$"*; the unquantified wording of `1902.10935v1` `con:v1` is false for all $n \in \{1..6\}$ (`PROOF.md` §7). (b) Valiant's cyclic-shift Conjecture $1'$ at $\varepsilon = 1/2$ was already refuted for odd $n \ge 5$ by Riis (2007) Lemma 5 and extended to even $n \ge 4$ in `notes/attempt-1.md`. Cyclic shifts for $\varepsilon \in [1/4, 1/2)$ and Conjecture 2 ($O(n^{1+\epsilon})$ edges) remain open and are not claimed.
