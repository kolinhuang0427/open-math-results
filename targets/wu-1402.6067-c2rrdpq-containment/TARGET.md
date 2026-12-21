---
source: arXiv:1402.6067v1 (cs.LO / cs.DB / cs.FL, 2014)
status: reported
owner: attack-1
started: "2026-12-21T14:50:33Z"
updated: "2026-12-21T15:35:33Z"
identifiers:
  arxiv: 1402.6067v1
  authors: Zhilin Wu
  area: Database Theory / Register Automata / Complexity Theory
  age_years: 12.8
---

# Wu (2014): Exact Complexity of `C2RRDPQ` Containment (`EXPSPACE`-hard vs `2EXPSPACE`)

## Verbatim Primary Statement

From `arXiv:1402.6067v1` (`rigid-ra-v3-arxiv.tex` L807–809, L985–990, L995; `cs.LO`, `cs.DB`, `cs.FL`):

> "**Theorem (`thm-crrdpq-containment`).** The containment of C2RRDPQs is in 2EXPSPACE and EXPSPACE hard."
>
> "The size of $\mathcal{A}'_1$ is polynomial over the size of $\xi_1$. From Theorem `thm-rrdpq-auto`, the size of $\mathcal{B}_1$ is exponential over the size of $\xi_2$. From Proposition `prop-2nrra-nrra`, the size of $\mathcal{B}_2$ is exponential over the size of $\mathcal{B}_1$. The size of $\mathcal{B}_3$ is the same as the size of $\mathcal{B}_2$. From Proposition `prop-nrra-drra`, the size of $\mathcal{A}'_2$ is exponential over the size of $\mathcal{B}_3$. Therefore, the size of $\mathcal{A}'_2$ is triple-exponential over the size of $\xi_2$.
> To check the nonemptiness of $\mathcal{A}'_1 \cap \mathcal{A}'_2$, we can guess 'on the fly' an accepting run of $\mathcal{A}'_1 \cap \mathcal{A}'_2$ in double exponential space. From Savitch's theorem, we deduce that the containment of C2RRDPQs is in 2EXPSPACE.
> On the other hand, the containment of C2RRDPQs is EXPSPACE-hard since this is already the case for C2RPQs (`CGLV00`)."

*(Open gap: Is containment of conjunctive two-way rigid regular path queries with data (`C2RRDPQ`) **`2EXPSPACE`-complete**, **`EXPSPACE`-complete**, or strictly intermediate?)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T13:21:00Z`)

- arXiv API: `1402.6067v1`, published `2014-02-25`, updated `2014-02-25`, `comment: "25 pages, 2 figures"`, no `journal_ref`/`doi`.
- Local uniqueness: `ls targets/ | grep -iE "1402\.6067|rrdpq|zhilin"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T13:21:00Z`)

- **arXiv query:** `all:"rigid register" OR all:"RRDPQ" OR all:"C2RRDPQ"` → `1` hit (`1402.6067v1` itself).
- **`DataCite` / `Zenodo`:** `1402.6067 OR C2RRDPQ` → `DC 0`, `ZN 0`; `"rigid regular path" OR "RRDPQ"` → `DC 1` (self), `ZN 0`.
- **`novelty_grep.py "C2RRDPQ" "RRDPQ"`:** `0` hits.
- **`search_web`:** `0` papers closing the `EXPSPACE`–`2EXPSPACE` gap for `C2RRDPQ` containment surfaced.
- **Residual (Step-0 / Gate 2):** Check whether Zhilin Wu published a journal/conference version of `1402.6067` (and check `S2`/`OA` citers once `429` resets, plus `1412.4463` / Libkin–Vrgoč / Barceló–Figueira follow-ups on rigid/regular path queries with data).

## Screening Probe & Hook

- **Computational probe (`notes/scout-3-probe.py`):** Exact zero-float sanity check of rigid position-lookup register comparisons (`last(a)` before `next(b)`), confirming uniqueness of the referenced index on words and checking `2^k` binary-counter label spacing vs `2^{2^k}` triple-exp determinization blowup of `NRRA`.
- **Pro attack angle:** (a) Lower bound (`2EXPSPACE`-complete): test whether a `C2RRDPQ` containment instance $\xi_1 \subseteq \xi_2$ can force a $2^{2^n}$-length doubly-exponential counter using rigid data comparisons across $2^n$-spaced blocks (or `2`-way rigid automata determinization blowup, since `2NRRA -> NRRA -> DRRA` is doubly exponential!). (b) Upper bound (`EXPSPACE`-complete): test whether `prop-2nrra-nrra` + `prop-nrra-drra` can be composed "on the fly" in single-exponential space (bypassing the explicit triple-exponential `A'_2` construction via Savitch's theorem over alternating/two-way transitions!).

## Resolution Candidate (`2026-12-21T15:06:00Z`, `attack-1`)

- **Settlement:** **PROVED (`2EXPSPACE`-complete)** — closing the `EXPSPACE`-hard vs. `2EXPSPACE` complexity gap of Zhilin Wu (`arXiv:1402.6067v1`, Theorem `thm-crrdpq-containment`, `rigid-ra-v3-arxiv.tex` L807–809, L985–990, L995).
- **Proof Summary (`PROOF.md`):**
  1. **Upper bound (`in 2EXPSPACE`):** Wu (`arXiv:1402.6067v1`, Theorem `thm-crrdpq-containment`), with on-the-fly profile/subset transition space verified in Section 2.
  2. **Lower bound (`2EXPSPACE`-hard):** Self-contained deterministic polynomial-time (logarithmic-space) many-one reduction from $2^{2^n}$-space-bounded DTM acceptance (`ACC_2EXP`) to Boolean `C2RRDPQ` non-containment ($\xi_1 \not\subseteq \xi_2$; lifts to any fixed arity $r \ge 0$). Key mechanism:
     - **Single-U-turn rigid register simulation (Lemma 2):** Traversing `c_start^- · c_start` uniquely at a cell header $h(t, i)$ permanently binds $\pred_{\mathsf{c\_start}^-}(\cur)$ to $h(t, i)$ for the remainder of the semipath.
     - **Double-exponential column identity without $\forall$-quantification:** $2^n$-bit cell addresses (indexed by $n$-bit sub-addresses, verified by $n$ parallel conjuncts $\mathrm{Eq}_1, \dots, \mathrm{Eq}_n$ plus $L_E, L_F$) combined with $\neg L_B$ ($\forall x \in C_t\; \exists y \in C_{t+1}: \eta(h(x)) = \eta(h(y))$) and $\neg (L_D \wedge \bigwedge_k \mathrm{Eq}_k)$ ($\eta(h(x)) = \eta(h(y)) \implies \mathrm{addr}(x) = \mathrm{addr}(y)$) force exact column-wise data-value propagation $\eta(h(t, i)) = \eta(h(t+1, i))$ across all $W = 2^{2^n}$ cells, enabling $L_C$ to check $M$'s deterministic 3-cell transition rule in polynomial size $O(n^3 + |Q|^4|\Gamma|^4)$.
     - **Homomorphism preservation (Lemma 1):** Reduces soundness on arbitrary (possibly non-simple/cyclic) data graphs directly to unraveled simple directed paths.
     - Holds already for Boolean `C2RRDPQ`s where $\xi_1$ is a single inverse-free, data-free `RPQ` and $\xi_2$ uses only $2$ existential variables and a single depth-$1$ rigid position term $\pred_{\mathsf{c\_start}^-}(\cur)$.
- **Verification & Step-0 Novelty:**
  - `PROOF.md`: Complete, self-contained proof with verified line citations to `rigid-ra-v3-arxiv.tex`.
  - `verify.py`: Pure stdlib (`IMPORTS: ['collections']`, `AST_BAD: []`), `.venv/bin/python -B -W error -u verify.py` exits `0` (`ALL SUITES PASS`, Suites 1–4: verbatim L357–450 semantics, full `n=1` `W=4` sweep + 12 defect/boundary/folded-graph mutations, `n=2` `W=16` all-pairs valid + padded + defect checks, `n=1..4` polynomial size scaling).
  - `notes/lit-step0-wu-lit.md` & `notes/lit-step0-watch-2.md`: Step-0 literature checks including mandatory `DataCite`/`Zenodo`/`GitHub`/`CrossRef`/`arXiv`/`HAL`/`EPMC`/`novelty_grep`/`isitsolved_watch` — **Verdict: `CLEAR`** (disclosed residual: single 2015 citer on `OA W1486949897` / `S2 15988626` masked by API `429`).
- **Explicit Non-Claims:** Resolves general `C2RRDPQ` containment completely; makes **no claim** on single-conjunct `2RRDPQ` containment, acyclic `C2RRDPQ` containment, inverse-free `CRRDPQ` containment, or fixed finite data domains $\mathcal{D}$.
