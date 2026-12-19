# Blind Adversarial Audit — `targets/watson-tr12-070-2local-minent`

- **Auditor:** `audit-1` (blind audit + re-audit after `#91` fix; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Thomas Watson `ECCC TR12-070` May 2012 / Rev. 1 April 2014)
- **Timestamp (UTC):** `2026-12-12T02:58:00Z`
- **Verdict:** **`PASS`** (re-audit passed after the `#91` boundary-instance defect was cleanly fixed)

## Re-Audit Verification of `#91` Fix

- **Blocking Defect 1 (Step 1 boundary instances violating $3 \le h \le r < m$) — FIXED:** `PROOF.md` L104–106 replaces $(A_{\mathrm{yes}}, h_{\mathrm{yes}})$ with $(A_{K_6}, 4)$ ($r=6, m=15, h=4$, $3 \le 4 \le 6 < 15$, $|\mathrm{IS}(K_6)| = 7 > 4 = 2^{6-4} \implies H_\infty < 4$) and $(A_{\mathrm{no}}, h_{\mathrm{no}})$ with $(A_{K_8}, 3)$ ($r=8, m=28, h=3$, $3 \le 3 \le 8 < 28$, $|\mathrm{IS}(K_8)| = 9 < 16 = 2^{8-3-1} \implies H_\infty > 4 = 3+1$). Remark 1 (L221) scales $(A_{\mathrm{no}}, h_{\mathrm{no}})$ to $(A_{K_{2\lceil g\rceil+6}}, 3)$ for arbitrary gap $g \ge 1$. `verify.py` (`test_base_instances`, L193–220) explicitly enforces `3 <= h <= r < m`, enumerates all $2^6$ / $2^8$ inputs, verifies `g = 1..20`, passes zero-float AST check under `.venv/bin/python -B -W error -u`, and prints `PASS`.

## Core Mathematical & Primary-Source Audit Summary

- **Primary-source fidelity (`TR12-070` Rev. 1):** Exact match to Definition 1 (`d-Local-Min-Ent-Gap`), Definition 2 (`prSBP`), Theorem 4 (`3-Local-Min-Ent-Gap`), and Watson's chief open problem (*"The complexity of estimating min-entropy for 2-local samplers remains open"* / §5).
- **Part 1 (`2-Local-Min-Ent-Gap` $\in \mathsf{prSBP}$):** Airtight (unread-bit stripping, $h < 0$ / $h \ge r'$ boundary cases, main $t = m + 1$ collision-counting witness).
- **Part 2 (Lemma 1 — Monotone 2-OR Fiber Dominance):** Airtight 4-line injection $\Phi_x : A_G^{-1}(x) \hookrightarrow A_G^{-1}(1^E)$ proving $\max_x |A_G^{-1}(x)| = |\mathrm{IS}(G)|$.
- **Part 3 (`prSBP`-Hardness, Steps 1–5 & Running Time):** Airtight end-to-end self-contained reduction (gap amplification, parsimonious exact 3-CNF, FGLSS, $B = 10M$ cloud blow-up, strict $H_\infty < h$ / $H_\infty > h + 1$ thresholds, all output instances simple-graph monotone 2-OR samplers with $3 \le h \le r < m$).

## What Is NOT Established

Accurately delimited in `PROOF.md` Remark 4: does not cover bounded-fan-out (read-$k$) samplers, Shannon entropy estimation for 2-local samplers, or structural separations among $\mathsf{NP}, \mathsf{MA}, \mathsf{SBP}, \mathsf{AM}$.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
