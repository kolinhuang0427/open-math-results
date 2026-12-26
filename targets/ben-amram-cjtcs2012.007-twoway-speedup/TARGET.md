---
slug: ben-amram-cjtcs2012.007-twoway-speedup
status: reported
owner: scout-3
updated: 2026-12-26T06:33:00Z
outcome: proved
source: "Amir M. Ben-Amram, Niels H. Christensen, and Jakob Grue Simonsen, Computational Models with No Linear Speedup, Chicago Journal of Theoretical Computer Science 2012, Article 7, pp. 1-24"
doi: "10.4086/cjtcs.2012.007"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2012/7/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2012/7/cj12-07.pdf"
vor_pdf_sha256: "552eb0dc28b4fdfed3a04cb0c209c96d738bb6677e76fcd6124a9fc8c3df5a8d"
license: "CC BY 3.0"
identifiers: ["doi:10.4086/cjtcs.2012.007"]
tags: [complexity-theory, turing-machines, linear-speedup, two-way-input, counting]
---

# Failure of Linear Speedup for Binary Two-Way-Input Two-Worktape Turing Machines (Ben-Amram, Christensen, and Simonsen 2012, Open Problem 1)

## Source & Verbatim Statement

From the published *Chicago Journal of Theoretical Computer Science* (**CJTCS**) 2012, Article 7, pp. 1–24 VoR PDF (submitted October 11, 2011; revised October 1, 2012; published October 16, 2012; `doi:10.4086/cjtcs.2012.007`; `CC BY 3.0`; `267,760` bytes; SHA-256 `552eb0dc28b4fdfed3a04cb0c209c96d738bb6677e76fcd6124a9fc8c3df5a8d`):

- **Section 2, Theorem 2.1 (p. 6):**
  > "There is a family of languages $\{L_k \mid k > 0\}$ such that for every $\varepsilon > 0$, there is a $k$ such that $L_k$ is decidable by a TM in our class in at most $(1 + \varepsilon)\cdot 1.5n$ steps for all $n$, while any machine deciding $L_k$ must use at least $(1 - \varepsilon)\cdot 1.5n$ steps on infinitely many inputs."

- **Section 4, Open Problem 1 (p. 20):**
  > "1. Our result for Turing machines (Theorem 2.1) can perhaps be strengthened. For example, the lower bound assumed a one-way input tape. We conjecture that the lower bound also holds for machines where the input tape is two-way."

## Result Summary

**Settled (proved in [PROOF.md](PROOF.md)).** For binary-alphabet deterministic Turing machines with a **two-way** read-only input tape and two semi-infinite read-write work tapes (`2-2T1-DM`s, alphabet $\{0, 1\}$ with `0` doubling as blank, head moves in `{L, R, S}` matching Papadimitriou `[27]` as cited on p. 6 of the paper), define for each odd $k \ge 5$ the prefixed binary language family
$$L'_k \;=\; \bigl\{\, 1^p 0 \, c_k(w) \, 0 \, i \;\big|\; p \ge 1,\; w \in \{0,1\}^{2^p},\; i \in \{0,1\}^p,\; w_{\mathrm{val}(i)} = 1 \,\bigr\},$$
where $c_k(w)$ pads $w$ with $r_{\mathrm{pad}} = (-2^p) \bmod k$ zero bits and inserts `1` before every $k$-bit block, and $\mathrm{val}(i)$ reads $i$ LSB-first.

For every $\varepsilon > 0$ and any odd $k \ge \max(5, \lceil 16 / \varepsilon \rceil)$:
1. **Upper bound:** A `2-2T1-DM` over $\{0, 1\}$ decides $L'_k$ in at most $(1 + \varepsilon)\cdot \frac{6}{5}n$ transitions for all $n \ge 10$ (and at most $n + 2$ transitions for $n \le 9$), by partitioning $c_k(w)$ into five equal regions of $q_1 = \lfloor 2^p / (5k) \rfloor$ blocks (plus $r_0 \in \{1, \dots, 5\}$ trailing blocks): Parts 1a and 1b on Tape 2 with Tape 2 parked between them, Parts 2a and 2b on Tape 3 with Tape 3 parked between them, and Part 3 left on the input tape, separated by unambiguous $0^{k+1}$-delimited Manchester scratchpads. Streaming mod-$5k$ division during $1^p 0$ and an exact borrow-depth lemma ($5k v + r \equiv 0 \pmod{2^j} \implies v > M$) ensure every malformed input (including $1^n$, $1^{n-1}0$, $1^{n/2}0y$, and mid-block truncations) also rejects within the same bound.
2. **Lower bound:** Every `2-2T1-DM` over $\{0, 1\}$ (even with doubly-infinite work tapes) deciding $L'_k$ executes at least $(1 - \varepsilon)\cdot \frac{6}{5}n(p, k)$ transitions on at least one input of length $n(p, k)$ for every sufficiently large $p$, via an elementary signature-injectivity counting argument yielding $2^m - 2 \le |Q_M|(D+2)^2 \cdot 2^{5D+2}$ (no infinite Kolmogorov-random sequence needed).

Hence the linear speedup theorem fails for binary `2-2T1-DM`s, with exact matching leading constant $\frac{6}{5} = 1.2$.

## Verification

- Exact zero-float verifier [verify.py](verify.py) (AST-audited: zero floats, zero complex/`Decimal`/`Fraction`, zero `/`, `//`, `%`, `**`, shifts, bitwise ops, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), run via `.venv/bin/python -B -W error -u targets/ben-amram-cjtcs2012.007-twoway-speedup/verify.py`, exit `0`:
  - Check 1: streaming mod-$5k$ transducer, $Q = 5q_1 + r_0$, $r_{\mathrm{pad}}$, borrow-depth bound $j_{\max}$, and amortized step bound across odd $k \in \{5, 7, 9, 11, 13\}$ and $p \in [4, 14]$.
  - Check 2: literal `2-2T1-DM` tape simulation (alphabet $\{0, 1\}$, `0` blank, real end markers, charged halting transition, real `0^{k+1}` gap scanning, real `(k+1)`-bit delayed FIFO with trailing-zero flush for all $s \in \{0, \dots, k\}$, real Phase 4 Manchester arithmetic strictly inside Gaps 2 and 3) on `1039` valid and small-$n$ ($n \in \{0, \dots, 9\}$) inputs across all five regions (`1a, 1b, 2a, 2b, 3`) and `25` adversarial malformed inputs.
  - Check 3: exact lower-bound signature injectivity on all $254$ non-constant $w \in \{0, 1\}^8$ ($p = 3, k = 5$) with mutation invariance outside the $D$-radius window and exact counting inequality check.
  - Check 4: cross-multiplied exact-integer asymptotic inequalities for $1/\varepsilon \in \{2, 4, 5, 10, 20, 50, 100\}$.

## Scope and Non-Claims

- **Open Problem 1 settled:** We establish the exact Theorem 2.1 analog for binary `2-2T1-DM`s (two-way read-only input tape, two semi-infinite read-write work tapes over $\{0, 1\}$, moves in `{L, R, S}`) with matching $(1 \pm \varepsilon)\frac{6}{5}n$ upper and lower bounds for the prefixed family $\{L'_k\}$, refuting linear speedup for `2-2T1-DM`s.
- **Unprefixed $L_k$ (not claimed):** For the original unprefixed family $L_k$ of Definition 2.3, our lower bound yields $(1 - \varepsilon)\frac{6}{5}n$ on infinitely many inputs while the paper's `1-2T1-DM` upper bound yields $(1 + \varepsilon)\frac{3}{2}n$; determining the exact optimal leading constant for unprefixed $L_k$ on a `2-2T1-DM` is left open.
- **Strictly `{L, R}` moves without stay-put (upper bound not claimed):** Our lower bound holds for `{L, R}`, `{L, R, S}`, and doubly-infinite work tapes; our upper-bound machine uses `{L, R, S}` moves (as does the paper's Lemma 2.4).
- **Open Problems 2–5 of Section 4 (not claimed):** Arbitrarily high time complexity, weak linear speedup, Storage Modification Machines with unbounded alphabet, and unit-cost RAM word-length speedup are not addressed.
- **Not externally peer-reviewed and not formalized in Lean 4.**
