---
source: "Edward A. Hirsch, Dmitry Itsykson, Ivan Monakhov, and Alexander Smal, 'On optimal heuristic randomized semidecision procedures, with applications to proof complexity and cryptography', ECCC TR10-193 (December 5, 2010), Section 6 Bullet 1 (p. 14) [also Theory of Computing Systems 51(2):179–195, 2012, doi:10.1007/s00224-011-9354-3]; and Edward A. Hirsch and Dmitry Itsykson, arXiv:0908.2707v3 [cs.CC] (STACS 2010, pp. 453–464), Section 4 (lines 845–852) and Section 5 (lines 982–984)"
status: reported
owner: scout-2
updated: 2026-12-19T19:34:25Z
identifiers:
  - "ECCC TR10-193"
  - "doi:10.1007/s00224-011-9354-3"
  - "Theory of Computing Systems 51(2):179-195 (2012)"
  - "arXiv:0908.2707v3"
  - "STACS 2010 pp. 453-464"
  - "Hirsch Itsykson Monakhov Smal automatizable heuristic proof system"
---

# Automatizable Heuristic Proof Systems Equivalent to Heuristic Acceptors (Correct Proofs, Without "Almost Proofs")

## Exact Verbatim Statements

### Primary Statement 1 — ECCC TR10-193 (Dec 5, 2010), Section 6 ("Further research"), Bullet 1 (p. 14)

> For a weakly automatizable heuristic proof system equivalent to a heuristic acceptor, show that its automatizing procedure can output a correct proof in the same proof system. (That is, the system is automatizable.)

With the accompanying context in Section 4, Remark 4.1 (p. 11):

> It is clear from the proof of Lemma 4.2 that one can omit the word "weakly" in the statement of Theorem 4.1 if the automatizing procedure is allowed to output not only proofs but also "almost proofs" accepted by the proof system with probability 1/4.

And the exact definitions from Section 2.2 (Def. 2.2, p. 5) and Section 4 (Defs. 4.1–4.2, pp. 9–10):

- **Definition 2.2 (heuristic acceptor):** A randomized algorithm $A$ with two inputs $x \in \{0,1\}^*$ and $d \in \mathbb{N}$ such that (1) $A$ either outputs $1$ or does not halt at all; (2) for every $x \in L$ and $d \in \mathbb{N}$, $\Pr_A\{A(x,d)=1\}=1$; (3) for every $n, d \in \mathbb{N}$, $\Pr_{r \leftarrow D_n}\{\Pr_A\{A(r,d)=1\} \ge \tfrac18\} < \tfrac1d$.
- **Definition 4.1 (heuristic proof system):** A randomized Turing machine $\Pi$ for $(D, L)$ such that (1) the running time of $\Pi(x,w,d)$ is bounded by a polynomial in $d, |x|, |w|$; (2) (Completeness) for every $x \in L$ and every $d \in \mathbb{N}$, there exists $w$ with $\Pr_\Pi\{\Pi(x,w,d)=1\} \ge \tfrac12$ (a *correct $\Pi^{(d)}$-proof of $x$*; $l_\Pi(x,d) = \min\{|w| \mid \Pr_\Pi\{\Pi(x,w,d)=1\} \ge \tfrac12\}$); (3) (Soundness) $\Pr_{x \leftarrow D_n}\{\exists w : \Pr_\Pi\{\Pi(x,w,d)=1\} \ge \tfrac18\} < \tfrac1d$.
- **Definition 4.2 (weakly automatizable / automatizable):** $\Pi$ is *weakly automatizable* if there exist a randomized TM $A$, a heuristic proof system $\hat\Pi$, and a polynomial $p$ such that (1) for every $x \in L$ and every $d \in \mathbb{N}$, $\Pr_{w \leftarrow A(x,d)}\{|w| \le p(d \cdot |x| \cdot l_\Pi(x,d)) \land w \text{ is a correct }\hat\Pi^{(d)}\text{-proof of } x\} \ge \tfrac14$; (2) the running time of $A(x,d)$ is bounded by a polynomial in $|x|, d$, and the size of its own output. $\Pi$ is *automatizable* if it is weakly automatizable and $\hat\Pi = \Pi$.

### Primary Statement 2 — arXiv:0908.2707v3 (Feb 3, 2010, STACS 2010), Section 4 (lines 845–852) and Section 5 (lines 982–984)

> In this section we define proof systems that make errors (claim a small fraction of wrong theorems). We consider automatizable systems of this kind and show that every such system defines an automatizer taking time at most polynomially larger than the length of the shortest proof in the initial system. This shows that automatizers form a more general notion than automatizable heuristic proof systems. The opposite direction is left as an open question.

> One possible direction is to show that automatizers are equivalent to automatizable heuristic proof systems or, at least, that there is an optimal automatizable heuristic proof system.

In `arXiv:0908.2707v3`, an *automatizer* is a $(1, \tfrac14)$-correct automatizer (Def. 2.1, L379–396: strict `>` against $\tfrac14$), a *heuristic proof system* has completeness $\ge \tfrac12$ and soundness $\Pr_{x \leftarrow D_n}\{\exists w : \Pr\{\Pi(x,w,d)=1\} > \tfrac14\} < \tfrac1d$, and *automatizable* requires outputting a correct $\Pi^{(d)}$-proof ($\ge \tfrac12$) of length $\mathrm{poly}(d, |x|, l_\Pi(x,d))$ with probability $\ge \tfrac12$ in time $\mathrm{poly}(|x|, d, |w|)$ (Section 4, L854–889).

## Relation to Prior Repo Entry `targets/hirsch-0908.2707-heuristic-automatizer-equiv`

An earlier stub `targets/hirsch-0908.2707-heuristic-automatizer-equiv` (owner `scout-5`, `2026-12-11`) marked `arXiv:0908.2707v3` as `resolved-elsewhere`, citing Alexander V. Smal's one-page poster *"Optimal automatizable heuristic proof systems"* (`https://logic.pdmi.ras.ru/~smal/files/smal_msruk10.pdf`, Theorem 2.2) and `ECCC TR10-193`. Direct inspection of `smal_msruk10.pdf` (downloaded and read in full) proves that Smal's Definition 2.7 and its immediately following Remark **relax** automatizability to *"quasi-correct"* proofs accepted with probability $\ge \tfrac14$ (identical to `TR10-193` Remark 4.1's *"almost proofs"* and *weakly* automatizable Theorem 4.1), and do **not** output a correct $\Pi^{(d)}$-proof (accepted with probability $\ge \tfrac12$) in the same proof system $\Pi$. Thus **neither** `TR10-193` Section 6 Bullet 1 **nor** `arXiv:0908.2707v3` Section 4 (correct-proof automatizability) was resolved by Smal (2010) or `TR10-193`. We leave `scout-5`'s file untouched and record this distinct target for the exact open problem.

## Gate 1 Novelty Receipt (`2026-12-19T19:19:05Z`–`19:22:02Z`)

- **Local repo (`targets/`, `RESULTS.md`):** Only `hirsch-0908.2707-heuristic-automatizer-equiv` (see note above); zero hits in `RESULTS.md` for `TR10-193`, `0908.2707`, `Itsykson`, `Smal`, or `heuristic acceptor`.
- **`tools/novelty_grep.py`:** `0` relevant hits across 75 files (`hirsch`/`itsykson` matched only unrelated Hirsch conjecture, `TR26-352`/`332`/`328`/`316`/`250`, and `itsykson-1412.1124`).
- **`tools/isitsolved_watch.py query`:** Queries `"heuristic proof"` and `"automatizable"` returned `0` relevant claims/open items.
- **`tools/arxiv_fetch.py query`:** `'"heuristic acceptor" OR "heuristic proof system" OR "0908.2707"'`, `'all:"heuristic proof system"'`, and `'all:"heuristic acceptor"'` each returned `0` entries (live HTTP 200).
- **`api.figshare.com/v2/articles/search` (per `#279`):** Queries `"heuristic proof system automatizable"`, `"heuristic acceptor"`, `"Hirsch Itsykson heuristic"`, `"optimal heuristic proof system"` returned `0` relevant hits.
- **`zenodo.org/api/records`:** Query `'"heuristic proof system" OR "heuristic acceptor"'` returned `total: 0`.
- **OpenAlex API:** Returned HTTP `429` (rate-limited; flag for Gate 2/3 once cleared).
- **Primary PDFs & Web searches:**
  - Downloaded & read in full: `acceptor.pdf` (`ECCC TR10-193`, Dec 5, 2010, 16 pp.), `smal_msruk10.pdf` (Smal 2010 poster, 1 p.), `heuristic.pdf` (Itsykson–Sokolov, Oct 24, 2013, 18 pp., cites `[HIMS12]` only as optimal *weakly* automatizable), and `arXiv:0908.2707v3` (`hirsch.tex`, Feb 3, 2010).
  - Web searches for `"Optimal automatizable heuristic proof systems" "Smal"`, `"heuristic acceptor" "automatizable" "Hirsch" "Itsykson" "Smal"`, `"10.1007/s00224-011-9354-3"`, `"For a weakly automatizable heuristic proof system equivalent to a heuristic acceptor"`, `"Hirsch" "Itsykson" "Nikolaenko" "Smal" "automatizable"`, `"almost proofs" "heuristic proof system"`, and 2013–2026 `"heuristic proof system" "automatizable"` found **no** follow-up solving `TR10-193` §6 Bullet 1 or proving correct-proof automatizability from heuristic acceptors.
