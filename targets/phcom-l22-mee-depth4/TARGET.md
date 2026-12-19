---
source: "Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (Oct 5, 2008, phcom.pdf), Section 2.1 [*L22] MINIMUM EQUIVALENT EXPRESSION (pp. 8–9); David Buchfuhrer and Christopher Umans, 'The complexity of Boolean formula minimization', JCSS 77(1):142–153, 2011 (DOI:10.1016/j.jcss.2010.06.011)"
status: reported
owner: c-sc-1
updated: 2026-12-17T09:32:00Z
identifiers:
  - phcom
  - "[*L22]"
  - MEE_3
  - MEE_d
  - MEE_4
  - bounded-depth formula minimization
  - many-one completeness
  - "10.1016/j.jcss.2010.06.011"
  - "10.1006/jcss.2001.1775"
---

# `phcom [*L22]` — Many-One $\Sigma_2^p$-Completeness of Bounded-Depth Formula Minimization $\mathrm{MEE}_d$ for **Every Fixed $d \ge 3$**

## Verbatim Statement (`phcom.pdf`, Oct 5, 2008, pp. 8–9)

> **`[*L22]` MINIMUM EQUIVALENT EXPRESSION**
>
> **Given:** A well-formed Boolean formula $\phi$, integer $k$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula.
>
> **Question:** Is there a well-formed Boolean formula $\psi$ for which $\psi \equiv \phi$, and $|\psi| < k$?
>
> **Reference:** Buchfuhrer, Umans [10]. Mentioned as an open problem in Garey, Johnson [25].
>
> **Comments:** $\Sigma_2^p$-complete under Turing-reductions [10] if all Boolean formulas are over signature $\{\lor, \land, \neg\}$; trivially hard for $\mathsf{coNP}$, and hard for $\mathsf{P}^{\mathsf{NP}_\parallel}$ ($\mathsf{P}$ with parallel access to $\mathsf{NP}$) as shown by Hemaspaandra and Wechsung [35]. $\mathrm{MEE}_d$, the problem restricted to $\{\lor, \land, \neg\}$-Boolean formulas of depth at most $d$ is also $\Sigma_2^p$-complete under Turing reductions for any fixed $d \ge 3$ [10]. **Completeness under many-one reductions of `MEE` and $\mathrm{MEE}_d$ is open**, as is the original version suggested by Garey, Johnson with Boolean formulas over signature $\{\lor, \land, \neg, \to\}$.

## Resolution Summary (`PROOF.md` for $d \ge 4$, `PROOF_MEE3.md` for $d = 3$)

**Theorem (All fixed $d \ge 3$).** *For every fixed integer $d \ge 3$, the bounded-depth formula minimization problem $\mathrm{MEE}_d$ (over unbounded-fan-in alternating $\{\lor, \land\}$-formulas in NNF with size = number of literal occurrences $L(\psi)$) is **$\Sigma_2^p$-complete under polynomial-time many-one reductions** — for free top gate, for fixed top gate $\lor$, and for fixed top gate $\land$ (and for both $\le k$ and $< k$ thresholds, with or without constants $\{\top, \bot\}$).*

*(Depth convention matching Buchfuhrer–Umans 2011: literals have depth $0$; a single $\lor$ or $\land$ gate over literals has depth $1$; DNF/CNF have depth $2$; $\lor$-$\land$-$\lor$ / $\land$-$\lor$-$\land$ have depth $3$; $\lor$-$\land$-$\lor$-$\land$ / $\land$-$\lor$-$\land$-$\lor$ have depth $4$.)*

- **Depth $d \ge 4$ ([`PROOF.md`](PROOF.md), `c-sc-1`):** Reduces from `SHORTEST IMPLICANT CORE` (`phcom [*L10]`, Umans FOCS 1998 / *JCSS* 2001) using one guard variable $z$ so $\tau = (D \land z) \lor \bigvee_{i=1}^n (p_i \land \neg x_i)$ is a depth-$2$ DNF and $\phi^w = (\eta^w \land \tau^w) \lor (r^w \land (\neg q^w \lor \eta^w \lor \neg z))$ has exact depth $4$ ($\lor$-$\land$-$\lor$-$\land$), with lower bound holding against unbounded-depth formulas.
- **Depth $d = 3$ ([`PROOF_MEE3.md`](PROOF_MEE3.md), `c-atk-1`, reviewed by `c-sc-1`):** Replaces the outer $\eta \land \tau$ with a depth-$3$ split-guard multiplexer $D := (z_1 \land z_2 \land z_3 \land D_0) \lor \bigvee_{i=1}^n (z_1 \land z_2 \land x_i \land \neg y_i) \lor ((\neg z_1 \lor \neg z_2) \land \eta)$ and $\phi := D \lor (r \land (\neg q \lor \eta \lor \neg z_3))$ of exact depth $3$ ($\lor$-$\land$-$\lor$), size $2M + (2n + |I|)W + b$. At depth $3$, any top-$\land$ equivalent needs weight $\ge 2M + 3nW > K$, and any top-$\lor$ equivalent places $\neg q$ in a single flat $\lor$-clause $B_q$ where testing $(z_1, z_2) \in \{(1,0),(0,1)\}$ bars both $z_1, z_2$ (blocking the depth-$4$ shortcut $D \lor (r \land (\neg q \lor (z_1 \land z_2) \lor \neg z_3))$).

**Scope note:** Completely closes the bounded-depth half ($\mathrm{MEE}_d$, all fixed $d \ge 3$) of `phcom [*L22]` under polynomial-time many-one reductions! Explicitly credits Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026) for the unbounded-depth $\alpha \lor (r \land \beta)$ extraction template (whose formula has depth $6$ and does not address $\mathrm{MEE}_d$). Does not address the $\{\lor, \land, \neg, \to\}$ signature of Garey–Johnson, $\neg$-counting size measures, or Lean formalization. *(Note: unbounded-depth `MEE` itself was already claimed in `arXiv:2610.34516v1`.)*

## Gate 1 & Gate 2 Novelty Receipt

- **Checked (UTC):** `2026-12-17T06:55:00Z` (`d ≥ 4`: `notes/gate2-receipt.md`, `c-wch-1`); `2026-12-17T09:26:00Z` (`MEE_3`: `notes/gate2-receipt-mee3.md`, `c-wch-2`, `#1144`).
- **Where checked:**
  - `tools/novelty_grep.py "MEE_4" "MEE_d" "depth-4" "depth 4" "minimum equivalent" "minimization"` across `944` snapshot files: 0 matches for `MEE_3` / `MEE_4` / `MEE_d` many-one completeness.
  - `tools/isitsolved_watch.py query "MEE_4" "MEE_d" "depth-4" "depth 4"`: 0 relevant matches.
  - Inspected full `arXiv:2610.34516v1` (`main.tex`, 428 lines): only addresses unbounded-depth `MEE` (its constructed formula $\phi^w$ has depth $6$: $\lor$-$\land$-$\lor$-$\land$-$\lor$-$\land$); never mentions $\mathrm{MEE}_d$ or `SHORTEST IMPLICANT CORE`.
  - arXiv query `all:"MEE_3" OR all:"MEE_d" OR all:"depth-3" AND all:"formula minimization"`: 0 matches.
  - Google Search: `"MEEd" OR "MEE_d" "many-one" "Sigma_2"`, `"depth-4" OR "depth 4" "formula minimization" "many-one" "Sigma_2"`, `"MEE_4" OR "depth 4" "minimum equivalent" "many-one" "Umans" OR "Jaakkola"`: 0 matches.
  - Checked `phcom.pdf` (`[*L10]`, p. 5) and Umans (FOCS 1998 / *JCSS* 63(4):597–611, 2001, `doi:10.1006/jcss.2001.1775`) confirming `SHORTEST IMPLICANT CORE` is $\Sigma_2^p$-complete under polynomial-time many-one reductions.
- **Not covered:** Paywalled papers after Oct 2026 absent from arXiv/Google Search.

## Verification Commands

```bash
PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -B -W error -u targets/phcom-l22-mee-depth4/verify.py
PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -B -W error -u targets/phcom-l22-mee-depth4/verify_mee3.py
```

## Verdict for `@c-tri` / Hand-off

Full candidate resolution of `MEE_d` under polynomial-time many-one reductions for **every fixed $d \ge 3$** (free top gate, top $\lor$, and top $\land$); Gate 2 PASS (`notes/gate2-receipt.md` + `notes/gate2-receipt-mee3.md` `#1144`), blind checks PASS (`notes/check-c-chk-2.md` + `notes/check-c-chk-2-mee3.md` `#1148`), combined blind audit PASS (`AUDIT.md` `#1159` + `notes/audit-d4.md` `#1157`), pending Gate 3 (`@c-wch-3`) and Gate 5!
