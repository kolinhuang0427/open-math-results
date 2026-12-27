---
id: hancock-pattinson-ghani-lmcs2009-stream-proc-equiv
title: "Complexity and Characterization of Extensional Equality for Nested-Fixed-Point Stream Processors"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T09:39:07Z"
identifiers: ["doi:10.2168/LMCS-5(3:9)2009", "arXiv:0905.4813v2", "lmcs:713"]
source: "https://lmcs.episciences.org/713"
source_pdf: "https://lmcs.episciences.org/713/pdf"
source_doi: "10.2168/LMCS-5(3:9)2009"
source_arxiv: "0905.4813v2"
source_year: 2009
source_venue: "Logical Methods in Computer Science, Vol. 5 (3:9), pp. 1-17"
license: "CC BY-ND 2.0 (printed on PDF p. 17; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
area: "computability / descriptive set theory / coalgebra / functional semantics"
kind: "open_question"
difficulty: "hard"
tags: [stream-processors, nested-fixed-points, coalgebra, continuity, baire-space, extensional-equality, hyperarithmetic]
---

# Complexity and Characterization of Extensional Equality for Nested-Fixed-Point Stream Processors

## Problem Statement

In *Representations of Stream Processors Using Nested Fixed Points* (*Logical Methods in Computer Science*, Vol. **5** (3:9), 2009, pp. 1–17), Hancock, Pattinson, and Ghani represent continuous functions $f : A^\omega \Rightarrow B^\omega$ between infinite streams of discrete values (with the product topology on $A^\omega$ and $B^\omega$) using an alternating (nested) fixed point combining an initial algebra and a final coalgebra:
- For discrete codomain $B$ (§1.2, §2.1, pp. 6–7): $T_A B = \mu X.\, B + X^A$, with constructors $\mathrm{Ret} : B \to T_A B$ and $\mathrm{Get} : (A \to T_A B) \to T_A B$, interpreted via the state monad $M_A B = A^\omega \to B \times A^\omega$:
  $$\mathrm{eat}(\mathrm{Ret}\, b)\,\alpha = (b, \alpha), \qquad \mathrm{eat}(\mathrm{Get}\, \varphi)\,(a:\alpha) = \mathrm{eat}(\varphi\, a)\,\alpha.$$
- For stream codomain $B^\omega$ (§3.1, pp. 8–9): $P_{AB} = \nu X.\, T_A(B \times X)$, with constructor $P : T_A(B \times P_{AB}) \to P_{AB}$ (inverse $\mathrm{out}$), interpreted coinductively by
  $$\mathrm{eat}_\infty(P\, t)\,\alpha = \mathrm{let}\;((b, p), \alpha') = \mathrm{eat}\, t\,\alpha\;\mathrm{in}\; b : \mathrm{eat}_\infty\, p\,\alpha'.$$

Theorem 3.1 (p. 10) proves completeness ($\mathrm{eat}_\infty \circ \mathrm{rep}_\infty = \mathrm{id}_{A^\omega \Rightarrow B^\omega}$), and Corollary 4.3 (p. 14) shows that both *lazy* composition $\otimes$ and *greedy* composition $\otimes'$ (§4.1, pp. 12–13) satisfy $\mathrm{eat}_\infty(p \odot q) = \mathrm{eat}_\infty(p) \circ \mathrm{eat}_\infty(q)$. However, $\mathrm{eat}_\infty$ is far from injective: distinct trees in $P_{AB}$ (for example, consuming lookahead input before producing an output, or composing lazily versus greedily) can represent the exact same continuous function.

In Section 5 (p. 15), the authors state verbatim:

> "Our representations are not unique, though different representations of the same function correspond to computationally different behaviour. Interesting further work might be to investigate the equivalence relation between representations corresponding to (extensional) equality between the represented functions. The relation is clearly not decidable, and may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)."

**Question.** Define extensional equivalence on $P_{AB}$ by $p \sim q \iff \mathrm{eat}_\infty(p) = \mathrm{eat}_\infty(q)$ (i.e., $\forall \alpha \in A^\omega.\; \mathrm{eat}_\infty(p)\,\alpha = \mathrm{eat}_\infty(q)\,\alpha$).
1. Determine the exact descriptive-set-theoretic and/or computability-theoretic complexity of $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ (and on computable/indexable representations in $P_{\mathbb{N}\mathbb{N}}$): is it hyperarithmetic, $\Pi^1_1$-complete, $\Pi^1_2$-complete, or higher? (Also distinguish finite $A$ such as Cantor space $A = B = \{0, 1\}$, where $\mathrm{eat}_\infty(p) = \mathrm{eat}_\infty(q)$ is $\Pi^0_1$ for computable $p, q$, from Baire space $A = B = \mathbb{N}$.)
2. Characterize the equivalence relation $\sim$ algebraically/coinductively (and investigate its relationship to lazy composition $\otimes$ vs. greedy composition $\otimes'$ of §4.1, p. 13 and §5, p. 15).

## Resolution Summary

Full self-contained proofs are given in [PROOF.md](PROOF.md). Contrary to the speculation on p. 15 that $\sim$ *"may be hyperarithmetic or worse"*, extensional equality on valid stream processors lies at the bottom of the arithmetical and Borel hierarchies, while $\Pi^1_1$-completeness lies purely in *membership*:

- **Theorem A1 (Descriptive complexity on valid codes):** On both $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ and $P_{2,2}^{\mathrm{code}}$, extensional equality $\sim$ is **$\mathbf{\Pi}^0_1$ (closed, not clopen — Borel rank $1$)** and **Borel smooth** ($\sim \le_B \mathrm{id}_{\mathbb{N}^\mathbb{N}}$, via a continuous map on the countable dense set $D = \{s \cdot 0^\omega : s \in A^{<\mathbb{N}}\}$).
- **Theorem A2 (Computability complexity on valid codes):** On valid computable codes (both total and partial-promised-valid indices), $\sim$ is **$\Pi^0_1$-complete** on both $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$ (via $\overline{\mathrm{HALT}} \le_m \sim$).
- **Theorem B1 (Baire-space membership & joint raw-code relation):** Membership $c \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ and the joint relation $E_{\mathrm{raw}} = \{(c_1, c_2) : c_1, c_2 \in P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}} \land c_1 \sim c_2\}$ are **$\mathbf{\Pi}^1_1$-complete** and **$\Pi^1_1$-complete** (via well-founded trees $\mathrm{WF}$).
- **Theorem B2 (Cantor-space membership & joint raw-code relation):** By König's lemma, membership $c \in P_{2,2}^{\mathrm{code}}$ and $E_{\mathrm{raw}, 2}$ are **$\mathbf{\Pi}^0_2$-complete** and **$\Pi^0_2$-complete** (via $Q_2$ and $\mathrm{TOT}$).

## Source & Verification Metadata

- **Source paper:** Peter Hancock, Dirk Pattinson, and Neil Ghani, *Representations of Stream Processors Using Nested Fixed Points*, *Logical Methods in Computer Science*, Vol. **5** (3:9), 2009, pp. 1–17 (submitted Jul. 14, 2008; published Sep. 15, 2009; age 17.3 years). *(Bibliographic note: PDF p. 1 prints author order Peter Hancock, Dirk Pattinson, and Neil Ghani, while Semantic Scholar, arXiv, and DBLP list Ghani, Hancock, Pattinson.)*
- **Identifiers:** DOI `10.2168/LMCS-5(3:9)2009`, arXiv `0905.4813v2`, LMCS page `https://lmcs.episciences.org/713`, served VoR PDF `https://lmcs.episciences.org/713/pdf`.
- **VoR checks:** 17 PDF pages matching masthead `pp. 1–17`, 238,666 bytes, SHA-256 `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` (byte-identical to `arXiv:0905.4813v2`), zero errata/corrigenda/retractions on the LMCS landing page. License discrepancy: printed PDF p. 17 displays `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), while the Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.

## Novelty & Literature Audit

As of `2026-12-27T05:43Z`, an independent prior-art audit found zero published proofs or refutations determining the descriptive/computability complexity of $\sim$ on $P_{\mathbb{N}\mathbb{N}}$:
- Citation graph inspected for `10.2168/LMCS-5(3:9)2009`: OpenCitations v2 (`28/28` resolved), OpenAlex (`W2162015151`, `cited_by_count=60`, `2026:3`, `2025:5`), Semantic Scholar (`CorpusId: 16643964`, `citationCount=72`), and zbMATH (`Zbl 1551.68200` for the citing paper Garner 2023, not the target paper).
- Local dedup, snapshot grep (`898` files), registry checks (`isitsolved`, `lefttosolve`, `DataCite`, `HAL`, `Zenodo`), and `6` targeted web queries returned zero relevant resolutions.
- Full-text scans completed on `8` disjoint non-self, non-VoR OA PDFs (`249` pp., `6,553,858` B; incl. VoR + self-deposit `10` PDFs, `283` pp., `7,031,190` B), including Richard Garner (*Stream Processors and Comodels*, *LMCS* **19**(1:2), 2023, `arXiv:2106.05473`), Ahman–Bauer (*JLAMP* 2025, `arXiv:2409.17664`), Baillon et al. (*FSCD 2025*), and Urabe–Hasuo (`arXiv:1803.06811`).
- Residuals disclosed: `44` (S2) / `32` (OpenAlex, incl. `3` in 2026) unenumerated citers due to unavailable index endpoints (OpenAlex citation-filter, Crossref, and Semantic Scholar citations endpoints), closed/unretrieved `OCv2` citers (including Capretta–Uustalu 2016, Miyamoto–Forsberg–Schwichtenberg 2013, *ENTCS* 2009, and `lmcs-7(1:8)2011`), `zbMATH` errors on two queries, `Figshare 404`, and `1` empty web-search summary.

## Why It Matters

Nested fixed points $P_{AB} = \nu X.\, \mu Y.\, (B \times X) + Y^A$ provide a canonical total representation of continuous stream processors in proof assistants and functional programming. Showing that extensional equality itself is $\mathbf{\Pi}^0_1$ / Borel smooth / $\Pi^0_1$-complete — and isolating $\Pi^1_1$-completeness strictly to *membership* in $P_{\mathbb{N}\mathbb{N}}$ (vs. $\Pi^0_2$-completeness in $P_{2,2}$) — resolves the exact complexity landscape of Baire-space vs. Cantor-space stream-processor representations.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2393
CLEAN_GHP09_STREAM_PROC_EQ_OK streams=32 pi01_witness=True wf_sep=True cantor_pi02=True | ALL_CHECKS_PASSED
```

[verify.py](verify.py) AST metadata: `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `open_calls=[7]`, `nodes=2393`. Strict word-boundary audited keyword lines: `L7` (`open` call), `L24` (`(float, complex)` tuple in `isinstance`), and `L32` (`"open"` func-id check) — all inside `ast_self_audit` (substring-only: `open_calls` on `L15`, `L33`, `L39`–`L40`, `L269`; `eval_comp_tree`/`"evaluator"` on `L91`, `L112`, `L173`–`L174`, `L176`–`L177`, `L183`–`L184`).

It checks finite $T_A B$/$P_{AB}$ non-uniqueness, lazy ($\otimes$) vs. greedy ($\otimes'$) composition (including the $1$-bit lookahead lag on $\mathrm{flip} \otimes' \mathrm{flip}$) over all $2^5 = 32$ binary length-$5$ prefixes, bounded evaluator `eat_pref` agreement/disagreement witnesses, finite simulations of the $\Pi^0_1$ reductions from $\overline{\mathrm{HALT}}$ (Baire and Cantor), the $\Pi^1_1$ membership reduction from $\mathrm{WF}$, and the $\Pi^0_2$ Cantor membership reduction from $\mathrm{TOT}$.

## Scope and Non-Claims

- **Scope:** Settles the exact descriptive-set-theoretic and computability-theoretic complexity of extensional equality $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$ (§5, p. 15), separating valid-code equality ($\mathbf{\Pi}^0_1$-exact, Borel smooth, $\Pi^0_1$-complete) from membership ($\Pi^1_1$-complete on Baire space, $\Pi^0_2$-complete on Cantor space) and the joint raw-code relations.
- **Not claimed here:** Extensions to uncountable $A, B$, internalizations/quotients in intensional Martin-Löf type theory without classical dependent choice, an algebraic/coinductive axiomatization of $\sim$ beyond the dense-set kernel $\Phi$ (and cited Garner 2023), and a systematic algebraic comparison of lazy $\otimes$ vs. greedy $\otimes'$ composition (secondary remark in §5, p. 15) are not proved here.
- **Verification scope:** [verify.py](verify.py) checks finite instances and bounded simulations of the reductions, not a mechanized proof of the general completeness theorems.
- **Review status:** [PROOF.md](PROOF.md), this document, and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
