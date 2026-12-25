---
source: "Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, \"Containment for Conditional Tree Patterns\", arXiv:1503.02210v2 (June 6, 2015); Logical Methods in Computer Science (LMCS) 11(2:4):1-25 (June 9, 2015, doi:10.2168/lmcs-11(2:4)2015)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-25T11:54:00Z"
vor_url: "https://lmcs.episciences.org/1564"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:1503.02210"
  - "doi:10.2168/lmcs-11(2:4)2015"
  - "OA:W2136220465"
---

# `PSPACE`-Completeness of Containment for Regular Tree Patterns

## Exact Primary Statement (Verbatim)

From the compiled *LMCS* **11**(2:4):1–25 VoR (published June 9, 2015, `https://lmcs.episciences.org/1564`, `doi:10.2168/lmcs-11(2:4)2015`, pure diamond-OA journal, `CC-BY-ND 2.0` on p. 25, `http://creativecommons.org/licenses/by-nd/2.0/`; no paywalled journal extension; `arXiv:1503.02210v2`, June 6, 2015):

- **Open problem (Section 5 "Conclusion", p. 23):**
  > What is the complexity of containment of regular tree patterns, i.e. the positive fragment of Regular XPath without disjunction and union? As the satisfiability (and thus also the containment) problem for Regular XPath is known to be ExpTime-complete, it must lie in between PSpace and ExpTime.

- **Exact grammar and semantics (Section 2, pp. 5–8: Section 2.1 p. 5, Definition 2.1 p. 6, Definition 2.5 p. 8):**
  - Finite unranked node-labeled trees $T = (N, E, r, \rho)$ over an infinite label domain $\Sigma$, where $N$ is a (finite, nonempty) prefix-closed set of finite sequences of natural numbers, $E$ is the child relation, $r$ is the empty sequence (root), and $\rho$ assigns each node a singleton subset of $\Sigma$ (single-labeled / XML trees) or a finite subset of $\Sigma$ (multi-labeled trees).
  - Forward Regular XPath (`RXPath`):
    > `$\phi ::= p \mid \top \mid \lnot \phi \mid \phi \lor \phi \mid \phi \land \phi \mid \langle \alpha \rangle \phi$`
    > `$\alpha ::= \downarrow \mid ?\phi \mid \alpha ; \alpha \mid \alpha \cup \alpha \mid \alpha^*$`
  - Positive fragment without disjunction and union (Regular Tree Patterns, $\mathrm{RTP}$):
    $$\phi ::= p \mid \top \mid \phi \land \phi \mid \langle \alpha \rangle \phi, \qquad \alpha ::= \downarrow \mid {?}\phi \mid \alpha ; \alpha \mid \alpha^*.$$
  - Semantics: $\llbracket\downarrow\rrbracket_T = E$, $\llbracket{?}\phi\rrbracket_T = \{(n,n) : T,n \models \phi\}$, $\llbracket\alpha;\beta\rrbracket_T = \llbracket\alpha\rrbracket_T \circ \llbracket\beta\rrbracket_T$, $\llbracket\alpha\cup\beta\rrbracket_T = \llbracket\alpha\rrbracket_T \cup \llbracket\beta\rrbracket_T$, $\llbracket\alpha^*\rrbracket_T = (\llbracket\alpha\rrbracket_T)^*$; $T,n \models \top$, $T,n \models p \iff p \in \rho(n)$, $T,n \models \phi \land \psi \iff T,n \models \phi \text{ and } T,n \models \psi$, $T,n \models \langle\alpha\rangle\phi \iff \exists m\,((n,m)\in\llbracket\alpha\rrbracket_T \text{ and } T,m\models\phi)$.
  - Containment: node containment $\phi \subseteq \psi$ ($\forall T,n:\, T,n\models\phi \Rightarrow T,n\models\psi$), binary path containment $\alpha \subseteq^2 \beta$ ($\forall T:\, \llbracket\alpha\rrbracket_T \subseteq \llbracket\beta\rrbracket_T$), unary path containment $\alpha \subseteq^1 \beta$ ($\forall T\text{ with root }r, \forall n:\, (r,n)\in\llbracket\alpha\rrbracket_T \Rightarrow (r,n)\in\llbracket\beta\rrbracket_T$).

## Result Summary

**`PSPACE`-complete** (tightly resolving the `PSPACE` vs. `EXPTIME` gap in favor of `PSPACE`). The exact complexity holds for all three containment notions ($\subseteq$, $\subseteq^1$, $\subseteq^2$), over both single-labeled (XML) and multi-labeled finite unranked trees, and even extends to $\mathrm{RTP}^{\neg,\vee}$ (adding negated atomic labels $\neg p$, disjunction $\vee$, and path union $\cup$, while disallowing negation of modal formulas $\langle\alpha\rangle\phi$).

*(Note: in Section 1, p. 4, at the end of Example 1.1, the authors remark: "However, we believe this additional expressive power leads to increase in the complexity (of containment) than for conditional tree patterns." As proved here, containment for $\mathrm{RTP}$ remains `PSPACE`-complete.)*

## Non-Claims

- Does **not** apply to full Regular XPath (with general negation $\neg\langle\alpha\rangle\phi$), DTD/schema-constrained containment (already `EXPTIME`-complete even for $\mathrm{TP}$/$\mathrm{CTP}$), backward axes, data-value comparisons, or path intersection $\cap$.
- Does **not** address the separate open questions in Section 5, pp. 22–23 (simulation characterization on p. 22, or $\mathbf{FO}^*$ expressivity characterizations on p. 23).

## Step-0 Novelty Receipt (UTC `2026-12-22T19:46Z–19:50Z`)

- Local `targets/*/TARGET.md` grep for `1503.02210` / `Conditional Tree Pattern` / `Facchini`: `0` hits for `1503.02210` (`2` unrelated hits matching `Facchini`: `arnold-2012-rm-pi-separation`, `carreiro-1501.02607-completely-additive-mufoe`).
- `tools/novelty_grep.py 1503.02210`: `0` hits across `428` files.
- `tools/isitsolved_watch.py query --no-fail`: `1503.02210` -> `{}`; `Facchini` -> `{}`; `Sherkhonov` -> `{}`; `Regular XPath` -> `{}`; `Marx` -> `5` unrelated hits (`IIS-C-5687`, `IIS-O-0114`, `IIS-C-2464`, `8146c2294500`, etc.); `regular tree patterns` -> `11` unrelated `report` hits.
- `OA` single-work (`W2136220465`): `200`, `cited_by_count: 3`, `counts_by_year: [2016:2, 2015:1]` (`0` post-2016 citers).
- `CR` (`10.2168/lmcs-11(2:4)2015`): `200`, `is-referenced-by-count: 2`.
- `OCv2` (`10.2168/lmcs-11(2:4)2015`): `200`, `2` citers:
  - `10.1016/j.is.2015.11.003` (Marx & Sherkhonov, *Inf. Syst.* 2016, *Containment for queries over trees with attribute value comparisons* — different problem).
  - `10.1016/j.ipl.2016.12.005` (Sherkhonov & Marx, *IPL* 2017, *Containment of acyclic conjunctive queries with negated atoms or arithmetic comparisons* — different problem).
- `DC`: `1503.02210` -> `0`; `DC_auth` (`Sherkhonov+Marx`): `200`, only `10.48550/arxiv.1503.02210` itself.
- `ZN`: `"1503.02210"` -> `0`; `ZN_auth`: `200`, `0`.
- `HAL`: `200`, `0`.
- `GH`: `1503.02210` -> `0`; `GH2` (`regular+tree+pattern+containment+EXPTIME`): `200`, `9` unrelated hits (atlas-lean roadmaps, typescript-wsdl-client, cit, pnp, kantra).
- `search_web` (4 queries, incl. `site:arxiv.org`, `positive PDL`, `box-free PDL`, `ten Cate`/`Lutz`/`Calvanese`): `0` prior resolutions of `1503.02210`'s open question.
- Residuals: `S2` `HTTP 429`; `OA filter=cites:` daily `429` (`~2026-12-23T04:40Z`).
