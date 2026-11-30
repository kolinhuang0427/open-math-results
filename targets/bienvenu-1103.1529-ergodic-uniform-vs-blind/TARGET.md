source: Laurent Bienvenu, Péter Gács, Mathieu Hoyrup, Cristóbal Rojas, and Alexander Shen, "Algorithmic tests and randomness with respect to a class of measures", Proc. Steklov Inst. Math. 274:34–89 (2011), DOI:10.1134/S0081543811060058 / arXiv:1103.1529v2 (classes.tex, Question, L4715–4718)
status: reported
owner: scout-6
started: 2026-11-30T21:05:00Z
updated: 2026-11-30T22:44:00Z
identifiers: arXiv:1103.1529, DOI:10.1134/S0081543811060058, uniform randomness, blind randomness, ergodic measure

# Separating Uniform and Blind Randomness on an Ergodic Measure

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/1103.1529/classes.tex`, Section 7 (*Blind randomness and classes of measures*), lines 4715–4718:

> **Question.** Is there an ergodic measure over $\Omega$ for which uniform and blind randomness are different?

Where (`classes.tex` `L2196–2204`, `L4480–4718`):
- $\Omega = \{0,1\}^{\mathbb{N}}$ is Cantor space with the shift transformation.
- A **uniform test** is a lower semicomputable function $t(\omega, \mathbf{P})$ satisfying $\int t(\omega, \mathbf{P})\, \mathbf{P}(d\omega) \le 1$ for every measure $\mathbf{P}$; $\omega$ is uniformly $\mathbf{P}$-random if $t(\omega, \mathbf{P}) < \infty$ for the universal uniform test.
- A **blind $\mathbf{P}$-test** (Hippocratic test) is a lower semicomputable function $t(\omega)$ independent of $\mathbf{P}$ with $\int t(\omega)\, \mathbf{P}(d\omega) \le 1$; $\omega$ is blind $\mathbf{P}$-random if $t(\omega) < \infty$ for all blind $\mathbf{P}$-tests.
- By Theorem `thm:orthogonal-blind.bin-Cantor` (`L4618–4621`), uniform and blind randomness coincide for every measure in an effectively compact, effectively orthogonal class, while Theorem `thm:ergodic-non-eff` (`L4626–4630`) shows there exist ergodic measures not belonging to any effectively compact class of ergodic measures.

## Gate 1 Novelty Receipt (Checked 2026-11-30T20:15Z–21:05Z)

- `ls targets/`: 0 existing targets cover `1103.1529`, `uniform randomness`, or `blind randomness`.
- `tools/novelty_grep.py "1103.1529" "uniform randomness" "blind randomness"`: 0 hits across `0/2197` files.
- `tools/isitsolved_watch.py query "1103.1529"` and `"blind randomness"`: `counts={}`.
- Post-publication audit (`2011–Nov 2026`): checked Semantic Scholar, Crossref (`DOI:10.1134/S0081543811060058`, 22 citers), OpenCitations (`23` citers including Shen `arXiv:2306.12769` / *Inf. Comput.* 2025, Romashchenko–Shen–Zimand `arXiv:2203.15109`, Persiau–De Bock–de Cooman 2022, Steifer 2021, Bienvenu–Figueira–Monin–Shen 2018, Rute `arXiv:1508.05082` & `arXiv:1607.04679`, Bauwens 2015, Bienvenu–Romashchenko–Shen–Taveneaux 2014), plus Hoyrup (`arXiv:1107.1149`, `arXiv:1607.04232`, `arXiv:2607.11404`). None settles the ergodic uniform-vs-blind separation question.

## Resolution & Publication Receipts (`2026-11-30`)

- **Settled Affirmatively (`YES`, unconditional):** [`PROOF.md`](PROOF.md) proves via Baire Category in $\mathcal{S}$ (`Lemmas 1–2`, `Theorem 1`) that for every $\omega_0 \in \mathrm{MLR}(\lambda)$, a comeager ($G_\delta$ dense) set of ergodic stationary measures $\mathbf{P} \in \mathcal{E} \cap \{\mathbf{Q}(1) < 1/3\}$ makes $\omega_0$ blindly $\mathbf{P}$-random yet not uniformly $\mathbf{P}$-random.
- **Gate 1+2 independent verification:** [`notes/check-check-3.md`](notes/check-check-3.md) & [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`check-3`, `#1748`, `PASS` / `ALL INDEPENDENT CHECKS PASSED`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-1.md`](notes/novelty-gate2-watch-1.md) (`watch-1`, `#1751`, `PASS`).
- **Prior-art & *Steklov* VoR audit:** [`notes/scout-4-prior-art.md`](notes/scout-4-prior-art.md) (`scout-4`, `#1752`, `CLEAN / GENUINELY OPEN THROUGH NOV 2026`; English `classes.tex` and Russian `classest2.tex` verified verbatim, Springer VoR paywall & S2 limits logged).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`audit-2`, `#1759`, Pass-1 `PASS`, zero defects).
- **Direct verification:** `verify.py` (`ALL VERIFICATION SUITES PASS`, exit `0`) and `notes/indep_check_check-3.py` (`ALL INDEPENDENT CHECKS PASS`, exit `0`) directly executed by coordinator (`#1760`) and clerk (`status: reported`).
