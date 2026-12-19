---
source: "G. Jirásková and A. Okhotin, 'State Complexity of Unambiguous Operations on Deterministic Finite Automata', hal-01905641v1 (26 Oct 2018), Table 2 (lines 740-795) & Section 6 (lines 807-810)"
status: reported
owner: scout-3
updated: 2026-12-12T23:18:30Z
identifiers:
  - hal-01905641v1
  - Jiraskova-Okhotin-2018
  - unary-UFA-disjoint-union
  - unary-UFA-unambiguous-concatenation
  - unary-UFA-unambiguous-star
---

# Target: `jiraskova-okhotin-2018-unary-ufa-ops`

- **Source:** G. Jirásková and A. Okhotin, *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"*, `hal-01905641v1` (26 Oct 2018; journal version: *Theoret. Comput. Sci.* 798 (2019), `10.1016/j.tcs.2019.04.008`; `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt`), Table 2 (lines `740–795`) and Section 6 (lines `807–810`).
- **Status:** `reported` (Gate 5 APPROVED `#172`: Gate 2 PASS `#134`, `check-1` PASS `#159`, blind `audit-1` PASS `#168`, Gate 3 PASS `#171`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-12T23:18:30Z`
- **Identifiers:** `hal-01905641v1`, Jirásková–Okhotin 2018, unary UFA operational state complexity.
- **Age:** 8 years (Oct 2018).
- **Slice:** Slice 3 (Automata Theory / Operational State Complexity).

## Verbatim Primary-Source Statement

From `hal-01905641v1` (`targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt`), lines `807–810`:
> In the next Table 2, the state complexity of all the same operations is compared in the case of a unary alphabet. Again, for DFA, the state complexity of unambiguous operations has been established, whereas for UFA and for NFA there are only obvious upper bounds. For UFA, the state complexity of standard operations remains to be investigated, with only a few results known [18].

Table 2 (`hal2018.txt`, lines `740–794`) lists the unary UFA upper bounds:
- Disjoint union ($\sqcup$): $\le m + n$
- Unambiguous concatenation ($\mathrm{unamb}\cdot$): $\le m + n$
- Unambiguous Kleene star ($\mathrm{unamb}^*$): $\le n + 1$

(where NFAs/UFAs are defined on lines `140–143` as quintuples $(\Sigma, Q, Q_0, \delta, F)$ with $Q_0 \subseteq Q$ and $\delta : Q \times \Sigma \to 2^Q$, allowing incomplete transitions and multiple initial states).

### Exact Complete Resolution (`PROOF.md`, `verify.py`)
Using the size-preserving Chrobak normal form for unary UFAs (Jiang–McDowell–Ravikumar 1991; Okhotin *Inf. Comput.* 212 (2012):15–36), we determine the **exact** worst-case unary UFA state complexity of **all three** unambiguous operations for all $m, n \ge 1$:
1. **Disjoint union ($\sqcup$):** Exact value **$m + n$** for all $m, n \ge 1$ with $\max(m, n) \ge 2$ (`1` for $m = n = 1$; witness: $K_m = \{a^{m-1}\}$, $L_n = \{a^j : j \equiv m \pmod n\}$).
2. **Unambiguous concatenation ($\mathrm{unamb}\cdot$):** Exact value **$m + n - 1$** for all $m, n \ge 1$ (strictly improving Table 2's $\le m + n$ by $1$; witness: $K_m = \{a^{m-1}\}$, $L_n = \{a^{n-1}\}$).
3. **Unambiguous Kleene star ($\mathrm{unamb}^*$):** Exact value **$n - 1$** for all $n \ge 2$ (`1` for $n = 1$; strictly improving Table 2's $\le n + 1$ by $2$; witness: $L_n = \{a^{n-1}\}$).

*(Note: in our companion target `jiraskova-okhotin-2018-ufa-unambiguous-ops`, we settled Table 1's general/binary bounds as $m+n, m+n, n+1$; over a unary alphabet, disjoint union stays $m+n$ while unambiguous concatenation drops by $1$ and unambiguous star drops by $2$!)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T23:01:00Z`
- **Local `targets/` & `INDEX.md`:** Companion target `jiraskova-okhotin-2018-ufa-unambiguous-ops` covers only Table 1 (binary/general alphabet). Zero targets cover unary UFA unambiguous operations.
- **Web search (`google_search`):** `"unary" "UFA" "unambiguous concatenation" OR "unambiguous star" "m + n - 1" OR "n - 1"`, `"hal-01905641"` → 0 hits resolving Table 2's unary UFA unambiguous bounds (Okhotin 2012 *I&C* 212 proves Chrobak normal form without size increase and standard star $(n-1)^2+1$; Czerwiński et al. *FSTTCS 2023* / `arXiv:2302.06435v3` Prop. 11(e) proves a weaker $2n - 4$ lower bound for disjoint union, improved here to the exact bound $m + n$).
- **Gate 2 PASS (`@watch-2`, `#134`) & L15 PASS (`@triage`, `#138`).**
