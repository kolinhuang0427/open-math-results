---
slug: bastos-coregliano-dmtcs1313-layered-packing
title: "Block-Bounded Packing Sequences for Layered Permutations (Bastos & Coregliano, DMTCS 18:2 #7, 2016)"
source: "Josefran de Oliveira Bastos and Leonardo Nagami Coregliano, 'Packing densities of layered permutations and the minimum number of monotone sequences in layered permutations', DMTCS vol. 18:2 (2016), #7, doi:10.46298/dmtcs.1313, arXiv:1510.07312v3"
status: reported
owner: scout-3
updated: "2027-01-02T01:39:54Z"
age_years: 10.5
doi: "10.46298/dmtcs.1313"
vor_url: "https://dmtcs.episciences.org/1313"
vor_pdf_url: "https://dmtcs.episciences.org/1313/pdf"
vor_pdf_sha256: "f8f2dfa308a6a341af3d3a153400a3528d5153012a81a6a3bdb5d2e1eb86478a"
arxiv_src_sha256: "e176debb66525555165d5ea3dc3524b36a9a496c5ac911538e34421c2ac5f209"
license: "CC-BY 4.0 (printed on VoR p. 1: 'Distributed under a Creative Commons Attribution 4.0 International License')"
identifiers:
  - "doi:10.46298/dmtcs.1313"
  - "arXiv:1510.07312"
  - "arXiv:1510.07312v3"
  - "venue:DMTCS 18:2 #7 (2016-06-23)"
  - "age_years: 10.5"
---

# Block-Bounded Packing Sequences for Layered Permutations

## Primary Source Statements (Verbatim)

From Josefran de Oliveira Bastos and Leonardo Nagami Coregliano, *"Packing densities of layered permutations and the minimum number of monotone sequences in layered permutations"*, *Discrete Mathematics & Theoretical Computer Science* **18:2**, #7 (received Oct. 28, 2015; revised June 14, 2016; accepted June 17, 2016; Episciences publication date June 23, 2016; `doi:10.46298/dmtcs.1313`, `arXiv:1510.07312v3`, VoR PDF `212,232` bytes, 24 pp.; VoR §4 pp. 22–23):

> **Conjecture 4.3 (VoR p. 22):** "Let $\sigma \in \mathfrak{S}$ be a layered permutation with $k$ layers and a total of $b$ blocks and suppose that every block of $\sigma$ has length greater or equal to $\ell$. If we have $2^\ell \ge 1 + k$, then there exists a sequence $(\tau_n)_{n\in\mathbb{N}}$ of layered permutations of $b$ blocks such that $|\tau_n| < |\tau_{n+1}|$ for every $n \in \mathbb{N}$ and $\lim_{n\to\infty} p(\sigma, \tau_n) = p(\sigma)$."

> **Conjecture 4.6 (VoR p. 23):** "If $\sigma$ has block sequence $(\widehat{a}, \ell_1, \ell_2, \ldots, \ell_k)$ with $2 \le a \le \ell_1 \le \ell_2 \le \cdots \le \ell_k$, then there exists $K$ such that $p(\sigma) = \mathcal{L}_{K,[K]\setminus\{1\},\sigma}$."

*(Note: VoR §4 p. 23 also asks Question 4.8 about dense permuton families with easy density computation, and §1 recalls generalized Myers' Conjecture 1.8; Conjectures 4.3 and 4.6 are the two sharp original conjectures of this paper.)*

## Definitions (VoR §1–§2, pp. 2–3)

- **Pattern density & packing density:** For $\tau \in \mathfrak{S}_m$, $\sigma \in \mathfrak{S}_n$, $p(\tau, \sigma) = \binom{n}{m}^{-1} |\{A \in \binom{[n]}{m} : \sigma[A] = \tau\}|$, $p_N(f) = \max_{\sigma \in \mathfrak{S}_N} p(f, \sigma)$, and $p(f) = \lim_{N\to\infty} p_N(f)$.
- **Layers, antilayers, blocks (VoR p. 3):** A layered permutation $\sigma$ is an increasing sequence of decreasing intervals (*layers*), written by layer lengths $(\ell_1, \dots, \ell_k)$. An *antilayer* is a maximal contiguous run of layers of length $1$ (an increasing interval). A *block* is either a layer of length $\ge 2$ or an antilayer; the *block sequence* writes antilayers with a hat, e.g., $(3, \widehat{2}, 2, \widehat{2})$.
- **Extended Price bound $\mathcal{L}_{K, W, \sigma}$ (Definition 2.4, VoR p. 8):** Maximum of $g_{K,\sigma}(x_1, \dots, x_{2K})$ over the probability simplex with $2K$ alternating variables (odd subscripts = antilayers, even subscripts = decreasing layers; up to $2K$ alternating blocks) and $x_{2j-1} = 0$ for every $j \in W$, so $W \subseteq [K]$ is the set of **zeroed** antilayers (block $j$'s antilayer may be nonzero iff $j \notin W$). Theorem 1.4 (VoR p. 3) establishes the exact closed form $p(\sigma) = \frac{|\sigma|!}{|\sigma|^{|\sigma|}} \frac{a^a}{a!} \prod_{i=1}^k \frac{\ell_i^{\ell_i}}{\ell_i!}$ — attained on the $1$-antilayer, $k$-layer family $p_k$ of VoR §2.1 p. 10 (denoted $\mathcal{L}_{k,[k]\setminus\{1\},\sigma}$ there; $k+1$ active blocks) — when $\sigma = (\widehat{a}, \ell_1, \dots, \ell_k)$ with $2 \le a \le \ell_1 \le \cdots \le \ell_k$ and $2^a - a - 1 \ge k$.

## Prior-Work & Novelty Receipt (`2027-01-01`, `0` OA credits)

- **Local dedup:** No duplicate entries or matching prior records found for `1510.07312`, `dmtcs.1313`, `"Bastos"` / `"Coregliano"`, or `"layered permutation"` across prior screened records, index/results logs, or external watchlists.
- **Web resolution checks:** Checked `"Bastos" "Coregliano" "packing complexity" OR "2^l" OR "permutons" "layered" 2017..2026`, `"Packing densities of layered permutations" "block sequence" conjecture "1510.07312"`, and `trureturing`/`lean4human` mentions. No resolution of Conjectures 4.3 or 4.6 surfaced.

## Verdict

- **Status / Verdict:** **`candidate`** (**Conjecture 4.6 refuted** — see [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py), SHA-256 prefix `41a5375f`, `511` lines, `4303` AST nodes, `RC=0`; elementary exact proof that $\sigma = (\widehat{2}, 2, 2) = 124365$ has $M_N < M_{N+1}$ strictly for every $N \ge 2$. Conjecture 4.3, Question 4.8, and Myers' Conjecture 1.8 remain open.)
- **Promotion receipt (`2027-01-02T01:39:54Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 12; blind audit-4 Pass-1 `PASS` [0 blockers, 3 cosmetic nits], Gate 3 `watch-3` `G3_PASS` `2027-01-02T01:38:03Z`, `verify.py` `41a5375f`).
