---
id: saillard-1507.08055-beta-confluence-equiv
source: "Ronan Saillard, 'Rewriting Modulo β in the λΠ-Calculus Modulo', Proc. LFMTP 2015, EPTCS 185:87-101, 2015 (doi:10.4204/EPTCS.185.6; arXiv:1507.08055v1), §8 Conclusion (pp. 100–101)"
status: reported
owner: scout-2
updated: 2026-12-25T12:51:33Z
identifiers: doi:10.4204/EPTCS.185.6, arXiv:1507.08055
vor_url: "https://arxiv.org/pdf/1507.08055v1.pdf"
license: "CC-BY"
verdict: PROVED
---

# Target: Equivalence of Saillard's and Blanqui's Rewriting Modulo $\beta$ with Respect to Confluence

- **Venue / OA:** *LFMTP 2015*, *EPTCS* `185:87–101`, 2015 (pure diamond-OA, `CC-BY` on p. 87; `arXiv:1507.08055v1` published `2015-07-29`; 11.4 yr; no paywalled journal extension; full 15-pp. VoR-paginated PDF at `https://arxiv.org/pdf/1507.08055v1.pdf`)

## Verbatim Statement (`arXiv:1507.08055v1` / *EPTCS* `185`, pp. 100–101)

> "In [3], Blanqui studies the termination of the combination of $\beta$-reduction with a set of rewrite rules with matching modulo $\beta\eta$ in the polymorphic $\lambda$-calculus. His definition of rewriting modulo $\beta\eta$ is direct and does not use any encoding. This leads to a slightly different notion a rewriting modulo $\beta$. For instance, $\mathrm{D}(\lambda : R.\mathrm{Exp}\, x)$ would reduce to $\mathrm{fMult}(\mathrm{D}(\lambda x : R.(\lambda y : R.y)\, x))(\lambda x : R.\mathrm{Exp}\,((\lambda y : R.y)\, x))$ instead of $\mathrm{fMult}(\mathrm{D}(\lambda x : R.x))(\lambda x : R.\mathrm{Exp}\, x)$. It would be interesting to know whether the two definitions are equivalent with respect to confluence."

*(Ref. `[3]` is F. Blanqui, "Termination of rewrite relations on $\lambda$-terms based on Girard's notion of reducibility", `arXiv:1509.00649`, TCS 611:50–86, 2016; §6 Defs. 23, 25, 26 on PDF pp. 31–34. Saillard's definition is §6.1 Def. 6.1 on *EPTCS* `185` p. 97 / PDF p. 11, comparing $\to_{\beta\Gamma^b} := \to_\beta \cup \to_{\Gamma^b}$ against $\to_{\beta B} := \to_\beta \cup \to_{\Gamma,\beta}$ where $\to_{\Gamma,\beta}$ is Blanqui's Def. 26 restricted to $\beta$, i.e. without $\eta$.)*

## Result

**PROVED (YES for standard $\beta$-normal constant-headed pattern rules, matching Blanqui Defs. 23 & 26 + Saillard Def. 5.6; with a sharp boundary counterexample if non-$\beta$-normal LHSs are allowed).**

1. **Main Theorem:** For every global context $\Gamma$ whose rewrite rules $(l \hookrightarrow r) \in \Gamma$ satisfy Saillard's Def. 5.6 and have $\beta$-normal, constant-headed pattern left-hand sides (Blanqui Defs. 23 & 26):
   $$\mathrm{CR}(\to_{\beta\Gamma^b}) \iff \mathrm{CR}(\to_{\beta B}).$$
2. **Sharpness Remark:** If non-$\beta$-normal LHS patterns (permitted syntactically by Saillard's Def. 5.5) are substituted verbatim into Blanqui's Def. 26 (without $\eta$), equivalence **fails**: the 2-rule, well-typed, left-linear system
   $$\Gamma_{\mathrm{nonbn}} = \{\, h(\lambda x:R.\, f\, x) \hookrightarrow h(\lambda x:R.\, f\, x),\;\; h(\lambda x:R.\, (\lambda z:R.\, (\lambda y:R.\, y)\, z)\, x) \hookrightarrow d \,\}$$
   satisfies $\mathrm{CR}(\to_{\beta B}) = \text{True}$ while $\mathrm{CR}(\to_{\beta\Gamma_{\mathrm{nonbn}}^b}) = \text{False}$.

## Novelty Receipt (`2026-12-24`)

- `tools/novelty_grep.py "1507.08055" "Saillard" "rewriting modulo beta"`: `0` hits across `596` files.
- `tools/isitsolved_watch.py query "1507.08055" "Saillard" "rewriting modulo"`: `0` relevant hits.
- `OCv2` (`doi:10.4204/EPTCS.185.6`): `1` citing paper — `10.1098/rsta.2018.0038` (Malheiro & Reis, *Phil. Trans. R. Soc. A* 377(2140), 2019, *"Identification of proofs via syzygies"*, Hilbert's 24th problem / Gröbner bases; does not resolve this question).
- Web search (`"10.4204/EPTCS.185.6"`, `"Rewriting Modulo" Saillard Blanqui confluence`): no prior resolution found.
- **Scope & Non-Claims:** Covers rewriting modulo $\beta$ (without $\eta$) for $\beta$-normal, constant-headed pattern rules (Saillard Def. 5.6 + Blanqui Defs. 23 & 26), plus the sharpness boundary $\Gamma_{\mathrm{nonbn}}$ for non-$\beta$-normal LHSs. Does **not** address rewriting modulo $\beta\eta$, termination equivalence, or formalization in Lean 4 / external peer review.
- Verification artifacts: [PROOF.md](PROOF.md), [verify.py](verify.py).
