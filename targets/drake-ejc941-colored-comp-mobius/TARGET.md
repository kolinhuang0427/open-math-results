---
title: "Explicit Möbius function formula for arbitrary intervals in the m-colored composition poset"
source: "Brian Drake and T. Kyle Petersen, The m-colored composition poset, Electron. J. Combin. 14 (2007), #R23, Section 4 (p. 11)"
identifiers: ["doi:10.37236/941", "arxiv:math/0512369v1", "ejc:v14i1r23"]
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r23"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r23/pdf"
vor_pdf_sha256: "498f197da526a964f0ae3d71b0d8338e8666d7a0329d325cc6e07ea01b816088"
license: "Diamond open access (The Electronic Journal of Combinatorics)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T10:33:00Z"
---

# Explicit Möbius Function of Arbitrary Intervals in $\mathcal{C}^{(m)}$

**Problem source:** Brian Drake and T. Kyle Petersen, *The $m$-colored composition poset*, *The Electronic Journal of Combinatorics* **14** (2007), #R23 (14 pp.; submitted Oct 4, 2006; accepted Feb 13, 2007; published Feb 27, 2007; MSC 06A07, 05A99, 52B22; VoR PDF `144,782` bytes, SHA-256 `498f197da526a964f0ae3d71b0d8338e8666d7a0329d325cc6e07ea01b816088`).

## Verbatim Question (Section 4, p. 11)

> Although the Möbius function of lower intervals is either $-1$, $0$, or $1$, this is not the case for arbitrary intervals. Proposition 4.3 provides an example. We would like to have an explicit formula for the Möbius function of an arbitrary interval (perhaps in terms of counting “embeddings” as in [2]), but such a formula has eluded us so far.

## Definitions (Section 1, p. 2; Section 2, p. 6; Section 4, p. 9)

Fix $m \ge 1$ and an $m$-element color set $C = \{1, \omega, \dots, \omega^{m-1}\}$ (where $\omega$ is a primitive $m$-th root of unity). An *$m$-colored composition* of $n \ge 0$ is a tuple $\alpha = (\varepsilon_1 a_1, \dots, \varepsilon_k a_k)$ with $\varepsilon_i \in C$, positive integers $a_i \ge 1$, and $|\alpha| = \sum_{i=1}^k a_i = n$, with $\emptyset$ the unique composition of $0$. Let $\mathcal{C}^{(m)} = \bigcup_{n \ge 0} \mathrm{Comp}^{(m)}(n)$.

The covering relations $\alpha \prec \beta$ of $\mathcal{C}^{(m)}$ (with $\emptyset \prec (\varepsilon 1)$ for each $\varepsilon \in C$) add $1$ to a part, split a part $\varepsilon_j a_j$ into $\varepsilon_j(h+1), \varepsilon_j(a_j - h)$ ($0 \le h \le a_j - 1$), or insert a singleton $\varepsilon' 1$ with $\varepsilon' \ne \varepsilon_j$ at position $0 \le h \le a_j - 1$ inside/before part $j$ (omitting zero parts), or at the very end with $\varepsilon' \ne \varepsilon_k$ (explicitly included in the proof of Theorem 2.1, p. 6 as $s = k$, in Corollary 2.4, and in the urn model of Section 4, p. 9, though omitted from the formula in Section 1, p. 2). For $m = 1$, $\mathcal{C}^{(1)} \setminus \{\emptyset\}$ is isomorphic to binary subword order via $(a_1, \dots, a_k) \mapsto b^{a_1 - 1} a \cdots b^{a_k - 1}$.

## Resolution Summary

We give an explicit, non-recursive combinatorial formula for $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta)$ on every interval $[\alpha, \beta]$ in $\mathcal{C}^{(m)}$ for all $m \ge 1$ (proved in `PROOF.md`):

- **Theorem 1:** For $\alpha = (\delta_1 a_1, \dots, \delta_\ell a_\ell)$ and $\beta = (\varepsilon_1 b_1, \dots, \varepsilon_k b_k)$ in $\mathcal{C}^{(m)}$, call $j \in \{1, \dots, k\}$ *deletable* in $\beta$ if $b_j = 1$ and ($j = 1$ or $\varepsilon_{j-1} \ne \varepsilon_j$). Define a *valid block embedding* $\mathcal{B} = (B_1, \dots, B_\ell)$ of $\alpha$ into $\beta$ to be a tuple of nonempty subsets of $\{1, \dots, k\}$ satisfying:
  1. $\max(B_1) < \min(B_2) \le \max(B_2) < \cdots < \min(B_\ell)$ (for $\ell = 0$, the empty tuple $\mathcal{B} = ()$);
  2. $\varepsilon_i = \delta_r$ for all $r$ and all $i \in B_r$;
  3. every $j \in \{1, \dots, k\} \setminus \bigcup_{r=1}^\ell B_r$ is deletable in $\beta$;
  4. writing $B_r = \{i_1 < \cdots < i_t\}$, whenever $i_s + 1 = i_{s+1}$ we have $b_{i_s} \ge 2$.
  Set $u(B_r) = |\{s < t : i_s + 1 < i_{s+1}\}|$, $w(B_r) = |\{s < t : i_s + 1 = i_{s+1}\}|$, $v(B_r) = |\{i \in B_r : b_i \ge 2\}|$, and $S(B_r) = \bigl(\sum_{i \in B_r} b_i\bigr) - a_r$. Then (for all $\alpha, \beta \in \mathcal{C}^{(m)}$, including $\alpha \not\le \beta$),
  $$\mu_{\mathcal{C}^{(m)}}(\alpha, \beta) = (-1)^{|\beta| - |\alpha|} \sum_{\mathcal{B}} \prod_{r=1}^{\ell} \binom{u(B_r) + v(B_r)}{S(B_r) - w(B_r)},$$
  with $\binom{N}{K} = 0$ for $K < 0$ or $K > N$, and the empty product equal to $1$ for $\ell = 0$.
- **Method:** Using the urn-model dual CL-labeling of Drake–Petersen (Theorem 4.1, p. 10), we prove (Lemma 1) the exact bijection and label uniqueness of urn moves, (Lemma 2) a complete proof of length-$2$ monotonicity (Drake–Petersen Lemma 5.1, including constant-color runs of $1$'s), and (Lemma 3) an exact bijection between strictly decreasing maximal chains from $\beta$ down to $\alpha$ and marked valid block embeddings whose block loss generating polynomial is $y^{w(B_r)}(1+y)^{u(B_r)+v(B_r)}$.
- **Corollaries:** Setting $\ell = 0$ immediately recovers Proposition 4.2 ($\mu(\emptyset, \beta)$); setting $\alpha = (c_0 a)$ and $\beta = \omega_n = (c_0 1, c_1 1, \dots, c_0 1)$ ($m \ge 2$, $1 \le a \le n$) yields $\mu((c_0 a), \omega_n) = (-1)^{a-1} \sum_{t=a}^n \binom{n}{t} \binom{t-1}{a-1}$, recovering Proposition 4.3 ($2^n - 1$) at $a = 1$ and giving $-((n-2)2^{n-1} + 1)$ at $a = 2$; setting $m = 1$ yields the binary subword-order formula with $u(B_r) = 0$.

## Verification

- Full proof: `PROOF.md`.
- Command: `.venv/bin/python -B -W error -u targets/drake-ejc941-colored-comp-mobius/verify.py` (exit `0`, `0.25s`).
- Arithmetic/AST profile: imports `sys` only; zero floats, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `%`, `divmod`, `pow`, `round`, bitwise ops, shifts, `eval`, `exec`, `compile`, or `__import__`.
- Verbatim stdout:
  ```text
  COVER_LABELS_OK tops=560
  CL_AXIOMS_OK intervals=6255 stress=1144 lexmin_m2=3125
  THM1_DIRECT_OK exact=7713 dec=7713 bigger=452 noncomp=9689
  COROLLARIES_OK cor1=563 cor2=28 m1_spots=8
  NEG_MUTATIONS_OK no_adj=1 no_del=5 no_subw=1
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- This is an automated proof and finite verification artifact; it has **not** undergone external peer review and is **not** formalized in Lean 4, Coq, or Isabelle.
- The reduction from $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta)$ to strictly decreasing urn chains relies on Theorem 4.1 of Drake–Petersen (*Electron. J. Combin.* **14** (2007), #R23, p. 10) and the classical CL-shellability Möbius formula (Björner–Garsia–Stanley 1982, cited as [3] in Drake–Petersen); we prove Lemma 1 (urn-move bijection/label uniqueness), Lemma 2 (length-$2$ monotonicity), and Lemma 3 (decreasing-chain bijection) in full, and verify the dual CL-labeling axioms exhaustively on $6{,}255$ intervals plus higher-rank stress cases in `verify.py`, but do not reprove the uniqueness of weakly increasing chains in Theorem 4.1.
- `verify.py` verifies finite instances only (covering bijections, CL-labeling checks, direct recursive Möbius cross-checks, corollaries, and negative mutations); it does not substitute for the general proofs in `PROOF.md`.
- No claim is made about alternative partial orders on colored compositions or about the exact complexity of computing $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta)$ (beyond noting that the trace DP in Step 1 is polynomial in $|\beta|$ and $|\alpha|$).
