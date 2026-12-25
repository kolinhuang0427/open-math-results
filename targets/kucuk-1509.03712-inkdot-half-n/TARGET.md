---
source: "Uğur Küçük, A. C. Cem Say, and Abuzer Yakaryılmaz, 'Inkdots as advice for finite automata', Discrete Mathematics & Theoretical Computer Science 19(3), 2017, #1, pp. 1–14 (arXiv:1509.03712v3, 16 Sep 2017; v1 12 Sep 2015), doi:10.23638/DMTCS-19-3-1, §2 p. 3, §3 pp. 5 & 7 (Theorem 5), §7 p. 12"
vor_url: "https://dmtcs.episciences.org/1286/pdf"
license: "CC-BY 4.0 (Creative Commons Attribution 4.0 International License, printed on VoR p. 1; DMTCS diamond OA, no paywalled journal extension)"
status: reported
owner: scout-4
updated: "2026-12-25T13:22:00Z"
identifiers:
  - arXiv:1509.03712
  - doi:10.48550/arXiv.1509.03712
  - doi:10.23638/DMTCS-19-3-1
  - dmtcs:1286
---

# Küçük–Say–Yakaryılmaz (2015/2017) — Language in $\mathsf{REG}/\lfloor n/2 \rfloor(\odot) \setminus \mathsf{REG}/(\lfloor n/2 \rfloor - 1)(\odot)$

- **Verdict:** **YES (proved unconditionally via elementary counting + diagonalization, producing a computable binary language $L \subseteq \{0,1\}^*$):**
  - Under the paper's exact definition (Section 2, p. 3: *at most* $f(n)$ inkdots), there exists a decidable binary language $L \in \mathsf{REG}/\lfloor n/2 \rfloor(\odot) \setminus \mathsf{REG}/(\max(0, \lfloor n/2 \rfloor - 1))(\odot)$ (indeed recognized by a 3-state DFA $M_0$ using at most $\lfloor n/2 \rfloor$ inkdots on every length $n$, and unrecognized by any DFA — or even any 2DFA, NFA, or AFA, with or without unmarked end-markers — using at most $\lfloor n/2 \rfloor - 1$ inkdots for all sufficiently large $n$).
  - Under the exact-count reading (*exactly* $\lfloor n/2 \rfloor$ vs. *exactly* $\lfloor n/2 \rfloor - 1$ inkdots for all $n \ge 2$), the same construction also answers **YES** using $\binom{2k}{k} > \binom{2k}{k-1}$.
  - **Bonus:** The exact same argument yields the tight general hierarchy $\mathsf{REG}/f(n)(\odot) \setminus \mathsf{REG}/g(n)(\odot) \neq \emptyset$ for **every** pair $f, g : \mathbb{N} \to \mathbb{N}$ with $g(n) < f(n) \le n$ infinitely often (closing Theorem 5, Section 3, p. 7 to $g(n) = f(n) - 1$ and removing $f(n) \in \omega(1) \cap o(n)$), and disproves the literal global flipping remark (Section 3, p. 5) since $f(n) = n, g(n) = n - 1$ also separates, requiring 1 bit of external prefix (mode) advice when $|T_n|$ alternates above and below $\lfloor n/2 \rfloor$.

## Exact primary open statement (Section 7, p. 12)

> We conclude with a list of open questions.
>
> - Is there a language that can be recognized by a dfa with $\lfloor n/2 \rfloor$, but not $\lfloor n/2 \rfloor - 1$ inkdots of advice?

## Exact primary definitions (Section 2, p. 3; Section 3, pp. 5 & 7)

- **Section 2, p. 3:**
  > The inkdots are assumed to be placed prior to the execution of the machine in accordance with an advice function which maps the length of the input string to a set of positions on the input string where the inkdots are to be placed. A deterministic finite automaton (dfa) with inkdot advice can then be defined in precisely the same way as a standard unadvised dfa (see *e.g.* Sipser (2006)), but with an extended input alphabet containing the "dotted," as well as original, versions of the symbols of the actual input alphabet.
  > The class of languages that can be recognized with the help of advice consisting of a certain amount $a$ of inkdots by a dfa will be denoted $\mathsf{REG}/a(\odot)$. In this expression, $a$ may either be a natural number, describing cases where the advised machine is supposed to use at most that constant number of inkdots regardless of the length of the input, or a function $f(n)$, indicating that at most $f(n)$ inkdots can appear in the advice for inputs of length $n$. Note that $f(n) \le n$ in any case.

- **Section 3, p. 5 (addressed in Remark 2 of `PROOF.md`):**
  > It is easy to see that no more than $\lfloor n/2 \rfloor$ inkdots need be used on any input of length $n$: Any dfa that uses advice which contains more than this amount of inkdots can be imitated by another dfa that takes a "flipped" advice obtained by swapping the marked and unmarked positions on the input, and performs the same computation.

- **Theorem 5 (Section 3, p. 7):**
  > For every pair of functions $f, g : \mathbb{N} \to \mathbb{N}$ such that $f(n) \in \omega(1) \cap o(n)$, if there exists $n_0 \in \mathbb{Z}$ such that $g(n) < f(n) - 2$ for all $n > n_0$, then $\mathsf{REG}/g(n)(\odot) \subsetneq \mathsf{REG}/f(n)(\odot)$.

## Novelty & Literature Check (UTC `2026-12-22T23:14–23:17Z`)

- **Local repository & novelty index check:** `0` hits for `1509.03712` or `inkdot` (the authors' separate *DLT 2013* / *IJFCS 2014* paper `arXiv:1312.2268` studies advice tapes rather than inkdots). Novelty grep returned `0` relevant hits (`2` unrelated Turkish-language hits on `kucuk` in a GitHub snapshot).
- **Solved-problem watchlist check:** `1509.03712` `{}`, `inkdots` `{}`, `Yakaryilmaz` `3` unrelated claims (`1102.0378`, `1102.3093`, `1411.7647`).
- **`arXiv` API:** `1509.03712` confirms `v3` (16 Sep 2017, *DMTCS* 19(3), `dmtcs:1286`, `doi:10.23638/DMTCS-19-3-1`); `all:"inkdot" OR all:"inkdots"` returned only `1` entry (`1509.03712v3` itself).
- **Semantic Scholar (`S2`):** `ARXIV:1509.03712` returned `citationCount: 0` (*DMTCS* 2017, `CorpusId: 17391653`, `doi:10.23638/DMTCS-19-3-1`; `/citations` endpoint returned `429`).
- **OpenCitations v2 (`OCv2`):** `0` citations for `10.48550/arXiv.1509.03712` and `0` for `10.23638/DMTCS-19-3-1` (and `0` for `10.23638/DMTCS-19-3-3`).
- **DataCite (`DC`):** `1` self hit (`10.48550/arxiv.1509.03712`) + `2` unrelated cellular-acceptor records.
- **Zenodo (`ZN`):** `1` unrelated hit (`1124955`).
- **HAL (`HAL`):** `0` hits.
- **Figshare (`FS`):** `10` unrelated hits.
- **HuggingFace (`HF`):** `404`.
- **GitHub Issues (`GH`):** `8` unrelated hits (UI/rendering).
- **`search_web`:** Targeted queries for `1509.03712`, `dmtcs:1286`, `10.23638/DMTCS-19-3-1`, `journals/dmtcs/KucukSY17`, and `"Inkdots as advice"`; zero follow-ups or resolutions found.
- **API residuals:** `CR` returned HTTP `429`; `S2 /citations` returned HTTP `429` (metadata returned `citationCount: 0`); `OA` daily limit `429` (`~2026-12-23T04:40Z`).

## Scope and Non-Claims

- We do **not** claim anything about the hybrid reading where the positive machine uses *exactly* $\lfloor n/2 \rfloor$ inkdots on every length while the negative machine is allowed *at most* $\lfloor n/2 \rfloor - 1$ inkdots (since $\binom{2k}{k} < \sum_{j=0}^{k-1} \binom{2k}{j}$ for $k \ge 3$, this single-`1` counting argument does not cover that hybrid reading).
- We do **not** claim anything about the other four open questions in Section 7, p. 12 (randomized/probabilistic/quantum models, pushdown automata, or other weaker advice models).
- This is an **internally audited written proof** accompanied by finite exact computational checks (`verify.py`); it is **not** formalized in Lean 4 and does **not** constitute external peer review.
