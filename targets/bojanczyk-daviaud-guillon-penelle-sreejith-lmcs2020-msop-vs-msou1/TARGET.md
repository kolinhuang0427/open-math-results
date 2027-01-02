---
status: reported
owner: scout-3
updated: "2027-01-02T05:02:55Z"
title: "MSO+P Is Strictly More Expressive Than MSO+U_1 (and MSO+U) on Omega-Words"
source: "Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith, Undecidability of a weak version of MSO+U, Logical Methods in Computer Science 16(1), 2020, pp. 12:1–12:15, Section 4, p. 12:13"
identifiers: "doi:10.23638/LMCS-16(1:12)2020; arXiv:1807.08506v5"
doi: "10.23638/LMCS-16(1:12)2020"
venue: "Logical Methods in Computer Science 16(1), 2020, pp. 12:1–12:15"
year: 2020
license: "CC BY 4.0 (printed on VoR PDF p. 15 footer)"
vor_url: "https://lmcs.episciences.org/6084"
vor_pdf_sha256: "050190f2a9c7a7eb99abe59cd1a9035bdeefb004872bcc68ea8fcc1518f251e3"
problem_type: "disproof"
---

# $\mathsf{MSO}+\mathsf{P}$ vs. $\mathsf{MSO}+\mathsf{U}_1$ (and $\mathsf{MSO}+\mathsf{U}$) on $\omega$-Words

## Verbatim Problem Statement

From Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith, *Undecidability of a weak version of $\mathsf{MSO}+\mathsf{U}$*, *Logical Methods in Computer Science* **16**(1) (2020), pp. `12:1–12:15`, Section 4, p. `12:13`:

> "The predicate $\mathsf{U}_1$ can thus be expressed in $\mathsf{MSO}$ augmented with the quantifier $\mathsf{P}$. It is not clear that the converse is true, and we leave this as an open problem. However, in Theorem 4.2 below, we show that, up to a certain encoding, all languages expressible in $\mathsf{MSO}+\mathsf{P}$ can be expressed in $\mathsf{MSO}+\mathsf{U}$."

Supporting definitions from the same paper:

- **$\mathsf{MSO}+\mathsf{U}$ (p. `12:2`):** $\mathsf{MSO}$ on $\omega$-words extended with the quantifier $\mathsf{U}X\,\varphi(X)$ meaning *"for all $k \in \mathbb{N}$, $\varphi(X)$ is true for some finite set $X$ of size at least $k$."*
- **$\mathsf{MSO}+\mathsf{U}_1$ (p. `12:2`):** $\mathsf{MSO}$ on $\omega$-words extended with the second-order predicate $\mathsf{U}_1(X)$ meaning *"for all $k \in \mathbb{N}$, there exist two consecutive positions of $X$ at distance at least $k$."*
- **$\mathsf{MSO}+\mathsf{U}_2$ (pp. `12:3–12:4`):** $\mathsf{MSO}$ on $\omega$-words extended with $\mathsf{U}_2(R, I)$ meaning that $R, I \subseteq \mathbb{N}$ are disjoint, $R$ is infinite, and the sequence $\mathbf{f}_{R,I}$ counting positions of $I$ strictly between consecutive positions of $R$ is unbounded.
- **$\mathsf{MSO}+\mathsf{P}$ (p. `12:12`):** A set $X \subseteq \mathbb{N}$ is *ultimately periodic* if there exists a positive integer $p$ such that for all sufficiently large $x \in \mathbb{N}$, either both or none of $x$ and $x + p$ belong to $X$. The quantifier is $\mathsf{P}X\,\varphi(X)$: *"the formula $\varphi(X)$ is true for all ultimately periodic sets $X$."*
- **Example 4.1 (p. `12:12`, verbatim):**
  > "The language of $\omega$-words over $\{a,b\}$ such that the positions labeled by $a$ form an ultimately periodic set is definable in $\mathsf{MSO}+\mathsf{P}$ by the following formula:
  > $$\exists X \quad \forall x\;(x \in X \iff a(x)) \quad \wedge \quad \neg\bigl(\mathsf{P}Y\;(X \neq Y)\bigr).$$"

## Answer and Scope

**No.** The converse is false: $\mathsf{MSO}+\mathsf{P}$ is **strictly more expressive** than $\mathsf{MSO}+\mathsf{U}_1$ (and than $\mathsf{MSO}+\mathsf{U}$ and $\mathsf{MSO}+\mathsf{U}_2$) on $\omega$-words. Specifically, the witness language
$$L_{\mathrm{UP}} = \{ w \in \{a, b\}^\omega \mid \{i \in \mathbb{N} : w_i = a\} \text{ is ultimately periodic} \}$$
from Example 4.1 is definable in $\mathsf{MSO}+\mathsf{P}$ and is **not** definable in $\mathsf{MSO}+\mathsf{U}$, $\mathsf{MSO}+\mathsf{U}_1$, or $\mathsf{MSO}+\mathsf{U}_2$ (both the question of whether $\mathsf{P}$ is expressible in $\mathsf{MSO}+\mathsf{U}_1$ and the question of whether every $\mathsf{MSO}+\mathsf{P}$-definable language is definable in $\mathsf{MSO}+\mathsf{U}_1$ are answered in the negative).

The proof proceeds directly by blockwise $\mathsf{MSO}_{r+1}$ composition / structural induction on any $\mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ sentence of quantifier depth $D$ (so non-definability of $L_{\mathrm{UP}}$ and strictness over $\mathsf{MSO}+\mathsf{U}_1$ do not use Theorem 1.3 or Lemma 2.2 of the paper; strictness over $\mathsf{MSO}+\mathsf{U}$ and $\mathsf{MSO}+\mathsf{U}_2$ uses Theorem 1.3 and Lemma 2.2 to translate $\mathsf{U}$ and $\mathsf{U}_2$ into $\mathsf{U}_1$). Theorem 4.2 (that every $\mathsf{MSO}+\mathsf{P}$-definable language is the $\#$-erasing projection of an $\mathsf{MSO}+\mathsf{U}$-definable language) is unaffected.

## Files

- `PROOF.md`: complete self-contained proof (Lemmas 1–3 and main theorem), scope statement, and limitations.
- `verify.py`: pure-integer deterministic verification script (exact `MSO_m` Hintikka-type computations for small $m$, explicit non-ultimate-periodicity witnesses for $w'$, blockwise order/successor/gap/cardinality distortion bounds, and negative controls).
