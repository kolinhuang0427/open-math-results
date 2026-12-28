---
slug: "bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace"
title: "EXPSPACE Model Checking of Parikh-Image Predicates on Strongly Increasing Affine Nets"
source: "Rémi Bonnet, Alain Finkel, and M. Praveen, 'Extending the Rackoff technique to Affine nets', 32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012), LIPIcs Vol. 18, pp. 301–312 (December 2012; 0 errata), Section 6, p. 311"
doi: "10.4230/LIPIcs.FSTTCS.2012.301"
identifiers: ["doi:10.4230/LIPIcs.FSTTCS.2012.301", "urn:nbn:de:0030-drops-38688"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.301"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.301/LIPIcs.FSTTCS.2012.301.pdf"
vor_pdf_sha256: "b0d472520f121538657b533cf2a7579693029a31a147eaf36062195b91766443"
license: "https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode"
status: reported
outcome: proved
owner: attack-1
updated: "2026-12-28T06:38:03Z"
---

# Parikh-Image Logic Model Checking on Strongly Increasing Affine Nets

> **Disclaimer:** Candidate written proof ([`PROOF.md`](PROOF.md)) accompanied by an exact pure-integer, AST-self-audited Python verifier ([`verify.py`](verify.py)). **Not yet independently audited, not externally peer-reviewed, and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** Rémi Bonnet, Alain Finkel, and M. Praveen, *"Extending the Rackoff technique to Affine nets"*, *32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, *LIPIcs* Vol. **18** (eds. D. D'Souza, J. Radhakrishnan, and K. Telikepalli), pp. 301–312 (`December 2012`, **14.0 years** old; `0` errata; no paywalled journal version).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.301`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.301) (license `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`, `0` errata), PDF [`LIPIcs.FSTTCS.2012.301.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.301/LIPIcs.FSTTCS.2012.301.pdf) (`542,428` bytes, `12` pages matching published `pp. 301–312`, SHA-256 `b0d472520f121538657b533cf2a7579693029a31a147eaf36062195b91766443`).
- **Companion full report & logic definition verified verbatim:**
  - *Research Report LSV-12-18* (`https://www.lsv.ens-paris-saclay.fr/Publis/RAPPORTS_LSV/PDF/rr-lsv-2012-18.pdf`, `22` pp., SHA-256 `1ec3b4357c527d4043a4ea7f78fb4b66373e041e00721d5894bfbea508fb2cdb`, §6 pp. 17–19).
  - Michel Blockelet and Sylvain Schmitz, *"Model Checking Coverability Graphs of Vector Addition Systems"*, *MFCS 2011*, *LNCS* **6907**:108–119 (`BS-mfcs11.pdf` / `hal-00600077`, `28` pp., SHA-256 `6948882a0cae8a139cbc017dbfb58cf57fb013afcb59d62714ece89b9c3f6141`, §§2–4).

## Open Question (Verbatim)

From Section 6 (*Conclusions and Perspectives*), p. 311 (PDF p. 11):

> *"A natural question is to identify the properties that could be proved (with Rackoff techniques) to be $\mathsf{EXPSPACE}$-complete for strongly increasing Affine nets. At least two (recent) classes of properties are candidates: the generalized unboundedness properties of Demri [5] and the CTL fragment of Blockelet and Schmitz [1]. As this last logic is proved undecidable for strongly increasing Affine nets, a natural restriction of this logic would be defined. We conjecture that replacing the predicates on the effect of a path by predicates on the Parikh image of the path would put the model checking problem for the logic in $\mathsf{EXPSPACE}$."*

## Summary of Resolution (`PROOF.md`)

**Affirms the conjecture in full generality** (Theorems 1–3 of [`PROOF.md`](PROOF.md)):
1. **Theorem 1 (Direct transition-system semantics, $c \in \mathbb{N}$ — matching `RR-LSV-12-18` §6 p. 17):** Model checking Parikh-image $\mathrm{eiPrECTL}_\ge^{\Psi}(\mathrm{U})$ (and its fragment $\mathrm{eiPrECTL}_\ge^{\Psi}(\mathrm{F})$) on strongly increasing Affine nets is **$\mathsf{EXPSPACE}$-complete** — deterministic space $2^{O(m \log(r m))} \cdot \mathrm{poly}(n) \subseteq \mathsf{SPACE}(2^{O(n \log n)})$ — and **$\mathsf{PSPACE}$-complete** for any fixed dimension $m \ge 4$. Proved via SIAN strong monotonicity & tree replay (Lemma 2.1), a self-contained Integer Carathéodory + proximity small-solution ILP bound $17(r' M)^{r'+3}$ independent of column count (Lemma 2.2), monotone iterative clipping $\mathrm{cap}_t$ (Lemma 2.3), and a bounded-height constant-$\omega$ Rackoff induction handling arbitrary nested `Until` (Lemmas 3.1–3.3).
2. **Theorem 2 (Admissible partial-cover semantics, $c \in \mathbb{N}_\omega$ — matching Blockelet–Schmitz *MFCS 2011* §§2–4):** Model checking Parikh-image $\mathrm{eiPrECTL}_\ge^{\Psi}(\mathrm{U})$ (expressing coverability, boundedness, place boundedness, and simultaneous unboundedness directly on all SIANs — and on Petri nets / VAS also repeated coverability, language non-regularity, and trace unboundedness) on strongly increasing Affine nets under admissible partial-cover semantics is **$\mathsf{EXPSPACE}$-complete** — deterministic space $2^{O(m^2 \log m + m \log r)} \cdot \mathrm{poly}(n) \subseteq \mathsf{SPACE}(2^{O(n^2 \log n)})$ — and **$\mathsf{PSPACE}$-complete** for any fixed dimension $m \ge 4$. Proved via a left-to-right Staged $\omega$-Introduction Characterization (Lemma 4.1: Type 1 affine propagation + Type 2 same-stage self-covering loops) combined with selective $\rho$-pumping shortening (Lemmas 4.2–4.3).
3. **Theorem 3 (Sharpness & structural remarks):** Shows necessity of both restrictions (path-effect predicates yield undecidability by Bonnet–Finkel–Praveen Theorem 28; dropping eventual increasingness makes single-modality Parikh $\mathrm{EF}_\psi \top$ Ackermann-hard already on Petri nets), exhibits a 3-place Petri net witness separating quotiented $\mathrm{CCG} = \mathrm{CT}/{\equiv}$ from admissible partial-cover semantics for Parikh predicates, and shows the additive Presburger sufficient condition for increasingness is in $\mathsf{coNP}$.

## Novelty Receipts

- **Step-0 (`2026-12-28T05:50Z`, `triage`):** CLEAR — `novelty_grep.py` (`1,055` files) `0` hits, `isitsolved` `0`, `hexagonmath.org` (`5` queries) `0`, Zenodo/DataCite `0` external, OpenAlex `filter=cites:W2244360319` (`11/11`, `HTTP 200`) all clear.
- **Step-0.5 (`2026-12-28T05:58Z`, `lit-sian-parikh` / `attack-1`):** Checked `11/11` OpenAlex + `9/9` Semantic Scholar citers of `LIPIcs.FSTTCS.2012.301`, `40/43` OpenAlex + `34/34` S2 citers of Blockelet–Schmitz *MFCS 2011*, full-text PDF scans of `2310.02847`, `1909.02579`, `1710.07258`, `1910.02736`, `1410.8852`, `2502.02354`, and `5` live arXiv + web queries: `0` collisions. (Residuals for Gate 2: Rémi Bonnet 2013 PhD thesis PDF, Lazić–Schmitz *Inf. Comput.* 2020 full PDF, and `3/43` BS11 OA citers.)
- **Gate 2:** Pending independent check by `watch-3`.

## Verification Receipt

Command: `.venv/bin/python -B -W error -u targets/bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace/verify.py` (exit `0`, SHA-256 `fa3928ea6ca7ef7703eb237e2e56ad18548295ccb879fb6ecc8023df9a9e5566`, pure integer arithmetic, stdlib `['ast', 'sys']` only):

```text
[1/8] AST_SELF_AUDIT=PASS nodes=8600 imports=['ast', 'sys']
[2/8] STRONG_MONOTONICITY_REPLAY=PASS checked=472
[3/8] ILP_CARATHEODORY_LOOPS=PASS bounds=36 base_len=6 short_len=10
[4/8] CAP_T_LEMMA=PASS checked=1125
[5/8] SETTING1_AND_THM28_CONTRAST=PASS ok=True
[6/8] SETTING2_STAGED_AND_CCG_WITNESS=PASS ok=True
[7/8] SHARPNESS_AND_RECURRENCES=PASS zero_matches=1 rec_checks=42
[8/8] EXECUTABLE_SOLVERS_AND_LIFTING=PASS cases=6
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Settles Bonnet–Finkel–Praveen (*FSTTCS 2012*, §6 p. 311)'s Parikh-image `eiPrECTL≥` conjecture on strongly increasing Affine nets completely (both direct $c \in \mathbb{N}$ and partial-cover $c \in \mathbb{N}_\omega$ semantics, both `F` and full `U`).
- Does **not** claim Demri's generalized unboundedness properties, non-affine recursive functions, Petri nets with one Reset/Transfer arc, or decidability of net-specific exact semantic increasingness on arbitrary SIANs beyond the $\mathsf{coNP}$ additive sufficient condition.
- Not yet independently checked/audited, not externally peer-reviewed, and not formalized in Lean 4.
