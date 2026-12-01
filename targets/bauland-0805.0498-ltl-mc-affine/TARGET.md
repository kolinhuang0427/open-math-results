# Target: Complete Tractability Classification & NP-Completeness for Affine LTL Model-Checking Fragments (`arXiv:0805.0498` / *ACM TOCL* 2011)

- **Source:** Michael Bauland, Martin Mundhenk, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *"The Tractability of Model-Checking for LTL: The Good, the Bad, and the Ugly Fragments"*, `arXiv:0805.0498v1` (2008-05-05); published in *ACM Transactions on Computational Logic* (**12**(2), Article 13, pp. 1–28, 2011, DOI `10.1145/1877714.1877719`).
- **Exact Location:** `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`: Section 1 (pp. 3–4, lines `102–116` and Table `tab:overview`, lines `153–184`), Section 2 (Lemma `lemma:const`, lines `353–367`), and Section `sec:concl` (*"Conclusion, and open problems: the ugly fragments"*, lines `1898–1925`).
- **Status:** `reported`
- **Owner:** `scout-12`
- **Started:** `2026-11-30T17:30:00Z`
- **Updated:** `2026-12-01`
- **Identifiers:** `arXiv:0805.0498`, `10.1145/1877714.1877719`, `Bauland`, `Mundhenk`, `Vollmer`, `LTL`, `model-checking`, `Post-lattice`, `affine`, `XOR`, `NP-complete`, `P-vs-NP`

## Verbatim Open Problem Statement

From `ltl_modelchecking.tex`, Section 1 (lines `104–116`):

> "We will separate the MC problem for almost all LTL fragments into tractable (i.e., polynomial-time solvable) and intractable (i.e., $\mathrm{NP}$-hard) cases. ... There is only one set of Boolean operators, consisting of the binary $\mathrm{XOR}$-operator, that we will have to leave open."

From `ltl_modelchecking.tex`, Table `tab:overview` (lines `159–170`) and Section `sec:concl` (lines `1901–1921`):

- Table 1 (`\cL` column, representing all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$, i.e., $[B \cup \{0, 1\}] = \cL$ by Lemma `lemma:const`, line `353`) classifies `\X` as $\mathrm{NL}$-complete and all fragments with $\S$ or $\U$ (except `\S` alone, in $\mathrm{L}$) as $\mathrm{NP}$-hard / $\mathrm{NP}$-complete, **leaving blank (open)** the six temporal operator sets:
  $$T \in \{\{\G\}, \{\F\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}.$$
- Section `sec:concl` (lines `1906–1921`):
  > "The only fragments that we have not been able to cover by our classification are those where only the binary $\mathrm{XOR}$-operator is allowed. ... Further work should find a way to handle the open $\mathrm{XOR}$ cases from this paper ..."

## Settlement Summary

We **completely settle** the tractable-vs-intractable ($\mathrm{NL}/\mathrm{L}$ vs $\mathrm{NP}$-hard) classification of `arXiv:0805.0498` / *ACM TOCL* 2011 for **all six** remaining open affine cells in Table 1 across **all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$** (equivalently $[B \cup \{0, 1\}] = \cL$), and determine exact $\mathrm{NP}$-completeness for the pure future-operator fragments without $\X$ (`status: reported`, **written proof, internally audited** — internal blind audit and exact computation only, not peer review, not yet Lean-checked):

1. **Exact $\mathrm{NP}$-completeness (`\F`, `\G`, `\F\G`):** For every finite set $B$ of Boolean functions with $\cL_2 \subseteq [B] \subseteq \cL$ and every $T \in \{\{\F\}, \{\G\}, \{\F,\G\}\}$, $\mathrm{MC}(T, B)$ is **$\mathrm{NP}$-complete**.
2. **$\mathrm{NP}$-hardness of the remaining three `\X`-cells (`\F\X`, `\G\X`, `\F\G\X`):** For every finite set $B$ with $\cL_2 \subseteq [B] \subseteq \cL$ and every $T \in \{\{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}$, $\mathrm{MC}(T, B)$ is **$\mathrm{NP}$-hard** (hence intractable, completing the full tractable-vs-intractable dichotomy of Table 1 in `arXiv:0805.0498`; upgraded to exact $\mathrm{PSPACE}$-completeness alongside general `MC(T, B) ∈ PSPACE` in Settlement #111 [`targets/bauland-0805.0498-ltl-fx-pspace/`](../bauland-0805.0498-ltl-fx-pspace/TARGET.md)).

- **Internal Audit & Literature Receipts:** Gate 1+2 Pass-2 (`check-2`, [`notes/check-check-2.md`](notes/check-check-2.md), `#1961`), 2008–Nov 2026 prior-art & *ACM TOCL* 2011 VoR (`watch-2`, [`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md), `#1953`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1954`), blind Pro Gate 3 Pass-2 `PASS` (`audit-2`, [`notes/audit-audit-2.md`](notes/audit-audit-2.md), `#1997`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-2.py`, exit `0`).

## Origin Year & P-vs-NP Connection

- **Origin:** 2008 (`arXiv:0805.0498v1`; published *ACM TOCL* 2011; explicitly cited as open in Krebs–Meier `arXiv:2512.17378v1` [Dec 2025] and `arXiv:2603.05055v1` [Mar 2026]).
- **Connection to P vs NP:** Resolves the long-standing "affine mystery" for LTL model checking in Post's lattice: although propositional and $\X$-only $\oplus$-problems are tractable ($\mathrm{P}$ / $\mathrm{NL}$-complete), adding reflexivity-plus-reachability (`\F` or `\G`) turns pure linear Boolean connectives into $\mathrm{NP}$-complete model checking via the non-linear commutator $E(A,B) = \F A \oplus \F B \oplus \F(A \oplus B)$.

## Gate 1 Novelty Receipt (`2026-11-30T17:47:00Z`)

- `targets/` search: zero duplicate or overlapping targets (`bauland-2004-isoimp-trichotomy` is a different problem).
- `tools/novelty_grep.py "LMCS-5" "1926385" "Bauland" "LTL" "Generalized Satisfiability" "ugly fragments"`: 0 hits settling LTL affine model checking.
- `tools/isitsolved_watch.py query "0805.0498"` / `"Generalized Modal Satisfiability"`: `counts={}`.
- Crossref + OpenCitations (`10.1145/1877714.1877719`, 12 citations) + arXiv/web search + Krebs–Meier (`arXiv:2512.17378v1` Dec 2025, `L126`; `arXiv:2603.05055v1` Mar 2026, `L2241, L2318`): all confirm the six affine cells of `0805.0498` remain **OPEN** as of Nov 2026. See `notes/lit-check.md`.
