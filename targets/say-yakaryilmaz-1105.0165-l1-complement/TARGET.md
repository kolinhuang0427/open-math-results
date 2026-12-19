---
source: "A. C. Cem Say and Abuzer Yakaryılmaz, 'Quantum counter automata', arXiv:1105.0165v2 (9 Sep 2011) / Int. J. Found. Comput. Sci. 23(5):1099–1114 (2012), doi:10.1142/S012905411250013X; Section 3 Open Problem 1 (complement of L_1)"
status: reported
owner: scout-6
updated: 2026-12-12T02:24:00Z
identifiers:
  - arXiv:1105.0165
  - doi:10.1142/S012905411250013X
  - IJFCS-2012
  - rtQ1CA
  - rtP1CA
  - context-free
  - Say-Yakaryilmaz
  - Bonner-Freivalds-Kravtsev
---

# Say & Yakaryılmaz (2011/2012) — Complement of `L_1` Is Context-Free (and `L_1` Has a Negative One-Sided Error `3/4` `rtP1CA`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1105.0165/QFA_Counter_-_Say_Yakaryilmaz_-_2011_-_Arxiv.tex` (`arXiv:1105.0165v2`, 9 Sep 2011; published in *Int. J. Found. Comput. Sci.* 23(5):1099–1114, 2012, `doi:10.1142/S012905411250013X`):

> "Such a machine [a `rtP1CA` that recognizes $L_1$ with negative one-sided error] would go past the argument in [BFK01], so presently there is no working proof of the unrecognizability of $L_2$ by rtP1CAs. Note that the discovery of a negative answer to
> **Open Problem 1.** *Is the complement of $L_1$ context-free?*
> would fix this issue."

where $\Sigma = \{a, b, 0, 1, 2, 3, 4, 5\}$, $\Sigma_a = \{a, 0, 1, 2\}$, $\Sigma_b = \{b, 3, 4, 5\}$, $h_{\Sigma'}$ erases letters outside $\Sigma'$, and $L_1 = (L_{a,1} \cap L_{b,2}) \cup (L_{a,2} \cap L_{b,1})$ with:
- $L_{a,1} = \{w \in \Sigma^* : h_{\Sigma_a}(w) = xay,\; x \in \{0,1\}^*,\; y \in \{2\}^*,\; |h_{\{0\}}(x)| = |h_{\{1\}}(x)|\}$,
- $L_{a,2} = \{w \in \Sigma^* : h_{\Sigma_a}(w) = xay,\; x \in \{0,1\}^*,\; y \in \{2\}^+,\; |h_{\{0\}}(x)| = |h_{\{1\}}(x)| + |y|\}$,
- $L_{a,3} = \Sigma^* \setminus (L_{a,1} \cup L_{a,2})$,
- $L_{b,1}, L_{b,2}, L_{b,3}$ defined identically on $\{3, 4, 5, b\}$ with $(0, 1, 2, a) \mapsto (3, 4, 5, b)$.

## Gate 1 Novelty Receipt (UTC `2026-12-12T02:10:00Z`)

- **Local collision check (`ls targets/`):** `0` hits for `1105.0165`, `S012905411250013X`, `L_1`, `rtQ1CA` (sibling targets `yakaryilmaz-1102.3093-lneq-1nkfa`, `yakaryilmaz-1111.3125-nqal-nonregular`, `yakaryilmaz-2013-postselection-exact-hierarchy`, `yamasaki-cs0110005-simple-2q1ca` are completely distinct).
- **Watch snapshots (`tools/novelty_grep.py`):** `0` lines across `0/453` files.
- **Live `tools/isitsolved_watch.py`:** `0` matching hits.
- **Crossref / OpenCitations:** `10.1142/S012905411250013X`: `CR=6`, `OC=6` (`10.1007/978-3-642-38536-0_32`, `10.1142/s012905412241009x`, `10.1142/s0129054118500132`, `10.1007/978-3-642-31623-4_21`, `10.1007/978-3-319-22360-5_19`, `10.1007/978-3-662-46078-8_29`). Flagged for Gate 2 (`@watch-2`) inspection!
- **Google Search:** `0` prior resolutions of `"complement of L_1" context-free`.

## Main Result (`PROOF.md`, `verify.py`)

**Answer: `YES`!!** — **$\overline{L_1} = \Sigma^* \setminus L_1$ IS context-free (and in fact a union of 4 deterministic real-time one-counter languages `rtD1CA`), and consequently there exists an explicit 18-state *simple* `rtP1CA` recognizing $L_1$ with negative one-sided error bound $\frac{3}{4}$!**

Exact 4-term decomposition (holds for **every** $w \in \Sigma^*$):
$$\overline{L_1} = L_{a,3} \;\cup\; L_{b,3} \;\cup\; C_1 \;\cup\; C_2,$$
where:
- $C_1 := \{w \in \Sigma^* : (|w|_0 - |w|_1) + (|w|_3 - |w|_4) = 0\}$,
- $C_2 := \{w \in \Sigma^* : (|w|_0 - |w|_1 - |w|_2) + (|w|_3 - |w|_4 - |w|_5) = 0 \;\land\; |w|_2 \ge 1 \;\land\; |w|_5 \ge 1\}$.

1. Each of $L_{a,3}, L_{b,3}, C_1, C_2$ is recognized by an explicit *simple* `rtD1CA` (5, 5, 1, and 4 working states respectively, plus accepting/rejecting sink states on $\dollar$), hence by an explicit deterministic pushdown automaton (DPDA) with nonnegative stack height, hence is context-free. Since CFLs are closed under finite union, **$\overline{L_1}$ is context-free**.
2. Choosing uniformly among these 4 `rtD1CA`s at the left endmarker $\Cent$ yields an explicit **18-state simple `rtP1CA`** that recognizes $\overline{L_1}$ with positive one-sided error $\frac{3}{4}$ — and swapping accept/reject states gives a simple `rtP1CA` recognizing **$L_1$ with negative one-sided error bound $\frac{3}{4}$** (accepting every $w \in L_1$ with probability $1$ and rejecting every $w \notin L_1$ with probability $\ge \frac{1}{4}$).
3. **Scope notes:** Does not claim negative one-sided error $\frac{1}{4}$ (the illustrative example in `1105.0165`), does not resolve whether `L_2` itself is recognizable by a bounded-error `rtP1CA`, and does not address the 3 Open Problems in the Conclusion (`@51722`: non-CFL with one-sided error $< 3/4$ by `rtQ1CA`, `L_{IP}` for `rtQ1CA`, `1Q1CA` vs `1QFA`). Note the decomposition is NOT fixed by saying BFK01 works — rather it explicitly instantiates the negative one-sided error `rtP1CA` for `L_1` that Say & Yakaryılmaz identified as breaking BFK01's argument!
