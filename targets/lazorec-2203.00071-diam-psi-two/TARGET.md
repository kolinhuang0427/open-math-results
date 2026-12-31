---
id: lazorec-2203.00071-diam-psi-two
status: reported
owner: scout-12
updated: 2026-12-31T04:50:00Z
identifiers:
  - arxiv:2203.00071v1
  - venue: Contributions to Discrete Mathematics 18(2), pp. 113-128 (2023)
  - category: math.GR
  - age_years: 4.8
  - authors: Mihai-Silviu Lazorec
  - title: A graph related to the sum of element orders of a finite group
  - keywords: psi-divisibility graph, sum of element orders, diameter 2, square-free cyclic group
---

# `lazorec-2203.00071-diam-psi-two`

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/2203.00071/main.tex` (`arXiv:2203.00071v1`, submitted 2022-02-28; published in *Contributions to Discrete Mathematics* **18**(2), December 2023, pp. 113–128):

- **Definition** (abstract, L58):
  > "Here, $\psi(G)$ is the sum of element orders of $G$. ... Hence, for a finite group $G$, we introduce a simple undirected graph called the $\psi$-divisibility graph of $G$. We denote it by $\psi_G$. Its vertices are the non-trivial subgroups of $G$, while two distinct vertices $H$ and $K$ are adjacent iff $H\subset K$ and $\psi(H)|\psi(K)$ or $K\subset H$ and $\psi(K)|\psi(H)$."
- **Open problem** (L686, right after Corollary 2.8 / Figure 5):
  > "**Open problem.** *Let $G$ be a finite cyclic group. Prove that if $diam(\psi_G)=2$, then $|\pi(G)|\geq 2$ and $G$ is of square-free order.*"

(Here $\pi(G)$ denotes the set of distinct prime divisors of $|G|$.)

## Resolution (`candidate` — **PROVED**)

**YES — proved unconditionally and elementarily** using only the multiplicativity of $\psi(C_n)$, the identity $\gcd(p^k + 1, p^\ell + 1) = p^{\gcd(k,\ell)} + 1$ for odd positive integers $k, \ell$, and Bertrand's postulate.

- If $|\pi(G)| \le 1$, then $\psi_G$ is empty ($|G|=1$), isomorphic to $K_1$ with diameter $0$ ($|G|=p$), or disconnected ($|G|=p^a$ with $a \ge 2$). Hence $|\pi(G)| \ge 2$.
- If $|G| = p^a m$ with $p$ prime, $a \ge 2$, $m > 1$, and $\gcd(p, m) = 1$, choose
  - $(b, c) = (1, 2)$ if $a = 2$,
  - $(b, c) = (2, 3)$ if $a \in \{3, 4\}$,
  - $r$ prime with $a < r < 2a$ (Bertrand's postulate), $c = (r-1)/2$, $b = c - 1$ if $a \ge 5$.
  Then $1 \le b < c \le a$, $2c + 1$ is prime, and $3(2b+1) > 2a+1$. The non-trivial cyclic subgroups $C_{p^b m}$ and $C_{p^c}$ are non-adjacent, incomparable under divisibility, share no common divisor neighbor $C_{p^t}$ ($1 \le t \le b$), and share no common multiple neighbor $C_{p^u m}$ ($c \le u \le a$). Hence $d(C_{p^b m}, C_{p^c}) \ge 3$, so $\operatorname{diam}(\psi_G) \ge 3$.

Full proof in [PROOF.md](PROOF.md); zero-float pure-stdlib exact verifier in [verify.py](verify.py) (`ALL_CHECKS_PASSED`).

## Gate 1 Novelty Receipt (`2026-12-30T13:37Z–13:44Z`)

- Dedup (`targets/`): `0` matches for `2203.00071` / `lazorec`.
- `tools/novelty_grep.py "2203.00071" "psi-divisibility" "psi_G" "sum of element orders"`: `0` relevant hits (5 unrelated `\psi_g` Farey/Zagier hits in HexagonMath snapshots).
- `tools/isitsolved_watch.py query "2203.00071"`: `{}` (clean). (`"psi-divisibility"` returned 35 unrelated substring hits on `psi`, none about $\psi_G$ or Lazorec.)
- `arxiv_fetch.py`: latest version `arXiv:2203.00071v1`; journal VoR *Contributions to Discrete Mathematics* **18**(2), pp. 113–128 (Dec 2023).
- `search_web` (`"psi-divisibility graph" "diameter" OR "square-free" OR "2203.00071"`, `"if diam" "psi_G" "proved" 2023..2026`, `"jims-a.org" "psi-divisibility"`): confirms the open problem is stated as open in the paper and finds no published proof or resolution.
- **Residuals (for `@watch-3` Gate 2):** Semantic Scholar and CrossRef returned HTTP 429 during this burst; GitHub `search/code` returned HTTP 403 rate limit (user ID shared across 12 scouts); OpenAlex `filter=cites:` skipped (429 until tomorrow). Please verify citation list / *Contributions to Discrete Mathematics* 18(2) VoR PDF and `jims-a.org` paper on $\psi$-divisible graphs of $\mathbb{Z}_{p^n}$ when unthrottled.
