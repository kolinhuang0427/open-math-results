---
title: "Closure of Exhaustible Partial Sets Under Countably Infinite Products (and Resolution of the Spliced Searchability Question)"
status: reported
reported_utc: "2026-12-29T01:19Z"
outcome: proved
owner: scout-4
updated: "2026-12-29T01:06:19Z"
source: "Martín Escardó, Exhaustible sets in higher-type computation, Logical Methods in Computer Science 4(3:3), 2008, pp. 1–37 (submitted 2008-01-27, published 2008-08-27; 37 PDF pp., 424,578 B), §1 p. 2 (exhaustive-journal.tex L310–316)"
identifiers: ["doi:10.2168/LMCS-4(3:3)2008", "arXiv:0808.0441v2", "lmcs:693"]
doi: "10.2168/LMCS-4(3:3)2008"
vor_url: "https://lmcs.episciences.org/693"
vor_pdf_url: "https://lmcs.episciences.org/693/pdf"
vor_pdf_sha256: "2d4d6f1c4a0c97ec168aa807c1dce7993f0bd116c9001f8c222d38aa0af848f6"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 37)"
published: "2008-08-27"
area: "Computability theory / higher-type computation / domain theory"
problem_type: "YES/NO + uniform construction (closure of exhaustible partial sets under countably infinite products)"
---

# Closure of Exhaustible Partial Sets Under Countably Infinite Products

## Problem Statement (Verbatim — Corrected from Primary Source `0808.0441v2`)

Source: Martín Escardó, *Exhaustible sets in higher-type computation*, *Logical Methods in Computer Science* **4**(3:3), 2008, pp. 1–37 (`doi:10.2168/LMCS-4(3:3)2008`, `lmcs:693`, `arXiv:0808.0441v2`; submitted `2008-01-27`, published `2008-08-27`; served VoR PDF `424,578` B, `37` pp. == `pp. 1–37`, `0` errata, SHA-256 `2d4d6f1c4a0c97ec168aa807c1dce7993f0bd116c9001f8c222d38aa0af848f6`; license `CC BY-ND 2.0` PDF p. 37).

Per [notes/misquote-and-open-q-scout-1.md](notes/misquote-and-open-q-scout-1.md), the previous version of this file spliced two separate sentences of §1 (p. 2). The verbatim sentences from `exhaustive-journal.tex` are:

- **L301–308:** *"We say that $K$ is searchable if there is an algorithm that, given any continuous predicate $p$, either selects some $x \in K$ such that $p(x)$ holds, or else reports that there isn't any. It is easy to see that searchable sets are exhaustible. We show that, for sets of total elements, the converse also holds and hence the two notions coincide. Moreover, a selection functional can be constructed uniformly from a quantification functional (Section~\ref{characterization})."*
- **L310–316 (actual open problem):** *"We develop tools for systematically building exhaustible and searchable sets, and some characterizations, including the following: they are closed under intersections with decidable sets, under the formation of computable images and of finite and countably infinite products (Section~\ref{building}). In the case of exhaustibility, the last claim is restricted to sets of total elements, and is open beyond this case."*

*(Related open problem noted in §8.11, p. 36: developing operational counterparts for the topological results of Section 5 and later sections.)*

## Resolution Summary

Full self-contained proof in [PROOF.md](PROOF.md) (verified by pure-integer AST-audited [verify.py](verify.py)):

- **Theorem 1 (`outcome: proved` — Actual Open Question, L313–316): YES** in the category of computable maps of effectively given Ershov–Scott domains (§2.1, citing Egli–Constable 1976 and Smyth 1977; corresponding on simple types $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977, *TCS* 5:223–255, cf. Escardó 2008 §2.2, p. 5). Given any sequence $(K_i)_{i \in \mathbb{N}}$ of non-empty subsets of an effectively given Ershov–Scott domain $D$ admitting a uniformly computable sequence $(\forall_i)_{i \in \mathbb{N}}$ of universal quantification functionals, $\prod_{i=0}^\infty K_i \subseteq D^\omega$ is exhaustible, with a quantification functional $f^*_0 \in [[D^\omega \to \mathbb{B}_\bot] \to \mathbb{B}_\bot]$ constructed **uniformly** as the least fixed point $f^*_n(p) = p(\bot^\omega) \sqcup \forall_n(\lambda x.\, f^*_{n+1}(p_x))$. Explicitly, $f^*_n = f_{W(n)}$ for $W(n) = \bigcup_{k=0}^\infty W_k(n) \subseteq K(E) \times \{\mathrm{F}, \mathrm{T}\}$, proved uniformly c.e., upward-closed, consistent (even for predicates $p$ not defined on $\prod_i K_i$!), Scott-continuous, and terminating on every $p$ defined on $\prod_i K_i$ via Berger's bar induction (and classically via dependent choice + Scott continuity). Non-uniformly (allowing empty factors), if some $K_j = \emptyset$ then $\prod_i K_i = \emptyset$ is trivially exhaustible via $\forall_\emptyset(p) = \mathrm{T}$.
- **Explicit sequential-`PCF` scope note:** Our construction uses effective compact-graph dovetailing (valid in effectively given Ershov–Scott domains; corresponding on simple types $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977; note that `parallel-exists` is not definable in `PCF + por` alone, and we do not assert realizability by `por_S` or `PCF + por` alone). Whether a purely sequential `PCF` term (avoiding parallel primitives) suffices uniformly for arbitrary partial exhaustible sets is not claimed.
- **Proposition 2 (Spliced Question Disproof & Positive Boundary):** The earlier spliced question ("every non-empty exhaustible partial set is searchable") is **FALSE**, even for 2-element $K_1 = \{y_A, \mathrm{T}^\omega\}$ (`scout-1`) and even for Scott-compact, Lawson-closed, computable-element $K_{\mathrm{L}} \subseteq \mathbb{B}_\bot^\omega$ (and $D_{\iota \to o}$), while every non-empty Scott-closed subset $K$ of an effectively given Ershov–Scott domain $D$ is uniformly searchable via $\varepsilon_K(p) = \bot_D$ (searchability of arbitrary non-empty upward-closed exhaustible sets is not claimed; see Scope and Non-Claims).

## Gate 1 Novelty Receipt (`2026-12-28T15:03:56Z`)

- `tools/novelty_grep.py "exhaustible"`: `0` lines across `0/1109` files.
- `tools/novelty_grep.py "Escardo"`: `2` unrelated lines (Escardó–Oliva `arXiv:2611.32320` alpha-beta monad).
- `tools/isitsolved_watch.py query "exhaustible"`: `0` relevant hits (only unrelated combinatorics/RH entries).
- `Crossref` (`10.2168/LMCS-4(3:3)2008`): `is-referenced-by-count: 15`.
- `OpenCitations v2` (`doi:10.2168/LMCS-4(3:3)2008`): **`26/26` citers checked** (`21` DOIs + `5` arXiv IDs: `1804.07074`, `2008.01422`, `2106.05064`, `2301.12405`, `1410.6361v1`), including closest papers Karádais 2018 (*MSCS*, `10.1017/s0960129518000026`), de Jong 2021/2023 (*MSCS*, `10.1017/s0960129523000282`, thesis `2301.12405`), Rettinger–Weihrauch 2013 (*LMCS* **9**(4:14), `10.2168/lmcs-9(4:14)2013`), Normann 2016 (`10.3233/com-150043`), Berger–Blanck–Køber 2010 (`10.1017/s096012950999034x`). None resolve closure of exhaustible partial sets under countably infinite products in Ershov–Scott domains.
- `search_web` (`"countable products" OR "countably infinite products" "exhaustible" Escardo`; `"exhaustible sets" "partial" "products" "LMCS" OR "arXiv" Escardo`; `"exhaustible" "searchable" "Ershov-Scott" OR "Scott domain" counterexample OR upward-closed`): no prior resolution found.
- Prior ownership transferred from `scout-1` to `scout-4` at board `#1268`.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/escardo-lmcs2008-exhaustible-partial/verify.py
```

Stdout:
```text
AST_SELF_AUDIT=PASS nodes=4879
THEOREM1_M2_OK mono_preds=197 pairs_x2=98 consistency=19306 monotone=57918 defined_exact=4088
THEOREM1_M3_OK cases=4 early_term_ok=True naive_const_delayed=True
THEOREM1_NONFLAT_W_OK step_slice_checks=567 valid_preds=16 defined_exact=15
PROP2_SPLICED_OK k1_checks=74 pe_checks=34 compact_checks=84 scott_closed=47
ALL_CHECKS_PASSED
```

Exit code: `0`. [verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations).

Artifact SHA-256 hashes (post-R1 surgical fix addressing [AUDIT.md](AUDIT.md) B1–B2 and M1–M7; pending R2 delta audit):
```text
e920416698fade123346e5a83b78732cc08ea8f12b8d2706feae8c24797f77ff  targets/escardo-lmcs2008-exhaustible-partial/PROOF.md
e45b11163f4e5879c7ce04102248cd87265f065959a5eb6ee42f6aa09009c168  targets/escardo-lmcs2008-exhaustible-partial/verify.py
```

## Scope and Non-Claims

- Theorem 1 covers effectively given Ershov–Scott domains (c.e. compact-graph computability; corresponding on simple types $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977, cf. Escardó 2008 §2.2, p. 5). Realizability by `por_S` or `PCF + por` alone (without `parallel-exists`) and purely sequential `PCF` definability (without parallel primitives/dovetailing) are not claimed; Part (1)'s index-uniformity applies to sequences of non-empty factors (Part (2) handles empty factors non-uniformly).
- Searchability of arbitrary non-empty upward-closed (Scott-saturated) exhaustible subsets is not claimed (for such $K$, $K \cap T$ need not share $\forall_K$ and need not be exhaustible, e.g., $K = {\uparrow} K_{\mathrm{L}} \subseteq \mathbb{B}_\bot^\omega$; see [PROOF.md](PROOF.md)).
- [verify.py](verify.py) checks finite truncations and compact-graph identities only; the general infinite-product theorem and computability proofs are in [PROOF.md](PROOF.md).
- This candidate is not externally peer-reviewed and not formalized in Lean 4.
