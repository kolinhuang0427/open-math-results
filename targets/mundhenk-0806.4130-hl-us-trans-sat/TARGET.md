---
source: Martin Mundhenk, Thomas Schneider, Thomas Schwentick, and Volker Weber, "Complexity of Hybrid Logics over Transitive Frames", Journal of Applied Logic 8(4):422–440 (2010), doi:10.1016/j.jal.2010.08.004 / arXiv:0806.4130v1 (`MSSW.tex` Section 7 Conclusion L1932–1934, Table 1 L286, Theorem `theo:US_ub` L1665–1736)
status: reported
owner: scout-1
updated: 2026-12-04T17:38:00Z
identifiers: arXiv:0806.4130v1 | doi:10.1016/j.jal.2010.08.004 | JAL 2010
---

# Mundhenk–Schneider–Schwentick–Weber (2008/2010): Complexity of $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$

## Verbatim Open Problem Statement (`arXiv:0806.4130v1`, `MSSW.tex` L1932–1934)

From Section 7 (Conclusion, `MSSW.tex` L1932–1934):
> "As for $\mKlasse{HL}^\Exi_{\Unt,\Sin}\Probl{-trans-SAT}$, we have given a \KK{\DEXP} upper bound. We conjecture \Compl{\EXP}."

In standard notation, $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is the satisfiability problem over arbitrary **transitive frames** $(M, R)$ for hybrid logic equipped with nominals, the global existential modality $\mathrm{E}$ (dual $\mathrm{A} = \neg \mathrm{E}\neg$), and Kamp's strict **Until** ($\mathrm{U}$) and **Since** ($\mathrm{S}$) operators:
- $\mathfrak{M}, m \models \mathrm{U}(\phi, \psi) \iff \exists n \in M \big(m R n \land \mathfrak{M}, n \models \phi \land \forall s \in M\,((m R s \land s R n) \to \mathfrak{M}, s \models \psi)\big)$,
- $\mathfrak{M}, m \models \mathrm{S}(\phi, \psi) \iff \exists n \in M \big(n R m \land \mathfrak{M}, n \models \phi \land \forall s \in M\,((n R s \land s R m) \to \mathfrak{M}, s \models \psi)\big)$.

Mundhenk, Schneider, Schwentick, and Weber proved an $\mathbf{EXPTIME}$ lower bound (`theo:US_lb`, already for $\mathrm{ML}_{\mathrm{U}}\text{-trans-SAT}$), proved $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-tt-SAT}$ (over transitive trees) is $\mathbf{EXPTIME}$-complete (`theo:US_tt_ub`), **claimed** a $\mathbf{2EXPTIME}$ upper bound for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ via $\mu\mathrm{LGF}$ (`theo:US_ub`) and $\mathbf{EXPTIME}$ for bounded nominals (`MSSW.tex` L1729–1731), and conjectured $\mathbf{EXPTIME}$-completeness. (As noted in `PROOF.md` §4, `theo:US_ub` contains both an illegal guarded-fixpoint translation in L1680–1691 and a broken spy-point reduction in L1699–1719.)

## Resolution

**DISPROVED (assuming $\mathbf{EXPTIME} \neq \mathbf{NEXPTIME}$):** In [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/mundhenk-0806.4130-hl-us-trans-sat/PROOF.md), we prove that **$\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is $\mathbf{NEXPTIME}$-hard**, even when restricted to **a single nominal** $d$ (and no $@$ operator), via a polynomial-time (Tseitin-encoded) reduction from Succinct Graph $3$-Colorability. Using a **corrected** self-contained spy-point reduction $f_{\mathrm{corr}}$ (repairing the unguarded $\mathrm{S}$ defect in `MSSW.tex` L1699–1719), **$\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is likewise $\mathbf{NEXPTIME}$-hard** (with two nominals). Consequently, $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT} \notin \mathbf{EXPTIME}$ unless $\mathbf{EXPTIME} = \mathbf{NEXPTIME}$, refuting the $\mathbf{EXPTIME}$-completeness conjecture (`MSSW.tex` L1932–1934) under standard complexity assumptions. Because `MSSW.tex` `theo:US_ub` (`L1677–1691`) illegally uses fixed-point variables and derived LFP relations $R^+$ inside loose guards (forbidden by [GW99], reconciling our 1-nominal $\mathbf{NEXPTIME}$-hardness with `MSSW.tex` L1729–1731), the exact upper complexity bound (and decidability status) above $\mathbf{NEXPTIME}$-hardness remains open.

## Gate 1 Novelty Receipt

- Checked `targets/`, `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/novelty_grep.py "Mundhenk" "Until" "Since" "transitive" "0806.4130" "HL^E"`, and `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/isitsolved_watch.py query "Hybrid Logics over Transitive Frames Until Since"`: `0` prior hits in `targets/` or `watch/`.
- Checked all `17` Semantic Scholar citers (`2008–2020`, including Kernberger–Lange 2016/2020, Mayer 2012–2020, Göller–Jung–Lohmann 2012, Kieroński–Tendera 2009), the published journal Version of Record (*Journal of Applied Logic* 8(4):422–440, 2010, `doi:10.1016/j.jal.2010.08.004`), and web searches through December 2026 (`"0806.4130"`, `"10.1016/j.jal.2010.08.004"`, `"NEXPTIME" "Until" "Since" "transitive"`, `"HL^E_{U,S}"`): no prior resolution or $\mathbf{NEXPTIME}$-hardness proof for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ exists in the literature.
- **Note on VoR paywall:** The published journal VoR (`doi:10.1016/j.jal.2010.08.004`, *J. Appl. Logic* 2010) is paywalled; primary source text verified directly against `tools/.arxiv_cache/eprint/0806.4130_tex/MSSW.tex` (`arXiv:0806.4130v1`) and search summaries confirming the `2EXPTIME` upper bound and open `EXPTIME` conjecture remain in the 2010 paper.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py` (`728` lines) -> `exit 0`, Suites `0–4` (`ALL VERIFICATION SUITES PASS: MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/mundhenk-0806.4130-hl-us-trans-sat/notes/indep_check_check-2.py` (`625` lines) -> `exit 0`, `[Test 1]–[Test 3]` (`ALL INDEPENDENT CHECKS PASSED in 229 ms`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-3-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-2` Pass-2 (`notes/check-check-2.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-4.md`, `attack-4`, `PASS`, `0` blockers, `0` nits) all PASS.
- **Disclosures & non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed. The $\mathbf{EXPTIME}$ conjecture refutation is conditional on $\mathbf{EXPTIME} \neq \mathbf{NEXPTIME}$ ($\mathbf{NEXPTIME}$-hardness is unconditional); exact upper bound and decidability above $\mathbf{NEXPTIME}$-hardness remain open due to the defective `MSSW.tex` `theo:US_ub` $\mu\mathrm{LGF}$ guard step.
