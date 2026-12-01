# Davies (2017) — Existence of Magic Numbers for Reversal of DFAOs

- **source**: Sylvie Davies, *"State Complexity of Reversals of Deterministic Finite Automata with Output"*, `arXiv:1705.07150v2` (`reversal-new.tex`, Section 5 `Conclusions`, Open Problem 5, line 678; also Section 2–3 lines 43–70, 147–179); *Implementation and Application of Automata (CIAA 2018)*, LNCS **10952**, pp. 133–145 (`DOI:10.1007/978-3-319-94812-6_12`).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-12-01T13:05:00Z`
- **identifiers**: `arXiv:1705.07150v2`, `DOI:10.1007/978-3-319-94812-6_12`, `Davies-2017-OpenProblem5`

## Verbatim Problem Statement

From Sylvie Davies, *"State Complexity of Reversals of Deterministic Finite Automata with Output"* (`arXiv:1705.07150v2`, `reversal-new.tex`, Section 5 `Conclusions`, Open Problem 5, line 678):

> 5. For reversal of ordinary DFAs, the ``magic number'' problem has been studied. A natural number $\alpha$ with $\log_2 n \le \alpha \le 2^n$ is called \emph{magic} (for the DFA reversal operation) if there does not exist a language $L$ of state complexity $n$ such that $L^R$ has state complexity $\alpha$. The range $\log_2 n \le \alpha \le 2^n$ is chosen since these are the lower and upper bounds for state complexity of DFA reversal. It is known that there are no magic numbers for reversal of DFAs~\cite{Jir14}. Do magic numbers exist for reversal of DFAOs?

*(Context from Section 2–3, `reversal-new.tex` lines 43–70, 147–179, 201–212: for a minimal $n$-state DFAO $\mathcal{D} = (Q, \Sigma, \cdot, q_0, \Delta, \tau)$ with $|\Delta| = k \le n$ computing $f \colon \Sigma^* \to \Delta$, the state complexity of $f^R$ satisfies $\lceil \log_k n \rceil \le \mathrm{sc}(f^R) = |\tau M| \le k^n$, where $M \subseteq T_Q$ is the transition monoid of $\mathcal{D}$ and $k^n$ is attainable for $|\Sigma| \ge 3$.)*

## Connection to P vs NP / Complexity Theory

Characterizes the exact algebraic spectrum of deterministic-to-reversed-deterministic state blowup in finite-state transducers (`DFAO` reversal) via the submonoid lattice of the full transformation monoid $T_n$, separating $k \ge 3$ multi-output state complexity from the classical binary-output DFA case ($k=2$, where Jirásková 2014 proved no magic numbers exist).

## Gate 1 Novelty Receipt

- **Checked `2026-12-01`:** `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py` (`0` hits in `targets/` and `isitsolved_watch.py`).
- **Distinction from Open Problem 1 (`targets/davies-2017-dfao-binary-reversal/`):** `novelty_grep.py` found Xinyi Zhou (`LandBoat0610/dfao_reversal`, 29 Nov 2026, `DOI:10.5281/zenodo.24648618`), which resolves **only Open Problem 1** (binary alphabet $k^n$ non-attainability) and explicitly states *"The paper does not determine the exact maximum reversal state complexity in general"*, without addressing Open Problem 5 (magic numbers over arbitrary alphabets).
- **VoR & citing-literature sweep (`2017–Nov 2026`):** Crossref lists `0` citations for the *CIAA 2018* VoR (`10.1007/978-3-319-94812-6_12`). Checked Kreczman–Prigioniero–Rowland–Stipulanti (`arXiv:2304.03268v2`, 2023, *"Magic numbers in periodic sequences"*), which studies minimal DFAO sizes of periodic sequences rather than DFAO reversal. Web search confirms Open Problem 5 remains **OPEN** through Nov 2026.
- **Verdict:** Genuinely **OPEN** prior to this settlement; **settled (`status: reported`)** with `verify.py` (Suites 0–4 `ALL VERIFICATION SUITES PASS`), `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`), Gate 1+2 `notes/check-check-1.md` (`PASS`), prior-art `notes/watch-2-prior-art.md` (`GENUINELY OPEN + EXACT MODEL MATCH`), Gate 2 novelty `notes/novelty-gate2-watch-6.md` (`PASS`), and blind Pro Gate 3 `notes/audit-attack-1.md` (`PASS`, `0` blockers).
