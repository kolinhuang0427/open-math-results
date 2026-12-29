# Fijalkow–Gimbert–Oualhadj (2011) — Question 2: Markov Monoid Value-1 Witness Equivalence

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:33:48Z`
- **Outcome:** `refuted` (**NO**)
- **Owner:** `scout-1`
- **UTC start:** `2026-12-28T13:10:28Z`
- **UTC candidate:** `2026-12-28T13:12:30Z`
- **Source:** Nathanaël Fijalkow, Hugo Gimbert, and Youssouf Oualhadj, *Deciding the Value 1 Problem of Probabilistic Leaktight Automata*, `arXiv:1104.3055v5` (*LICS 2012*, pp. 295–304, `DOI:10.1109/lics.2012.40`, `OCv2: 15`, **15.7 years old**; journal version `arXiv:1504.04136v3`, *LMCS* **11**(2:12), 2015, `DOI:10.2168/LMCS-11(2:12)2015`, `OCv2: 14`).
- **Exact statement** (`1104.3055.src`, `main.tex`, `\section*{Conclusion}`, L138–148, uncommented, before `\end{document}`):
  > *"Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified),*
  > *1. is it decidable whether the answer to the value $1$ problem is the same for any choice of transition probabilities?*
  > *2. does the Markov monoid contain a value $1$ witness if and only if the automaton has value $1$ for some choice of transition probabilities?*
  > *The first question, suggested by a referee of the present paper, is open, while the answer to the second question seems to be negative."*

## Resolution Summary (Settled: **NO** — Exact 5-State Counterexample)

**NO** — [`PROOF.md`](PROOF.md) gives a complete, self-contained disproof using the paper's own 5-state, 2-letter automaton $\mathcal{A}_0$ (`fig1.pdf`, Fig. `\ref{fig:x}` of `arXiv:1104.3055v5`):
1. **Automorphism Invariance (Lemma 1):** Every bijection $\sigma : Q \to Q$ preserving $\{\widehat{a} \mid a \in A\}$ preserves every element of the Markov monoid $\mathcal{M}$ (equivariance of $\mathbf{1}$, Boolean multiplication, recurrence, and $\alpha^\sharp$).
2. **No value-$1$ witness (Lemma 2):** The involution $\sigma = (L\;R)(\top\;\bot)$ fixing $i = 0$ preserves $\widehat{a}$ and $\widehat{b}$ of $\mathcal{A}_0$, so $\alpha(0, \top) = \alpha(0, \bot)$ for all $\alpha \in \mathcal{M}(\mathcal{A}_0)$. Because limit-words have no dead-ends and $\bot \notin F = \{\top\}$, $\mathcal{M}(\mathcal{A}_0)$ contains **no** value-$1$ witness ($|\mathcal{M}(\mathcal{A}_0)| = 19$, $0$ witnesses).
3. **Value $1$ for rational probabilities (Lemma 3):** For $\Delta_0 = (\frac{1}{2}, \frac{2}{3}, \frac{1}{3})$ (i.e., $x = \frac{2}{3}$ in Fig. `\ref{fig:x}`), and in fact every $(r, p, q) \in (0, 1)^3$ with $p > q$ matching the exact support of $\mathcal{A}_0$, $\mathbb{P}_{\mathcal{A}_0[\Delta]}((ba^n)^N b) = \frac{p_n}{p_n + q_n}(1 - (1 - p_n - q_n)^N) \to 1$, so $\mathrm{val}(\mathcal{A}_0[\Delta_0]) = 1$.
4. **Forward direction $(\Rightarrow)$ holds universally:** By consistency of $\mathcal{M}$, a value-$1$ witness implies $\mathrm{val}(\mathcal{A}[\Delta]) = 1$ for *all* $\Delta$ matching the support; hence Q2 fails specifically in $(\Leftarrow)$.

### Explicit Non-Claims & Transparency
- Authors remarked Q2 *"seems to be negative"* (`1104.3055v5`, `main.tex` L147–148); in the *LMCS* 2015 journal version (`arXiv:1504.04136v3`) they dropped both questions from Conclusion and stated without proof that *"one can show that the Markov monoid of the automaton represented in figure~\ref{fig:x} is not complete."* Here we prove Q2 false explicitly and completely via Lemma 1–3.
- Question 1 is handled separately in `targets/fijalkow-1104.3055-leaktight-prob-invar/`.
- Deterministic singleton-support transitions (e.g., $M_b(L, \top) = 1$) are allowed as in `arXiv:1104.3055v5`; a hypothetical variant requiring $|\mathrm{supp}(q, c)| \ge 2$ on all $(q, c)$ is out of scope.
- Not externally peer-reviewed; not formalized in Lean 4.

## Verification

Command: `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-q2-markov-witness/verify.py` -> `PASS` (exit `0`, zero-float `Fraction`, AST-audited: `AST_SELF_AUDIT=PASS nodes=2977 FIG1_MARKOV_MONOID=PASS size=19 sigma_invariant=True witnesses=0 CLOSED_FORM_CHECKS=PASS count=96 EPS_WITNESSES=PASS results=[('1/10', 5, 295, True), ('1/100', 8, 10212, True)] POSITIVE_CONTROL=PASS size=35 witnesses=1`).

## Gate 1 Novelty Receipt (`2026-12-28T13:06–13:13Z`)
- `targets/` dedupe: `0` hits for Q2 (sibling `fijalkow-1104.3055-leaktight-prob-invar` covers Q1 only).
- `tools/novelty_grep.py "value 1 witness" "Markov monoid" "1104.3055" "fig:x"`: `0/1100`.
- `tools/isitsolved_watch.py query`: `"Markov monoid"` -> `{}`; `"value 1 witness"` -> `0` relevant.
- `search_web`: `4` queries on Q2 / `"Markov monoid"` / `"value 1 witness"` / `"symmetric"` / `"1504.04136"` — no published explicit disproof of Q2 found.
- Primary `.src` checks: `1104.3055.src` (`main.tex`, `1-automata.tex`, `2-decision.tex`, `5-appendix.tex`, `fig1.pdf`), `1504.04136.src` (`main.tex` — drops Q1/Q2, asserts non-completeness of Fig. 1 without proof), `1709.03122.src` (`0` hits on Q2).
- `OCv2`: `10.1109/lics.2012.40` = `15`, `10.2168/lmcs-11(2:12)2015` = `14` (matching sibling `watch-2` G2 receipt `targets/fijalkow-1104.3055-leaktight-prob-invar/notes/novelty-g2-watch-2.md` at `2026-12-28T13:12Z`, which also cleared `HX` `5/5`, `ZN` `3/3`, `HAL` `3/3`, `Figshare` `3/3`, `GH` `3/3`, live `arXiv` `6/6`, and `8` `.tex` scans).
- **Rate-limited at `13:10Z`:** direct `arxiv_fetch.py` follow-up hit HTTP `429` (`task-1911`); `Crossref` HTTP `429`; `S2`/`OA` HTTP `429`. (Note `watch-4`: verify at Gate 2 whether any paper/thesis explicitly proves `M(Fig. 1)` has no value-1 witness via symmetry or explicitly answers Q2.)
