---
source: "Fritz Müller, \"On Berry's conjectures about the stable order in PCF\", arXiv:1108.0556v3 (LMCS 8(4:7):1–39, 2012, doi:10.2168/LMCS-8(4:7)2012), §7 Conjecture 7.2 (p. 33 / T7.tex \\label{c:maximality})"
status: reported
owner: scout-2
started: "2026-12-21T01:49:07Z"
updated: "2026-12-21T02:17:38Z"
identifiers:
  - "arXiv:1108.0556"
  - "doi:10.2168/LMCS-8(4:7)2012"
---

# `mueller-1108.0556-maximality`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/pdf/1108.0556.pdf` (Section 7, p. 33; matching `tools/.arxiv_cache/eprint/1108.0556/T7.tex`, `\label{c:maximality}`):

> **Conjecture 7.2 (Maximality Conjecture).** Every PCF-term without $\mathbf{Y}$ that is syntactically maximal (i.e. contains no $\bot$) is also stably maximal.

Context from `tools/.arxiv_cache/pdf/1108.0556.pdf`:
- **§2 Syntax of PCF (pp. 5–6 / `T2.tex`):** Ground type $\iota$, function types $\sigma \to \tau$, constants $0, 1, 2, \dots : \iota$, $\mathrm{suc}, \mathrm{pre} : \iota \to \iota$, $\mathrm{if}\_\,\mathrm{then}\_\,\mathrm{else}\_ : \iota \to \iota \to \iota \to \iota$, undefined term $\bot^\sigma$ (`\Omega`), $\mathbf{Y}$. Syntactic order: $M \prec N$ iff $N$ can be obtained by replacing some occurrences of $\bot$ in $M$ by terms. Reduction rules:
  $$(\lambda x. M) N \to M[x := N], \quad \mathbf{Y} M \to M(\mathbf{Y} M), \quad \mathrm{suc}\, n \to n+1,$$
  $$\mathrm{pre}\, n \to n-1 \text{ for } n \ge 1, \quad \mathrm{if}\, 0\, \mathrm{then}\, M\, \mathrm{else}\, N \to M, \quad \mathrm{if}\, n\, \mathrm{then}\, M\, \mathrm{else}\, N \to N \text{ for } n \ge 1.$$
  *(No reduction rule is given for $\mathrm{pre}\, 0$; `T4.tex` explicitly confirms $\mathrm{pre}$ maps $0 \mapsto \bot$.)*
- **§3 f-models and stable order (pp. 7–10 / `T3.tex`):** Every f-model $D$ consists of ideals $D^\sigma \subseteq I(F^\sigma)$ containing all closed PCF-term denotations (Def. 3.2), is order-extensional (Prop. 3.4), and carries Berry's stable order $\le$ (Def. 3.10, Prop. 3.11) satisfying syntactic monotony $M \prec N \implies \llbracket M \rrbracket \le \llbracket N \rrbracket$ (Prop. 3.14).

## Answer (Complete Dichotomy Across Both `pre` Conventions)

1. **FALSE under the verbatim partial-`pre` rules of §2/§4 (`pre 0` diverges, `0 ↦ ⊥`):** Both the closed ground-type term $M_0 = \mathrm{pre}\, 0 : \iota$ ($\llbracket M_0 \rrbracket = \bot < 0 = \llbracket 0 \rrbracket$) and the closed $\beta$-$\delta$-normal term $M_1 = \mathrm{pre} : \iota \to \iota$ ($\llbracket \mathrm{pre} \rrbracket < \llbracket \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}\, x \rrbracket$) contain neither $\mathbf{Y}$ nor $\bot$, yet are not stably maximal in any f-model.
2. **TRUE under total `pre` (`pre 0 → 0`), AND TRUE on the `pre`-free fragment even under verbatim partial `pre`:** Every closed $\mathbf{Y},\bot$-free PCF-term $M : \sigma$ (that is `pre`-free under partial `pre`, or arbitrary under total `pre`) is stably maximal in $D^\sigma$ for **every** f-model $D$ (even against non-definable elements $g \in D^\sigma$); and every open such term $M$ admits no PCF-term $N$ with $\llbracket M \rrbracket < \llbracket N \rrbracket$ in $\mathrm{ENV} \to D^\sigma$. (Proved in 10 lines via Game Term Theorem 4.12, `0`-completion of $\bot$ with `pre`-safety via Tait logical relations, Berry's syntactic monotony Prop. 3.14, and uncurried stable order Prop. 3.11.)

*(Both conventions are settled completely and unconditionally, closing Conjecture 7.2 under every standard reading of PCF.)*

## Gate 1 Novelty Receipt

Checked `2026-12-21T01:21Z–01:50Z`:
1. **arXiv `Comments:` metadata:** `arXiv:1108.0556v3` (2011-08-02, updated 2012-10-11; published verbatim as *LMCS* 8(4:7), Oct. 12, 2012, `doi:10.2168/LMCS-8(4:7)2012`) — comments list only v3 edits (`4.1: proof of game term theorem corrected, 7.: the improved chain conjecture is made precise, more references added`), no resolution of Conjecture 7.2.
2. **Repo uniqueness:** `ls targets/` shows only `muller-1101.3970-dense-3cnf-weaker-tc0` and `muller-1303.6424-mdl-splitjunction` (different author/topics). `tools/novelty_grep.py "1108.0556" "Maximality Conjecture" "stably maximal" "LMCS-8"` -> `0` hits across `266` files; `tools/isitsolved_watch.py query "Maximality Conjecture"` -> `0` relevant hits.
3. **Citation sweep (`2012–2026-12`):**
   - CrossRef (`10.2168/LMCS-8(4:7)2012`): `is-referenced-by-count: 0`.
   - OpenCitations v2 (`10.2168/LMCS-8(4:7)2012`): `0` citations.
   - OpenAlex (`W1985422639`): `cited_by_count: 2` (both in `2016`; `0` citations 2017–2026).
   - Semantic Scholar (`ARXIV:1108.0556`): **`2/2` exact match**:
     1. Fritz Müller (`arXiv:1605.01886`, 2016, *"From Sazonov's Non-Dcpo Natural Domains to Closed Directed-Lub Partial Orders"*): full eprint extracted and scanned — `0` hits for `maximality`, `stably maximal`, `syntactically maximal`, `Conjecture 7.2`.
     2. Fritz Müller (`10.22028/D291-26678`, 2016, *"On confluence and semantic full abstraction of lambda calculus languages"*, Saarland University thesis compilation).
   - Live arXiv queries (`all:"Maximality Conjecture" AND all:"PCF"` -> `0`; `au:Muller AND all:"Berry" AND all:"PCF"` -> `1` [self]).
   - `search_web` queries (`"Fritz Müller" "PCF" "maximality" OR "stably maximal"`, `"On Berry's conjectures about the stable order in PCF" "2016"`): no prior resolution found.
4. **Not covered / unread residuals:** Fritz Müller's 2016 Saarland University thesis `10.22028/D291-26678` (`publikationen.sulb.uni-saarland.de/handle/20.500.11880/26734`) returned `HTTP 403` (Anubis bot check — not bypassed; search summary identifies it as a thesis compilation); OpenAlex `/works?filter=cites:` is on `HTTP 429` cooldown (though `S2 2/2` matches `OA cited_by_count: 2` exactly).

## Files

- `PROOF.md`: Complete proofs of both Part A (disproof under §2 verbatim partial `pre`) and Part B (proof under total `pre 0 → 0` and on the `pre`-free fragment under partial `pre`), including Tait logical-relations lemma and open-term reduction.
- `verify.py`: Exact-arithmetic, zero-float, zero-division call-by-name PCF evaluator verifying Part A (`pre 0` stuck; `pre < λx. if x then 0 else pre x` across all `≤`-ordered pairs on `{⊥, 0, 1, 2, 3}`), `pre`-safety of `comp(case_k)` across `k = 0..5, v = 0..8`, and Part B's `A_i ≤ B_i` & termination on nontrivial higher-order grade-2 game terms.
