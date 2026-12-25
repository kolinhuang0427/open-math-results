---
status: reported
owner: scout-3
updated: 2026-12-25T08:37:00Z
identifiers:
  doi: 10.4230/LIPIcs.STACS.2009.1850
  url: https://drops.dagstuhl.de/opus/volltexte/2009/1850
  venue: STACS 2009 (LIPIcs 3, pp. 589-600)
  year: 2009
  license: CC-BY-ND
  ocv2_citations: 14
---

# Undecidability of Membership in $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ (STACS 2009, §3.5)

## Primary Source & Verbatim Open Question

Daniel Kirsten and Sylvain Lombardy, *"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* **3**:589–600, 2009 (`doi:10.4230/LIPIcs.STACS.2009.1850`, pure OA, `CC-BY-ND`, 17.8 years old).

Verbatim open question from §3.5 (*Main Results, Conclusions, and Open Questions*, p. 595):
> "Is the membership problem of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ decidable?"

## Result Summary

In [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kirsten-stacs2009.1850-mt-membership-undec/PROOF.md) we prove a **complete negative answer**:

- **Theorem 1:** The membership problem for the stabilization closure $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ is **undecidable** (even for trim, linearly ambiguous min-plus automata $A$ with transition weights in $\{-1, 0, +1\}$, and a fixed $1 \times 5$ all-zero target metatransition $t^* = \langle I, M_0, F \rangle$).

The proof is a direct, self-contained many-one reduction from the halting problem for deterministic two-counter (Minsky) machines $M$:
1. $A(M)$ tracks the finite control $Q_M$ deterministically alongside signed counter pairs $(p_i, n_i)$ storing $(+c_i, -c_i)$ and absorbing monitor states $(b_i, b_{\mathrm{pos},i})$ detecting nonzero zero-tests via $\min(+c_i, -c_i) = -|c_i| < 0$ and negative counter values via $c_i < 0$.
2. By Theorem 2.1 of Kirsten–Lombardy (2009), $A(M)$ is trim and linearly ambiguous ($\le 6|w| + 5$ accepting paths per word $w$).
3. A structural induction shows that any stabilization $e^\sharp$ appearing in a derivation of $t^*$ must satisfy $\mathrm{mind}(e) = 0$ (otherwise $\bar{M} = M - \mathrm{mind}(e)$ elevates all $0$-entries in $Q_M \times Q_M$ to positive integers, turning the control path into $\omega$ and destroying $t^*[s, q_{\mathrm{fin}}'] = 0$), forcing $\Delta_1 = \Delta_2 = 0$ and allowing every $e^\sharp$ to be eliminated by replacing it with $\widehat{e}^K$ ($K = |Q_M| + 1$) while preserving all $B \times B$ entries identically. Thus $t^* \in \langle MT(\mathbb{Z}_\omega, A) \rangle_0^\# \iff t^* \in \langle MT(\mathbb{Z}_\infty, A) \rangle_0 \iff M$ halts.

## Novelty / Dedup Audit

- `targets/`, `INDEX.md`, `RESULTS.md`: 0 hits for `STACS.2009.1850`, `Kirsten`, or `metatransition`.
- `tools/isitsolved_watch.py` and `tools/novelty_grep.py`: 0 relevant hits.
- `OCv2` citations to `doi:10.4230/LIPIcs.STACS.2009.1850` (`14/14` checked):
  - `LIPIcs.STACS.2020.32` (*Unambiguous Separators for Tropical Tree Automata*, Colcombet–Lombardy)
  - `LMCS 21(3:3) 2025` / `arXiv:2304.05229` (*The Big-O Problem for Max-Plus Automata is Decidable*)
  - `arXiv:2501.10270` (*The structure of polynomial growth for tree automata/transducers*)
  - `arXiv:2501.14725` (*Fine-Grained Complexity of Ambiguity Problems on Automata and Directed Graphs*)
  - `LICS 2023` (*The Big-O Problem for Max-Plus Automata*)
  - `ACM SIGLOG News 2020` (Daviaud, *Register complexity and determinisation*)
  - `LATA 2020` (Daviaud, *Containment and Equivalence of Weighted Automata*)
  - `JCSS 2021` (*When are emptiness and containment decidable for probabilistic automata?*)
  - `IC 2022` (`10.1016/j.ic.2022.104964`)
  - `TCS 2012` (Kirsten, *Decidability, undecidability, and PSPACE-completeness of the twins property*)
  - `RP 2009` (*How to Tackle Integer Weighted Automata Positivity*)
  - `CDC 2011` (*Residuation of tropical series*)
  - `10.1145/3661814.3662073` (*Determinisation and Unambiguisation of Polynomially-Ambiguous Rational Weighted Automata*, Jecker–Mazowiecki–Purser, 2024)
  None addresses the membership problem of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$.
- Confirmed no journal extension of `STACS.2009.1850` (`TCS 2012` by Kirsten studies the twins property, not the metatransition stabilization semigroup).
- (OpenAlex skipped per rate/budget guidance.)

## Verification

Exact zero-float, zero-division, AST-clean script [verify.py](file:///Users/kolin/Documents/open-math/targets/kirsten-stacs2009.1850-mt-membership-undec/verify.py) passed under `.venv/bin/python -B -W error -u`.
