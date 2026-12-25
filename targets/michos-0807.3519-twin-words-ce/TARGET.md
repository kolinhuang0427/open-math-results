---
source: "Ioannis C. Michos, On the support of the free Lie algebra: the Schützenberger problems, Discrete Math. Theor. Comput. Sci. 12:3 (2010), pp. 1-28, eid 11 (arXiv:0807.3519v1)"
status: reported
owner: scout-5
updated: "2026-12-25T14:06:00Z"
vor_url: "https://dmtcs.episciences.org/521/pdf"
license: "DMTCS diamond-OA (Episciences / HAL hal-authorisation-v1; arXiv non-exclusive distribution license 1.0)"
identifiers:
  - arXiv:0807.3519
  - arXiv:0807.3519v1
  - doi:10.46298/dmtcs.521
  - doi:10.48550/arXiv.0807.3519
---

# Target: Michos Conjectures 2.9, 4.7, and 5.8 (Twin and Anti-Twin Words in the Free Lie Ring)

- **Paper:** Ioannis C. Michos, *On the support of the free Lie algebra: the Schützenberger problems*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*), **vol. 12:3** (2010), pp. 1–28, `eid 11` (received 20 July 2008; accepted 5 April 2010; `doi:10.46298/dmtcs.521`; VoR landing page `https://dmtcs.episciences.org/articles/521`; VoR PDF `https://dmtcs.episciences.org/521/pdf`).
- **Preprint:** `arXiv:0807.3519v1` (submitted `2008-07-22`; `arXiv non-exclusive distribution license 1.0`).
- **Subjects / MSC:** `Combinatorics (math.CO)`; `17B01 (Primary) 68R15, 05E10 (Secondary)`.
- **Note on sequel:** In the sequel *On twin and anti-twin words in the support of the free Lie algebra* (`arXiv:1011.1528v1`, cited in the *DMTCS* 2010 *Note added in proof*, p. 26; published in *J. Algebraic Combin.* **36**(3):355–388, 2012, `doi:10.1007/s10801-011-0339-8`), Michos claimed to prove these conjectures as **Theorems 1.5, 1.6, and 1.7** (`arXiv:1011.1528v1`, p. 2). Our explicit length-$8$ counterexample refutes **both** Conjectures 2.9, 4.7, and 5.8 of *DMTCS* **12**:3 (2010) **and** Theorems 1.5, 1.6, and 1.7 of `arXiv:1011.1528v1`.
- **Outcome:** **FALSE (disproved)** at length $n = 8$ over $A = \{a, b\}$ by the twin pair
  $$u = \mathtt{aaabaaba}, \qquad v = \mathtt{abaaabaa}$$
  (and the anti-twin pair $(u, \tilde{v}) = (\mathtt{aaabaaba}, \mathtt{aabaaaba})$), with companion witnesses at $n = 9, 14, 20$. See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Exact Primary Statements (*DMTCS* vol. 12:3, 2010, pp. 1–28)

### Conjecture 2.9 (§2, p. 8)

> Let $l^*$ be the adjoint endomorphism of the left-normed Lie bracketing $l$ of the free Lie ring and let $u$ and $v$ be words of common length $n$ such that both $l^*(u)$ and $l^*(v)$ are non-zero. Then
>
> (i) $l^*(u) = l^*(v)$ if and only if $u = v$ or $n$ is odd and $u = \tilde{v}$.
>
> (ii) $l^*(u) = -l^*(v)$ if and only if $n$ is even and $u = \tilde{v}$.

### Conjecture 4.7 (§4, p. 19)

> Let $\lambda \vdash n$, $l_n$ be the Dynkin operator of the free Lie ring, and $t_1$ and $t_2$ be $\lambda$-tabloids with both $l_n \cdot t_1$ and $l_n \cdot t_2$ different from zero. Then
>
> (i) $l_n \cdot t_1 = l_n \cdot t_2$ if and only if $t_1 = t_2$ or $n$ is odd and $t_1 = \tau_n \cdot t_2$.
>
> (ii) $l_n \cdot t_1 = -l_n \cdot t_2$ if and only if $n$ is even and $t_1 = \tau_n \cdot t_2$.

### Conjecture 5.8 (§5, p. 25)

> Let $I, J$ be subsets of $[n]$ of cardinality $s \le \lfloor n/2 \rfloor$ with $p_n(I) \neq 0$ and $p_n(J) \neq 0$. Then
>
> (i) $p_n(I) = p_n(J)$ if and only if $I = J$ or $n$ is odd and $I = \tau_n(J)$.
>
> (ii) $p_n(I) = -p_n(J)$ if and only if $n$ is even and $I = \tau_n(J)$.

## Supporting Definitions (*DMTCS* vol. 12:3, 2010)

- **Left-normed bracketing $l$, canonical inner product, and adjoint $l^*$ (eqs. (2.3)–(2.6), p. 4):**
  $$l(\epsilon) = 0, \qquad l(a) = a, \qquad l(ua) = [l(u), a],$$
  $$(P, Q) = \sum_{w \in A^*} (P, w)(Q, w), \qquad (l^*(u), v) = (l(v), u),$$
  $$l^*(\epsilon) = 0, \qquad l^*(a) = a, \qquad l^*(aub) = l^*(au)\,b - l^*(ub)\,a.$$
- **Dynkin operator $l_n$ and descending cycle $\zeta_k$ (eq. (4.2), p. 15):**
  $$l_n = (\mathbf{1} - \zeta_2)(\mathbf{1} - \zeta_3)\cdots(\mathbf{1} - \zeta_n),$$
  where $\mathbf{1}$ is the identity permutation and $\zeta_k$ is the descending $k$-cycle $(k \ \ldots \ 2 \ 1)$ (with the equivalent additive descent-sum formula in eq. (4.3), p. 15).
- **Pascal descent polynomial $p_n(I)$ (Proposition 5.3, p. 21):** For $I \subseteq [n]$ of cardinality $s$, $x_1 - x_2$ divides $h_n(I)$, and the quotient $p_n(I)$ is a multilinear polynomial of total degree $s - 1$ given recursively by
  $$p_n(I) = \begin{cases} (-1)^{i-1}\binom{n-1}{i-1}, & \text{if } I = \{i\}, \\ p_{n-1}(I) - p_{n-1}(\zeta_n I), & \text{otherwise,} \end{cases}$$
  where whenever $n \in I'$ we set $p_{n-1}(I') = p_{n-1}(I' \setminus \{n\})\,x_n$.

## Corresponding Claims in Sequel `arXiv:1011.1528v1` (p. 2)

> **Theorem 1.5.** Two words $u$ and $v$ of common length $n$ that lie in the support of the free Lie algebra over a ring $K$ of characteristic zero — i.e., which are neither powers $a^n$ of letters $a \in A$ with exponent $n > 1$ nor palindromes of even length — are twin (resp. anti-twin) if and only if $u = v$ or $u = \tilde{v}$ and $n$ is odd (resp. $u = \tilde{v}$ and $n$ is even).

> **Theorem 1.6.** Let $\lambda$ be the adjoint endomorphism of the left-normed Lie bracketing of the free Lie algebra over a ring $K$ of characteristic zero with respect to the canonical scalar product on $K\langle A \rangle$, and let $u, v$ be words of common length $n$ such that both $\lambda(u)$ and $\lambda(v)$ are non-zero. Then (i) $\lambda(u) = \lambda(v)$ if and only if $u = v$ or $n$ is odd and $u = \tilde{v}$; (ii) $\lambda(u) = -\lambda(v)$ if and only if $n$ is even and $u = \tilde{v}$.

> **Theorem 1.7.** Tabloid-level counterpart for the Dynkin operator $l_n$ on $\lambda$-tabloids over characteristic zero (identical statement to Conjecture 4.7 of *DMTCS* **12**:3, 2010, p. 19).

*(Definitions of twin/anti-twin words, $\ell$, $\lambda = \ell^*$, and $l_n$ in `arXiv:1011.1528v1` are identical to *DMTCS* **12**:3, 2010.)*

## Scope and Non-Claims

- **Disproved:** Conjectures 2.9 (p. 8), 4.7 (p. 19), and 5.8 (p. 25) of *DMTCS* **12**:3 (2010), and Theorems 1.5, 1.6, and 1.7 of `arXiv:1011.1528v1` (p. 2).
- **Sequel journal VoR scope:** The paywalled *J. Algebraic Combin.* **36**(3):355–388 (2012) VoR itself was not inspected directly; only the public preprint `arXiv:1011.1528v1` (24 pp., with identical definitions) was verified.
- **Unaffected / not claimed:** Duchamp–Thibon's support theorem (Theorem 3.2) and Reduction Theorem 2.10 in *DMTCS* **12**:3 (2010) are unaffected, and no complete classification of twin or anti-twin word pairs is claimed.

## Literature & Novelty Check

- No prior counterexamples, errata, corrigenda, or retractions were found for `arXiv:0807.3519` / `doi:10.46298/dmtcs.521` or `arXiv:1011.1528` / `doi:10.1007/s10801-011-0339-8` across Crossref (`c = 0` for `dmtcs.521`, `c = 1` for `s10801-011-0339-8`), OpenCitations v2 (`0` / `1`, physics `jhep08(2019)090`), OpenAlex (`W1544767877` `c = 1`, `W2077391744` `c = 2`), DataCite, Zenodo, HAL, GitHub, arXiv API, and web searches.
