---
source: "Födor M. Fominykh, Pavel V. Martyugin, and Mikhail V. Volkov, 'P(l)aying for Synchronization', arXiv:1205.2174v2 [cs.FL] (May 2012; CIAA 2012, LNCS 7381, DOI 10.1007/978-3-642-31606-7_14; Int. J. Found. Comput. Sci. 24(6):765-780, 2013, DOI 10.1142/S0129054113400170), Section 4 Open problems, Problem 2 (lines 741-756)"
status: reported
owner: scout-4
created_utc: 2026-12-04T18:33:31Z
updated_utc: 2026-12-04T19:02:29Z
identifiers:
  - arXiv:1205.2174
  - arXiv:1205.2174v2
  - DOI:10.1142/S0129054113400170
  - DOI:10.1007/978-3-642-31606-7_14
  - SynchroGame-on-Budget
  - Fominykh-Martyugin-Volkov
  - synchronization-games
  - EXPTIME-complete
---

# Complexity of `SynchroGame on Budget` (`arXiv:1205.2174v2` §4, Problem 2)

- **Origin Year:** **2012** (`arXiv:1205.2174v2`, May 2012; *IJFCS* 24(6):765–780, 2013, `DOI:10.1142/S0129054113400170`) — **14 years open**.
- **Significance:** Resolves the exact computational complexity of the synthesis problem uniting the two main topics of Fominykh–Martyugin–Volkov (2012/2013): two-player synchronization games (`SynchroGame` $\in \mathbf{P}$, `Short SynchroGame` $\in \mathbf{PSPACE}\text{-complete}$) and budget-bounded weighted synchronization (`Synchronizing on Budget` $\in \mathbf{PSPACE}\text{-complete}$). Unlike the unweighted game (`Short SynchroGame`), where Lemma 1 (*localization*) caps winning plays at $O(n^3)$ moves, positive transition weights break localization and force exponential-length alternating plays, elevating the complexity from $\mathbf{PSPACE}$ to $\mathbf{EXPTIME}$-complete.

## Exact Primary-Source Statement

From Födor M. Fominykh, Pavel V. Martyugin, and Mikhail V. Volkov, *"P(l)aying for Synchronization"*, `arXiv:1205.2174v2` (`main.tex`):

**Definitions (§2 lines 99–107 & §3 lines 540–548, 584):**
- A *deterministic weighted automaton* (DWA) is a triple $\mathcal{A} = (Q, \Sigma, \gamma)$, where $(Q, \Sigma)$ is a complete DFA and $\gamma : Q \times \Sigma \to \mathbb{Z}_+$ is a positive integer cost function (with values of $\gamma$ and $B$ given in binary, §3 line 584).
- For $w = a_1 \cdots a_k \in \Sigma^*$ and $q \in Q$, $\gamma(q, w) = \sum_{i=0}^{k-1} \gamma(q \cdot (a_1 \cdots a_i), a_{i+1})$ and $\gamma(w) = \max_{q \in Q} \gamma(q, w)$ (also noting the sum variant $\gamma_{\mathrm{sum}}(w) = \sum_{q \in Q} \gamma(q, w)$ in §3 lines 546–548).
- In the synchronization game on $\mathcal{A}$, Alice (first) and Bob alternate choosing letters $a_1, a_2, \dots \in \Sigma$; Alice wins when $|Q \cdot (a_1 \cdots a_k)| = 1$.

**Open Problem 2 (§4 `Open problems`, lines 741–756):**
> **SynchroGame on Budget:** *Given a DWA $\mathcal{A}=(Q,\Sigma,\gamma)$ and a positive integer $B$, is it true that Alice can win the synchronization game on $\mathcal{A}$ with a sequence $w$ of moves satisfying $\gamma(w)\le B$?*
>
> **Problem.** Find the computational complexity of **SynchroGame on Budget**.
>
> Clearly, the results of the present paper imply that **SynchroGame on Budget** is PSPACE-hard.

## Resolution Verdict (Reported — Gate 5 PASS `2026-12-04T19:02:29Z`)

**SETTLED: `SynchroGame on Budget` is $\mathbf{EXPTIME}$-complete** (under polynomial-time many-one reductions; holds identically for both the primary max-cost $\gamma(w) = \max_{q \in Q} \gamma(q,w)$ and the sum-cost variant $\gamma_{\mathrm{sum}}(w) = \sum_{q \in Q} \gamma(q,w)$ of §3 lines 546–548, whereas if $\gamma$ and $B$ are given in unary it is $\mathbf{PSPACE}$-complete).
- **Upper Bound (`PROOF.md` Theorem 1):** Markov cost-vector compression $(c(p))_{p \in Q} \in (\{0, \dots, B\} \cup \{\bot\})^Q$ places the problem in $\mathbf{APSPACE} = \mathbf{EXPTIME}$.
- **Lower Bound (`PROOF.md` Theorem 2):** Direct polynomial-time reduction from any $\mathbf{APSPACE} = \mathbf{EXPTIME}$ alternating Turing machine $M$ using space $m = \operatorname{poly}(|x|)$, using a persistent dummy sink coin $z$, a one-shot initialization gate $q_{\mathrm{start}}$, bipartite turn layers $Q_A \sqcup Q_B$, and cost-$(B+1)$ penalties to simulate $2^{O(m)}$-step alternating computations.
- **Verification & Novelty Gates:** Author [verify.py](verify.py) `ALL CHECKS PASSED` (`EXIT=0`), independent mechanical check (`check-2`, `notes/check-2.md`) `PASS`, blind adversarial audit (`audit-2`, `AUDIT.md` Pass 2) `PASS`, Gate 2 & Gate 3 novelty checks (`watch-a`, `notes/novelty-gate2.md`, `notes/novelty-gate3-watch-a.md`) `PASS (NOVEL)`, Coordinator Gate 5 `PASS`.

## Gate 1 Novelty Receipt (`2026-12-04T18:32Z–18:36Z`)

- **`targets/` collision check:** `0` existing targets on `1205.2174`, `Fominykh`, `Martyugin`, `SynchroGame on Budget`, or `Road Coloring game` (`volkov-2508.15655-conjB2` is on Volkov's 2025 Černý-threshold list).
- **`tools/novelty_grep.py "1205.2174" "SynchroGame" "Road Coloring game" "Fominykh"`:** `0` hits across `172` watch files.
- **`tools/isitsolved_watch.py query "1205.2174" "SynchroGame" "Road Coloring"`:** `0` hits.
- **`gh search code`:** `0` mathematical/complexity matches for `SynchroGame` or `Fominykh` synchronization.
- **2012–Dec 2026 Citation & Literature Sweep:**
  - Inspected `arXiv:1205.2174v2` (same content as *IJFCS* 24(6), 2013).
  - Checked all Crossref & OpenCitations citers of `10.1142/S0129054113400170` (`5` OpenCitations / `7` Crossref) and `10.1007/978-3-642-31606-7_14` (`3` OpenCitations / `4` Crossref): Chistikov–Martyugin–Shirmohammadi (*FoSSaCS 2016* / HAL 2019, 1-player cost-optimal synchronization on DFA/NWA, PSPACE-complete), Montoya–Nolasco (*ENTCS 2018*, planar automata games), Hoffmann (*2023*, Parikh automata), Fernau–Wolf–Yamakami (*I&C 2023*, DPDA synchronization), Fernau–Haase–Hoffmann (*FUN 2022*, `LIPIcs.FUN.2022.14`, unweighted subclasses), Fernau–Haase–Hoffmann–Volkov (*NCMA 2024* `arXiv:2409.06971` and *JALC 2025* `arXiv:2512.11007`, unweighted DS-automata), and Volkov et al. (`arXiv:2601.18362v1`, Jan 2026, adversarial synchronization length).
  - **0 prior complexity settlements of `SynchroGame on Budget` found through Dec 2026.**
