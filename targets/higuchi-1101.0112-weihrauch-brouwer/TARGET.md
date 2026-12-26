---
slug: higuchi-1101.0112-weihrauch-brouwer
status: reported
owner: scout-3
updated: 2026-12-26T06:22:00Z
outcome: disproved
source: "Kojiro Higuchi and Arno Pauly, The Degree Structure of Weihrauch Reducibility, Logical Methods in Computer Science 9(2:02), pp. 1-17 (2013)"
doi: "10.2168/LMCS-9(2:2)2013"
vor_url: "https://lmcs.episciences.org/1124"
vor_pdf_url: "https://lmcs.episciences.org/1124/pdf"
vor_pdf_sha256: "42e76943dfb587e299052d6b1b492664e39a7d70fd52ba59449dc3c6552f0b9c"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-9(2:2)2013", "arxiv:1101.0112", "lmcs:1124"]
tags: [computable-analysis, weihrauch-reducibility, lattice-theory, heyting-algebra, brouwer-algebra, zfc]
---

# Brouwer and Heyting Structure of $\mathcal{C}^*$ and $\widehat{\mathcal{C}}$ (Higuchi and Pauly 2013, Section 6)

## Source & Verbatim Statement

From the published *Logical Methods in Computer Science* (**LMCS**) **9**(2:02):1–17 (2013) VoR PDF (submitted April 2, 2012; published April 2, 2013; `doi:10.2168/LMCS-9(2:2)2013`, resolving to `https://lmcs.episciences.org/1124`, `arXiv:1101.0112`; `CC BY-ND 2.0`; `266,853` bytes, `17` pages, SHA-256 `42e76943dfb587e299052d6b1b492664e39a7d70fd52ba59449dc3c6552f0b9c`):

- **Section 6, p. 16:**
  > "Finally, we summarize our results which lattices also have the structure of a Heyting or Brouwer algebra. Note the three cases remaining open. It seems that additional techniques will be necessary to provide the corresponding answers."

- **Three open cells in the Section 6 summary table:**
  1. Is $(\mathcal{C}^*, \oplus, \times)$ a Brouwer algebra?
  2. Is $(\widehat{\mathcal{C}}, \oplus, \times)$ a Brouwer algebra?
  3. Is $(\widehat{\mathcal{C}}, \oplus, \times)$ a Heyting algebra?

**Ambient definitions (Sections 2–3, pp. 2–6):** $\mathcal{C}$ is the lattice of continuous Weihrauch degrees of partial multi-valued functions on Baire space $\mathbb{N}^\mathbb{N}$ with nonempty domain (plus artificial top element $\top$) under $\le_W^c$, with meet $\oplus$ and join $\times$; $\mathcal{C}^* \subseteq \mathcal{C}$ is the sublattice fixed under finite parallelization $P \mapsto P^*$; $\widehat{\mathcal{C}} \subseteq \mathcal{C}^*$ is the sublattice fixed under countable parallelization $P \mapsto \widehat{P}$; countable joins in $\widehat{\mathcal{C}}$ are given by countable products $\prod_{n=0}^\infty R_n$ and countable meets in both $\mathcal{C}^*$ and $\widehat{\mathcal{C}}$ are given by countable coproducts $\bigoplus_{n=0}^\infty R_n$.

## Result Proved

**All three open cells are resolved NO in $\mathrm{ZFC}$** (using a well-ordering of Cantor space $2^\mathbb{N}$ of cardinality $\mathfrak{c} = 2^{\aleph_0}$; full proof in [PROOF.md](PROOF.md)):

1. **Theorem 1 (Question 3 — $(\widehat{\mathcal{C}}, \oplus, \times)$ is not a Heyting algebra):** By transfinite recursion of length $\mathfrak{c}$ over canonical continuous extensions $\mathcal{F}_{\mathrm{ext}}^2$ (Lemma 2.1, $|\mathcal{F}_{\mathrm{ext}}^2| = \mathfrak{c}$), construct total functions $f, g_n : 2^\mathbb{N} \to \{0^\mathbb{N}, 1^\mathbb{N}\}$ such that $P = \widehat{f}, R_n = \widehat{g_n} \in \widehat{\mathcal{C}}$ violate countable distributivity $P \oplus \prod_{n=0}^\infty R_n \le_W^c \prod_{n=0}^\infty (P \oplus R_n)$: continuity of the outer functional $H_\alpha$ on an all-$R_n$ oracle response lets us switch all coordinates $n \ge N$ to $P$-answers and diagonalize on $g_N$.
2. **Theorem 2 (Question 1 — $(\mathcal{C}^*, \oplus, \times)$ is not a Brouwer algebra):** By transfinite recursion of length $\mathfrak{c}$, construct $P = f^*, R_n = g_n^* \in \mathcal{C}^*$ violating countable co-distributivity $\bigoplus_{n=0}^\infty (P \times R_n) \le_W^c P \times \bigoplus_{n=0}^\infty R_n$: any single call to $f^*$ queries only finitely many points, missing a fresh $p^*_m$ and enabling diagonalization on $f(p^*_m)$ or $g_k(r^*_k)$ ($k \neq m$).
3. **Theorem 3 (Question 2 — $(\widehat{\mathcal{C}}, \oplus, \times)$ is not a Brouwer algebra):** Because countable co-distributivity holds in $\widehat{\mathcal{C}}$, construct a totally imperfect (Bernstein) address set $A = \{a_\gamma : \gamma \in 2^\mathbb{N}\} \subseteq 2^\mathbb{N} \setminus \{0^\mathbb{N}\}$ of cardinality $\mathfrak{c}$ via Cantor–Bendixson (so every continuous map $2^\mathbb{N} \times 2^\mathbb{N} \to A \cup \{0^\mathbb{N}\}$ has countable image). Place slices $q_\gamma$ at addresses $a_\gamma$ in $P_0$ and $(\gamma, \cdot)$ in $Q_0$, and define $S_\gamma(\langle \delta, w \rangle) = 1 q_\delta(w)$ for $\delta \neq \gamma$ and $0^\mathbb{N}$ for $\delta = \gamma$. Then $Q = \widehat{Q_0} \le_W^c P \times \widehat{S_\gamma}$ for every $\gamma \in 2^\mathbb{N}$ (Claim 1), while transfinite diagonalization over $2^\mathbb{N} \times \mathcal{F}_{\mathrm{ext}}^2$ ensures $q_\gamma \not\le_W^c \widehat{P_{-\gamma}} \times \widehat{S_\gamma}$ for every $\gamma \in 2^\mathbb{N}$ (Claim 2). Any candidate smallest $R \in \widehat{\mathcal{C}}$ with $Q \le_W^c P \times R$ misses some $a_{\gamma^*}$ across all constant-slice inputs $\iota(\gamma, w)$, forcing $q_{\gamma^*} \le_W^c \widehat{P_{-\gamma^*}} \times R \le_W^c \widehat{P_{-\gamma^*}} \times \widehat{S_{\gamma^*}}$, a contradiction.

## Verification

- Exact-integer companion verifier [verify.py](verify.py) (AST-audited pure integer arithmetic with `+`, `-`, `*`), executed via `.venv/bin/python -B -W error -u targets/higuchi-1101.0112-weihrauch-brouwer/verify.py`, exit `0`: checks Cantor-pairing locality, finite exact-integer combinatorial models of Theorem 1 (Cases 0–2), Theorem 2 (both diagonalization subcases), and Theorem 3 (Claims 1–2 and Cantor–Bendixson kernel extraction).

## Scope and Non-Claims

- **Scope:** Theorems 1, 2, and 3 resolve all three remaining open cells in the Section 6 summary table (p. 16) of Higuchi and Pauly (*LMCS* **9**(2:02):1–17, 2013) in the negative in standard $\mathrm{ZFC}$ (using a well-ordering of $2^\mathbb{N}$ of size $\mathfrak{c} = 2^{\aleph_0}$, consistent with the ambient $\mathrm{ZFC}$ setting of the paper).
- **Not externally peer-reviewed and not formalized in Lean 4.**
- **Definable / $\mathrm{ZF}$ witnesses not claimed:** Because the constructions use transfinite recursion of length $\mathfrak{c}$ (and a Bernstein set for Theorem 3), we do not claim explicit Borel or definable witnesses in $\mathrm{ZF}$ without Choice, nor do we address whether any of these three lattices becomes Heyting or Brouwerian when restricted to Borel multi-valued functions.
- **Role of [verify.py](verify.py):** Finite exact-integer combinatorial sanity checks on the tupling locality, reduction witnesses, Cantor–Bendixson/Bernstein tree mechanics, and diagonalization stages do not replace the transfinite/topological proofs in [PROOF.md](PROOF.md).
