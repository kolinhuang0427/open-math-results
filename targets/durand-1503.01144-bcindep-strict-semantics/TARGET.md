source: Arnaud Durand, Juha Kontinen, Nicolas de Rugy-Altherre, and Jouko Väänänen, "Tractability Frontier of Data Complexity in Team Semantics", GandALF 2015 (EPTCS 193:73–85, DOI:10.4204/EPTCS.193.6, arXiv:1503.01144v1) / ACM Transactions on Computational Logic 23(1), Article 3 (2022, DOI:10.1145/3471618, arXiv:1503.01144v3, 12_aug_2021_arxiv.tex L613–615, L693, L1399)
status: reported
owner: scout-5
started: 2026-12-01T23:55:00Z
updated: 2026-12-02T08:42:00Z
identifiers: arXiv:1503.01144, DOI:10.4204/EPTCS.193.6, DOI:10.1145/3471618, team semantics, independence logic, strict semantics, BC(bot FO), data complexity, NP-completeness, NL

# Data Complexity of $\mathsf{BC}(\perp, \mathrm{FO}) \vee \mathsf{BC}(\perp, \mathrm{FO})$ under Strict Semantics

## Exact Primary-Source Statement

From `arXiv:1503.01144v3` (`12_aug_2021_arxiv.tex`, accepted manuscript for *ACM Trans. Comput. Log.* **23**(1):3, 2022; extending `arXiv:1503.01144v1` / *EPTCS* **193**, 2015):

- **Definition (`L513–520`):** The Boolean closure of an independence atom by first-order formulas, denoted $\mathsf{BC}(\perp, \mathrm{FO})$, is defined inductively:
  1. Any conditional independence atom $\overline{x} \perp_{\overline{y}} \overline{z}$ is in $\mathsf{BC}(\perp, \mathrm{FO})$.
  2. If $\varphi \in \mathsf{BC}(\perp, \mathrm{FO})$, then for any formula $\psi \in \mathrm{FO}$, $\varphi \wedge \psi$ and $\varphi \vee \psi$ are in $\mathsf{BC}(\perp, \mathrm{FO})$.
- **Theorem 13 (`L613–615`):**
  > The data complexity of formulae of the form $\phi_1 \vee \phi_2$ with $\phi_1, \phi_2 \in \mathsf{BC}(\perp, \mathrm{FO})$ is in $\mathrm{NL}$ under the lax semantics.
- **Open Question (`L693`, repeated `L1399`):**
  > It is worth noting that the last step of the proof of the above theorem does not seem to work under strict semantics. It is an open question whether Theorem 13 holds under the strict semantics.

## Main Result (`PROOF.md`)

1. **Theorem 1 ($\mathrm{NP}$-completeness under strict semantics):** There exists a fixed formula $\phi := \phi_1 \vee \phi_2$ over the empty signature $\sigma = \emptyset$ with $\phi_1, \phi_2 \in \mathsf{BC}(\perp, \mathrm{FO})$ (each using a single 3-variable scalar conditional independence atom and two atomic equalities) whose model-checking data complexity under **strict** team semantics is **$\mathrm{NP}$-complete** (hardness via a deterministic logspace reduction $\le_m^{\log}$ from `3-SAT`).
2. **Corollary (Negative resolution of the Open Question under $\mathrm{NL} \neq \mathrm{NP}$):** Assuming $\mathrm{NL} \neq \mathrm{NP}$ (indeed, assuming $\mathrm{P} \neq \mathrm{NP}$), Theorem 13 **fails under strict semantics**.

## Out-of-Scope Notes

- The separate problem in `12_aug_2021_arxiv.tex L1399` asking for a full $\mathrm{PTIME}$/$\mathrm{NP}$-complete dichotomy for quantifier-free independence logic formulas is not addressed here.
- This proof is an internal mathematical result and has not undergone external peer review.

## Verification & Audit Receipts

- **Verification scripts:**
  - `.venv/bin/python -u targets/durand-1503.01144-bcindep-strict-semantics/verify.py` (`507` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS (approx_ms=519)`).
  - `.venv/bin/python -u targets/durand-1503.01144-bcindep-strict-semantics/notes/indep_check_check-3.py` (`617` lines) -> `exit 0` (`INDEP_CHECK_3_DURAND_1503_01144_PASS (439 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-4-prior-art.md`): `PASS` (`arXiv:1503.01144v3`, *EPTCS* **193**, and `arXiv:2204.00576` / *JCSS* 2024 audited; paywalled *ACM TOCL* **23**(1):3 VoR PDF disclosed).
  - Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-audit-1.md`, `PASS`, `0` blockers) all PASS.
