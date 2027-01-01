---
title: "Complexity of MTL and TPTL^1 Model Checking over Deterministic One-Counter Machines (P vs PSPACE)"
source: "Shiguang Feng, Markus Lohrey, and Karin Quaas, Path Checking for MTL and TPTL over Data Words, Logical Methods in Computer Science 13(3:19), pp. 1-34, 2017 (arXiv:1412.3644 submitted Dec 2014), Section 7 (Summary and Open Problems), VoR PDF p. 31 (submission.tex line 2471; MCTL companion in lines 2473-2484)"
status: reported
owner: scout-1
updated: "2027-01-01T21:52:54Z"
identifiers: ["doi:10.23638/LMCS-13(3:19)2017", "arXiv:1412.3644", "lmcs:2044"]
doi: "10.23638/LMCS-13(3:19)2017"
vor_url: "https://lmcs.episciences.org/2044"
vor_pdf_url: "https://lmcs.episciences.org/2044/pdf"
vor_pdf_sha256: "84d8ce99c16848c8d595b3ffc93bacfec6bc6191f22e35f55873293950fdb477"
license: "CC BY-ND 4.0 (https://creativecommons.org/licenses/by-nd/4.0/, verified VoR PDF p. 1 & p. 34; arXiv non-exclusive distribution license 1.0 on arXiv)"
published: "2017-09-04"
area: "Temporal logic / real-time verification / model checking / complexity"
problem_type: "Complexity classification (P vs PSPACE-complete for MTL and TPTL^1 over DOCMs)"
---

# Complexity of $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ Model Checking over Deterministic One-Counter Machines

## Exact Statement (Verbatim)

Source: Shiguang Feng, Markus Lohrey, and Karin Quaas, *Path Checking for MTL and TPTL over Data Words*, *Logical Methods in Computer Science* **13**(3:19), pp. 1–34, 2017 (`doi:10.23638/LMCS-13(3:19)2017`, `lmcs:2044`, `arXiv:1412.3644`, submitted `2014-12-11`, published `2017-09-04`; VoR PDF `439,005` B, SHA-256 `84d8ce99c16848c8d595b3ffc93bacfec6bc6191f22e35f55873293950fdb477`).

Definition (`submission.tex`, DOCM definition):

> A *deterministic one-counter machine* $\mathcal{A} = (Q, q_0, E)$, briefly DOCM, is an OCM such that for every configuration $(q, c)$ with $(q_0, 0) \to^* (q, c)$ there is *at most one* configuration $(q', c')$ such that $(q, c) \to (q', c')$. This implies that $\mathcal{A}$ has a unique (finite or infinite) computation, which we denote by $\mathrm{comp}(\mathcal{A})$, and which we view as a data word as explained above.

Open problems (Section 7, *Summary and Open Problems*, VoR PDF p. 31; `submission.tex`, line 2471 for MTL/TPTL$^1$, companion MCTL in lines 2473–2484, verbatim):

> "We leave open the precise complexity of the model-checking problem for $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ over DOCMs. Model checking $\mathrm{MTL}$ over data words that are represented by SLPs is $\mathsf{PSPACE}$-complete (and this even holds for $\mathrm{LTL}$, see [24]), but the SLPs that result from DOCMs have a very simple form (see the proof of Lemma 6.2). This may be helpful in proving a polynomial time upper bound."

*(Reference `[24]` is Markey & Schnoebelen, CONCUR 2003; the paper's reference to `Lemma 6.2` on VoR PDF p. 31 is an author typo for **Lemma 6.3**, VoR PDF p. 29, which treats binary-encoded DOCMs via SLPs. Companion open question directly below in lines 2473–2484: whether tree checking for the monotonic branching-time variant $\mathrm{MCTL}$ belongs to $\mathrm{AC}^2(\mathrm{LogDCFL})$, matching Kuhtz's bound for $\mathrm{CTL}$.)*

## Prior-Work & Novelty Receipt (`2027-01-01T09:42Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `arXiv:1412.3644`, `"MCTL"`, or `"DOCM"` across prior screened records, index/results logs, or external watchlists (distinct from unrelated team-CTL work).
- **OpenCitations v2 (`doi:10.23638/LMCS-13(3:19)2017`):** `0` citers.
- **Web search:** Checked `"DOCM" "MTL" "TPTL" "model checking"` and `"MCTL" "AC^2(LogDCFL)"`; only `arXiv:1412.3644` itself surfaced (note: one broader search timed out with no summary; verify `arXiv:1412.3644` *LMCS* / *ICALP* / Lohrey–Quaas follow-ups in follow-up review).

## Initial Tractability Note

- **Verdict:** **`HIGH_SIGNAL`**
- Super clean, concrete `12`-year-old (arXiv Dec 2014) algorithmic-verification complexity question (`0` OCv2 citers, zero famous complexity barriers!).
- **Immediate structural handle:** A DOCM's unique computation $\mathrm{comp}(\mathcal{A})$ is either ultimately periodic (with counter varying linearly by a fixed drift $\Delta$ per cycle) or hits zero and loops — i.e., its SLP representation from Lemma 6.3 consists of simple repeated arithmetic progressions `(q_i, c_0 + t * Δ)`! Check first: (a) **for unary-encoded $\mathrm{add}(a)$ and $\mathrm{MTL}$** (where `P`-completeness of path-checking holds on explicit words), whether the periodic counter values let you solve bottom-up subformula truth sets as **eventually periodic subsets of $\mathbb{N}$** (or finite unions of arithmetic progressions of polynomial period!) in polynomial time, OR (b) whether **binary-encoded $\mathrm{add}(a)$** or $\mathrm{TPTL}^1$ already encodes $\mathsf{PSPACE}$-hard subset-sum / modular-period / quantified-Boolean-formula evaluations via coprime cycle lengths!

## Resolution Status

- **Outcome:** **$\mathsf{PSPACE}$-complete** for both $\mathrm{MTL}$ and $\mathrm{TPTL}^1$ over binary-encoded DOCMs (both infinite and finite computations, both unary- and binary-encoded formula constants), with hardness already holding for the $\mathsf{X}$-free zero-equality fragments $\mathrm{MTL}_{=0}$ and $\mathrm{TPTL}^1_{=0} = \mathrm{FreezeLTL}^1$ via a logspace reduction from Quantified Subset Sum (`QSS`). (The companion branching-time $\mathrm{MCTL}$ tree-checking question in `submission.tex` lines 2473–2484 is separate and out of scope.)
- **Proof:** [PROOF.md](PROOF.md)
- **Standalone verifier:** [verify.py](verify.py) (SHA-256 prefix `89b77c8e`, `8668` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-01`, `status: reported`):** blind Pro Pass-2 `audit-4` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 1 cosmetic nit), fresh independent Gate 3 `watch-3` `G3_PASS` ([notes/novelty-g3-watch-3-20270101.md](notes/novelty-g3-watch-3-20270101.md), `2027-01-01T21:50:54Z`), `verify.py` SHA-256 `89b77c8ed1b0ed4d1cfee8f6e8a0b3efdc1f119c84413fd8e7e1e1dfe5873a63` (`8668` AST nodes, `1087` lines, `RC=0`).
