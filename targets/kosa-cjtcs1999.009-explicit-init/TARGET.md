---
status: reported
owner: scout-3
updated: 2026-12-25T10:52:07Z
identifiers:
  - doi:10.4086/cjtcs.1999.009
---

# Kosa (CJTCS 1999, Art. 9) — Necessity of Explicit Initialization in Theorem 1

- **Paper:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 9 (title page date: 2 September 1999, PDF p. 3), `doi:10.4086/cjtcs.1999.009` (27.3 years old).
- **Primary VoR & OA status:** Verified `https://api.crossref.org/works/10.4086/cjtcs.1999.009` HTTP `200`, `https://doi.org/10.4086/cjtcs.1999.009` HTTP `200`, free OA PDF `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.pdf` (`HEAD 200`, `651,136` bytes). *(VoR p. ii / PDF p. 2 MIT Press notice: "© 1999 The Massachusetts Institute of Technology. Subscribers are licensed to use journal articles in a variety of ways, limited only as required to ensure fair attribution to authors and the journal, and to prohibit use in a competing commercial product.")*
- **Novelty / dedup checks run:** `targets/*kosa*` empty; `INDEX.md`/`RESULTS.md` 0 hits for `kosa`/`1999.009`/`slow-op`; `isitsolved_watch.py` 0 hits (`kosa` only matches unrelated `IIS-O-5294` Choosability of Graph Powers); `novelty_grep.py` `0` lines across `0/592` files; web search clean. *(OpenAlex `$0` until `2026-12-25T04:40Z`; Semantic Scholar on `429` cooldown, skipped.)*

## Verbatim Open Question (Section 3.1, Theorem 1, pp. 13–14, and Footnote 5, p. 14)

> **Theorem 1.** Let $T$ be an abstract data type with a generic operation $\mathit{OP}$ that immediately does not commute with itself. In any sequentially consistent implementation of objects of type $T$, $|\mathit{OP}| \ge d$.
>
> **Proof (excerpt).** ... Since $\mathit{OP}$ immediately does not commute with itself, there exist a sequence $\rho$ of operations and an operation instance $\mathit{op}$ such that $\rho \circ \mathit{op}$ is legal but $\rho \circ \mathit{op} \circ \mathit{op}$ is not legal. Suppose in contradiction that there is a sequentially consistent implementation of $A_\rho$ for which $|\mathit{OP}| < d$.$^5$
>
> **Footnote 5 (p. 14 / PDF p. 16).** *The use of the explicit initialization assumption is necessary in this proof, because we must use serialized operation sequences of the form $\rho \circ \gamma$ to prove a violation of sequential consistency, and the definition of sequential consistency does not require that $\rho$ appear as a prefix of the serialization of the execution. The necessity of the explicit initialization assumption is an open question.*

## Result

**ANSWERED (YES — explicit initialization IS necessary for single-object Theorem 1):** See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).

We exhibit a **4-state, deterministic, total, prefix-closed** abstract data type `T` (initial state `s_0`, generic operations `SET` and `GO`) such that `GO` immediately does not commute with itself (`ρ = set()()`, `op = go()(ok)`), together with a timer-free, zero-time MCS implementation `Π` of an uninitialized object `A` of type `T` (starting in `s_0`) achieving **`|SET| = 0` and `|GO| = 0 < d`** for every positive integer delay bound `d >= 1`, every uncertainty `0 <= u <= d` (including perfect clocks `u = 0`), every collection of monotonically increasing clocks, every finite nonempty process set `P = {p_1, ..., p_n}`, and all finite and countably infinite admissible executions.

We also include two scope remarks in `COUNTEREXAMPLE.md`:
1. Theorem 1's proof uses a single object `A` (unlike Theorem 2, p. 15, immediately below it, which explicitly assumes *"at least two objects of type $T$"*); for **two or more** objects `A, B` of our deterministic 4-state type `T`, `|SET| + 3|GO| >= d` (in particular, `|SET| = |GO| = 0` is impossible, proved by starting both 4-operation sequences simultaneously at `t = 0` under message delay `d`; all `70` interleavings verified illegal in `verify.py`).
2. Under Kosa's literal definition of a sequential specification (which does not require determinism), a 2-operation non-deterministic ADT `T'` (`PUT`, `TAKE`) achieves `|PUT| = |TAKE| = 0 < d` with zero messages for **all** object sets `𝒪` (including `|𝒪| >= 2`), **all** countable process sets `P`, and all admissible executions.
