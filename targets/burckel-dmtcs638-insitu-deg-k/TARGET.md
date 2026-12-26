---
title: "Bounded-degree in situ programs do not exist for every degree-k Boolean mapping"
source: "Serge Burckel, Emeric Gioan, and Emmanuel Thome, Computation with No Memory, and Rearrangeable Multicast Networks, Discrete Math. Theor. Comput. Sci. 16:1 (2014), 121-142, Open problem 3(1) (p. 140)"
identifiers: ["doi:10.46298/dmtcs.638", "dmtcs:638", "hal:lirmm-00959964", "arXiv:1310.5380", "zbl:1291.90041"]
vor_url: "https://dmtcs.episciences.org/638"
vor_pdf_url: "https://dmtcs.episciences.org/638/pdf"
vor_pdf_sha256: "7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: disproved
owner: scout-4
updated: "2026-12-26T18:26:45Z"
---

# Burckel–Gioan–Thomé (2014), Open Problem 3(1): Bounded-Degree In Situ Programs over $\mathbb{F}_2$

**Problem source:** Serge Burckel, Emeric Gioan, and Emmanuel Thomé, *Computation with No Memory, and Rearrangeable Multicast Networks*, *Discrete Mathematics & Theoretical Computer Science* **16:1** (2014), 121–142 (`doi:10.46298/dmtcs.638`, `hal:lirmm-00959964`, `arXiv:1310.5380`, `zbl:1291.90041`; published Mar 10, 2014; **12.8 years** old; VoR PDF `391,522` bytes, `22` pp., SHA-256 `7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b`, zero errata).

## Definitions (§2 Definition 1, p. 125)

Let $S = \mathbb{F}_2 = \{0, 1\}$ and $n \ge 1$. An *in situ program* of a mapping $E : S^n \to S^n$ is a finite sequence of elementary assignments $(\psi_1, i_1), \dots, (\psi_m, i_m)$ with $\psi_r : S^n \to S$ and $i_r \in \{1, \dots, n\}$ such that sequentially executing $x_{i_r} := \psi_r(x_1, \dots, x_n)$ for $r = 1, \dots, m$ maps every $X \in S^n$ to $E(X)$. Each Boolean function $\psi : \mathbb{F}_2^n \to \mathbb{F}_2$ has a unique multilinear polynomial representation (algebraic normal form) in $\mathbb{F}_2[x_1, \dots, x_n] / \langle x_1^2 - x_1, \dots, x_n^2 - x_n \rangle$, whose total degree equals the minimum degree of any polynomial in $\mathbb{F}_2[x_1, \dots, x_n]$ representing $\psi$.

## Verbatim Open Problem (§6, p. 140)

> **Open problem 3** As mentioned in the introduction, natural subsequent questions are the following. Let $S = \{0, 1\}$ be the binary field, and $E : S^n \to S^n$ be a mapping the components of which are polynomials of degree at most $k$.
>
> 1. Does there always exist an in situ program of $E$ the assignments of which are polynomials of degree at most $k$?
> 2. If so, what is the maximum (over all such $E$) of the minimum (over all such in situ programs of $E$) number of assignments in the program?

## Result Summary

**Answer to Open Problem 3(1): NO** (for **every** $k \ge 2$, and for infinitely many $n$ for each $k$; hence Open Problem 3(2) is vacuous for every $k \ge 2$). Full self-contained proof in `COUNTEREXAMPLE.md`:

- **Lemma 1 (Parity Obstruction):** Whenever $k \le n - 2$, every bijective elementary assignment $x_i := \psi(x_1, \dots, x_n)$ with $\deg(\psi) \le k$ has the form $x_i \mapsto x_i + h(x_{-i})$ with $\deg(h) \le k \le n - 2$, which transposes $w(h) = |\{a \in \mathbb{F}_2^{n-1} : h(a) = 1\}| \equiv 0 \pmod 2$ disjoint pairs, and is therefore an **even** permutation in $\operatorname{Alt}(\mathbb{F}_2^n)$. Consequently, any bijection $E : \mathbb{F}_2^n \to \mathbb{F}_2^n$ admitting a degree-$\le k$ in situ program (even if augmented with arbitrary affine bijections from $\operatorname{AGL}(n, \mathbb{F}_2)$, which are also even for $n \ge 3$) must be even.
- **Lemma 2 (Self-Contained Frobenius–Zolotarev Lemma):** For every odd integer $M \ge 1$ and integer $a$ with $\gcd(a, M) = 1$, the multiplication permutation $\mu_{a, M}(x) = ax \bmod M$ on $\mathbb{Z}/M\mathbb{Z}$ satisfies $\operatorname{sgn}(\mu_{a, M}) = \bigl(\frac{a}{M}\bigr)$ (the Jacobi symbol).
- **Theorem 1 (Infinite Counterexample Family for Every $k \ge 2$):**
  1. For **every** $k \ge 2$ and every integer $m \ge 1$, set $n := 2mk + 1$ (so $n \ge 2k + 1 \ge k + 3 > k + 2$) and $d := 2^k - 1$. Under any $\mathbb{F}_2$-linear identification $\mathbb{F}_{2^n} \cong \mathbb{F}_2^n$, the power map $E(x) = x^{2^k - 1}$ is a bijection whose components have degree $\le k$ (with at least one component of exact degree $k$, by nonvanishing of the Moore determinant), yet by Lemma 2 and quadratic reciprocity its sign is $\bigl(\frac{2^k - 1}{2^n - 1}\bigr) = -\bigl(\frac{1}{2^k - 1}\bigr) = -1$ (odd). Hence $E$ has **no** degree-$\le k$ in situ program.
  2. For every $k \ge 2$ and every odd $n \ge k + 2$, the quadratic map $E(x) = x^3$ on $\mathbb{F}_{2^n} \cong \mathbb{F}_2^n$ already provides an odd-permutation counterexample of component degree $2 \le k$.
  3. Concrete minimal witness ($k = 2, n = 5$): on $\mathbb{F}_{32} = \mathbb{F}_2[t]/(t^5 + t^2 + 1)$, $E(x) = x^3$ fixes $0, 1$ and acts as a single $30$-cycle on $\mathbb{F}_{32} \setminus \{0, 1\}$ (sign $-1$), with all five coordinate polynomials of exact degree $2$.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/burckel-dmtcs638-insitu-deg-k/verify.py` (exit `0`; zero imports, pure-integer, AST-clean, zero floats/division/modulo/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  IRRED_OK f5=True f7=True
  WITNESS_K2_N5_OK bij=True cycles=[1, 1, 30] parity=1 anf_degs=[2, 2, 2, 2, 2]
  EVEN_SHEARS_K2_N5_OK total=2048 odd=0 deg3_monoms_even=15 agl_gens=25
  FAMILY_OK cases=5 k3_n7_degs=[3, 3, 3, 3, 3, 3, 3]
  ZOLOTAREV_OK odd_m_up_to=35 pairs=256
  PAPER_EXAMPLE_K2_N3_OK steps=6
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves Open Problem 3(1) of Burckel–Gioan–Thomé (*DMTCS* **16:1**, 2014, p. 140) unconditionally (**NO**) for every $k \ge 2$ (and makes Open Problem 3(2) vacuous for every $k \ge 2$). Note that for $k = 1$ (linear maps), the answer is **YES** for all $n \ge 1$ by §6 of the same paper.
- It does **not** settle which small pairs $(n, k)$ with $n \le k + 1$ (e.g., $(n, k) = (3, 2)$ or $(4, 2)$) admit degree-$\le k$ in situ programs, nor whether every *even* degree-$\le k$ bijection (or every non-bijective degree-$\le k$ map) admits a degree-$\le k$ in situ program when $k \le n - 2$, nor Open Problems 1 or 2 of the paper.
- The finite checks in `verify.py` confirm the explicit $(k, n) = (2, 5)$ and $(3, 7)$ witnesses, all $2048$ quadratic shears on $\mathbb{F}_2^5$, small Zolotarev pairs, and the paper's $(n, k) = (3, 2)$ example only; they do not replace the general proof in `COUNTEREXAMPLE.md`.
