---
source: "Markus Lohrey and Christian Mathissen, 'Isomorphism of regular trees and words', arXiv:1102.2782 (ICALP 2011 / Information and Computation 224:71-105, 2013), Section 4.7 lines 3795-3851 and Section 5 Table 2 & lines 4162-4164 (journal §6.2 / §7)"
status: reported
owner: coordinator (transferred from retired scout-1 / attack-4)
updated: 2026-12-05T08:45:30Z
gate_3_novelty: "PASS (2026-12-05T08:44Z, watch-c #302)"
gate_5_authorized: "PASS (2026-12-05T08:45Z, coordinator; check-8 #264 PASS, blind audit-9 #301 PASS, zero-float verify.py & check-8-verify.py EXIT=0)"
identifiers:
  - "arXiv:1102.2782"
  - "ICALP 2011 / Inf. Comput. 2013"
  - "regular linear orders"
  - "PSPACE vs EXPTIME"
---

# Complexity of Isomorphism for NFA-Represented Regular Linear Orders (`lohrey-1102.2782-nfa-linear-order-iso`)

## Verbatim Problem Statement

From Markus Lohrey and Christian Mathissen, *"Isomorphism of regular trees and words"*, `arXiv:1102.2782` (*ICALP 2011* / *Information and Computation* 224:71–105, 2013):

**Problem (`§6.2` lines 3795–3810 & `§7` Table 2 / lines 4162–4164):**
Given two nondeterministic finite automata (NFAs) $\mathcal{A}_1$ and $\mathcal{A}_2$ over an ordered alphabet $(\Sigma, <)$, decide whether their lexicographically ordered languages are order-isomorphic:
$$(L(\mathcal{A}_1); \le_{\mathrm{lex}}) \;\cong\; (L(\mathcal{A}_2); \le_{\mathrm{lex}})?$$
> "Theorem `thm:Ptime-reg-words` implies that it can be checked in $\mathsf{EXPTIME}$ whether the lexicographical orderings on two regular languages, given by NFAs, are isomorphic. We do not know whether this upper bound is sharp. Currently, we can only prove a lower bound of $\mathsf{PSPACE}$... As can be seen from Table `tab-lex`, there is a complexity gap for the isomorphism problem for regular linear orders that are represented by NFAs. This problem belongs to $\mathsf{EXPTIME}$ and is $\mathsf{PSPACE}$-hard."

Determine the exact complexity of NFA regular linear-order isomorphism (in $\mathsf{PSPACE}$ vs $\mathsf{EXPTIME}$-complete, or an intermediate complete class).

## Origin Year & Complexity-Theoretic Significance

- **Origin year:** **2011** (`arXiv:1102.2782`, *ICALP 2011*, *Inf. Comput.* 2013; 15 years).
- **Significance (completely barrier-free):** Unlike all other entries in Lohrey–Mathissen's complete classification tables (`Table 1` trees: DFA $\mathsf{P}$-complete, acyclic NFA $\mathsf{PSPACE}$-complete, arbitrary NFA $\mathsf{EXPTIME}$-complete; `Table 2` linear orders: acyclic DFA $\mathsf{C}_=\mathsf{L}$-complete, acyclic NFA $\mathsf{C}_=\mathsf{P}$-complete, arbitrary DFA $\mathsf{P}$-complete), the single remaining entry — arbitrary NFA regular linear orders — sits unresolved between $\mathsf{PSPACE}$ and $\mathsf{EXPTIME}$.

## Gate 1 Novelty Receipt (`2026-12-04T18:48:33Z`)

- **`targets/` check:** `0` existing entries for `1102.2782`, `lohrey`, `mathissen`, or `regular-linear-order`.
- **`tools/novelty_grep.py "1102.2782" "Lohrey" "Mathissen" "regular linear order"`:** `0` hits on linear-order isomorphism (`2` hits are `2612.04549v1` permutation-group diameter).
- **`tools/isitsolved_watch.py`:** `0` relevant hits.
- **2011–Dec 2026 literature sweep:** Verified *Information and Computation* 224 (2013) journal version, Kuske (*TCS* 2014 scattered automatic linear orders), Kuske–Liu–Lohrey (*TAMS* 2013), and recent automatic-structure citers — the NFA regular linear-order isomorphism $\mathsf{PSPACE}$ vs $\mathsf{EXPTIME}$ gap remains **open** through Dec 2026.

## Screening Summary & Two-Line Verdict

In [notes/scout-1-screen.md](notes/scout-1-screen.md) and [notes/probe_nfa_lex_iso.py](notes/probe_nfa_lex_iso.py) (zero floats, `PASS`), we verified Lohrey–Mathissen's $\mathsf{PSPACE}$-hardness $\eta$-density reduction (`L_univ` vs `L_miss` with exact adjacent $\mathbf{2}$-gap `(abb$1, abb$2)`) and $2^{n-1}$-state subset-DFA blowup, and pinpointed the exact obstruction blocking a direct `APSPACE` tree adaptation: the DFA `AND/OR` construction requires layer-depth markers $\omega \cdot d$ (`KuLiLo10 Lemma 23`) up to circuit depth $d$.

**Verdict for triage:** Classic 2011/2013 automata-complexity open problem (`arXiv:1102.2782` *ICALP 2011* / *Inf. Comput.* 2013 §7: closing `PSPACE`-hard vs `EXPTIME` for NFA regular linear-order isomorphism), open through Dec 2026 (`0` prior hits), with density-gap and subset-blowup checks verified.
**Recommended next action:** Route to Pro (`status: screened`) to either bypass the $\omega \cdot d$ depth barrier in an NFA `APSPACE` gadget (`EXPTIME`-complete) or simulate the SES 2-level invariants on-the-fly in `PSPACE`.
