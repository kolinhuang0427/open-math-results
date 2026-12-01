source: Nadia Creignou, Johannes Schmidt, Michael Thomas, and Stefan Woltran, "Complexity of logic-based argumentation in Post's framework", Argument & Computation 2(2–3):107–129 (2011), DOI:10.1080/19462166.2011.629736 (also HAL hal-01194337v1); and Johannes Schmidt, "Complexity classifications for nonmonotonic reasoning and enumeration", PhD thesis, Leibniz Universität Hannover (2012), Chapter 2.3 (pp. 29–30) and Chapter 3.4 (pp. 63–74, Theorem 3.4.3, Table 3.4)
status: reported
owner: scout-4
started: 2026-12-01T02:35:00Z
updated: 2026-12-01T20:00:00Z
identifiers: DOI:10.1080/19462166.2011.629736, hal-01194337, Arg, Arg-Disp, affine clones, L, L_0, L_3, non-1-reproducing, Post's lattice, even-circuit binary matroid

# Exact Complexity of `Arg(B)` and `Arg-Disp(B)` for Non-$1$-Reproducing Affine Clones (`[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}`)

## Exact Primary-Source Statement

From Johannes Schmidt, *Complexity classifications for nonmonotonic reasoning and enumeration* (PhD thesis, Leibniz Universität Hannover, 2012), Section 3.4 (`Theorem 3.4.3`, p. 65, `L3078–3096`; `Arg-Disp` reduction, p. 71, `L3403–3430`; and Section 3.4.5, p. 74, `L3772–3776`):

> **Problem: `Arg(B)`**
> **Instance:** $I = (\Delta, \alpha)$, where $\Delta \subseteq \mathcal{L}(B)$ and $\alpha \in \mathcal{L}(B)$.
> **Question:** Does there exist $\Phi \subseteq \Delta$ such that $\Phi$ is satisfiable (`C1`), $\Phi \models \alpha$ (`C2`), and $\Phi$ is subset-minimal with respect to $\Phi \models \alpha$ (`C3`)?
>
> **Problem: `Arg-Disp(B)`**
> **Instance:** $I = (\Delta, \alpha, \phi)$, where $\Delta \subseteq \mathcal{L}(B)$ and $\alpha, \phi \in \mathcal{L}(B)$.
> **Question:** Does there exist an argument $(\Phi, \alpha)$ in $\Delta$ such that $\phi \notin \Phi$?
>
> **Theorem 3.4.3.** Let $B$ be a finite set of Boolean functions. Then `Arg(B)` is ... (3) in $\mathrm{NP}$ if $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ ... The same classification holds for `Arg-Disp(B)`.
>
> "In fact, the exact classification of the problems into tractable and intractable cases remains open for affine sets of Boolean connectives in the following cases: `Arg(B)` with $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ and `Arg-Rel(B)` with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$."

*(Note: Both `Arg-Rel(B)` for `[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}` — settled in [creignou-2011-argrel-affine-1valid](../creignou-2011-argrel-affine-1valid/TARGET.md) — and the remaining open `Arg-Rel(B)` case for `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}` — tracked separately in [creignou-2011-argrel-affine-non1rep](../creignou-2011-argrel-affine-non1rep/TARGET.md) — are decoupled cleanly from this settlement of `Arg(B)` and `Arg-Disp(B)`.)*

## Gate 1 & Gate 2 Novelty Receipt

- **Repo grep (`tools/novelty_grep.py`):** `.venv/bin/python tools/novelty_grep.py "Arg-Rel" "argument-relevance" "19462166"` returned `0` hits (`0 lines across 0/2250 files`).
- **Open-problem DB (`tools/isitsolved_watch.py`):** `query "19462166"` returned `counts={}`.
- **Citing literature (`2011–2026`):**
  - `arXiv:1304.5388` (`Creignou–Egly–Schmidt`, published in *ACM TOCL* 15(3):19, 2014) classifies `Arg(\Gamma)` as $\mathrm{NP}$-complete for affine constraint languages in **Schaefer's framework** (`L1691–1692` of `CORR-ARG-Revised.tex`), where each knowledge-base formula $\phi_i \in \Delta$ is a conjunction of XOR clauses; in Post's framework (`Creignou et al. 2011`), conjunction is absent inside `[B] \subseteq \mathrm{L}` so each $\phi_i$ is a single linear equation over $\mathbb{F}_2$.
  - All `7` OpenCitations citers of `10.1080/19462166.2011.629736` handle Schaefer's framework, parameterized abduction, or tutorials. `arXiv:2603.05055v1` (`Bezhanishvili–ten Cate–Ganguly–Meier`, March 2026, `L2316–2320`) explicitly cites `Creignou0TW11` as still containing unresolved affine-clone gaps.

## Settlement Summary

See [PROOF.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/PROOF.md) and [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/verify.py). Both `Arg(B)` and `Arg-Disp(B)` for all `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}` are in $\mathrm{P}$ (in fact, $\oplus\mathrm{L}$-complete under $\le_m^{\log}$).

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (Suites 0–3) and independent [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`[1/4]`–`[4/4]`) pass (`exit 0`); see [`notes/check-check-2.md`](notes/check-check-2.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses Taylor & Francis `HTTP 403` paywall (`DOI:10.1080/19462166.2011.629736`), HAL `hal-01194337` Anubis gate, and verified open-access Schmidt 2012 Hannover thesis PDF (`728986620.pdf`), plus the Post-lattice vs. Schaefer-framework (`arXiv:1304.5388` / *ACM TOCL* 2014) distinction and `Arg-Rel(B)` remaining open/out of scope.
- **Audit:** Blind Pro Gate 3 audit [`notes/audit-attack-1.md`](notes/audit-attack-1.md) (`PASS`, `0` blockers; `L12` `p. 75` -> `p. 74` polish applied). Written proof, internally audited (not peer-reviewed, not Lean-checked).
