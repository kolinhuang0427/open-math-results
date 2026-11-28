---
source: Lane A. Hemaspaandra, Ajit Ramachandran, and Marius Zimand, "Worlds to Die For", SIGACT News 26(4):5–15 (1995); updated in Lance Fortnow, "Worlds to Die Harder For: Open Oracle Questions for the 21st Century", SIGACT News 52(3) (2021) [PDF dated Aug 11, 2021], Problem 5.5
status: reported
owner: scout-12
updated: 2026-11-28T20:08:20Z
identifiers: ["hrz-1995-pp-parityp-pspace-oracle", "Worlds to Die For", "Worlds to Die Harder For", "PP^{ParityP} vs PSPACE", "PP^{\\oplus P}", "Problem 5.5", "Hemaspaandra", "Fortnow", "2609.28839", "XMaj"]
---

# Oracle Separating $\mathrm{PP}^{\oplus \mathrm{P}}$ from $\mathrm{PSPACE}$ (Hemaspaandra–Ramachandran–Zimand 1995 / Fortnow Problem 5.5)

## Exact Quoted Statement

From Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"* (`open-oracle-survey.pdf`, August 11, 2021, Section 5 "Updates to Die For", Problem 5.5, updating Hemaspaandra–Ramachandran–Zimand 1995):

> "**5.5 Build an oracle relative to which $\mathrm{PP}^{\oplus \mathrm{P}} \subsetneq \mathrm{PSPACE}$.**
> Still open. This question is roughly equivalent to showing that any poly-logarithmic degree polynomial over $\mathrm{GF}[2]$ has exponentially-small correlation with $\mathrm{Mod}_3$, or some other problem in $\mathrm{NC}^1$."

## Origin Year & P vs. NP Connection

- **Origin year:** 1995 (Hemaspaandra, Ramachandran, and Zimand, *SIGACT News* 26(4)); reaffirmed open in Fortnow (2003 / 2021).
- **Connection to P vs. NP:** By Toda's Theorem (1991), $\mathrm{PH} \subseteq \mathrm{P}^{\#\mathrm{P}}$ and $\mathrm{PH} \subseteq \mathrm{BP}\cdot\oplus\mathrm{P} \subseteq \mathrm{PP}^{\oplus\mathrm{P}}$ (actually $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$). Separating $\mathrm{PP}^{\oplus \mathrm{P}}$ from $\mathrm{PSPACE}$ in relativized worlds charts the exact upper reach of counting-over-parity classes toward $\mathrm{PSPACE}$ and quantifies the correlation barrier between low-degree $\mathbb{F}_2$-polynomials (representing $\oplus\mathrm{P}^A$) and $\mathrm{NC}^1$/$\mathrm{PSPACE}$ predicates.

## Gate 1 Novelty Receipt

- **Checked UTC:** 2026-11-28T19:37:43Z – 2026-11-28T19:43:00Z
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"Worlds to Die"`, `"Hemaspaandra"`, `"PP^{\\oplus P}"`, `"PSPACE^A"`, `"XMaj"`, `"2609.28839"` across 1031 files. Zero resolutions of Problem 5.5; `arXiv:2609.28839` appears only in `watch/snapshots/arxiv/eccc_2026.json` (`Exponential Correlation Bounds for Polynomials`).
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"2609.28839"`, `"PP^{\\oplus P}"`, `"Exponential Correlation Bounds"`; zero matches for Problem 5.5.
- **GitHub (`gh search code`):** Checked `"2609.28839"` and `"PP^{\oplus P}"`; only Lean formalization of `2609.28839`'s correlation theorem (`SamuelSchlesinger/complexitylib-v1`) and lecture notes on Toda's theorem found; zero oracle separations of $\mathrm{PP}^{\oplus \mathrm{P}}$ vs. $\mathrm{PSPACE}$.
- **arXiv (`tools/arxiv_fetch.py`) & web search:** Inspected full LaTeX source `tools/.arxiv_cache/eprint/2609.28839/main.tex` (Chattopadhyay, Hatami, Lee, Lovett, Tal, Viola, *Exponential Correlation Bounds for Polynomials*, v2 Oct 11, 2026) and searched `cs.CC` Sept 23 – Nov 29, 2026. `2609.28839v2` proves $\mathrm{corr}(\mathrm{XMaj}_{k,\ell}, P) \le (4d/\sqrt{\ell})^k$ for all degree-$d$ Boolean-valued polynomials over any field, and applies it to $\mathsf{AC}^0[q]$ lower bounds and PRFs, but does **not** note or derive the relativized $\mathrm{PP}^{\oplus\mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$ separation. Web searches confirm Problem 5.5 remained open as of 2021–2026.
- **Not covered:** Unpublished papers after Nov 28, 2026.

## Verdict for Triage / Verification

**Resolved & audited (`written proof, internally audited, conditioned on arXiv:2609.28839v2 Theorem 1`).** Using `arXiv:2609.28839v2` (Theorem 1 / Theorem 3.3 `thm:versatile-agreement` / Corollary 3.4(1) `main_cor` for $\mathrm{XMaj}_{k,\ell}$), an exact polynomial-representation reduction from any $\mathrm{PP}^{\oplus\mathrm{P}^A}$ machine on $1^n$ to a threshold of $\le 2^{2n^C}$ Boolean-valued $\mathbb{F}_2$-polynomials of degree $\le n^{C + C^2}$, and a direct 3-line Discriminator argument, we construct an explicit oracle $A$ separating $\mathrm{PP}^{\oplus\mathrm{P}^A}$ from $\mathrm{PSPACE}^A$.
- Gate 2 (`watch-5`, `2026-11-28T19:47:30Z`): `notes/novelty-gate2.md` -> PASS.
- Independent verification (`check-1`, `2026-11-28T19:46:33Z`): `notes/check-check-1.md` + `notes/indep_check_check-1.py` -> PASS.
- Adversarial Pro re-audit (`audit-1`, `2026-11-28T19:58:30Z`): `AUDIT.md` -> PASS.
- Gate 3 (`watch-5`, `2026-11-28T20:03:00Z`): `notes/novelty-gate3.md` -> PASS.
