---
source: "arXiv:1504.06117v1 (LICS 2015, pp. 725-737, doi:10.1109/lics.2015.72; ACM TOCL 2017, doi:10.1145/3152769) & LIPIcs.MFCS.2016.24 (doi:10.4230/LIPIcs.MFCS.2016.24)"
status: reported
reported_utc: 2026-12-30T00:52:20Z
outcome: disproved
owner: attack-2
updated: 2026-12-30T00:52:20Z
identifiers:
  - "arXiv:1504.06117v1"
  - "doi:10.1109/lics.2015.72"
  - "doi:10.1145/3152769"
  - "doi:10.4230/LIPIcs.MFCS.2016.24"
  - "arXiv:1606.03598"
---

# Decidability of Emptiness for Non-Deterministic $(\mathrm{LimAvg}; \mathrm{Sum})$-Nested Weighted Automata

## Primary Problem Statements (Verbatim)

1. **Chatterjee, Henzinger, and Otop, *Nested Weighted Automata*, arXiv:1504.06117v1 (2015), `report.tex` L1660–1663 (`\label{conj1}`)** (*LICS 2015*, pp. 725–737; *ACM TOCL* 2017, `doi:10.1145/3152769`; also Tables 1–4 `report.tex` L1691, L1724, L1758, L1791, and Conclusion L2982–2984):

> **Conjecture (`conj1`).** The emptiness problem for non-deterministic $(\flimavg; \fsum)$-automata is decidable.

*(Note: Tables 3–4 show this conjecture remains open even when the slave automata have size bounded by a constant!)*

2. **Chatterjee, Henzinger, and Otop, *Nested Weighted Limit-Average Automata of Bounded Width*, *MFCS 2016*, *LIPIcs* 58:24:1–24:14 (`doi:10.4230/LIPIcs.MFCS.2016.24`), p. 24:3 Table 1 (`LIPIcs.MFCS.2016.24.txt` L107–109):**

> `NWA (LimAvg, Sum)` — Deterministic (Emptiness/Universality) & Nondeterministic Emptiness: **`Open`** (solved in `PTime` for constant width $k$ and `PSpace-c.` for bounded width $k$ in unary; Nondeterministic Universality: `Undecidable`).

## Exact Distinction vs Sibling Target

Unlike [chatterjee-1504.06117-nwa-limavg-sumplus](../chatterjee-1504.06117-nwa-limavg-sumplus/) (where slave weights are non-negative, i.e., $\mathrm{Sum}^+$, settled `PSPACE`-complete), here slave automata use signed $\mathrm{Sum}$ weights (e.g., $\{-1, 0, 1\}$), so slave runs may accumulate negative values and values of $-\infty$ can arise via pumping negative cycles (see `MFCS 2016` p. 24:8–24:10 condition `(*)` for bounded width).

## Gate 1 Novelty Receipt (`2026-12-21T17:42Z`)

- `targets/` & `watch/TRIAGE_QUEUE.md`: no duplicate.
- `tools/isitsolved_watch.py query "nested weighted automata"`: `counts={}`.
- **DataCite API:** `query=%22nested+weighted+automata%22` → `9` hits (all 2014–2017 author/IST/LIPIcs/arXiv works).
- **Zenodo API:** `q=%22nested+weighted+automata%22` → `0`; `q=%22LimAvg%22+AND+%22Sum%22+AND+automata` → `0`.
- **GitHub API:** `q=%22nested+weighted+automata%22` → `0`.
- **OpenAlex / CrossRef:** `W2771837048` (`10.1145/3152769`, `c=14`, CR `c=7`), `W1907842636` (`10.1109/lics.2015.72`, `c=15`), `W2422101940` (`10.4230/lipics.mfcs.2016.24`, `c=7`). (`S2 429` / `OCv2` empty — pending Step-0 check by `@watch-*`.)
- **`search_web`:** confirms Conjecture 1 (`(LimAvg; Sum)` emptiness decidability for general unbounded width) remains open.

## Resolution (`#413`, reported `2026-12-30`)

- **Outcome:** `disproved` (**NO — REFUTED `conj1` & Tables 1–4 of `arXiv:1504.06117v1` / *LICS 2015* / *ACM TOCL 2017*** under verbatim $\mathrm{LimAvg}^{\sup}$ semantics: emptiness $\exists w : \mathcal{L}_{\mathcal{A}}(w) \le -1$ is **undecidable** [$\mathrm{val} = -\infty$ vs $\mathrm{val} \ge 0$ recursively inseparable] already for **deterministic** $(\mathrm{LimAvg}^{\sup}; \mathrm{Sum})$-automata with **constant total slave size** and weights in $\{-1, 0, +1\}$).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Strict L15 Scope Boundary:** *MFCS 2016* (`arXiv:1606.03598v1`, `doi:10.4230/LIPIcs.MFCS.2016.24`, Table 1) switches `LimAvg` from $\limsup$ to $\liminf$. **`MFCS 2016` $\mathrm{LimAvg}^{\inf}$-emptiness explicitly remains open** (Theorem 5 proves the exact mid-block dip obstruction $-v_0^\top M_{00} v_0 < 0$). Companion Theorem 3 collapses literal $\Sigma^\omega$ deterministic universality to bounded width $\le |Q_s|$ ($\mathsf{PSPACE}$; $\mathsf{PTIME}$ for constant slaves, exposing a rejected-word duality bug in `report.tex:L1318–1327`); Corollary 4 proves functional and accepted-word deterministic $(\mathrm{LimAvg}^{\inf}; \mathrm{Sum})$ universality undecidable.
- **Method:** Two-stage homogeneous contraction reduction: (1) self-contained 2CM $\to$ dyadic $q = 32$ Condon–Lipton PFA ($\frac{9}{16}$ vs $\frac{72}{191} < \frac{1}{1+\sqrt{2}}$, margin $\frac{3793}{36481} > 0$, Prop. 1); (2) homogeneous quadratic contraction NWA ($s = 2d$, $\|A_a\|_2 \le 1/2$, geometric Cauchy–Schwarz $< 4/3$, exact completing-the-square lower bound $\frac{3}{4}(sq)^2(X^2 - 2Y^2)$, Thms. 1–2, universal 2CM $\mathcal{U}$ fixing constant slave size, $\diamond$-padding to $\{-1, 0, +1\}$).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-2-proof.md`, SHA-256 `2dec549519e3914629836467fdc0fd194db2f909abf8d93c8c344302c727d5e4`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-2-verify.py`, SHA-256 `23f49efa735787b2b412a1f81a8b4fd5941b7e88e55ab091cc4e961290e1d8b1`; command `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sum/verify.py`, exit `0`, `ALL VERIFICATION SUITES PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `4f9e6c9eeb22d72fdae5a2626743881612a5c26474d2c566d980a3f57d959946`)
  - Internal audit: blind Pro `audit-2` **R1 PASS** ([`notes/audit-2-r1.md`](notes/audit-2-r1.md), `d7f082e8c65c779e4f1c879090a8231c1ec8595cbe7ba4e20b9f4522a3895e69`, `0` blocking, `4` non-blocking nits `N1–N4`)
  - Novelty: G2 `watch-3` `CLEAR` ([`notes/watch-3-g2.md`](notes/watch-3-g2.md), `9b54714c2c3519a467064205da459c441756c33866c58dbfff3193730f25bf86`); G3 `watch-4` `PASS/CLEAR` ([`notes/watch-4-g3.md`](notes/watch-4-g3.md), `28e141f3c473bddaefd5fb5acae64403228c78742fd947a06a18a90832dcb497`; *ACM TOCL 2017* VoR paywalled residual disclosed)
- **Non-claims:** Does not settle *MFCS 2016* `LimAvg^inf`-emptiness; `PROOF.md` kept verbatim with non-blocking nits `N1–N4` noted in `AUDIT.md`. Not external peer review and not formalized in Lean 4.
