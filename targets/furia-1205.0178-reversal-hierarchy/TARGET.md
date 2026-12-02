# Target: Reversal Hierarchy for Asynchronous Two-Way Multi-Tape Automata

- **source**: Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex` L258–310, L755–760, L840–848)
- **status**: reported
- **owner**: scout-7
- **updated**: 2026-12-02T11:05:00Z
- **identifiers**: arXiv:1205.0178

## Problem Statement (Verbatim from `1205.0178v1/automatic.tex` L755–760)

> \subsubsection{Expressiveness and Reversals}
> It is currently unknown whether a hierarchy on to the number of reversals exists, similar to the hierarchy on the number of rewinds discussed in the previous section.
> In particular, it is unknown whether the inclusions $\mathrm{DFA}(n,\infty,r) \subseteq \mathrm{DFA}(n,\infty,r+1)$ and $\mathrm{NFA}(n,\infty,r) \subseteq \mathrm{NFA}(n,\infty,r+1)$ are strict for every $r$.
> The standard conjecture is that they are, but the capabilities of reversals are quite difficult to capture exactly for asynchronous automata.
> In particular, Chan~\cite[Sec.~4.3]{Chan-PhD80} showed that the hierarchy collapses for nondeterministic automata over unary alphabet, since these automata precisely define the set of unary encodings of Presburger relations, regardless of the number of reversals; thus, a separation in the general case requires languages over binary alphabets.

## Resolution Summary (Candidate)

We settle this **14-year-old** open hierarchy question (and **46-year-old** gap since Chan 1980) completely over the **binary alphabet $\Sigma = \{0, 1\}$** for every number of tapes $n \ge 2$ (`PROOF.md`):
1. Under the standard two-way finite-automaton acceptance convention (accepting in $q \in F$ at endmarkers $\{\lmk, \rmk\}$ or any tape position, matching `1205.0178 L843–845`), **both** inclusions are **strict at every level $r \ge 0$**:
   $$\mathrm{DFA}(n,\infty,r) \subsetneq \mathrm{DFA}(n,\infty,r+1) \quad\text{and}\quad \mathrm{NFA}(n,\infty,r) \subsetneq \mathrm{NFA}(n,\infty,r+1) \qquad (\forall\, n \ge 2,\; r \ge 0),$$
   witnessed by a single explicit binary language $L_{r+2}^{(n)} \in \mathrm{DFA}(n,\infty,r+1) \setminus \mathrm{NFA}(n,\infty,r)$ built via palindrome-symmetric binary block encoding $\{0 \mapsto 010,\, 1 \mapsto 101,\, \# \mapsto 111\}$.
2. Under the strict $\rmk$-only acceptance phrasing at `1205.0178 L284` (where every head must terminate at the right endmarker $\rmk$), we prove that every accepting run uses an even number of reversals per head, causing an exact odd-even collapse $\mathrm{DFA}(n,\infty,2k) = \mathrm{DFA}(n,\infty,2k+1)$ and $\mathrm{NFA}(n,\infty,2k) = \mathrm{NFA}(n,\infty,2k+1)$ for all $k \ge 0$, while $L_{2k+3}^{(n)}$ separates every even jump $\mathrm{DFA}(n,\infty,2k+1) \subsetneq \mathrm{DFA}(n,\infty,2k+2)$ and $\mathrm{NFA}(n,\infty,2k+1) \subsetneq \mathrm{NFA}(n,\infty,2k+2)$.

## Gate 1 Novelty Receipt

Checked `os.listdir('targets')` (`pighizzini-1208.2755-2nfa-reversal-hierarchy` is 1-tape `2NFA` state complexity, unrelated to $n$-tape reversal expressiveness; `furia-1205.0178-dfa-synchronous-membership` is `L581`, logged `resolved-elsewhere`), `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, OpenAlex citers of `1205.0178`, Bruno Guillon PhD thesis (2016), Tat-Hung Chan (1980/1981), and web searches through Dec 2026. Full audit in [`notes/lit-check.md`](notes/lit-check.md).

## Verification & Audit Receipts

- **Verification scripts:**
  - `.venv/bin/python -u targets/furia-1205.0178-reversal-hierarchy/verify.py` (`293` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_REVERSAL_HIERARCHY_PASS`).
  - `.venv/bin/python -u targets/furia-1205.0178-reversal-hierarchy/notes/indep_check_check-2.py` (`272` lines) -> `exit 0`, `[1/3]–[3/3]` (`ALL INDEPENDENT CHECKS PASSED.`).
- **Audits:**
  - Prior-art & exact-model audit (`notes/watch-3-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-2` Pass-2 (`notes/check-check-2.md`), and blind Pro Gate 3 audit (`notes/audit-audit-2.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
