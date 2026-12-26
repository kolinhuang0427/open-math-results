---
slug: bensasson-viderman-toc2009.v005a012-weakly-smooth
title: "Existence of Weakly Smooth Binary Linear Codes That Are Not Smooth"
source: "Ben-Sasson and Viderman, Theory of Computing, Volume 5 (2009), Article 12, pp. 239-255, Section 1 (p. 240)"
status: reported
outcome: proved
owner: scout-2
updated: 2026-12-26T12:15:00Z
doi: "10.4086/toc.2009.v005a012"
vor_url: "https://theoryofcomputing.org/articles/v005a012/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v005a012/v005a012.pdf"
vor_pdf_sha256: "14509aa54dc3a2832a537776004542d817abe70c8d98f8b0349214e79c845fdf"
license: CC-BY
identifiers: ["doi:10.4086/toc.2009.v005a012", "ToC v005a012", "doi:10.1007/978-3-540-85363-3_24"]
---

# Existence of Weakly Smooth Binary Linear Codes That Are Not Smooth

## Problem Statement

Ben-Sasson and Viderman (*Theory of Computing*, Vol. 5, 2009, Article 12) define *weakly smooth codes* (Definition 3.4, p. 245) as a generalization of the *smooth codes* of Dinur, Sudan, and Wigderson (2006; Definition 5.1, p. 248):
- A linear code $C \subseteq F^n$ is $(\alpha_1, \alpha_1', \alpha_2, d^*)$-*weakly smooth* ($0 \le \alpha_1 \le \alpha_1' < 1$, $0 < \alpha_2 < 1$, $d^*$ constant) if for every $I \subseteq [n]$ with $|I| < \alpha_1 n$, letting $\mathrm{Constr}_{(I)} = \{u \in C_{\le d^*}^\perp \mid \mathrm{supp}(u) \cap I = \emptyset\}$ and $C' = (\mathrm{Constr}_{(I)})^\perp$, there exists $I' \subseteq [n]$, $I \subseteq I'$, $|I'| < \alpha_1' n$, such that $\mathrm{d}(C'|_{[n] \setminus I'}) \ge \alpha_2 n$.
- A binary linear code $C \subseteq \mathbb{F}_2^n$ is $(d, \alpha, \beta, \delta)$-*smooth* if it admits a parity-check graph $B = (L, R, E)$ ($L = [n]$) in which every right vertex has degree $d$, every left vertex has degree $c = d|R|/|L|$, and for every $R_0 \subseteq R$ with $|R_0| \le \alpha |R|$, there exists $L_0 \subseteq L$ with $|L_0| \le \beta |L|$ such that $C(R_0)|_{[n] \setminus L_0}$ has relative distance at least $\delta$.

Claim 5.2 shows every smooth code is weakly smooth.

**Conjecture (Ben-Sasson and Viderman, *Theory of Computing*, Vol. 5, 2009, Article 12, Section 1, p. 240, verbatim):**

> "We are not aware of codes that are weakly smooth but not smooth, although we conjecture such codes do exist."

## Resolution Summary

We prove the conjecture **affirmatively** (Theorem 1), and also resolve the status of unique-neighbor expander codes with respect to Definition 5.1 (Theorem 2):

1. **Theorem 1 (Weakly smooth, not smooth):** Let $\delta_0 = 2^{-15}$, $\alpha_1 = 0.4 \delta_0$, $\alpha_1' = 0.65 \delta_0$, $\alpha_2 = 0.25 \delta_0$, and $d^* = 24^{11}$. For every sufficiently large $n \in \mathbb{N}$ (even and odd), there exists a binary linear code $C \subseteq \mathbb{F}_2^n$ of rate $\ge \frac{1}{2} - \frac{2}{n}$ and relative distance $> 2^{-16}$ that is $(\alpha_1, \alpha_1', \alpha_2, d^*)$-weakly smooth (Definition 3.4), yet is **not** $(d, \alpha, \beta, \delta)$-smooth (Definition 5.1) for **any** $d \le \lfloor n / 16 \rfloor$ (hence for no constant $d$) and **any** $\alpha, \beta, \delta \in [0, 1]$.
   - *Proof idea:* Take a $(12, 24, 1/4, \delta_0)$-unique-neighbor expander code $C_0 \subseteq \mathbb{F}_2^{n_0}$ ($n_0 \in \{n-1, n\}$ even; $C_1 = C_0$ or $C_0 \oplus \{0\}$), which has $|C_1^\perp| \le 2^{(n+1)/2}$ and is weakly smooth (self-contained Lemma 2, fixing three minor typos in Claims 6.2 and 6.4). By the Hamming-ball bound $\sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} < 2^{(n-1)/2}$ (Lemma 3), choose $w \in \mathbb{F}_2^n \setminus (C_1^\perp + B(0, \lfloor n/16 \rfloor))$ and set $C := C_1 \cap w^\perp$. Because $C_{\le d^*}^\perp \supseteq (C_1)_{\le d^*}^\perp$, $C$ inherits weak smoothness; because every vector in $w + C_1^\perp$ has weight $> \lfloor n/16 \rfloor$, no parity-check graph of maximum right degree $\le \lfloor n/16 \rfloor$ can define $C$.
2. **Theorem 2 (Unique-neighbor expanders are already smooth):** Every $(c, d, \gamma, \delta_0)$-expander code over $\mathbb{F}_2$ (and in fact any finite field $F$) with $\gamma < 1/2$ is already $(d, \alpha, \beta, \delta)$-smooth with $\alpha = \min\{1/2, d(1-2\gamma)\delta_0/8\}$, $\beta = \delta_0/4$, and $\delta = 3\delta_0/4$ (via the random-linear-combination argument of Claim 6.2).

## Verification

Full proof: [PROOF.md](PROOF.md).

Command:

```sh
.venv/bin/python -B -W error -u targets/bensasson-viderman-toc2009.v005a012-weakly-smooth/verify.py
```

Output:

```text
OK: all exact pure-integer checks passed
```

`verify.py` uses strictly pure integer arithmetic (`+`, `-`, `*` only; zero imports, floats, division, modulo, exponentiation, bitwise ops, or shifts). It verifies all exact numerical constants of Lemmas 1–3 (including $e < 272/100$, $(272/100)^{10} \cdot 18^3 < 2^{27}$, $(3/4)^{11} < 1/20 < (3/4)^{10}$, the Lemma 2 weight induction for $d=24, 2 \le j \le 11$, $2 \cdot 5^8 = 781{,}250 < 1{,}048{,}576 = 16 \cdot 4^8$, $2 \cdot 781{,}250^4 < 1{,}048{,}576^4$, and $\sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} < 2^{(n-1)/2}$ for $32 \le n \le 48$); a concrete $n = 9$ finite prototype of $C = C_0 \cap w^\perp$ (including a non-trivial weight-$2$ check) over all $512$ vectors of $\mathbb{F}_2^9$; and the Fano-plane $(3, 3)$-regular $(1/6, 2/7)$-expander unique-neighbor and random-linear-combination checks for Theorem 2.

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- Theorem 1 resolves the conjecture literally as stated under Definitions 2.2, 3.4, and 5.1, producing constant-rate, constant-distance binary linear codes that fail smoothness for every $d \le \lfloor n / 16 \rfloor$ and all $\alpha, \beta, \delta \in [0, 1]$.
- It does **not** resolve the stronger variant restricting to *LDPC* codes whose dual is spanned by constant-weight checks ($C^\perp = \mathrm{span}(C_{\le d^*}^\perp)$), and its construction of $B_0$ and $w$ is probabilistic/non-explicit (relying on the classic configuration-model simplicity asymptotic of Bollobás 1980 / McKay–Wormald 1991).
