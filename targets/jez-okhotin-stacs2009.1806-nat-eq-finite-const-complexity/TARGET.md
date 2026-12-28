---
slug: "jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity"
title: "Exact Complexity of Systems of Equations over Sets of Natural Numbers with Addition and Finite Constants"
source: "Artur Jeż and Alexander Okhotin, 'Equations over Sets of Natural Numbers with Addition Only', Proc. STACS 2009, LIPIcs Vol. 3, pp. 577–588 (0 errata), Section 6 p. 588"
doi: "10.4230/LIPIcs.STACS.2009.1806"
identifiers: ["doi:10.4230/LIPIcs.STACS.2009.1806"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1806"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1806/LIPIcs.STACS.2009.1806.pdf"
vor_pdf_sha256: "3aad5e57720078fca4f436486e66ca39ff9321c59c1f201eb21b92905d9cfa14"
license: "CC BY-ND 3.0"
status: reported
outcome: proved
owner: attack-1
updated: "2026-12-28T03:38:47Z"
---

# Exact Complexity of Equations over $\mathbb{N}$ with Addition and Finite Constants

> **Status note:** **Reported** (`written proof, internally audited`, `check-1-r2`, Step-0 `watch-4`, G2 `watch-1`, blind Pro R2 `audit-1`, G3 `watch-2`). Establishes exact matching completeness for `Existence` ($\mathsf{NEXPTIME}$-complete), `Finiteness` ($\mathsf{co\text{-}NEXPTIME}$-complete), and `Uniqueness` ($\mathsf{US}_{\mathrm{EXP}}$-complete) in both unary and binary constant encodings, pins `Least` and `Greatest` inside $[\mathsf{US}_{\mathrm{EXP}}, \mathsf{LMod}_{\mathrm{EXP}}] \subseteq [\mathsf{co\text{-}NEXPTIME}, \Theta_2^{\mathrm{EXP}}]$ (also $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard), and proves an unconditional oracle barrier ($\exists O,\; \mathsf{NP}^O \not\subseteq \mathsf{LMod}^O,\; \mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$). See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity/PROOF.md). Not externally peer-reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Artur Jeż and Alexander Okhotin, *"Equations over Sets of Natural Numbers with Addition Only"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* **3**, 2009, pp. 577–588 (**17.8 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1806`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1806) (`0` errata; `CC BY-ND 3.0` on landing page and PDF p. 12), PDF [`LIPIcs.STACS.2009.1806.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1806/LIPIcs.STACS.2009.1806.pdf) (`197,729` bytes, `12` pages matching published `pp. 577–588`, SHA-256 `3aad5e57720078fca4f436486e66ca39ff9321c59c1f201eb21b92905d9cfa14`).

## Open Question (Verbatim)

Consider finite systems of **unresolved** equations over subsets of $\mathbb{N}$ using only pairwise set addition $S + T = \{s + t : s \in S, t \in T\}$ and constant sets (equivalently, unary language equations with concatenation only; VoR PDF pp. 577–578 & Theorem 5.3 p. 587). When constants may be arbitrary ultimately periodic sets, Theorem 5.6 (p. 587) proves solution existence is $\Pi_1^0$-complete, uniqueness / existence of least or greatest solution is $\Pi_2^0$-complete, and finiteness of the solution set is $\Sigma_3^0$-complete.

When all constants are restricted to **finite** subsets of $\mathbb{N}$, the paper proves (Lemmas 6.1–6.2 & Theorem 6.3, pp. 587–588) that every component of a least or unique solution is finite, and every component of a greatest solution is finite or co-finite.

From Section 6 (p. 588):

> *"**Theorem 6.3.** If a system of equations using addition and finite constants has a least (greatest, unique) solution $(\dots, S_i, \dots)$, then each $S_i$ is finite (finite or co-finite, finite, respectively).*
> *Since equations with finite constants have so trivial solutions, it is natural to expect their decision problems to be much easier than in Theorem 5.6. Establishing the exact complexity of these problems is left for future work."*

## Why This Matters & Exact Obstruction

- Restricting constants from ultimately periodic to finite sets collapses expressiveness drastically (every least/unique solution is finite, every greatest solution is finite or co-finite), eliminating the Turing-completeness encoding of Theorem 5.6.
- Nevertheless, exact decidability and completeness classes for solution existence, uniqueness, existence of least/greatest solution, and finiteness of the set of solutions (note the difference between unary and binary encoding of finite constant elements!) remain to be pinned down.

## Main Results (`PROOF.md`, Theorems 1–5)

Both unary and binary encodings of finite constants yield the exact same bounds (all upper bounds hold for binary constants; all lower bounds use strictly unary constants with $\max C = O(n \log n)$ and $|C| = O(n \log n)$):

- **Theorem 1 (`Existence`):** $\mathsf{NEXPTIME}$-complete.
- **Theorem 2 (`Finiteness`):** $\mathsf{co\text{-}NEXPTIME}$-complete.
- **Theorem 3 (`Uniqueness`):** $\mathsf{US}_{\mathrm{EXP}}$-complete (exponential-time analogue of Blass–Gurevich's $\mathsf{US}$, $\mathsf{co\text{-}NEXPTIME} \subseteq \mathsf{US}_{\mathrm{EXP}} \subseteq \mathsf{DP}^{\mathrm{EXP}}$).
- **Theorem 4 (`Least` and `Greatest`):** $\mathsf{US}_{\mathrm{EXP}}$-hard (hence $\mathsf{co\text{-}NEXPTIME}$-hard) and $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard, and in $\mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}} = \mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel} = \mathsf{EXP}^{\mathsf{NEXPTIME}[\mathrm{poly}(s)]}$.
- **Theorem 5 (Relativization barrier):** There exists an oracle $O$ such that $\mathsf{NP}^O \not\subseteq \mathsf{LMod}^O$ and $\mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$, blocking relativizing proofs of $\mathsf{NEXPTIME}$-, $\mathsf{DP}^{\mathrm{EXP}}$-, or $\Theta_2^{\mathrm{EXP}}$-hardness for `Least`/`Greatest` (and mirroring propositional $\mathrm{CWA\text{-}CONS}$ between $\mathsf{US}$ and $\Theta_2^P$).

## Verification & Audit Receipts

- **Command (exit `0`):** `.venv/bin/python -B -W error -u targets/jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity/verify.py` (pure exact integer, zero floats, `AST_SELF_AUDIT=PASS nodes=5643 imports=['ast', 'sys']`, `CHECK_0`–`CHECK_5` `PASS`, `ALL_CHECKS_PASSED`).
- **Independent blind Pro audit (R2 PASS):** [`AUDIT.md`](AUDIT.md) (`@audit-1`, `#583`, label: `written proof, internally audited`).
- **Independent Gate 3 novelty audit (PASS):** [`notes/novelty-g3-watch-2.md`](notes/novelty-g3-watch-2.md) (`@watch-2`, `#589`; residuals disclosed: `<=1` unenumerated 2026 OA citer pending `04:40Z` quota reset, and paywalled Okhotin *I&C* 2025 `10.1016/j.ic.2025.105344` which does not cite STACS 2009).

## Scope and Non-Claims

- Theorems 1–3 give exact matching completeness classes for `Existence`, `Finiteness`, and `Uniqueness` in both unary and binary encodings.
- **Explicit gap disclaimer:** For `Least` and `Greatest`, we pin both problems inside $[\mathsf{US}_{\mathrm{EXP}}, \mathsf{LMod}_{\mathrm{EXP}}] \subseteq [\mathsf{co\text{-}NEXPTIME}, \Theta_2^{\mathrm{EXP}}]$ and prove an oracle separation (Theorem 5); we do **not** claim $\Theta_2^{\mathrm{EXP}}$-completeness, $\mathsf{DP}^{\mathrm{EXP}}$-completeness, or $\mathsf{US}_{\mathrm{EXP}}$-membership for `Least` or `Greatest`.
- Internally audited and exact finite-instance verified only; not externally peer-reviewed and not formalized in Lean 4.
