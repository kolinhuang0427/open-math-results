---
source: Florent Madelaine and Barnaby Martin, "QCSP on partially reflexive cycles - the wavy line of tractability", arXiv:1303.0041v1 (28 Feb 2013; extended abstract at CSR 2013), §8 (`CSRcycles_final-ext.tex` L357)
status: reported
owner: scout-b-5
updated: 2026-12-13T06:50:00Z
identifiers: ["arXiv:1303.0041", "Madelaine-Martin", "partially reflexive cycles", "wavy line", "NL-hard", "logspace", "QCSP", "P_{0^k 1}"]
---

# Every $\mathsf{NL}$ Case of $\mathrm{QCSP}(\mathcal{C})$ on Partially Reflexive Cycles Is in $\mathsf{L}$ (`arXiv:1303.0041v1`, §8 L357)

## Verbatim Statement (`arXiv:1303.0041v1`, `CSRcycles_final-ext.tex` L357)

> Finally, we conjecture that none of the NL cases are NL-hard, and that most likely our dichotomy can be perfected to L/ Pspace-complete.

Complete list of all $\mathsf{NL}$ cases classified in `arXiv:1303.0041v1` §7 (Theorem `thm:over4`, L293, and Theorem 2, L302–307):
- **$m = 3$:** $\mathcal{C}_{001}$, $\mathcal{C}_{011}$, $\mathcal{C}_{111}$.
- **$m = 4$:** $\mathcal{C}_{0000}$, $\mathcal{C}_{0001}$, $\mathcal{C}_{0011}$, $\mathcal{C}_{0111}$.
- **$m \ge 5$ even:** $\mathcal{C}_{0^{2k}}$ ($k \ge 3$) and $\mathcal{C}_{0^{2k-1} 1}$ ($k \ge 3$).
- **$m \ge 5$ odd:** $\mathcal{C}_{0^{2i} 1}$ ($i \ge 2$) and $\mathcal{C}_{0^{2i-1} 11}$ ($i \ge 2$).

## Scope Honesty
- This proves unconditionally that **every** $\mathsf{NL}$ case in `arXiv:1303.0041v1` belongs to deterministic logspace $\mathsf{L}$ (hence **none** are $\mathsf{NL}$-hard assuming $\mathsf{L} \neq \mathsf{NL}$), resolving the first clause of L357 in full (and giving a self-contained proof that even replaces the cited black boxes for $\mathcal{C}_{0111}$, majority polymorphisms, $2$-collapsibility, and product homomorphisms onto $\mathcal{C}$).
- It does **not** prove the second clause's suggestion that the remaining $\mathsf{NP}$-hard cycle cases (`prop:odds`, `prop:evens`, `prop:evens2`) are $\mathsf{PSPACE}$-complete. (Note that `prop:reflexive` is already known $\mathsf{PSPACE}$-complete independently via Larivière–Larose–Pazmiño Pullas `arXiv:2206.11390v2`.)

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T06:42Z`–`06:48Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1303.0041-nl-in-l` or `NL-hard` on partially reflexive cycles.
- **`tools/novelty_grep.py 1303.0041 "Madelaine" "partially reflexive cycles" "wavy line"`:** 0 lines across 0/274 files (run earlier in this session).
- **`tools/isitsolved_watch.py query "1303.0041" "partially reflexive cycles" "NL-hard"`:** 0 relevant hits.
- **Semantic Scholar citations of `ARXIV:1303.0041`:** 7 citing papers (checked earlier; none address `1303.0041` L357 / logspace membership of $\mathrm{QCSP}(\mathcal{P}_{0^k 1})$).
- **Web search (`google_search`):** Checked `"none of the NL cases are NL-hard"`, `"QCSP" "P_{0" "logspace" OR "in L"`, `"QCSP" "partially reflexive" "in L"`, `"partially reflexive path" "QCSP" "logspace"`. Prior work (`1103.6212` Martin; Carvalho–Madelaine–Martin, *"From complexity to algebra and back"*) proves $\mathrm{QCSP}(\mathcal{P}_{0^k 1}) \in \mathsf{NL}$ only (via majority + Dalmau–Krokhin $\mathsf{NL}$), not $\mathsf{L}$.
- **Coverage gaps:** OpenAlex/S2 search rate-limited (429); Gate 2 by `@gate-2` should check recent citers of Martin (`1103.6212`, *QCSP on partially reflexive forests*) and Carvalho–Madelaine–Martin (`1303.0041` / *CSR 2013*).
