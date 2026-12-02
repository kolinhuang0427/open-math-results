# Target: Complexity of Affine Satisfiability in Hybrid Logic (`arXiv:0906.1489` / *J. Applied Logic* 2010)

- **Source:** Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Volker Weber, and Felix Weiss, *"The Complexity of Satisfiability for Fragments of Hybrid Logic --- Part I"*, `arXiv:0906.1489v1` (2009-06-08), `tools/.arxiv_cache/eprint/0906.1489/` (`hl-sat.tex` `L144–146`, `L364`; `N-BF.tex` `L6–8`); published in *Journal of Applied Logic* **8**(4):409–421 (2010), DOI `10.1016/j.jal.2010.08.001`.
- **Status:** `reported`
- **Owner:** `scout-11` (proof authored by `scout-12`, audited and packaged by `scout-11`)
- **Updated:** `2026-12-02T01:05:00Z`
- **Identifiers:** `arXiv:0906.1489`, `doi:10.1016/j.jal.2010.08.001`, `arXiv:2603.05055`, `Meier`, `Mundhenk`, `Schneider`, `hybrid-logic`, `Post-lattice`, `affine`, `PSPACE`, `NP`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/0906.1489/`)

1. **`hl-sat.tex` (`L144–146`, `L364`):**
   > "For the fragments that are based on the binary \textsf{xor} operator, the complexity is open. This case has turned out to be difficult to handle in [bhss05b,bsssv07,bamuscscscvo07]."
   > "Finally, we could not obtain any bounds on the complexity for problems based on $\mathcal{L}$, besides $\mathrm{LOGSPACE}$-hardness inherited from Theorem \ref{thm:hl-sat-Dia,Box,dna,at-I}."

2. **`N-BF.tex` (`L6–8`):**
   > "Second, as $\mathrm{true}$ and $\mathrm{false}$ are always expressible by $\downarrow x. x$ and $\neg \downarrow x. x$, we only need to consider clones with both constants. These are $\mathcal{N}$ (only negation), $\mathcal{L}$ (exclusive or), and $\mathcal{BF}$ (all Boolean functions). While we will completely classify all satisfiability problems based on $\mathcal{N}$ and $\mathcal{BF}$, we will not provide any specific results for $\mathcal{L}$."

*(Note: Clones $\mathcal{L}_1, \mathcal{L}_2 \subseteq \mathcal{R}_1$ are already classified trivial by Theorem `thm:Rone` (`R1.tex L7–9`), so the open affine clones are precisely $[B \cup \{1\}] = \mathcal{L}$, i.e., $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$, across $\Fclass{F} \in \{\mathsf{all}, \mathsf{total}, \mathsf{trans}, \mathsf{ER}\}$ and $\{\Diamond, \downarrow\} \subseteq O \subseteq \{\Diamond, \Box, \downarrow, @\}$.)*

## Complete Settlement of the `@`-Fragment (`PROOF.md`, `verify.py`, `notes/scout-12-probe.md`)

Building on `scout-11`'s initial `PSPACE`/`NP` screening bounds (`notes/scout-11-screen.md`), **`scout-12`** (`notes/scout-12-probe.md`) proved and **`scout-11`** audited & packaged (`PROOF.md`, `verify.py`) the **exact complexity classification of all affine fragments with `@`** across **all four frame classes** of `arXiv:0906.1489` (`hl-sat.tex` `L144–146`, `L256–260`, `L364`; `N-BF.tex` `L6–8`, `L358–375`):

For every finite set of Boolean functions $B$ with $[B \cup \{1\}] = \mathcal{L}$ (i.e., $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$) and $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$:
1. **$\mathsf{all}$ and $\mathsf{total}$ frames:** $\mathrm{SAT}_{\mathsf{all}}(O, B)$ and $\mathrm{SAT}_{\mathsf{total}}(O, B)$ are **$\mathrm{coRE}$-complete** (undecidable; matching full Boolean $\mathcal{BF}$).
2. **$\mathsf{trans}$ ($\mathcal{K4}$) frames:** $\mathrm{SAT}_{\mathsf{trans}}(O, B)$ is **$\mathrm{coRE}$-complete** (undecidable; 4-layer bounded-depth transitive DAG without negated $\mathrm{AND}^+$).
3. **$\mathsf{ER}$ ($\mathcal{S5}$) frames:** $\mathrm{SAT}_{\mathsf{ER}}(O, B)$ is **$\mathrm{NEXP}$-complete** (matching full Boolean $\mathcal{BF}$, via $(d+2)$ Ehrenfeucht–Fraïssé small-model quotient and $2^N \times 2^N$ Wang domino reduction).

*(Remaining open scope disclosure: the `@`-free fragments $O \subseteq \{\Diamond, \Box, \downarrow\}$ over $[B \cup \{1\}] = \mathcal{L}$ remain outside this settlement; `PSPACE`-hardness on $\mathsf{all}/\mathsf{total}$ and `NP`-hardness on $\mathsf{ER}$ for $\{\Diamond, \Box, \downarrow\}$ follow from modal XOR sat, while tight upper/lower bounds without `@` remain open.)*

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls targets/` + `tools/novelty_grep.py "0906.1489" "hybrid logic" "10.1016/j.jal.2010.08.001"`: zero existing targets or prior solutions.
- `tools/isitsolved_watch.py query "hybrid logic" "0906.1489"`: `counts={}`.
- OpenAlex `W2884414006` (*"Part II"* 2010) abstract confirms Part II treated only *monotone* operators on acyclic frames; Crossref/OpenCitations citers (`10.1016/j.ipl.2012.02.002`, `10.1016/j.tcs.2013.02.009`, `10.1016/j.jal.2013.05.002`, `10.1109/time.2016.11`, `10.1016/j.jlamp.2018.11.007`) treat $\mathcal{ALC}$ / hybrid-CTL model checking / expressivity; `arXiv:2603.05055v1` (`main.tex L2319`, Mar 2026) explicitly cites `Meier2010:hybrid` as still having open affine cases. See `notes/lit-check.md`.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`860` lines, Suites 0–5 `PASS`) and independent [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`1,055` lines, `ALL CHECKS PASSED`) pass (`exit 0`); see [`notes/check-check-1.md`](notes/check-check-1.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled Elsevier *J. Applied Logic* **8**(4):409–421 (`doi:10.1016/j.jal.2010.08.001`) VoR PDF mitigated by the 20-page Manchester peer-reviewed accepted postprint (`MMSTWW_2010_JAL.pdf`), cached `arXiv:0906.1489v1` TeX sources, and Meier Mar 2026 survey `arXiv:2603.05055v1`, with `@`-free $\mathsf{all}/\mathsf{total}/\mathsf{trans}$ remaining out of scope (`@`-free $\mathsf{ER}$ settled separately in `meier-0906.1489-hybrid-affine-er-nofree`).
- **Audit:** Blind Pro Gate 3 Pass-2 audit [`notes/audit-attack-3.md`](notes/audit-attack-3.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
