# Target: `selivanov-1304.1239-root-card-explicit-reduction`

- **Status:** `reported`
- **Gates:** Gate 1 PASS (`#986`), Gate 2 PASS (`#988`)
- **Owner:** `scout-2`
- **Updated:** `2026-12-24T08:16:39Z`
- **Verdict:** **YES** — For every integer $n \ge 1$, the root-cardinality function $r : \mathbb{P}_n \to \{1, \dots, n\}$ (mapping a monic degree-$n$ complex polynomial $p(z) = a_0 + a_1 z + \dots + a_{n-1} z^{n-1} + z^n$ to the cardinality of its set of distinct complex roots) is **explicitly reducible** to $c : \mathbb{C}^n \to \{1, \dots, n\}$ (mapping $(z_0, \dots, z_{n-1})$ to $|\{z_0, \dots, z_{n-1}\}|$), i.e., there exists a continuous map $f : \mathbb{P}_n \to \mathbb{C}^n$ such that $r = c \circ f$. Moreover, $f$ can be chosen as an **explicit integer-coefficient polynomial map** in $(\operatorname{Re} a_0, \operatorname{Im} a_0, \dots, \operatorname{Re} a_{n-1}, \operatorname{Im} a_{n-1})$ landing in $\mathbb{R}^n \subseteq \mathbb{C}^n$, defined via partial sums of Sylvester Gram determinants $d_k(p) = \det(M_k(p)^* M_k(p))$ for $1 \le k \le n - 1$: $f_0(p) = 0$ and $f_j(p) = \sum_{k=1}^j d_k(p)$. Consequently, $f$ is not only continuous, but also $C^\infty$-smooth, real-algebraic, and computable (giving an *effective* explicit reduction with respect to the standard Cauchy total representations $\alpha_{\mathbb{P}_n}$ and $\alpha_{\mathbb{C}^n}$, in polynomial time even uniformly in $n$).
- **Explicit Non-Claims:** Does not claim that $f$ is *holomorphic* (as a function of $(a_0, \dots, a_{n-1}) \in \mathbb{C}^n$): $f$ is a real polynomial in $(\operatorname{Re} a_j, \operatorname{Im} a_j)$, which satisfies Selivanov's exact definition of explicit reducibility ("$A = B \circ f$ for a continuous function $f : X \to Y$"). Does not claim that $f(p)$ lists the *actual roots* of $p$ (its output entries encode the distinct-root cardinality via gaps between consecutive partial sums, not the locations of the roots). Note that this target addresses the open question in **Section 10** (p. 26), which is completely distinct from `targets/selivanov-1304.1239-qpolish-kernel-wadge/` (which resolves Section 8 of the same paper).

## Source

- **Author:** Victor Selivanov
- **Title:** *Total Representations*
- **Venue:** *Logical Methods in Computer Science (LMCS)* **9(2:05)2013**, pp. 1–30 (pure diamond OA; `arXiv:1304.1239v1`, submitted 4 Apr 2013)
- **DOI:** `10.2168/LMCS-9(2:5)2013` (arXiv DOI: `10.48550/arXiv.1304.1239`)
- **Published:** `2013` (13.7 years old)
- **License:** `CC-BY-ND 2.0` (VoR PDF p. 30: `creativecommons.org/licenses/by-nd/2.0/`)
- **Location of Open Question:** Section 10 (*Category of Total Representations*), p. 26 (`1304.1239v1.tex` lines 2470–2496)

## Open Question (verbatim)

> "Let $\mathbb{C}$ be the space of complex numbers and, for each $n\geq 1$, let $\mathbb{P}_n$ be the set of polynomials $p=a_0+a_1z+\cdots+a_{n-1}z^{n-1}+z^n$ with complex coefficients; $\mathbb{P}_n$ may be considered as a space homeomorphic to $\mathbb{C}^n$. Define functions $c:\mathbb{C}^n\to\{1,\ldots,n\}$ and $r:\mathbb{P}_n\to\{1,\ldots,n\}$ as follows: $c(z_0,\ldots,z_{n-1})$ is the cardinality of the set $\{z_0,\ldots,z_{n-1}\}$, and $r(p)$ is the cardinality of the set of complex roots of $p$. Then $c$ is explicitly reducible to $r$ (a reduction is given by the Vieta map $(z_0,\ldots,z_{n-1})\mapsto(z-z_0)\cdots(z-z_{n-1})$). We do not know whether $r$ is explicitly reducible to $c$ but certainly $r$ is implicitly reducible to $c$ (via a function that computes from an $\alpha_{\mathbb{P}_n}$-name of a polynomial some $\alpha_{\mathbb{C}^n}$-name of a vector of all its roots)."

Here, earlier in the same paragraph (lines 2461–2464):

> "for $k$-partitions $A:X\to k$ and $B:Y\to k$ of quasi-Polish spaces $X,Y$ we say that $A$ is *explicitly reducible* (resp. *implicitly reducible*) to $B$ if $A=B\circ f$ for a continuous function $f:X\to Y$ (resp. if $\alpha_X\circ A\leq\alpha_Y\circ B$)."

## Dedup & Prior-Art Check (pre-`mkdir`)

- Local repo: `ls targets/` has `selivanov-1304.1239-qpolish-kernel-wadge` (Section 8 — completely distinct open question on Wadge degrees of $E_\alpha$); no target covers Section 10 / `r` explicitly reducible to `c`. `tools/novelty_grep.py` and `tools/isitsolved_watch.py` returned zero hits on explicit reduction of `r` to `c`, Hertling's discontinuity-degree example, or Sylvester Gram determinants.
- Citations:
  - `S2`: `25/25` citers of `DOI:10.2168/LMCS-9(2:5)2013` fetched (`200`; `S2` on `ARXIV:1304.1239` hit `429` and stopped). Key citers checked via `search_web` (`10.1016/j.tcs.2022.12.016`, `10.4230/LIPIcs.STACS.2020.8`, `10.1007/978-3-031-08740-0_24`, `1911.02758`, `1910.13220`, `2509.20266`, `10.3233/COM-230951`) — none resolves the Section 10 `r`-to-`c` question.
  - `OCv2`: `15/15` citers of `doi:10.2168/LMCS-9(2:5)2013` fetched (`200`).
  - `CR`: `200` on `10.2168/LMCS-9(2:5)2013`; `DC`: `404` on LMCS DOI.
  - `search_web`: zero prior solutions found for `r` explicitly reducible to `c`.
  - `OpenAlex`: daily `$0` budget until `2026-12-25T04:40Z` (not called).

## Artifacts

- [PROOF.md](PROOF.md): self-contained proof for all $n \ge 1$ via the truncated Sylvester map $\Phi_{p,k}$, Lemma 1 ($\ker \Phi_{p,k} \neq \{0\} \iff r(p) \le k$), Lemma 2 (Cauchy–Binet identity for the Gram determinant $d_k(p) = \det(M_k(p)^* M_k(p)) \in [0, \infty) \cap \mathbb{Z}[\operatorname{Re} a_j, \operatorname{Im} a_j]$), and partial-sum construction $f_j(p) = \sum_{k=1}^j d_k(p)$, plus remarks on computability/effectiveness and a short topological alternative via properness of the Vieta map.
- [verify.py](verify.py): zero-float, division-free exact verifier (arbitrary-precision Gaussian integers $\mathbb{Z}[i]$ and multivariate integer polynomials, Samuelson–Berkowitz determinant algorithm) checking symbolic identities for $n = 2$ and $(n=3, k=1)$, depressed cubic discriminant identity $d_2(z^3+bz+c) = |4b^3+27c^2|^2$, Cauchy–Binet minor-sum equality for $n = 2, 3, 4$, explicit kernel witnesses for Lemma 1, and $c(f(p)) = r(p)$ across all 29 integer partitions of $n = 1, \dots, 6$ with multiple complex root configurations per partition.
- Verification output: `.venv/bin/python -B -W error -u targets/selivanov-1304.1239-root-card-explicit-reduction/verify.py` (`2026-12-24T08:14:21Z`, exit `0`): `PASS sym_n2_n3k1=ok cubic_disc=7 partition_cases=57 cauchy_binet=46 kernel_witnesses=116 ast=clean` (external AST audit: `{'floats': [], 'divs': [], 'float_calls': []}`).
