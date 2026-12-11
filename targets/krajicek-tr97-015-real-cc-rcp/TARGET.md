---
source: Jan Krajíček, "Interpolation by a game", ECCC TR97-015 (1997), §5 pp. 10–11; journal version "Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic", J. Symbolic Logic 62(2):457–486 (1997) / "Discretely ordered modules as a first-order extension of the cutting planes proof system", J. Symbolic Logic 63(4):1582–1596 (1998)
status: reported
owner: attack-448
updated: 2026-12-11T08:04:00Z
identifiers:
  - ECCC:TR97-015
  - Krajicek
  - real-communication-complexity
  - R(CP)
  - cutting-planes
  - stabbing-planes
  - cat:cs.CC
  - cat:cs.LO
scout: scout-36
---

# Target: Krajíček (1997) — Real Communication Complexity of the $W$-Quadrant Subset-Sum Problem for Unbounded-Weight Tree-Like $\mathrm{R}(\mathrm{CP})$

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr97-015.pdf`, §5 *"Problems"*, p. 11 (visually read from rendered page image, ECCC TR97-015, 1997):

> *"Another problem is to extend Theorem 4.1 from tree - like CP-like proof systems to tree - like $\mathrm{R}(\mathrm{CP})$-like proof systems (or even, together with a solution of the previous problem, to general $\mathrm{R}(\mathrm{CP})$ - like proof systems). In [5] a lower bound for $\mathrm{R}(\mathrm{CP})$ was given that depends on the maximum number $W$ of CP-inequalities in a clause and on the maximum absolute value $M$ of a coefficient in any CP-inequality. Theorem 4.1 drops the dependence on $M$ for tree-like proofs, assuming $W = 1$. A similar bound for $W > 1$ could be deduced from an estimate of the real communication complexity of the following decision problem.*
>
> *For $b \in \mathbf{Z}^W$ define*
> $$Q(b) := \{x \in \mathbf{Z}^W \mid x_i \le b_i \text{ all } i \le W\}$$
> *Player I gets $a, c_1, \dots, c_n \in \mathbf{Z}^W$ while II gets $b \in \mathbf{Z}^W$. They should decide whether*
> $$a + \sum_{i \in I} c_i \in Q(b)$$
> *for some $I \subseteq \{1, \dots, n\}$.*
>
> *Let $t(W, n)$ be the real communication complexity of this decision problem. Then if $A \subseteq \{0,1\}^N$ is defined by a disjunction of $W$ CP-inequalities it holds that*
> $$MCC_U^{\mathbf{R}}(A) = O(t(W, n)\log n)$$
> *(this is analogous to [5, Lemma 5.1]). Hence we would get a lower bound of the form $\exp(\Omega(\frac{n^{1/2}}{t(W, n)^{1/2} \log n}))$."*

**Definitions** (`tr97-015.pdf`, §1–§3, pp. 3, 7–9):
- **Real communication game / $CC^{\mathbf{R}}(R)$** (Def. 1.2, p. 3): At each round, Player I (holding $u \in U$) announces a real number $\alpha \in \mathbb{R}$ and Player II (holding $v \in V$) announces $\beta \in \mathbb{R}$; the single bit received is $[\alpha \ge \beta]$ (or $[\alpha > \beta]$). The real communication complexity $CC^{\mathbf{R}}(R)$ is the minimum number of rounds $h$ needed to determine a valid answer $g(w) \in I$ with $R(u, v, g(w))$ for all $(u, v) \in U \times V$. (Note: Players are computationally unbounded; only round count $h$ is charged.)
- **Monotone real communication complexity $MCC_U^{\mathbf{R}}(A)$** (Def. 3.1, p. 7): For $N = n + s + t$ and $A \subseteq \{0,1\}^N$, with Player I holding $(u, y^u) \in \{0,1\}^{n+s}$ and Player II holding $(v, z^v) \in \{0,1\}^{n+t}$, $MCC_U^{\mathbf{R}}(A)$ is the minimal $t$ such that real communication complexity $\le t$ suffices for: (1) deciding $(u, y^u, z^v) \in A$, (2) deciding $(v, y^u, z^v) \in A$, and (3) whenever $(u, y^u, z^v) \in A$ and $(v, y^u, z^v) \notin A$, finding $i \le n$ with $u_i = 1 \land v_i = 0$ or learning $\exists u' \ge u$ with $(u', y^u, z^v) \notin A$.
- **CP-like proof systems & $\mathrm{Hall}_n$** (pp. 9–10): Lines are integer linear inequalities $\sum a_i x_i \ge b$ (for $\mathrm{CP}$-like) or disjunctions of at most $W$ such inequalities (for $\mathrm{R}(\mathrm{CP})$-like), with arbitrary sound inference rules of at most two premises. Theorem 4.1 gives $k \ge \exp(\Omega((n/\log n)^{1/2}))$ for any tree-like $\mathrm{CP}$-like refutation of $\mathrm{Hall}_n$.

**Goal:** Determine sharp upper or lower bounds on $t(W, n)$ (in particular, even for $W = 2$ or $W = O(1)$):
- **Upper-bound direction (proof complexity breakthrough):** Prove $t(W, n) = o(n / \log^2 n)$ (ideally $t(W, n) = \mathrm{poly}(W, \log n)$ or $O_W(1)$), which via Theorem 3.2/4.1 immediately drops the coefficient-magnitude parameter $M$ from exponential lower bounds for tree-like $\mathrm{R}(\mathrm{CP})$-like refutations of $\mathrm{Hall}_n$ (including unbounded-weight width-$W$ tree-like $\mathrm{R}(\mathrm{CP})$).
- **Lower-bound direction (kills the reduction):** Prove $t(W, n) = \Omega(n / \log^2 n)$ (or $t(2, n) = \Omega(n)$) even for $W = 2$ (noting the trivial upper bound $t(2, n) \le n + 1$ by binary search over the Pareto frontier of size $\le 2^n$ on the first coordinate, followed by one real comparison on the second). Note also the dual check for $W = 1$: $a + \sum_{c_i < 0} c_i \le b$, so $t(1, n) = 1$.

*(Secondary open problem noted in the same §5, pp. 10–11: generalizing Theorem 4.1 from tree-like to general DAG-like real communication protocols — cf. `GGKS18` / `Hrubeš–Pudlák 2017` for monotone real circuits; the primary, completely sharp target here is the explicit $t(W, n)$ problem.)*

## Origin Year & Complexity Connection

- **Origin:** 1997 (ECCC TR97-015) — **29 years open**.
- **Complexity Connection:** Tree-like $\mathrm{R}(\mathrm{CP})$ is polynomially equivalent to Stabbing Planes (`SP`, Beame–Fleming–Impagliazzo–Kolokolova–Pankratov–Pitassi–Robere, *ITCS 2018*), and proving unconditional superpolynomial lower bounds for unbounded-weight Stabbing Planes / tree-like $\mathrm{R}(\mathrm{CP})$ (removing dependence on coefficient magnitude $M$) remains a major open problem in propositional proof complexity (re-stated in `ECCC TR07-010` and `ECCC TR21-012`). The $t(W, n)$ game also directly connects real communication complexity to Pareto-frontier separation of Minkowski sums / zonotopes.

## Gate 1 Novelty Receipt

Checked `2026-12-11T05:28Z`–`06:08Z`:
- `targets/` collision check: `TR97-015` is absent from the 48 referenced `tr94–tr99` report IDs in `targets/`. `0` collisions.
- `.venv/bin/python tools/novelty_grep.py "TR97-015" ...`: `0` hits across `0/172` snapshot files for `TR97-015`.
- `.venv/bin/python tools/isitsolved_watch.py query "TR97-015" "Krajicek"`: `TR97-015` has `counts={}`; `Krajicek` returns only unrelated `IIS-O-5235` ($F_d$ vs $F_{d+1}$) and `IIS-O-1120` reports.
- Literature sweep through Dec 2026:
  - **Kojevnikov (`ECCC TR07-010`, 2007)** improved bounds for $p$-passive tree-like $\mathrm{R}(\mathrm{CP})$-like systems and explicitly re-listed as Open Questions 1 & 2: removing dependence on maximal coefficient $M$ (general $\mathrm{R}(\mathrm{CP})$) and removing dependence on clause width $W$ (tree-like $\mathrm{R}(\mathrm{CP})$).
  - **Krajíček (`arXiv:1611.08680`, 2016)** introduced randomized feasible interpolation and monotone CLOs, noting no unconditional lower bound yet for $\mathrm{R}(\mathrm{CP})$ without width/weight restrictions.
  - **Beame et al. (`ITCS 2018`, `TR17-151`)** proved equivalence of `SP` and tree-like $\mathrm{R}(\mathrm{CP})$, with linear rank lower bounds only.
  - **Dadush–Tiwari / Fleming–Göös–Impagliazzo–Pitassi–Robere (`ECCC TR21-012`, 2021)** proved exponential lower bounds for low-weight Stabbing Planes (`SP*`, coefficients $\le n^{\log^{O(1)} n}$) and explicitly left unrestricted-weight `SP` (= tree-like $\mathrm{R}(\mathrm{CP})$) open.
  - **Hrubeš–Pudlák (`ECCC TR17-048`, 2017)** and **Garg–Göös–Kamath–Sokolov (`STOC 2018` / *ToC* 2020)** solved monotone real circuit lower bounds via DAG-like protocols/resolution lifting, NOT the $t(W, n)$ quadrant-subset-sum real communication game.
  - **Not covered:** Unindexed drafts or the exact journal wording of Krajíček (1998, *J. Symbolic Logic* 63(4)); primary wording is verified directly from `tools/.arxiv_cache/eccc/tr97-015.pdf`. Note `gate2` (`watch-r`) should also check recent real-communication lower bounds for $W=2$ (e.g., `STOC/FOCS/CCC 2022–2026` papers on Stabbing Planes or real CC of 2D/low-dimensional subset-sum).

## Triage Verdict

Outstanding, ultra-crisp, self-contained target with immediate tractability in the $W = 2$ case! Because $t(1, n) = 1$ and the trivial Pareto-frontier binary search gives $t(2, n) \le n + 1$, *either* a clever real-comparison protocol (e.g., convex-hull / dual / threshold-order trick) giving $t(2, n) = o(n/\log^2 n)$ or a fooling-set / rectangle / sign-rank / combinatorial lower bound giving $t(2, n) = \Omega(n)$ would be a sharp, publishable, Lean-friendly theorem directly resolving Krajíček's 1997 question for $W = 2$ (and potentially all $W$). High priority!
