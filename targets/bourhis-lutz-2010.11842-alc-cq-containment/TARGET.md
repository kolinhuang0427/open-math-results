# `bourhis-lutz-2010.11842-alc-cq-containment`

- **source:** Pierre Bourhis, Carsten Lutz, *"Containment in Monadic Disjunctive Datalog, MMSNP, and Expressive Description Logics"*, arXiv:2010.11842 (`cs.LO`/`cs.AI`, *KR 2016*, §Outlook, `kr16.tex` L2469–2477)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-10
- **updated:** 2026-12-31T00:11:30Z
- **identifiers:** `2010.11842`, `Bourhis`, `Lutz`, `Containment in Monadic Disjunctive Datalog`, `(ALC, CQ)`, `OMQ containment`, `NExpTime`, `2NExpTime`

## Verbatim Statement (arXiv:2010.11842, §Outlook, `kr16.tex` L2469–2477)

> "Other open problems concern containment between OMQs. In particular, it would be good to know the complexity of containment in $(\mathcal{ALC}, \text{CQ})$ which must lie between $\mathrm{NExpTime}$ and $2\mathrm{NExpTime}$. Note that our first lower bound crucially relies on *unions* of conjunctive queries to be evailable, and the second one on inverse roles. It is known that adding inverse roles to $\mathcal{ALC}$ tends to increase the complexity of querying-related problems \cite{DBLP:conf/cade/Lutz08}, so the complexity of containment in $(\mathcal{ALC}, \text{CQ})$ might indeed be lower than $2\mathrm{NExpTime}$."

*(In the same paper, Theorem `thm:alcicompl` establishes $2\mathrm{NExpTime}$-completeness for containment of an $(\mathcal{ALC}, \text{UCQ})$-OMQ in a CQ, of an $(\mathcal{ALC}, \text{UCQ})$-OMQ in an $(\mathcal{ALC}, \text{UCQ})$-OMQ, and of an $(\mathcal{ALCI}, \text{CQ})$-OMQ in a CQ; the complexity of containment for $(\mathcal{ALC}, \text{CQ})$ — without unions and without inverse roles — remained open between $\mathrm{NExpTime}$ and $2\mathrm{NExpTime}$.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

- **Theorem 1 (`(\mathcal{ALC}, \mathrm{CQ})` OMQ containment):** **$2\mathrm{NExpTime}$-complete.** The lower bound already holds for containment of an $(\mathcal{ALC}, \mathrm{BAQ})$-OMQ in an $(\mathcal{ALC}, \mathrm{CQ})$-OMQ with identical, negation-free, $\bot$-free $\mathcal{ELU}_\forall$-TBoxes, simultaneously for unrestricted containment ($\subseteq$) and consistent containment ($\subseteq^{\mathbf{c}}$). Modal adjunction ($\exists r^- . C \sqsubseteq D \iff C \sqsubseteq \forall r . D$) conservatively eliminates all positive LHS $\exists (r^- ; r) . C$ occurrences into pure $\mathcal{ALC}$ while the single CQ $q_2$ natively encodes $S = r^- ; r$; the proof also repairs two defects in the `arXiv:2010.11842` appendix (period-3 wrap-around parity on the $2^{2^n} \times 2^{2^n}$ torus and a trivial self-match of `fig:cq` on clean $I_0$).
- **Corollary 1 (FO-/MDLog-/Datalog-rewritability & data complexity):** In $(\mathcal{ALC}, \mathrm{CQ})$, FO-rewritability (equivalently UCQ-rewritability) is **$2\mathrm{NExpTime}$-complete**, deciding $\mathrm{PTime}$ data complexity (query evaluation) is **$2\mathrm{NExpTime}$-complete** assuming $\mathrm{P} \neq \mathrm{NP}$, and MDLog- and Datalog-rewritability are **$2\mathrm{NExpTime}$-hard** (MDLog-rewritability is $2\mathrm{NExpTime}$-complete; the **Datalog-rewritability upper bound remains open**).
- **Corollary 2 (IQ-rewritability):** Deciding whether a unary $(\mathcal{ALC}, \mathrm{CQ})$-OMQ is $(\mathcal{ALC}, \mathrm{IQ})$-rewritable is **$2\mathrm{NExpTime}$-complete** (both unrestricted and consistent IQ-rewritability coincide on the constructed pure-$\mathcal{ELU}_\forall$ TBox $\mathcal{T}^*$).
- **Verification & Audit:** Independent adversarial audit recorded in `AUDIT.md` (`PASS`, 0 blocking defects; all 5 minor non-blocking notes applied in `PROOF.md`, `L163–164` comment updated in `verify.py`). Exact zero-float verifier `verify.py` (`.venv/bin/python -B -W error -u targets/bourhis-lutz-2010.11842-alc-cq-containment/verify.py`) exits `0` (`ALL_CHECKS_PASSED`). Status: `reported` (independent Gate 3 `G3_PASS` in `notes/novelty-g3-watch-3-20261230.md`).

## Gate 1 Novelty Receipt (`2026-12-30T13:36Z`)
- `ls targets/`: no prior target for `2010.11842` (existing `bourhis-1406.7801-linmq-containment` is a different paper).
- `tools/novelty_grep.py "2010.11842"`: 0 hits.
- `tools/isitsolved_watch.py query 2010.11842`: `counts={}`.
- `../open-conjectures/conjectures/`: no match for `2010`, `bourhis`, or `alc`.
- `search_web`: checked `"containment" "ALC, CQ" "2NExpTime" OR "NExpTime"` (2017–2026); found only the *KR 2016* `2NExpTime`-completeness results for $(\mathcal{ALC},\text{UCQ})$ and $(\mathcal{ALCI},\text{CQ})$ and papers on IQ-rewritability (Feier, Kuusisto, Lutz 2019), no closure of $(\mathcal{ALC},\text{CQ})$ containment.
- **Not covered:** `gh api search/code` returned HTTP 403 during initial triage (later checked read-only with 0 hits on `lefttosolve2/open-math-agents` and `suii00/2026-zushi-math-workshop-public`); OpenAlex `filter=cites:` (429 until tomorrow); Semantic Scholar and CrossRef (429 during burst). OpenAlex single-work `W2579756286`: `cited_by_count = 2` (`2023: 1`, `2016: 1`); all 9 OpenCitations OCv2 citers of `10.23638/lmcs-15(2:15)2019` resolved with 0 prior closures.
