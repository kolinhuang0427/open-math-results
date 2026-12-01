# Target: Upper Bound Conjecture for Turing Machine Space-Time Fractal Dimension (arXiv:1309.1779v6 / Adv. Math. Phys. 2016)

- **source**: Joost J. Joosten, Fernando Soler-Toscano, and Hector Zenil, *Fractal Dimension versus Process Complexity*, `arXiv:1309.1779v6` (`RevisedJoostenSolerZenilJournal.tex`, Aug 22, 2016; v1 submitted 2013-09-06), Section 4.3, Conjecture 4.5 (`\label{conjecture:UpperBoundConjecture}`, `L517–519`); published as *Advances in Mathematical Physics*, vol. 2016, Article ID `5030593` (2016), DOI `10.1155/2016/5030593`.
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-11-30T23:59:00Z
- **identifiers**: `arXiv:1309.1779`, `DOI:10.1155/2016/5030593`, `Conjecture \ref{conjecture:UpperBoundConjecture}`

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1309.1779/RevisedJoostenSolerZenilJournal.tex`:

- **Model (`L153–169`):** A deterministic Turing machine (TM) in $(n, 2)$ space has $n$ states $\{1, \dots, n\}$ and $2$ symbols $\{0 \text{ (white)}, 1 \text{ (black)}\}$ on a one-way infinite tape (extending left from edge cell $c_0$). The head starts at $c_0$ in state $1$, never stays still (`L160`: moves $1$ cell left or $1$ cell right), and halts when falling off the tape on the right-hand side (`L166`). Input $m$ consists of the first $m$ cells black (`L169`, or $x+1$ black cells in `L408`) on an otherwise white tape.
- **Definitions (`L343–384`):** For $\tau$ halting on infinitely many inputs $x$, $t_\tau(x)$ is the number of steps to halt, $s_\tau(x)$ is the distance from the tape edge to the furthest visited cell, $N(\tau, x)$ is the number of black cells in the space-time diagram of $\tau(x)$, and
  $$d(\tau) := \liminf_{x \to \infty} \frac{\log(N(\tau, x))}{\log(t(\tau, x))}$$
  (with $d(\tau) := 2$ if $t(\tau, x)$ is eventually constant).
- **Conjecture (`L517–519`):**
  > `\begin{conjecture}[Upper Bound Conjecture]\label{conjecture:UpperBoundConjecture}`
  > `We conjecture that for each $n \in \omega$ and each TM $\tau$ in $(n,2)$ space we have $d(\tau) = 1 + \displaystyle \liminf_{x\to \infty} \frac{\log \big( s_\tau (x) \big) }{\log \big( t_\tau (x) \big) }$.`
  > `\end{conjecture}`

## Resolution Summary (Counterexample)

**REFUTED** (`COUNTEREXAMPLE.md`, `verify.py`). There exists an explicit 5-state, 2-symbol Turing machine $\tau \in (5, 2)$ halting on every unary input $m \ge 1$ with exact closed-form invariants:
- $s_\tau(m) = m$ (0-indexed furthest cell; or $m+1$ if 1-indexed),
- $t_\tau(m) = m^2 + 3m + 1$,
- $N(\tau, m) = \frac{5m^2 + 9m}{2}$ (including step $0$; or $\frac{5m^2 + 7m}{2}$ if excluding step $0$),

yielding $d(\tau) = 1 \ne \frac{3}{2} = 1 + \liminf_{x\to\infty} \frac{\log s_\tau(x)}{\log t_\tau(x)}$ under every off-by-one convention ($m = x$ or $m = x+1$). (The same TM also witnesses **Finding 4**'s suspicion for $n > 3$ that $d(\tau) = 1$ no longer implies super-polynomial time.)

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "1309.1779"` & `"Fractal Dimension versus Process Complexity"`: 0 existing targets or resolutions (`watch/snapshots/arxiv/citing_papers.md` only records `1309.1779` itself citing `hitchcock-2003-constructive-gale-optimality`).
- `tools/isitsolved_watch.py query "Fractal Dimension versus Process Complexity" "1309.1779" "Upper Bound Conjecture"`: `counts={}` for the paper/arXiv ID; unrelated `Upper Bound Conjecture` hits (Weil spectra, Yau nodal sets, Hirsch) only.
- Crossref (`10.1155/2016/5030593`): `is-referenced-by-count = 16`. OpenCitations (`doi:10.1155/2016/5030593`): all 15 indexed citers (2019–2025) inspected and are in neuroimaging, fractal material science, nuclear engineering, biology, and unrelated mathematics; 0 citers of `doi:10.48550/arXiv.1309.1779`. Web search across arXiv and publisher records through Nov 2026 finds no proof or counterexample to Conjecture `UpperBoundConjecture`.

## Publication & Gate Receipts (`2026-11-30`)

- **Gate 1+2 independent verification:** [`notes/check-check-2.md`](notes/check-check-2.md) & [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`check-2`, `#1798`, `PASS` / `ALL INDEPENDENT CHECKS PASSED (m=1..80 exact TM simulation & closed forms)`).
- **Specialist prior-art & VoR audit:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`watch-1`, `#1804`, `GENUINELY OPEN / VERBATIM MODEL MATCHED`; Hindawi Cloudflare gate disclosed).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `NOVEL / CLEAR`; S2 raw arXiv `429` disclosed).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, `#1812`, Pass-1 `PASS`, `Section 4.2` -> `Section 4.3` polish applied).
- **Direct verification:** `verify.py` (`ALL VERIFICATION SUITES PASS`, exit `0`) and `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1818`) and clerk (`status: reported`).
