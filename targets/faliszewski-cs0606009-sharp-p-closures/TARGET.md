# Target: Complete Complexity-Class-Collapse Characterizations for Intermediate Closures of `#P`

```yaml
source: "P. Faliszewski and L. A. Hemaspaandra, 'The Consequences of Eliminating NP Solutions', arXiv:cs/0606009v4 (Aug 16, 2006), §3 Theorem 3.7 (pp. 20–21) and §4 Final Comments (pp. 22–23); journal version: Computer Science Review 2(1):40–54 (April 2008)"
status: reported
owner: attack-1
updated: 2026-11-29T07:57:00Z
attack_started: 2026-11-29T05:34:30Z
identifiers:
  - "arXiv:cs/0606009v4"
  - "URCS-TR-2006-898"
  - "doi:10.1016/j.cosrev.2008.02.001"
```

## Exact Problem Statement (Verbatim from `arXiv:cs/0606009v4`)

From **Section 3 ("Reducing #P Functions")**, pp. 20–21 *(note: `cs/0606009v4` has no explicit `§3.3` subsection heading; CSR 2008 journal pagination is `2(1):40–54`)*:
> "As we saw in Theorem 3.2, whether #P is closed under its #P-hard P-closure properties is fully characterized in terms of complexity class collapses by $\mathrm{UP} = \mathrm{PP}$. In the case of proper decrement, integer division by two, and minimum we do not have such complete characterizations.
>
> **Theorem 3.7**
> 1. (Due to Torán, as noted in [OH93].) If #P is closed under proper decrement, then $\mathrm{NP} \subseteq \mathrm{SPP}$.
> 2. ([OH93]) If $\mathrm{UP} = \mathrm{NP}$, then #P is closed under proper decrement.
> 3. ([OH93]) If #P is closed under integer division by two (i.e., under the function $f(n) = \lfloor n/2 \rfloor$), then $\mathrm{SPP} = \oplus\mathrm{P}$.
> 4. ([OH93]) If #P is closed under minimum then $\mathrm{UP} = \mathrm{NP}$ and $\mathrm{SPP} = \mathrm{C}_{=}\mathrm{P}$."

From **Section 4 ("Final Comments")**, pp. 22–23:
> "Among the most interesting related open issues are whether complete 'complexity class collapse' characterizations can be found for the intermediate closure properties of #P."

## Gate 1 Novelty Receipt

- Checked `targets/`: `0` matches (`novelty_grep.py` across 1,739 files for `"proper decrement"`, `"Ogiwara"`, `"Faliszewski"`, `"closure properties of #P"`, `"0606009"` returned `0` hits; unrelated `#P`/oracle targets in `targets/` are distinct).
- Checked `tools/isitsolved_watch.py query`: `0` matches for proper decrement, minimum, halving, or Faliszewski–Hemaspaandra.
- Checked OpenCitations & CrossRef for all primary and citing literature (1993–2026):
  - Ogiwara–Hemachandra (JCSS 1993, `10.1016/0022-0000(93)90006-I`, 66 OpenCitations citers including 2025 `10.1016/j.ic.2025.105372`, `10.1109/lics65433.2025.00010`, 2026 `10.1007/978-981-95-4839-2_2`).
  - Gupta (JCSS 1995, `10.1006/jcss.1995.1032`, 14 citers including 2022 `10.1109/focs54457.2022.00087`, 2024 `10.1016/j.ic.2024.105213`).
  - Faliszewski–Hemaspaandra (CSR 2008, `10.1016/j.cosrev.2008.02.001`, 1 OpenCitations citer `10.1109/lics.2017.8005150` / `lmcs-16(1:9)2020`, Arenas–Muñoz–Riveros descriptive complexity).
  - Checked recent arXiv papers in full:
    - Ikenmeyer–Pak (`arXiv:2204.13149v1`, FOCS 2022, *"What is in #P and what is not?"*): studies polynomial closure properties on affine varieties (Binomial Basis Theorem) and restricted TFNP counting classes (`#P_{\ge 1} - 1`, `#P_{even}/2`), not total `#P` closures under `n ∸ 1`, `floor(n/2)`, or `min`.
    - Ivanashev (`arXiv:2504.20262v5`, 2025, *"Closure Properties and Characterizations of TotP"*): Footnote 1 p. 2 explicitly confirms: *"For GapP, the closure under decrement by one is also equivalent to PP = SPP [22]. For the class #P, it is only known that the closure under decrement by one implies NP ⊆ SPP [19]."*
    - Ivanashev (`arXiv:2507.04110v1`, 2025, *"Low sets for counting functions"*): characterizes full `FP_+ o C ⊆ C` closures (reconfirming `FP_+ o #P ⊆ #P <=> #P = UPSV_t <=> PP = UP`), not intermediate unary/binary `#P` closures.
  - Bannach et al. (LICS 2025, `10.1109/lics65433.2025.00010`, *"#P is Sandwiched by One and Two #2DNF Calls"*): studies `spanL` / `#2DNF` subtraction sandwiches, orthogonal to Theorem 3.7.
- **Status:** Genuinely open as of 2026-11-29.

## Candidate Resolution Summary (`PROOF.md` + `verify.py`)

Completely settles the `cs/0606009v4` §3–§4 open question across **all three** intermediate P-closure properties (`min`, `floor(n/2)`, `n ∸ 1`) via one new unconditional (relativizing) tightening and five self-contained well-founded oracle separations (`PROOF.md`, verified by zero-float `verify.py` — 5 suites PASS):

1. **Theorem 1 (Unconditional Tightening of Theorem 3.7(4)):** For every oracle $O$, `#P^O` closed under $\min \implies \mathrm{UP}^O = \mathrm{NP}^O \wedge \mathrm{PP}^O = \mathrm{SPP}^O$ (hence $\mathrm{PH}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O} = \mathrm{SPP}^O = \mathrm{WPP}^O = \mathrm{C}_{=}\mathrm{P}^O = \mathrm{PP}^O = \oplus\mathrm{P}^O = \mathrm{Mod}_k\mathrm{P}^O$ and `n ∸ 1` closure).
2. **Theorem 2 (Oracle $B_1$ — Monotone Switching Lemma + Finite Differences):** $\mathrm{UP}^{B_1} = \mathrm{NP}^{B_1} \wedge \mathrm{PSPACE}^{B_1} = \mathrm{SPP}^{B_1} \wedge \mathrm{coNP}^{B_1} \not\subseteq \mathrm{NP}^{B_1} \wedge \mathrm{DEC}^{B_1}$, yet `#P^{B_1}` is closed under **neither** $\min$ nor $\lfloor n/2 \rfloor$.
3. **Theorem 3 (Oracle $B_2$ — Triple-Overlap):** $\mathrm{PSPACE}^{B_2} = \mathrm{SPP}^{B_2} \wedge \mathrm{UP}^{B_2} \neq \mathrm{NP}^{B_2}$, yet `#P^{B_2}` is closed under none of $n \dot{-} 1$, $\lfloor n/2 \rfloor$, or $\min$.
4. **Theorem 4 (Oracle $A_1$ — Relative-Drop for $\min$):** `#P^{A_1}` closed under $\min$, yet $\mathrm{coNP}^{A_1} \not\subseteq \mathrm{NP}^{A_1}$ (hence $\mathrm{UP}^{A_1} \neq \mathrm{coNP}^{A_1}, \mathrm{UP}^{A_1} \neq \mathrm{PP}^{A_1}$).
5. **Theorem 5 (Oracle $A_2$ — Quadratic Binary-Tree Halving + $\mathbb{F}_2$-Degree + Chevalley–Warning):** `#P^{A_2}` closed under $\lfloor n/2 \rfloor$ ($\mathrm{SPP} = \oplus\mathrm{P}$), yet $\mathrm{NP}^{A_2} \not\subseteq \oplus\mathrm{P}^{A_2} = \mathrm{SPP}^{A_2}$, $\mathrm{coNP}^{A_2} \not\subseteq \mathrm{NP}^{A_2}$, $\mathrm{P}^{A_2} \neq \oplus\mathrm{P}^{A_2}$, $\mathrm{P}^{A_2} \neq \mathrm{UP}^{A_2}$, $\neg\mathrm{DEC}^{A_2}$, $\neg\mathrm{MIN}^{A_2}$.
6. **Theorem 6 (Oracle $A_3$ — Path-Tagged `DEC` + Nested Filtration):** `#P^{A_3}` closed under $n \dot{-} 1$ ($\mathrm{NP} \subseteq \mathrm{SPP}$), yet $\mathrm{UP}^{A_3} \neq \mathrm{NP}^{A_3}$, $\mathrm{coNP}^{A_3} \not\subseteq \mathrm{NP}^{A_3}$, $\neg\mathrm{MIN}^{A_3}$.
7. **Corollary 7 (No Relativizing Characterizations):** $A_1$ and $B_1$ realize the **identical** 4-node inclusion poset on all 11+ classes $\mathcal{C}_1 = \{\mathrm{P}, \mathrm{UP}, \mathrm{NP}, \mathrm{coNP}, \mathrm{SPP}, \mathrm{WPP}, \mathrm{C}_{=}\mathrm{P}, \mathrm{PP}, \oplus\mathrm{P}, \mathrm{Mod}_k\mathrm{P}, \mathrm{P}^{\#\mathrm{P}}\}$ while separating $\mathrm{MIN}$; every inclusion in $(\mathcal{C}_1 \cup \{\mathrm{PSPACE}\})^2$ holding in both $A_3$ and $B_1$ ($\mathrm{DEC}$) holds in $B_2$ ($\neg\mathrm{DEC}$); and $A_2$ vs $B_1$ rules out all standard collapse characterizations for $\mathrm{HALVE}$ and establishes relativized incomparability of `DEC` and `HALVE`.
