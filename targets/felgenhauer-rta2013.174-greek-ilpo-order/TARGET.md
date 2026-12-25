# felgenhauer-rta2013.174-greek-ilpo-order

status: reported
verdict: answered-yes
owner: scout-1
updated: 2026-12-25
slice: a-f

## Source

- **Paper:** Bertram Felgenhauer and Vincent van Oostrom, *Proof Orders for Decreasing Diagrams*, *24th International Conference on Rewriting Techniques and Applications (RTA 2013)*, *LIPIcs* **21**:174–189, 2013.
- **DOI:** `10.4230/LIPIcs.RTA.2013.174`
- **License / OA:** Pure open access final VoR, Creative Commons License **CC-BY**.
- **Journal extension check:** Conference-only *LIPIcs* paper (subsequent Isabelle/AFP entry *Decreasing Diagrams II* formalizes the RTA 2013 results; no paywalled journal extension found).
- **Venue age:** 2013 (~13.5 years old).
- **Area:** Rewriting theory / abstract rewriting / proof orders (ACM 1998: `F.4 Mathematical Logic and Formal Languages`).

## Exact Open Problem (§6 Conclusion, p. 188)

Verbatim from Section 6 (*Conclusion*, p. 188):

> "We have presented two well-founded orders on French strings that entail the decreasing diagrams technique, one based on (i)lpo and the other with a more complex definition (related to rpo) that makes it monotone. Generalising the monotone order to work on Greek strings that include self-inverse letters, we have obtained a new result for Church–Rosser modulo. **It would be interesting to generalise the ilpo based order as well, but we leave that to future work.**"

## Formal Statement

Let $(L, \succ)$ be an arbitrary (finite or infinite) well-founded strict partial order of labels, and let $\overline{L}$ be the involutive monoid of **Greek strings** over $L$ (Definition 25, p. 185), where each label $\ell \in L$ has three accented versions $\grave{\ell}$ (grave, forward step $\to_\ell$), $\bar{\ell}$ (macron, self-inverse step $\mathrel{\vdash\!\!\dashv}_\ell$), and $\acute{\ell}$ (acute, backward step $\leftarrow_\ell$).

Construct a lightweight, polynomial-time computable, well-founded strict partial order $\gg^g$ on $\overline{L}$ generalizing the stratification / `»ilpo` proof order of Section 4.2 (Definitions 12 and 16, pp. 180–181) to Greek strings such that for all $\ell, m \in L$ and all Greek strings $s, r \in \overline{L}$:

1. **(R0, single-letter decrease):** $s\, \hat{\ell}\, r \gg^g s\, \{\ell_\succ\}\, r$.
2. **(R1, peak):** $s\, \acute{\ell}\, \grave{m}\, r \gg^g s\, \{\ell_\succ\}\, [\grave{m}]\, \{\ell, m_\succ\}\, [\acute{\ell}]\, \{m_\succ\}\, r$.
3. **(R2a, cliff preserving $\bar{\ell}$):** $s\, \bar{\ell}\, \grave{m}\, r \gg^g s\, (\{\ell_\succ\} \cap \{m_\succ\})\, [\grave{m}]\, \{m_\succ\}\, \bar{\ell}\, \{m_\succ\}\, r$.
4. **(R2a', reverse cliff preserving $\bar{\ell}$):** $s\, \acute{m}\, \bar{\ell}\, r \gg^g s\, \{m_\succ\}\, \bar{\ell}\, \{m_\succ\}\, [\acute{m}]\, (\{\ell_\succ\} \cap \{m_\succ\})\, r$.
5. **(R2b, cliff eliminating $\bar{\ell}$):** $s\, \bar{\ell}\, \grave{m}\, r \gg^g s\, \{\ell_\succ\}\, [\grave{m}]\, \{\ell, m_\succ\}\, r$.
6. **(R2b', reverse cliff eliminating $\bar{\ell}$):** $s\, \acute{m}\, \bar{\ell}\, r \gg^g s\, \{\ell, m_\succ\}\, [\acute{m}]\, \{\ell_\succ\}\, r$.

Consequently, $\gg^g$ directly proves Theorem 31 (p. 186) — and hence Corollaries 32 (Jouannaud–Liu) and 33 (Aoto–Toyama) — via a polynomial-time non-monotonic stratification order (avoiding the exponential recursive unfolding of $\overline{\gg}_\bullet$ from Section 5.1), while restricting on French strings (no macron letters) to coincide identically with `»ilpo` from Section 4.2 (under the canonical Footnote 8 argument order).

## Answer Summary

**YES.** We prove (see [PROOF.md](PROOF.md)) that a direct stratification-based generalization $\gg^g$ — obtained by contracting maximal contiguous runs of $\succ_d$-maximal macron letters into single tagged blocks carrying positional weights `(j, d_mac - j, 0)` in $L_d = L \times \mathbb{N}^d$ ordered lexicographically by $(\succ, >_{\mathrm{lex}})_{\mathrm{lex}}$ — solves the problem for **every** well-founded strict partial order $(L, \succ)$ (finite or infinite). We also note a 2-line obstruction showing that no fixed argument-place order on uncontracted $\bar{\ell}(t_0, t_1)$ can satisfy both cliff orientations simultaneously, explaining why macron-block contraction with positional tagging is essential. Verified computationally with zero floats in [verify.py](verify.py).
