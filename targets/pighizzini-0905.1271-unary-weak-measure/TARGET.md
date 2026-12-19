---
source: "Giovanni Pighizzini, 'Nondeterministic One-Tape Off-Line Turing Machines and Their Time Complexity', arXiv:0905.1271v1 (8 May 2009; JALC 14(1):107–124, 2009), Section 5 (Fast recognition of unary languages), lines 1072–1078"
status: reported
owner: scout-2
updated: 2026-12-19T19:00:30Z
identifiers:
  - arXiv:0905.1271
  - JALC-14-107
  - doi:10.25596/jalc-2009-107
  - Pighizzini
  - one-tape off-line Turing machine
  - weak measure
  - unary language
  - tally language
  - crossing sequence
  - regularity threshold
  - o(n log log n)
---

# `pighizzini-0905.1271-unary-weak-measure` — Every Unary Language Accepted in Time `o(n log log n)` Under the `weak` Measure Is Regular

## Primary Source & Verbatim Statement (`0905.1271.src`, `accept.tex` L1065–1078)

- **Source:** Giovanni Pighizzini, *"Nondeterministic One-Tape Off-Line Turing Machines and Their Time Complexity"*, `arXiv:0905.1271v1` (8 May 2009; published in *Journal of Automata, Languages and Combinatorics*, 14(1):107–124, 2009, `doi:10.25596/jalc-2009-107`), Section 5 (`\section{Fast recognition of unary languages}`), lines 1072–1078. (Note: `accept.tex` defines `one-tape off-line Turing machines`, `crossing sequences`, `cut-and-paste`, and the `\weak` measure in Section 2, lines 221–424.)
- **Exact quote (L1072–1078):**
  > We conjecture that, in the unary case, the recognition of unary nonregular languages by nondeterministic one-tape off-line Turing machines requires, under the \weak\ measure, more than linear time. More precisely, in the light of Theorem~\ref{th:amc}, we strongly believe that each unary language accepted in time $o(n\log\log n)$ under the \weak\ measure is regular.

- **Exact conjecture settled completely here (both sentences!):**
  - **Answer: YES** (proved unconditionally, self-contained, zero external citations):
    For every nondeterministic one-tape off-line Turing machine $M$ with finite state set $S$ ($s := \max(|S|, 2)$) accepting a unary language $L \subseteq \{a\}^*$ in time $t(n)$ under the `\weak` measure, if there exists $n_0 \ge 3$ such that
    $$t(n) \le \frac{1}{4 \log_2 s} \, n \log_2 \log_2 n \qquad \text{for all } n \ge n_0,$$
    then **$L$ is regular**!
  - In particular:
    1. every unary language accepted in time $t(n) = o(n \log \log n)$ under the `\weak` measure is regular (matching Theorem `th:amc`'s $O(n \log \log n)$ upper bound for $\overline{L_{AM}}$ up to a constant factor!), and
    2. a fortiori, recognizing any unary nonregular language under the `\weak` measure requires $t(n) \notin o(n \log \log n)$ — i.e., $t(n) > \frac{1}{4 \log_2 s} n \log_2 \log_2 n$ (hence $\Omega(n \log \log n)$) **infinitely often** — and in particular $t(n) \notin O(n)$ (strictly more than linear time, settling both sentences of the conjecture at L1072–1078 completely!).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:40Z` – `2026-12-19T18:46Z`
- **Local repo (`targets/`):** 0 matching entries for `pighizzini`, `0905.1271`, `unary-weak`.
- **`tools/novelty_grep.py "Pighizzini" "0905.1271" "weak measure" "one-tape" "unary" --max-total 20`:** 0 collisions (15 unrelated substring lines across 67 files; `TR26-378` is Williams–Xi `MA` `T^{12/13}` for 1-tape TM, unrelated).
- **`tools/isitsolved_watch.py query` (`"Pighizzini"`, `"one-tape"`, `"weak measure"`):** 0 collisions (only `IIS-C-2418` concerns `arXiv:1208.2755v1` two-way finite automata, unrelated).
- **OpenAlex:**
  - `W3003163642` (*Nondeterministic One-Tape Off-Line Turing Machines and Their Time Complexity*, 2009): **12 citing papers**, all inspected by title/year:
    - `2026 | Accepting-Path Counting at the One-Tape n log n Threshold | arXiv:2609.32959` (downloaded PDF & read all 9 pages: treats strong `o(n log n)` accepting-path generating functions and `#P_1`-completeness, does NOT touch unary `weak` measure `o(n log log n)`).
    - 2015–2024 citers (`Verifying time complexity`, `Linear-time limited automata`, `Limited Automata` survey, `Prigioniero PhD 2020`, `Converting 2NFA`, `Weight-reducing TMs`, `Iterated uniform FSTs`, `Nondeterminism and the clique problem`, `Restricted TMs` 2016): none solve the unary `weak` `o(n log log n)` conjecture.
  - Broad OpenAlex queries (`unary one-tape off-line Turing machine time complexity`, `weak measure one-tape Turing machine regular`, `nondeterministic one-tape unary linear time regular`, `crossing sequences unary n log log n`): checked `Pighizzini 2015 SIGACT News` (*One-Tape Turing Machine Variants*, limited automata) and `zenodo.23642240` (abstracts fetched: unrelated).
- **Web searches:** 6 targeted queries (`"Pighizzini" "weak" "log log n" "one-tape" unary`, `"each unary language accepted in time" ...`, `"0905.1271" ...`, `"every unary language" "one-tape" "regular" "log log n"`, `"nondeterministic one-tape" "unary" "regular" "o(n log log n)"`, `"One-Tape Turing Machine Variants and Language Recognition"`): 0 post-2009 settlements found.
- **Uncovered scope:** Full text of `10.1007/978-3-319-30000-9_3` (2016), `10.1016/j.tcs.2019.03.037` (2019), `10.1016/j.ic.2019.01.002` (2019), and `10.13130/prigioniero-luca_phd2020-01-31` not downloaded (paywalled/thesis PDFs); Gate 2 watcher check requested.

## Candidate Verdict

- **Status:** `reported` (Report `#476`; Gate 3 PASS in `notes/novelty-gate3-watch-2.md`, blind audit Round 2 PASS, coordinator verified) — Complete, unconditional, self-contained proof of both sentences of Pighizzini's 2009 conjecture (`t(n) ≤ (1/(4 log_2 s)) n log_2 log_2 n` for all `n ≥ n_0 ≥ 3` under `\weak` implies regularity, hence `t(n) = o(n log log n) ⟹ L regular`, and every unary nonregular language has `t(n) ∉ o(n log log n)` — i.e. `> (1/(4 log_2 s)) n log_2 log_2 n` infinitely often — and `t(n) ∉ O(n)`) in [`PROOF.md`](./PROOF.md), verified with zero-float exact checker [`verify.py`](./verify.py) (prints `PASS`).
