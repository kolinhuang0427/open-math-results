---
status: reported
reported_utc: 2026-12-29T12:58:41Z
owner: scout-3
updated: 2026-12-29T12:58:41Z
identifiers:
  - doi:10.4086/cjtcs.1999.009
---

# Kosa (CJTCS 1999, Art. 9) — Non-Necessity of Self-Obliviousness for Fast Linearizable Operations

- **Paper:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 9 (published 6 August 1999), `doi:10.4086/cjtcs.1999.009` (27.3 years old).
- **Primary VoR & OA status:** Verified `https://api.crossref.org/works/10.4086/cjtcs.1999.009` HTTP `200`, `https://doi.org/10.4086/cjtcs.1999.009` HTTP `200`, free OA PDF `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.pdf` (`HEAD 200`, `651,136` bytes), full LaTeX source `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.tex` (`178,601` bytes). *(Legacy MIT Press CJTCS copyright notice on `contents.html`: "Published by MIT Press. Copyright 1999 Massachusetts Institute of Technology.")*
- **Novelty / dedup checks run:** `targets/*kosa*` had no `self-oblivious` target (`targets/kosa-cjtcs1999.009-explicit-init/` targets the separate Theorem 1 footnote); `INDEX.md`/`RESULTS.md` 0 hits for `kosa`/`1999.009`/`self-oblivious`; `isitsolved_watch.py` 0 hits (`kosa` only matches unrelated `IIS-O-5294`); `novelty_grep.py` `0` lines across `0/592` files; web search clean. *(OpenAlex `$0` until `2026-12-25T04:40Z`; Semantic Scholar on `429` cooldown, skipped.)*

## Verbatim Open Question (`cj99-09.tex`, §1.1 & §6)

- **§1.1 (lines 465–468):**
  > Still unknown is the smallest possible worst-case completion time for a single operation that is not self-oblivious but does immediately commute with itself.
- **§6 Summary (lines 3837–3843):**
  > We determined a reasonably general algebraic property, self-obliviousness, such that if an operation is self-oblivious, then it could be optimized in a linearizable implementation assuming perfect process synchrony. However, we still do not know if we can optimize an operation that is not self-oblivious. The results in~\cite{cj99-09-14} support the hypothesis that self-obliviousness is necessary for optimizing a single operation.
- **Definition of self-obliviousness (§3.3, lines 2093–2102):**
  > Let $\alpha_1, \alpha_2, \ldots$ be operation sequences. $\FOP$ is self-oblivious if, whenever $\alpha_1 \circ \fop^1, \alpha_1 \circ \alpha_2 \circ \fop^2, \ldots, \alpha_1 \circ \alpha_2 \circ \cdots \circ \alpha_n \circ \fop^n, \ldots$ are legal, there exists an instantiation of return values for the operations in $\alpha_i$ for each $i \ge 1$, creating new sequences of operations $\alpha_i'$ for each $i \ge 1$, such that $\alpha_1' \circ \fop^1 \circ \alpha_2' \circ \fop^2 \circ \cdots \circ \alpha_n' \circ \fop^n \cdots$ is legal. It is assumed that no $\alpha_i$ contains a $\fop$ instance.

## Result

**ANSWERED (NO — self-obliviousness is NOT necessary; smallest worst-case completion time can be `0`):** See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).

We exhibit a **4-state, deterministic, total, prefix-closed** abstract data type `T` (initial state `s_0`, generic operations `FOP` and `TOGGLE`) such that:
1. `FOP` **fully commutes with itself** (in particular, immediately commutes with itself),
2. `FOP` is **NOT self-oblivious** (witnessed by `α_1 = ε`, `fop^1 = fop()(0)`, `α_2 = toggle()()`, `fop^2 = fop()(0)`, padded with `α_k = ε, fop^k = fop()(0)` for all `k >= 3`), and
3. Under Kosa's §3 perfect-clocks model (`u = 0`, constant message delay `d >= 1`), there is a **linearizable** MCS implementation `Π_2` for **any** set of objects `𝒪` of type `T` and **any** finite nonempty set of processes `P` achieving **`|FOP| = 0`** and **`|TOGGLE| = 2d`** (matching `Theorem \ref{selfopthm}`'s bounds), across all finite and countably infinite admissible executions.
