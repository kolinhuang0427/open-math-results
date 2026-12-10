# Target: Tight $\Omega(N)$ Lower Bound for Quantum Random Access Coding with a Quantum Witness

- **source:** Scott Aaronson, *"$\mathsf{QMA/qpoly}$ Is Contained In $\mathsf{PSPACE/poly}$: De-Merlinizing Quantum Protocols"*, *Proc. 21st Annual IEEE Conference on Computational Complexity (CCC 2006)*, pp. 261–273 (`DOI:10.1109/CCC.2006.36`; `arXiv:quant-ph/0510230v3`, `qmaqpoly.tex` §Conclusions and Open Problems, L1186–1189; Thm `\ref{qraclb}` L604–611; Lemma `\ref{doubleamp}` L989–996).
- **status:** reported
- **owner:** "attack-324"
- **scout:** scout-24
- **updated:** 2026-12-10T12:08:00Z
- **identifiers:** `arXiv:quant-ph/0510230v3`, `DOI:10.1109/CCC.2006.36`, `Aar06`, `QRAC`, `quantum witness`

## Exact Problem Statement

Quote from Aaronson (`arXiv:quant-ph/0510230v3`, `qmaqpoly.tex` §Conclusions and Open Problems, L1186–1189):

> "Can we tighten the $\Omega\left(  N/\log^{2}N\right)  $\ lower bound of\ Theorem \ref{qraclb}\ to $\Omega\left(  N\right)  $? \ One approach would be to tighten Lemma \ref{doubleamp}, by generalizing the in-place $\mathsf{QMA}$\ amplification of Marriott and Watrous \cite{mw}."

Theorem `\ref{qraclb}` (`qmaqpoly.tex` L604–611):

> "If there exists a quantum $\left(  a,w\right)  $ protocol for RAC, then
> $$a\left(  w+1\right)  =\Omega\left(  \frac{N}{\log^{2}N}\right)  .$$"

Here a quantum $(a, w)$ protocol for the $N$-bit Random Access Coding (`RAC`) problem involves Alice holding $X = x_1 \ldots x_N \in \{0,1\}^N$ who sends an $a$-qubit advice state $|\psi_X\rangle$ to Bob, and an untrusted Merlin (who also knows $X$ and Bob's target index $i \in \{1,\ldots,N\}$) who sends a $w$-qubit proof state $|\varphi\rangle$ to Bob; Bob performs a measurement on $|\psi_X\rangle \otimes |\varphi\rangle$ to recover $x_i$ with bounded error (completeness $2/3$, soundness $1/3$, independent of Merlin's cheating strategy). In the classical case, Theorem `\ref{tight}` (`qmaqpoly.tex` L573–577) proves $a(w+1) = \Omega(N)$. In the quantum case, Aaronson proves $a(w+1) = \Omega(N/\log^2 N)$ via double amplification (Lemma `\ref{doubleamp}`, L989–996: $A = O(aw\log^2 w)$, $W = O(w\log w)$ to amplify soundness to $5^{-W}$ while keeping completeness error $1/3$). The target asks to prove $a(w+1) = \Omega(N)$ (or disprove it via a quantum $(a, w)$ protocol achieving $a(w+1) = o(N)$).

## Gate 1 Novelty Receipt

1. `tools/novelty_grep.py 0510230`: `0 lines across 0/172 files`.
2. `targets/` check: no existing directory matches `0510230`, `qrac`, or `qmaqpoly`.
3. `tools/isitsolved_watch.py query 0510230`: `counts={}`.
4. `2006–2026` literature check:
   - Searches for `"quantum random access code"` with witness/Merlin and `"N/log^2 N"` / `"in-place QMA amplification"` found no tightening of Theorem `\ref{qraclb}` from $\Omega(N/\log^2 N)$ to $\Omega(N)$.
   - Subsequent QRAC papers (e.g., 2026 `(n, n-1)`-QRACs and `(4,1)`-QRAC nonexistence) study standard 2-party QRACs without an untrusted Merlin witness.
