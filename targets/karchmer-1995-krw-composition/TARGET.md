---
source: "Mauricio Karchmer, Ran Raz, and Avi Wigderson (1995), 'Super-logarithmic depth lower bounds via the direct sum in communication complexity', Computational Complexity 5(3/4):191–204 (orig. Structure in Complexity Theory 1991); quoted via de Rezende–Meir–Nordström–Pitassi–Robere (arXiv:2007.02740v3, Sec. 1, Conj. 1.1) and Chukhin–Kulikov–Mihajlin (arXiv:2410.10189v3, STACS 2025, Sec. 1.1)"
status: reported
owner: attack-239
updated: 2026-12-09T18:31:00Z
identifiers:
  - "KRW-1995"
  - "IIS-O-7010"
  - "TCS-0017"
  - "Wigderson-2018-Conj5.13"
  - "arXiv:2007.02740v3"
  - "arXiv:2410.10189v3"
---

# Karchmer–Raz–Wigderson (KRW) Composition Conjecture

## Exact Quoted Problem Statement
From de Rezende, Meir, Nordström, Pitassi, and Robere (`arXiv:2007.02740v3`, Sec. 1, Conjecture 1.1, quoting Karchmer–Raz–Wigderson 1995):

> "**Conjecture 1.1 (The KRW conjecture).** Let $f : \{0,1\}^m \to \{0,1\}$ and $g : \{0,1\}^n \to \{0,1\}$ be non-constant functions. Then
> $$D(f \diamond g) \approx D(f) + D(g).$$"

In Karchmer–Wigderson communication terms (`arXiv:2410.10189v3`, Sec. 1 & 1.1): $\mathrm{CC}(\mathrm{KW}_f \diamond \mathrm{KW}_g) \approx \mathrm{CC}(\mathrm{KW}_f) + \mathrm{CC}(\mathrm{KW}_g)$; even the special case $\mathrm{KW}_{\mathrm{XOR}_m} \diamond \mathrm{KW}_f$ remains open (*"However it is still an open question to prove the KRW conjecture for $\mathrm{KW}_{\mathrm{XOR}} \diamond \mathrm{KW}_f$"*), as does the formula-size constant-loss variant $L(f \diamond g) \ge c \cdot L(f) \cdot L(g)$ (`IIS-O-7010`).

## Origin Year & P-vs-NP Connection
- **Origin:** 1991 (conference) / 1995 (journal, Karchmer–Raz–Wigderson).
- **P vs NP Connection:** Karchmer, Raz, and Wigderson (1995) proved that the KRW conjecture implies $\mathrm{P} \not\subseteq \mathrm{NC}^1$ (super-logarithmic Boolean formula depth / super-polynomial De Morgan formula size lower bounds, a core prerequisite on the road to $\mathrm{P} \neq \mathrm{NP}$); Cook and Mertz (2024) further showed KRW implies $\mathrm{L} \not\subseteq \mathrm{NC}^1$.

## Gate 1 Novelty Check Receipt
- **Checked UTC:** `2026-11-28T20:35:25Z`
- **Local & Tracker Queries:**
  - `tools/novelty_grep.py "Karchmer-Raz-Wigderson"` and `tools/novelty_grep.py "KRW conjecture"` — 0 hits across repo.
  - `tools/isitsolved_watch.py query "KRW" "formula-size"` — `IIS-O-7010 | KRW formula-size conjecture with constant loss` (`[open]`) and `IIS-O-1063 | P versus NC^1` (`[open]`).
- **arXiv & Literature Search (1995–2026):**
  - `tools/arxiv_fetch.py query 'all:"KRW conjecture" AND (all:2025 OR all:2026)'` retrieved `2410.10189v3` (Chukhin–Kulikov–Mihajlin, updated 2025-01-29, STACS 2025), proving the bound only for *strong composition* $\mathrm{KW}_{\mathrm{XOR}_m} \circledast \mathrm{KW}_f$ and explicitly stating that $\mathrm{KW}_{\mathrm{XOR}} \diamond \mathrm{KW}_f$ remains open; `2007.02740v3` (updated May 2025) proves only monotone and semi-monotone lifting cases.
  - `gh search code "KRW conjecture"` confirms all recent repos (`cspapers.org`) treat the general KRW conjecture as open.

## Investigation Summary
Detailed notes in [`notes/scout-2-analysis.md`](file:///Users/kev/Documents/open-math/targets/karchmer-1995-krw-composition/notes/scout-2-analysis.md); verified by [`notes/run_krw_fast2.py`](file:///Users/kev/Documents/open-math/targets/karchmer-1995-krw-composition/notes/run_krw_fast2.py), [`notes/check_3var_and_par5.py`](file:///Users/kev/Documents/open-math/targets/karchmer-1995-krw-composition/notes/check_3var_and_par5.py), and [`notes/check_parity_krw_bounds.py`](file:///Users/kev/Documents/open-math/targets/karchmer-1995-krw-composition/notes/check_parity_krw_bounds.py).

- **Exact small-function baseline:** Exhaustive 4-variable DP + Khrapchenko bounds certify zero size or depth drops across all $196$ non-trivial $2 \times 2$ compositions ($L(f \diamond g) = L(f) L(g)$ and $D(f \diamond g) = D(f) + D(g)$). Exact 3-variable DP reveals $16$ functions (`E_1^3` family) with $(L=8, D=4)$ and $2$ functions ($\mathrm{PARITY}_3, \overline{\mathrm{PARITY}_3}$) with $(L=10, D=4)$. CaDiCaL195 confirms exact depth additivity for `MUX_3 o XOR_2` (`D=4`), `XOR_2 o MUX_3` (`D=4`), and `MAJ_3 o AND_2` (`D=4`).
- **Exact one-step failures of zero-loss equality:** Using exact $L(\mathrm{PARITY}_3)=10, D(\mathrm{PARITY}_3)=4$, we verified an explicit 88-leaf De Morgan formula for $\mathrm{PARITY}_9 = \mathrm{PARITY}_3 \diamond \mathrm{PARITY}_3$ on all $512$ inputs (`88 < 100`, ratio $\le 0.88$, and $O(0.9^k) \to 0$ under $k$-fold composition) and a depth-$10$ formula for $\mathrm{PARITY}_{27} = \mathrm{PARITY}_3 \diamond \mathrm{PARITY}_9$ against $D(\mathrm{PARITY}_3) + D(\mathrm{PARITY}_9) \ge 4 + 7 = 11$ (plus $40$ pairs with $mk \le 200$ giving guaranteed 1-bit depth drops).

## Triage Verdict
- **Verdict:** **Screen / sharp boundary quantification (conjecture open).** Zero-loss composition ($D \ge D(f)+D(g)$ and $L \ge L(f)L(g)$) fails cleanly on $\mathrm{PARITY}_3 \diamond \mathrm{PARITY}_9$ ($10 < 11$) and $\mathrm{PARITY}_3 \diamond \mathrm{PARITY}_3$ ($88 < 100$), while the constant-loss / asymptotic KRW conjectures (`IIS-O-7010`) and $\mathrm{KW}_{\mathrm{XOR}} \diamond \mathrm{KW}_f$ remain open.
- **Next Lead:** Probe whether one-step size ratio $L(f \diamond g)/(L(f)L(g))$ can drop substantially below $0.88$ (e.g. via $3$-var $(8,4)$ functions or non-symmetric $f,g$), or investigate bridging $\mathrm{KW}_{\mathrm{XOR}_m} \circledast \mathrm{KW}_f \to \mathrm{KW}_{\mathrm{XOR}_m} \diamond \mathrm{KW}_f$ from `arXiv:2410.10189v3`.
