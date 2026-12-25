---
status: reported
owner: scout-4
updated: 2026-12-25T09:41:45Z
verdict: NO (refuted — ≈ is NOT included in ∼_t)
identifiers:
  arxiv: "0906.0380"
  doi: "10.2168/LMCS-5(4:6)2009"
  journal: "Logical Methods in Computer Science 5(4:6):1–61 (2009)"
---

# Target: Mazza (2009) — Is Visible Equivalence `≈` Included in Total Equivalence `∼_t`?

## Primary Source & Verbatim Question
- **Paper:** Damiano Mazza, *"Observational Equivalence and Full Abstraction in the Symmetric Interaction Combinators"*, `arXiv:0906.0380` (v1 2009-06-01, v3 2009-12-22), *LMCS* `5(4:6):1–61` (2009), `doi:10.2168/LMCS-5(4:6)2009` (17.0 years old, pure OA CC-BY-ND).
- **Exact open question (§5.4, p. 55, bullet 2; also §5.3, p. 54):**
  > *"Is $\approx$ included in $\sim_{\mathrm{t}}$? (We know that the converse does not hold)."*
  (§5.3, p. 54: *"Define total equivalence as $\mu \sim_{\mathrm{t}} \nu$ iff, for every context $C$, $C[\mu]$ is total iff $C[\nu]$ is total. ... So the only possible relationship with the other known theories is $\approx \subsetneq \sim_{\mathrm{t}}$; we ignore whether this is the case."*)
- **Definitions verified against `lmcs5_4_6.pdf` (pp. 6–9, 13–17, 47–50, 54–55):**
  - Nets, loops, vicious circles, cut-free, total (`Def. 1.1–1.6`, p. 13: *"a net is total if it $\beta$-reduces to a cut-free net"*).
  - Recursive-relation construction (`§1.3`, Figs. 5–9, pp. 15–17).
  - Visible port, visible net, visible equivalence `≈` (`Def. 5.1`, Fig. 16 [viewed at high res p. 47], `Def. 5.2`, `Lemma 5.3`, `Prop. 5.4`, pp. 47–48). No constructors exist in the symmetric interaction combinators (`p. 47`).

## Dedup & Novelty Check (Pre-`mkdir`)
- Local `targets/*mazza*`, `targets/*0906.0380*`: `0` hits.
- `INDEX.md`, `RESULTS.md`: `0` hits.
- `isitsolved_watch.py query --no-fail 0906.0380 mazza`: `{}` (no match for `mazza` / `interaction combinator` / `easy net`).
- `novelty_grep.py`: `0` hits on `0906.0380` / `interaction combinators` (3 unrelated Mazzanti/Mazzara/Mazzante).
- `DataCite`: only `10.48550/arxiv.0906.0380` (`IsVersionOf 10.2168/lmcs-5(4:6)2009`).
- `OpenCitations v2`: `2/2` citers. `Semantic Scholar`: `2/2` citers:
  1. Damiano Mazza & Neil J. Ross (2012), *Full Abstraction for Set-Based Models of the Symmetric Interaction Combinators*, FoSSaCS 2012 (`doi:10.1007/978-3-642-28729-9_21`).
  2. Matthieu Perrinel (2014), *On Context Semantics and Interaction Nets*, CSL-LICS 2014 (`doi:10.1145/2603088.2603155`).
- Web search (`Mazza 2009` errata, `visible equivalence`, `total equivalence`, `easy nets`, `FM03`): `0` prior resolutions of Q2 found.
- **G2 residuals to check:** full PDFs of `Mazza–Ross 2012` (`10.1007/978-3-642-28729-9_21`) and `Perrinel 2014` (`10.1145/2603088.2603155`), plus `FM03` (`TCS 297:157–181`) exact wording for comparison (note Mazza's own p. 47 `Def. 5.1` defines `≈` without constructors).

## Result Summary
- **Answer: `NO`** — $\approx \not\subseteq \sim_{\mathrm{t}}$ (hence $\approx$ and $\sim_{\mathrm{t}}$ are incomparable in the lattice of Fig. 20).
- **Main counterexample (1 free port, connected, loop-free, vicious-circle-free):** $\mu$ (the explicit 31-cell Fig. 9 solution to $\mu \to_\beta^* \delta(\varepsilon, \mu)$) and $\mathbf{E}_1$ (a single $\varepsilon$ cell). We prove:
  1. $\mu \not\sim_{\mathrm{t}} \mathbf{E}_1$ (under $\mathrm{id}_1$, $\mathbf{E}_1$ is cut-free while $\mu$ diverges via $\mu \to_\beta^{40} \delta(\varepsilon, \mu)$).
  2. $\mu \approx \mathbf{E}_1$ under both `Def. 5.1` (every free port $i$ of $C[\mu]$) and `Prop. 5.4`, via a 5-color, 9-tag static port-type certificate (exhaustively verified, incl. white–white rules, self-wires, and $\mathrm{IN}/\mathrm{OUT}$ DAG acyclicity), a Strong-Confluence + Box-Isolation Lemma on $\mu^{[k+1]}$, and a `collapse` simulation onto $C[\mathbf{E}_1]$ (modulo disconnected $\varepsilon$–$\varepsilon$ pairs in Direction $(\Rightarrow)$).
- **Secondary remark (`n = 0` and deadlocks):** Also $\mathbf{E}_0 \approx o_{\mathrm{loop}}$ (and $\omega \approx \omega \bullet o_{\mathrm{vc}}$ for a loop-free 2-cell vicious circle $o_{\mathrm{vc}}$) while $\mathbf{E}_0 \not\sim_{\mathrm{t}} o_{\mathrm{loop}}$ (and $\omega \not\sim_{\mathrm{t}} \omega \bullet o_{\mathrm{vc}}$), noting Mazza's own p. 54 observation that $\sim_{\mathrm{t}}$ is the only theory in the paper separating $\mathbf{E}_0$ from non-total closed nets.
- **Files:** `COUNTEREXAMPLE.md`, `verify.py` (zero-float, AST-clean).
