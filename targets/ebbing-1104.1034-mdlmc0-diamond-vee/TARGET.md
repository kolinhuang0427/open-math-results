---
source: Johannes Ebbing and Peter Lohmann, "Complexity of Model Checking for Modal Dependence Logic", SOFSEM 2012 (LNCS 7147, pp. 226–237) / arXiv:1104.1034v2 (`mdl-mc.tex` L1372–1373, L1724, Table 2 L433–445)
status: reported
owner: scout-1
updated: 2026-12-02T13:45:00Z
identifiers: arXiv:1104.1034v2 | doi:10.1007/978-3-642-27660-6_19 | SOFSEM 2012
---

# Ebbing–Lohmann (2012): Complexity of $\MDLMC_0[\EX, \vee, \dep{}]$ (Arity Zero / Constancy Atoms)

## Verbatim Open Problem Statement (`arXiv:1104.1034v2`, `mdl-mc.tex` L1372–1373 & L1724)

From Section 4 (`mdl-mc.tex` L1372–1373):
> "We will now see that adding either $\wedge$ (\Cref{diamond-wedge-bounded}) or $\vee$ (\Cref{diamond-vee-bounded}) is already enough to get \NP-completeness again. But note that in the case of $\vee$ we need $k\geq 1$ while for $k=0$ the question remains open."

From Section 6 Conclusion (`mdl-mc.tex` L1724):
> "Another open question, apart from the unclassified unbounded arity case, is related to a case with bounded arity dependence atoms. In \cref{diamond-vee-bounded} it was only possible to prove \NP-hardness for arity at least one and it is not known what happens in the case where the arity is zero."

Note that Table 2 (`mdl-mc.tex` L433–445) explicitly restricts its classification to `k \geq 1` (`"Classification of complexity for fragments of \MDLMCk with k\geq 1"`). Every other subset $M \subseteq \{\AX, \EX, \wedge, \vee, \nor, \aneg, \true, \false, \dep{}\}$ at $k=0$ was already classified by Theorems 3.3 (`\wedge,\vee,\dep{}`), 3.5 (`\AX,\vee,\dep{}`), 3.6 (`box-wedge-in-p`), 4.4 (`vee-bounded-in-p`), 4.6 (`diamond-wedge-bounded`), 5.1 (`nor replaces dep`), 5.2 (`nor vee`), 5.3 (`nor and unary`), and Clarke–Emerson–Sistla (1986). Thus the missing $k=0$ fragments are precisely $\{\EX, \vee, \dep{}\} \subseteq M \subseteq \{\EX, \vee, \aneg, \true, \false, \dep{}\}$.

## Resolution

**SETTLED (`IN P`):** In [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1104.1034-mdlmc0-diamond-vee/PROOF.md), we prove that for every operator set $M$ satisfying $\{\EX, \vee, \dep{}\} \subseteq M \subseteq \{\EX, \vee, \aneg, \true, \false, \dep{}\}$, the model-checking problem $\MDLMC_0[M]$ is solvable in **deterministic polynomial time** $O(|\varphi|\cdot |S|\cdot (|S| + |R| + |\varphi|))$, completing the entire $k=0$ complexity classification of Table 2 (`mdl-mc.tex` L433–445).

## Gate 1 Novelty Receipt

- Checked repository `targets/`, `.venv/bin/python tools/novelty_grep.py "Ebbing" "Lohmann" "MDLMC" "constancy" "1104.1034"`, and `.venv/bin/python tools/isitsolved_watch.py query "modal dependence logic" "MDLMC"`: `0` prior hits for `MDLMC_0[\EX,\vee,\dep{}]` (only `ebbing-1210.3321-negative-eso-horn` and `muller-1303.6424-mdl-splitjunction` appear for `eblo12` citations).
- Checked all `20` OpenCitations citers and `40` OpenAlex citers (`W2137379463`) of `doi:10.1007/978-3-642-27660-6_19`, Crossref, and web search through Dec 2026:
  - Note: Ebbing–Lohmann's *other* open problem (`MDLMC[\vee, \dep{}]` for unbounded arity, `mdl-mc.tex` L1713) WAS resolved as $\mathrm{NP}$-complete (even for disjunctions of 3 dependence atoms; cf. Fröhlich–Kolaitis–Meier, `arXiv:2508.16146` / *CSL 2026*) and is recorded separately as `status: resolved-elsewhere` in `targets/ebbing-1104.1034-mdlmc-disjunction-dep/`.
  - Müller–Vollmer (*WoLLIC 2013*, `arXiv:1303.6424`) and Müller's 2014 dissertation classify Post's lattice for **unbounded** dependence atoms (not $k=0$ constancy atoms without propositional connectives).
  - Mahmood–Meier (`arXiv:1904.06107`) study parameterized complexity of propositional dependence logic (containing $\wedge$).
  - **Result for `MDLMC_0[\EX, \vee, \dep{}]` (`mdl-mc.tex` L1373, L1724):** Genuinely **OPEN** prior to this proof.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/ebbing-1104.1034-mdlmc0-diamond-vee/verify.py` (`456` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS: EBBING_1104_1034_MDLMC0_DIAMOND_VEE_PASS (elapsed=13.353s)`).
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/ebbing-1104.1034-mdlmc0-diamond-vee/notes/indep_check_check-3.py` (`822` lines) -> `exit 0` (`INDEP_CHECK_3_EBBING_1104_MDLMCO_PASS (7120 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-attack-2.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
