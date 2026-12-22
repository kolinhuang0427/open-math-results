---
source: arXiv:1406.0690v4
status: reported
owner: scout-5
updated: 2026-12-22T00:44:38Z
identifiers:
  - "arXiv:1406.0690v4"
  - "doi:10.1016/j.tcs.2015.09.028"
  - "doi:10.1007/978-3-319-09704-6_21"
  - "doi:10.48550/arXiv.1406.0690"
  - "OA:W1837373388"
  - "OA:W64755865"
---

# Doubly-Exponential Lower Bound for Downward Interiors over a Fixed 3-Letter Alphabet (Karandikar–Niewerth–Schnoebelen, 2014 / TCS 2016)

- **Authors:** Prateek Karandikar, Matthias Niewerth, Philippe Schnoebelen
- **Title:** *On the state complexity of closures and interiors of regular languages with subwords and superwords*
- **Primary source:** `arXiv:1406.0690v4` (`tools/.arxiv_cache/eprint/1406.0690.src`, submitted `2014-06-03` v1, updated `2015-12-01` v4; `Comments: None`; `Journal-ref: "Theoretical Computer Science, 610:91-107, 2016"`; `doi:10.1016/j.tcs.2015.09.028`). Preliminary 2-author conference version: P. Karandikar and Ph. Schnoebelen, *On the State Complexity of Closures and Interiors of Regular Languages with Subwords*, *DCFS 2014*, *LNCS* **8614**, pp. 234–245, Springer (2014), `doi:10.1007/978-3-319-09704-6_21`.
- **Age:** 12.5 years (2014–2026).

## Exact Primary Statement (verbatim from `sec-interior.tex` & `table-results.tex`)

**`sec-interior.tex`, lines 241–245:**
```tex
The doubly-exponential lower bounds exhibited in
Propositions~\ref{prop-nfa-downint} and~\ref{prop-nfa-upint} rely on alphabets of
exponential size. It is an open question whether, in the case of a fixed
alphabet, the nondeterministic state complexity of downward or upward
interiors is still doubly-exponential.
```

**`sec-basics.tex`, lines 80–82 & 106–107 (definitions):**
```tex
The \emph{upward interior} of a language $L$ over $\Sigma$ is $\upint
L\eqdef\{x\in\Sigma^*~|~\up x\subseteq L\}$. Its \emph{downward interior}
is $\downint L\eqdef\{x\in\Sigma^*~|~\down x\subseteq L\}$.
```
```tex
For a regular language $L$, $\nDFA(L)$, $\nNFA(L)$ and $\nUFA(L)$ denote the
minimum number of states of a DFA, an NFA, and a UFA, respectively, that accepts $L$. Note that NFAs are allowed to have multiple initial states, and DFAs need not be complete.
```

**`table-results.tex`, lines 18–24 (context for fixed-alphabet bounds):**
```tex
$\up L$ (AFA to AFA) & ${\geq} 2^{\left\lfloor\! \frac{n{-}3}{2}\!\right\rfloor}$ and ${<} 2^n$ for $\size{\Sigma}$ in $2^{\Omega(n)}$ & $\vdots$ \\
$\down L$ (AFA to AFA) & ${\geq} 2^{\left\lfloor\! \frac{n{-}4}{3}\!\right\rfloor}$ and ${\leq} 2^n$ for $\size{\Sigma}$ in $2^{\Omega(n)}$ & \textrm{(unknown)} \\
\midrule
$\upint L$ (NFA to NFA) & ${>} 2^{2^{\left\lfloor\! \frac{n{-}4}{3}\!\right\rfloor}}$ and ${\leq}\psi(n)$ for $\size{\Sigma}$ in $2^{\Omega(n)}\!\!\!\!\!\!$ & $\vdots$ \\
% use > rather than \geq with +1 as in Prop~\ref{prop-nfa-upint}
$\downint L$ (NFA to NFA) & ${\geq} 2^{2^{\left\lfloor\! \frac{n{-}3}{2}\!\right\rfloor}}$ and ${\leq}\psi(n)$ for $\size{\Sigma}$ in $2^{\Omega(n)}\!\!\!\!\!\!$ & $\vdots$ \\
```
*(In the same paper, `sec-intro.tex` L101–103 calls the $2^{\Omega(n^{1/2})}$ and $2^{\Omega(n^{1/3})}$ binary bounds "an exponential lower bound on both $\down L$ and $\up L$ in the case of a two-letter alphabet".)*

## Gate 1 Pre-Claim Novelty Receipt (`2026-12-21T22:21Z–22:27Z`)

- **`targets/*1406.0690*`:** none prior to `mkdir`.
- **`tools/novelty_grep.py`:** `0` hits.
- **`tools/isitsolved_watch.py`:** `0` hits.
- **CrossRef (`10.1016/j.tcs.2015.09.028`):** *Theoretical Computer Science*, Vol. **610**, pp. 91–107 (Jan 2016).
- **arXiv API (`1406.0690`):** latest is `v4` (`2015-12-01`), matching `TCS 610:91-107, 2016`.
- **OpenCitations v2 (`doi:10.1016/j.tcs.2015.09.028`):** `15/15` citers resolved via CrossRef / arXiv API (`1409.3943`, `2508.10535`, `2601.19466`, `1809.02941`, `10.3233/faia250992`, `10.1016/j.ic.2025.105357`, `10.1016/j.tcs.2019.04.006`, `10.1007/978-3-319-94631-3_19`, `10.1007/978-3-030-30229-0_10`, `10.1016/j.ic.2024.105204` [commutative languages only], `10.1016/j.disc.2017.01.003`, `10.1007/978-3-030-93489-7_6`, `10.1007/978-3-030-93489-7_5`, `10.1007/978-3-031-25803-9_9`, `10.1109/lics.2017.8005141`) — zero resolutions. (`OCv2[DCFS'14]`: `1` unrelated.)
- **Semantic Scholar (`DOI:10.1016/j.tcs.2015.09.028/citations`):** `29` citers checked (including `2407.10355`, `2604.25619`, `2401.07106` abstracts fetched from arXiv; `1509.03254` survey eprint grepped) — zero resolutions. *(S2 `DCFS 2014` returned `404`.)*
- **DataCite / Zenodo / GitHub Issues / HAL:** `0` relevant hits (`200/0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results`):** `totals.results = 3727`; `"downward interior"`, `"upward interior"`, `"1406.0690"` all `0` entries; `"subword"` = `2` unrelated entries (`PALOMAR-2026-12-10-000055`, `PALOMAR-2026-10-20-000014`).
- **`search_web`:** 4 targeted queries covering Karandikar's 2015 PhD thesis and 2015–2026 literature — confirms the fixed-alphabet doubly-exponential question remains open.

## Settlement (`status: reported`, `#676`, blind Pro-audited `PASS`)

See [PROOF.md](PROOF.md) and [verify.py](verify.py): **YES** — over the fixed 3-letter alphabet $\Sigma = \{a, b, c\}$, the nondeterministic state complexity of downward interiors is **doubly-exponential**: there exists a family of regular languages $(L_n)_{n \ge 26}$ over $\Sigma = \{a, b, c\}$ with $\mathrm{nNFA}(L_n) \le n$ (achieved by single-initial-state $\varepsilon$-free NFAs) and
$$\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\lfloor \sqrt{n/10} \rfloor - 2}} = 2^{2^{\Omega(\sqrt{n})}} \qquad (\forall n \ge 262{,}440)$$
proved completely elementarily via $\binom{2m}{m}$ and a $3$-line pure-integer induction (and sharpened to $2^{2^{\Omega(\sqrt{n \ln n})}}$ via Chebyshev's prime bounds). As an immediate corollary following `sec-interior.tex` L283–291, the family $(\Sigma^* \setminus L_n)_{n \ge 26}$ over $\Sigma = \{a, b, c\}$ satisfies $\mathrm{nAFA}(\Sigma^* \setminus L_n) \le n$ and $\mathrm{nAFA}({\uparrow}(\Sigma^* \setminus L_n)) \ge 2^{\lfloor \sqrt{n/10} \rfloor - 2}$ ($\forall n \ge 262{,}440$; $2^{\Omega(\sqrt{n \ln n})}$ via Chebyshev), settling the fixed-alphabet $\mathrm{nAFA}({\uparrow}L)$ entry of `table-results.tex` as well.

*(Explicit non-claims: fixed-alphabet $\mathrm{nNFA}(\mathrm{upint}\, L)$, fixed-alphabet $\mathrm{nAFA}({\downarrow} L)$, binary alphabet $|\Sigma|=2$, and whether the inner exponent can be raised from $\sqrt{n \ln n}$ to $\Omega(n)$ remain explicitly unclaimed.)*
