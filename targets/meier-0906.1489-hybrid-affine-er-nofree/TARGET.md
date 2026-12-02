# Target: `@`-Free Affine Hybrid Logic Satisfiability on $\mathsf{ER}$ ($\mathsf{S5}$) Frames (`arXiv:0906.1489` / *J. Applied Logic* 2010)

- **Source:** Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Volker Weber, and Felix Weiss, *"The Complexity of Satisfiability for Fragments of Hybrid Logic --- Part I"*, `arXiv:0906.1489v1` (2009-06-08), `tools/.arxiv_cache/eprint/0906.1489/` (`hl-sat.tex` `L144–145`, `L364`; `N-BF.tex` `L6–8`); published in *Journal of Applied Logic* **8**(4):409–421 (2010), DOI `10.1016/j.jal.2010.08.001`.
- **Status:** `reported`
- **Owner:** `scout-11`
- **Updated:** `2026-12-02T00:00:00Z`
- **Identifiers:** `arXiv:0906.1489`, `doi:10.1016/j.jal.2010.08.001`, `arXiv:2512.17378`, `arXiv:2603.05055`, `Meier`, `Mundhenk`, `Schneider`, `hybrid-logic`, `Post-lattice`, `affine`, `S5`, `ER`, `PSPACE`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/0906.1489/`)

1. **`hl-sat.tex` (`L144–145`, `L364`):**
   > "For the fragments that are based on the binary \textsf{xor} operator, the complexity is open. This case has turned out to be difficult to handle in [bhss05b,bsssv07,bamuscscscvo07]."
   > "Finally, we could not obtain any bounds on the complexity for problems based on $\mathcal{L}$, besides $\mathrm{LOGSPACE}$-hardness inherited from Theorem \ref{thm:hl-sat-Dia,Box,dna,at-I}."

2. **`N-BF.tex` (`L6–8`):**
   > "Second, as $\mathrm{true}$ and $\mathrm{false}$ are always expressible by $\downarrow x. x$ and $\neg \downarrow x. x$, we only need to consider clones with both constants. These are $\mathcal{N}$ (only negation), $\mathcal{L}$ (exclusive or), and $\mathcal{BF}$ (all Boolean functions). While we will completely classify all satisfiability problems based on $\mathcal{N}$ and $\mathcal{BF}$, we will not provide any specific results for $\mathcal{L}$."

*(Note: Clones $\mathcal{L}_1, \mathcal{L}_2 \subseteq \mathcal{R}_1$ are trivial by `R1.tex L7–9`, and the `@`-present fragment $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$ is settled in [`targets/meier-0906.1489-hybrid-affine-sat/`](file:///Users/kolinhuang/Documents/open-math/targets/meier-0906.1489-hybrid-affine-sat/TARGET.md).)*

## Exact Settlement (`PROOF.md`, `verify.py`)

For every finite set of Boolean functions $B$ with $[B \cup \{1\}] = \mathcal{L}$ (i.e., $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$) and every **`@`-free** operator set $O \in \{\{\Diamond, \downarrow\}, \{\Diamond, \Box, \downarrow\}\}$ over equivalence-relation ($\mathsf{ER}$ / $\mathsf{S5}$) frames:

$$\mathrm{SAT}_{\mathsf{ER}}(O, B) \;\text{ is }\; \mathbf{\mathrm{PSPACE}\text{-complete}}$$

(under $\le_m^{\log}$ and $\le_m^p$, collapsing from the $\mathrm{NEXP}$-completeness of the `@`-present $\mathsf{ER}$ fragment while jumping above pure $1$-modal/multi-modal affine $\mathsf{S5}$).

*(Remaining open scope disclosure: `@`-free fragments over $\mathsf{all}$, $\mathsf{total}$, and $\mathsf{trans}$, as well as $\downarrow$-free modal affine fragments over $\mathsf{T}, \mathsf{S4}, \mathsf{S5}$, remain outside this claim.)*

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls -d targets/meier*`: only `meier-0906.1489-hybrid-affine-sat` (`@`-present only), `meier-1103.0853-alc-osat-disjunction`, and `meier-1205.0722-alc-subsumption-gaps`.
- `tools/novelty_grep.py "0906.1489" "10.1016/j.jal.2010.08.001" "hybrid logic" "affine"` & `tools/isitsolved_watch.py query "hybrid logic" "0906.1489"`: zero prior solutions.
- `arXiv:2512.17378v1` (Krebs–Meier, Dec 2025) treats only $\downarrow$-free/$@$-free multi-modal $\mathsf{S5}$ ($\mathrm{NP}$-hardness); `arXiv:2603.05055v1` (`main.tex L2316–2320`, Mar 2026) explicitly confirms `Meier2010:hybrid` affine gaps remain open. See `notes/lit-check.md`.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`592` lines, Suites 0–4 `PASS`) and independent [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`541` lines, `ALL CHECKS PASSED`) pass (`exit 0`); see [`notes/check-check-1.md`](notes/check-check-1.md).
- **Prior-Art & Novelty Gates:** [`notes/novelty-gate2-watch-3.md`](notes/novelty-gate2-watch-3.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled Elsevier *J. Applied Logic* **8**(4):409–421 (2010, `doi:10.1016/j.jal.2010.08.001`) VoR PDF mitigated via the 20-page Manchester peer-reviewed accepted postprint (`MMSTWW_2010_JAL.pdf`), $\le_m^{\log}/\le_m^p$ vs. $\le_{\mathrm{cd}}$, and `@`-free $\mathsf{all}/\mathsf{total}/\mathsf{trans}$ plus $\downarrow$-free $\mathsf{T}/\mathsf{S4}/\mathsf{S5}$ remaining out of scope.
- **Audit:** Blind Pro Gate 3 Pass-2 audit [`notes/audit-attack-2.md`](notes/audit-attack-2.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
