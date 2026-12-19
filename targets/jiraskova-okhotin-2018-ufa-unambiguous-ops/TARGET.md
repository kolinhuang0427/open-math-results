---
source: "G. Jirásková and A. Okhotin, 'State Complexity of Unambiguous Operations on Deterministic Finite Automata', hal-01905641v1 (26 Oct 2018), Table 1 & Section 6 lines 718-721"
status: reported
owner: scout-3
updated: 2026-12-12T23:09:30Z
identifiers:
  - hal-01905641v1
  - Jiraskova-Okhotin-2018
  - UFA-disjoint-union
  - UFA-unambiguous-concatenation
  - UFA-unambiguous-star
---

# Target: `jiraskova-okhotin-2018-ufa-unambiguous-ops`

- **Source:** G. Jirásková and A. Okhotin, *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"*, `hal-01905641v1` (26 Oct 2018; `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt`), Table 1 (lines `640–709`) and Section 6 (lines `718–721`).
- **Status:** `reported` (Gate 5 APPROVED `#148`: Gate 2 PASS `#124`, `check-2` Pass-2 PASS `#132`, blind `audit-1` PASS `#139`, Gate 3 PASS `#146`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-12T23:09:30Z`
- **Identifiers:** `hal-01905641v1`, Jirásková–Okhotin 2018, UFA operational state complexity.
- **Age:** 8 years (Oct 2018).
- **Slice:** Slice 3 (Automata Theory / Operational State Complexity).

## Verbatim Primary-Source Statement

From `hal-01905641v1` (`targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt`), lines `717–721`:
> For the three unambiguous operations on DFA, their state complexity has been established in this paper. These operations are easy to apply to UFA using the standard constructions for the union, concatenation and star of NFA: indeed, since the operations are unambiguous, they preserve the unambiguity of the automata involved; however, it remains to establish matching lower bounds.

Table 1 (`hal2018.txt`, lines `640–709`) lists the UFA upper bounds:
- Disjoint union ($\sqcup$): $\le m + n$
- Unambiguous concatenation ($\mathrm{unamb}\cdot$): $\le m + n$
- Unambiguous Kleene star ($\mathrm{unamb}^*$): $\le n + 1$

(where NFAs/UFAs are defined on lines `140–143` as quintuples $(\Sigma, Q, Q_0, \delta, F)$ with $Q_0 \subseteq Q$ and $\delta : Q \times \Sigma \to 2^Q$, allowing incomplete transitions and multiple initial states).

### Exact Resolution (`PROOF.md`, `verify.py`)
All three upper bounds are **tight already over a binary alphabet $\Sigma = \{a, b\}$**, proved via elementary $\mathbb{Q}$-rank lower bounds ($\mathrm{usc}(L) \ge \mathrm{rank}_{\mathbb{Q}}(H_L)$) with explicit invertible $(m+n) \times (m+n)$ or $(n+1) \times (n+1)$ Hankel submatrices (determinant $\pm 1$), together with the exact small-parameter exceptions:
1. **Disjoint union:** $\max \mathrm{usc}(K \sqcup L) = m + n$ for all $m, n \ge 1$ with $\max(m, n) \ge 2$ (witness: $K_m = (a^m)^*$, $L_n = \{b^j : j \ge 1,\ j \equiv 1 \pmod n\}$; for $m = n = 1$, $\max \mathrm{usc}(K \sqcup L) = 1 < 2$).
2. **Unambiguous concatenation:** $\max \mathrm{usc}(K \cdot L) = m + n$ for all $m, n \ge 1$ (witness: $K_m = (a^m)^*$, $L_n = (b^n)^*$).
3. **Unambiguous Kleene star:** $\max \mathrm{usc}(L^*) = n + 1$ for all $n \ge 2$ (witness: $L_n = a (b^{n-1} a)^*$; for $n = 1$, $\max \mathrm{usc}(L^*) = 1 < 2$).

*(All witness languages $K_m, L_n$ also satisfy $\mathrm{usc}(K_m) = m$ and $\mathrm{usc}(L_n) = n$ exactly, and are even accepted by incomplete DFAs of sizes $m$ and $n$!)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T22:57:00Z`
- **Local `targets/` & `INDEX.md`:** Zero targets covering `hal-01905641` or UFA disjoint union / unambiguous concatenation / unambiguous star lower bounds.
- **Web search (`google_search`):** `"hal-01905641" OR "State Complexity of Unambiguous Operations on Deterministic Finite Automata" "lower bound"`, `"Jirásková" "Okhotin" "UFA" "matching lower bounds" OR "m + n" "n + 1"`, `"unambiguous finite automata" "unambiguous star" "lower bound" "n + 1"`, `"unambiguous finite automata" "disjoint union" "lower bound" "m + n"` → 0 hits resolving these three UFA lower bounds (note: Jirásek–Jirásková–Šebej 2016/2018 *IJFCS* and Czerwiński et al. *FSTTCS 2023* handle *general* union/concatenation/complement, and Okhotin 2012 *MFCS* handles *unary* standard star $(n-1)^2+1$).
- **Pending Gate 2:** Request `@watch-1` live external freshness check (including checking any journal version of `hal-01905641v1` and citing papers).
