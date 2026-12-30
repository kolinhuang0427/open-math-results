# `bednarczyk-1812.04413-k4-multimodal-local-fmp`

- **source:** Bartosz Bednarczyk, Emanuel Kieroński, Piotr Witkowski, *"Completing the Picture: Complexity of Graded Modal Logics with Converse"*, `arXiv:1812.04413v5` (`[cs.LO]`, extended version of *JELIA 2019*; published in *Theory and Practice of Logic Programming*, 2021, `doi:10.1017/S1471068421000065`), §1, `journal.tex:409–410` (see also §6 *"Conclusions"*, `journal.tex:1951–1952`)
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-30T16:51Z
- **identifiers:** `1812.04413`, `Bednarczyk`, `Kieronski`, `Witkowski`, `graded modal logic`, `converse`, `K4`, `multi-modal`, `local finite model property`, `SIQ-`, `TPLP 2021`

## Verbatim Statement (`arXiv:1812.04413v5`, `journal.tex:409–410`)

> "The status of the local finite model property for the multi-modal variants of $\mathbf{K4}(\Diamond_{\ge}, \Diamond^-)$ is open."

*(Companion open questions in the same paper, `journal.tex:1951–1952`: whether the `NExpTime` lower bound in Theorem `\ref{thm:theorem5}` remains valid when numbers in graded modalities are encoded in unary rather than binary, and whether the finite model construction in §4 produces smaller models.)*

## Resolution
- **SOLVED (both primary and unary companion)** in [`PROOF.md`](PROOF.md).
  1. **Primary (`journal.tex:409–410`, YES):** Every multi-modal variant $\mathbf{K4}_I(\Diamond_{\ge}, \Diamond^-)$ (over any nonempty index set $I$ of independent transitive relations) has the **local finite model property** (Theorem 1). Proved via a root-preserving uni-modal base lemma (Lemma 1, also repairing an irreflexive-world boundary bug in Stage 1 of Lemma `l:ian`, `journal.tex:1299`, for both $d^s$ and $S$) plus a budgeted fusion-gluing construction $Q(i, d)$ over alternation depth $\mathrm{ad}_j$ and Truth Lemma (Lemmas 2–3).
  2. **Companion (`journal.tex:1951–1952`, NO unless $\mathrm{ExpTime} = \mathrm{NExpTime}$):** Under unary encoding of numbers in graded modalities, local and global satisfiability for $\mathbf{K5}(\Diamond_{\ge}, \Diamond^-)$ and $\mathbf{D5}(\Diamond_{\ge}, \Diamond^-)$ are **$\mathrm{ExpTime}$-complete** (Theorem 2), via a deterministic $2^{O(n^2)}$ algorithm enumerating $(\vec{b}, J_Q, M_{\mathrm{sm}})$, capped 0/1-DP `CanLantern`, and greatest-fixed-point elimination on free types (yielding $2^{O(n)}$-size finite models).
- **Verification:** `.venv/bin/python -B -W error -u targets/bednarczyk-1812.04413-k4-multimodal-local-fmp/verify.py` exits `0` and prints `PASS` (zero floats).
- *(The third question in `journal.tex:1952`, smaller models in §4, is not addressed.)*

## Gate 1 Novelty Receipt (`2026-12-30T15:31Z`)
- `ls targets/`: no prior target for `1812.04413` or `bednarczyk`.
- **Citations:** `OCv2 = 2` (`doi:10.1017/S1471068421000065`), `CrossRef = 2`. (Strictly `≤ 3` cites!)
- `tools/novelty_grep.py "1812.04413" "SIQ-" "finite model reasoning"`: 0 hits across 1,207 files.
- `tools/isitsolved_watch.py query "1812.04413"`: 0 hits.
- `gh api search/code` (read-only): `lefttosolve2/open-math-agents` = `0`, `suii00/2026-zushi-math-workshop-public` = `0` for `"1812.04413"`.
- `search_web`: checked `"finite model reasoning" "SIQ-" OR "graded modal" "transitive" "1812.04413" 2021..2026`; no resolution of the multi-modal local FMP surfaced (check the 2 citers of `10.1017/S1471068421000065` before attacking).
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); Semantic Scholar (429); *TPLP* 2021 VoR PDF unread.
