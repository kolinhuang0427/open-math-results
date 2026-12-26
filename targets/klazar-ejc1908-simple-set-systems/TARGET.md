---
title: "Almost all normalized set systems of weight n (and of bounded max degree k) are simple"
source: "Martin Klazar, Counting set systems by weight, The Electronic Journal of Combinatorics 12 (2005), #R11, Section 3, p. 7"
year: 2005
age_years: 21.8
area: "enumerative combinatorics / set systems / hypergraphs / asymptotic enumeration"
identifiers: ["doi:10.37236/1908", "arxiv:math/0404217v1", "ejc:v12i1r11"]
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r11"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r11/pdf"
vor_pdf_sha256: "928a94a8a8d35c2050fee022d3b4df8ac25599d6b4d79b199ac6aef971b279a9"
license: "Diamond open access (The Electronic Journal of Combinatorics)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T10:55:19Z"
---

# Klazar (2005), Section 3: Simplicity Ratios $h'_{k,n}/h''_{k,n}$ and $h'_n/h''_n$ Tend to $1$

## Verbatim Target Statement

From Martin Klazar, *Counting set systems by weight*, *The Electronic Journal of Combinatorics* **12** (2005), #R11 (submitted Jun 21, 2004; accepted Jan 27, 2005; published Feb 14, 2005; MSC 05A16, 05C65), Section 3, p. 7:

> We conclude with two natural questions. What is the precise asymptotics of $h''_{k,n}$ and $h''_n$? By Propositions 2.3 and 2.4, $1/2 \le h'_{k,n}/h''_{k,n} \le 1$ and $1/2 \le h'_n/h''_n \le 1$. Do these ratios go to $1$ as $n \to \infty$?

Here $h''_n$ (equivalently $F_{0111}(n)$) counts normalized set systems (multisets of nonempty finite subsets of $\mathbb{N}$ whose union is $[m]$ for some $m \le n$) of total weight $\sum_{E \in H} |E| = n$; $h'_n$ (equivalently $F_{0011}(n)$) counts the simple ones (no repeated edges); and $h''_{k,n}, h'_{k,n}$ are the corresponding counts restricted to maximum vertex degree at most $k$.

## Verdict

**Proved (`status: candidate`, `outcome: proved`).** **Yes** — for every fixed $k \in \mathbb{N}$ we have $\lim_{n \to \infty} h'_{k,n}/h''_{k,n} = 1$, and likewise $\lim_{n \to \infty} h'_n/h''_n = 1$ (answering the second question of Klazar p. 7, as well as the simplicity-limit question for $F_{0011}(n)/F_{0111}(n)$). More precisely, $h'_{1,n}/h''_{1,n} = 1$ identically, and for every $k \in \{2, 3, \dots\} \cup \{\infty\}$,
$$1 - O_k\!\left(\frac{(\log n)^2}{n}\right) \le \frac{h'_{k,n}}{h''_{k,n}} \le 1.$$

The proof in `PROOF.md` is completely elementary and self-contained (modulo Klazar's Propositions 2.1, 2.2, 2.4, 2.5, and 2.8): it combines (1) a one-step edge-enlargement double-counting bound $h'_{k,n} \ge \frac{n}{C \log n} h'_{k,n-1}$ (giving $h'_{k,n-w_1}/h'_{k,n} \le (e C \log n / n)^{w_1}$ for all $1 \le w_1 \le n$) with (2) an injective decomposition of every non-simple set system $H = H_0 \sqcup R$ into its multiplicity-$1$ core $H_0$ and its repeated-edge sub-multiset $R$ (whose weight $w_1$ satisfies $w_1 \ge 2 w(\tilde{R}) \ge 2 |V(R)|$).

## Verification Output

Command: `.venv/bin/python -B -W error -u targets/klazar-ejc1908-simple-set-systems/verify.py` (exit `0`, wall `0.04s`, pure-integer AST-clean, imports `['sys']`, zero floats/division/modulo/power/bitwise):

```text
COUNTS_OK n1_6_hp=[1, 2, 7, 28, 134, 729] hd=[1, 3, 10, 41, 192, 1025]
DECOMP_AND_PHI_OK n6_nonsimple=296 k2_n6=689v844
INEQ_OK b10=115975 s100_21_ok=True j20=423324672
STABILIZER_EXACT_OK n1_5=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof resolves the **second** question on p. 7 of Klazar (2005): it proves $\lim_{n \to \infty} h'_{k,n}/h''_{k,n} = 1$ for every fixed $k \in \mathbb{N}$ and $\lim_{n \to \infty} h'_n/h''_n = 1$, with quantitative rate $1 - O_k((\log n)^2/n)$.
- It does **not** resolve Klazar's **first** question (exact asymptotics of $h''_{k,n}$ and $h''_n$), and does not optimize the constant in $O_k((\log n)^2/n)$ or prove uniformity in $k$.
- The proof is self-contained in `PROOF.md` and `verify.py` checks finite combinatorial steps and cleared-denominator inequalities; it has not been externally peer-reviewed and has not been formalized in Lean 4.
