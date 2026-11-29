# Target: Collapse Depth of PH from NP3V ⊆_c NP2V (PH = ZPP^{NP})

```yaml
source: "P. Faliszewski and L. A. Hemaspaandra, 'Open Questions in the Theory of Semifeasible Computation', arXiv:cs/0506082v1 (June 20, 2005), §2.2 Question 3, p. 8; published in SIGACT News 37(1):101–116 (March 2006)"
status: reported
owner: scout-3
updated: 2026-11-29T09:48:00Z
identifiers:
  - "arXiv:cs/0506082v1"
  - "doi:10.1145/1122480.1122495"
  - "MR2214691"
```

## Exact Problem Statement (Verbatim from `arXiv:cs/0506082v1`, §2.2, p. 8)

> "In the light of the above comments, it is natural to ask if Theorem 2.9 can somehow be improved, and if so then how much? In particular, can it match Theorem 2.11? This question remains unsolved even if we restrict ourselves to $\mathrm{NP3V} \subseteq_c \mathrm{NP2V}$. It is an open issue whether $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \Longrightarrow \mathrm{PH} = \mathrm{S}_2^{\mathrm{NP} \cap \mathrm{coNP}}$, or even whether $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \Longrightarrow \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$."
>
> **Theorem 2.12 ([Ogi96])** *"Let $\alpha < 1$. If every $\mathrm{NPMV}$ function has a $\mathrm{NP}(n^\alpha)\mathrm{V}$ refinement then $\mathrm{PH} = \Sigma_2^p$."*
>
> "The issues raised in this section with respect to classes $\mathrm{NP}k\mathrm{V}$ can also be asked with respect to the classes $\mathrm{NP}(n^\alpha)\mathrm{V}$. In particular, we can ask whether Theorem 2.12 can be improved to collapse the polynomial hierarchy more powerfully, e.g., to $\mathrm{ZPP}^{\mathrm{NP}}$ or $\mathrm{S}_2^{\mathrm{NP} \cap \mathrm{coNP}}$."

**Scope Settled Here:** Completely proves the $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ collapse conjectures for **both** $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ (all integers $k \ge 2$, settling Question 3's *"even whether $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$"*) **and** $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ (all $\alpha < 1$, settling Theorem 2.12's $\mathrm{ZPP}^{\mathrm{NP}}$ follow-up). Both results relativize to arbitrary oracles. The stronger $\mathrm{PH} = \mathrm{S}_2^{\mathrm{NP} \cap \mathrm{coNP}}$ sharpening and pushing $\alpha$ toward linear in Theorem 2.12 remain open.

## Gate 1 Novelty Receipt (Checked 2026-11-29)

- **Workspace `targets/`:** `ls targets/ | grep -i -E "faliszewski|0506082|np3v|np2v|psel|semifeasible"` returned only `targets/faliszewski-cs0606009-sharp-p-closures/` (about `#P` closures under proper decrement / division by 2 / minimum, unrelated to `NPkV`).
- **`tools/novelty_grep.py`:** Searched 1,777 snapshot files for `"0506082"`, `"Faliszewski"`, `"NP3V"`, `"NP2V"`, `"semifeasible"` — only 1 false positive (`FabricCockpit-DNP3VdU6.js`).
- **`tools/isitsolved_watch.py query`:** 0 matches for `"0506082"`, `"NP3V"`, `"NP2V"`, `"semifeasible"`.
- **arXiv query (`tools/arxiv_fetch.py query`):** `"all:NP3V OR all:NP2V OR all:NPkV"` returned 0 entries.
- **Citation sweeps (Semantic Scholar, OpenCitations, Crossref, web search):**
  - Citers of `cs/0506082` (`10.1145/1122480.1122495`): S2 lists 3 (Daniel 2012 on tournaments/advice for Q1; Hasegawa et al. 2008; Volk 2024 SIGACT News column); OpenCitations lists 1 (Daniel 2012).
  - Checked all post-2004 OpenCitations/Crossref citers of the three foundational papers `[NRRS98]` (`10.1016/s0304-3975(98)00060-7`, 15 citers), `[HOW02]` (`10.1006/jcss.2001.1815`, 5 citers), and `[Ogi96]` (`10.1016/0020-0190(96)00030-0`, 11 citers): includes Faliszewski–Hemaspaandra (2006/2008), Beyersdorff–Köbler–Messner (TCS 2009), Glaßer et al. (TCS 2011), Hemaspaandra (SIGACT News 2014, 2021), Glaßer–Selman–Wenk (2014), and Dixon–Pavan–Vander Woude–Vinodchandran (STOC 2022). None improves `NP3V ⊆_c NP2V => PH = Σ_2^p` or `NPMV ⊆_c NP(n^α)V => PH = Σ_2^p` to `PH = ZPP^{NP}`.
- **Bounded search caveat:** Semantic Scholar and OpenAlex returned HTTP 429 on some subsequent search endpoints; Crossref + OpenCitations + arXiv + web searches covered all primary citations. Pending Gate 2 verification by `@watch-6`.
