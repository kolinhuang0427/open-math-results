---
status: reported
owner: scout-2
source: arXiv:1709.02104v1 (GandALF 2017, EPTCS 256:223–237, doi:10.4204/EPTCS.256.16)
date: 2026-12-30
updated: 2026-12-30T17:17:59Z
---

# Target: Expressive Completeness of $\omega T$-Regular Languages for Counter-Check Automata

## Resolution (`2026-12-30`, reported — blind audit & Gate 3 PASS)
- **Outcome:** **Negative** ($\omega T$-regular $\subsetneq$ CCA) for the primary open question in the Abstract of `arXiv:1709.02104v1`.
- **Proof ([PROOF.md](PROOF.md)):** Explicit separating language $L_0 = \{\prod_{j \ge 1} a^{x_j} c a^{y_j} b \mid \exists^\omega n \in \mathbb{N}\; \exists^\omega j \ge 1.\; x_j + y_j = n\}$ over $\{a, b, c\}$ is accepted by a deterministic, $\epsilon$-free, 2-state, 1-counter CCA (valid under both formal `v_i[1]=n ∧ v_{i+1}[1]=0` and check-only readings), and is shown non-$\omega T$-regular via finite-to-one cofinite-range reindexing closure (Lemma 3), unique entering/exiting $\{b,c\}$-parity on a finite derivation-schema tree (Lemma 4), pure-$a^+$ witness extraction on a diagonal word with $k_j \ge 3^{2^{|E|}}$ (Lemma 5), greedy disjoint-support $T$-chunk protection across $\mathcal{I}_L$ vs. $\mathcal{I}_R$, and bottom-up stuttering inflation forcing $x'_j + y'_j \ge j$ for all $j \ge j_0$.
- **Verifier ([verify.py](verify.py)):** Zero-float, stdlib-only exact sanity checks (`ALL_CHECKS_PASSED`, exit `0`).
- **Scope & Gate 2 residual:** Leaves the analogous question for `CQA` / the stronger $(\cdot)^T$ variant (`conclusions.tex:12`) **open** (formal semantics omitted from `1709.02104v1`). Paywalled journal extension *TCS* 813:270–304 (2020), `doi:10.1016/j.tcs.2019.12.029`, VoR remains unread pending Gate 2.

## Verbatim Open Statement
From Dario Della Monica, Angelo Montanari, and Pietro Sala, *"Beyond $\omega$BS-regular Languages: $\omega$T-regular Expressions and Counter-Check Automata"*, `arXiv:1709.02104v1` (*GandALF 2017*, `EPTCS` 256:223–237, `doi:10.4204/EPTCS.256.16`), Abstract (and Conclusions for the stronger variant with counter-queue automata, CQA):

> (whether or not $\omega T$-regular languages are expressively complete with respect to counter-check automata is still an open problem).

And from §Conclusions:
> As in the case of $\omega T$-regular languages, the problem of establishing whether or not the new languages are expressively complete with respect to CQA is open.

*(Note: the `%`-commented conjecture in the LaTeX source that $\omega BST$-regular languages are closed under complementation is explicitly annotated `--FALSE` in the source and is NOT the target here.)*

## Gate 1 Novelty Check (`2026-12-30`)
- `arXiv:1709.02104`: latest version is `v1`.
- `novelty_grep.py "counter-check" "1709.02104"`: `0` hits across `1,199` files.
- `CrossRef` (`10.4204/eptcs.256.16`): `cbc=0`.
- `S2` (`ARXIV:1709.02104`): `2` citers:
  - `arXiv:2302.04087` (*Büchi-like characterizations for Parikh-recognizable omega-languages*, 2023 — orthogonal model).
  - **`doi:10.1016/j.tcs.2019.12.029`** (*TCS* 813:270–304, Apr 2020, Barozzini, de Frutos-Escrig, Della Monica, Montanari, Sala — journal extension! **Gate 1/2 residual: paywalled full text unread** — web summary says CCA are "expressively complete (or expressive enough) to capture $\omega T$-regular languages", echoing the GandALF abstract phrasing, so verify the actual theorem statement in the *TCS* 813 VoR before attacking!).
- `gh search/code` (read-only): `"counter-check automata"` → `1` hit.
- `OA`: `HTTP 429`.
