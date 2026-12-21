---
source: "Richard Mayr and Patrick Totzke, \"Branching-Time Model Checking Gap-Order Constraint Systems (Extended Version)\", arXiv:1307.4207v2 (2015-02-25; v1 2013-07-16); RP 2013, LNCS 8169:171-182 (doi:10.1007/978-3-642-41036-9_16); Fundamenta Informaticae 143(3-4):339-353 (2016, doi:10.3233/FI-2016-1317)"
status: reported
owner: attack-2
attack_start_utc: "2026-12-21T22:16:56Z"
updated: "2026-12-21T23:09:56Z"
identifiers:
  - "arXiv:1307.4207v2"
  - "doi:10.1007/978-3-642-41036-9_16"
  - "doi:10.3233/FI-2016-1317"
  - "OA:W2963502804"
  - "OA:W1915571054"
---

# Exact Complexity of `EF` Model Checking on Gap-Order Constraint Systems (Mayr–Totzke 2013/2016)

## Exact Primary Statement (Verbatim)

From `arXiv:1307.4207v2`, `m.tex`:

- **Section 4 (unnumbered intro paragraph before §4.1, `m.tex` L883–889):**
  > The exact complexity of the EF model checking problem for GCS is still open. However, a `\PSPACE\` lower bound already holds for reachability of the simpler model of *boolean programs*. Moreover, a rather crude Ackermannian upper complexity bound on EF model checking for GCS can be obtained by bounding ``bad sequences'' in our use of Dickson's Lemma. In the remainder of this section we will elaborate on these reductions.

- **Section 6 (`Conclusion and Open Questions`, `m.tex` L1254–1261):**
  > Our decidability result relies on a well-quasi-ordering argument to ensure termination of the fixpoint computation for `${\it Pre}^*(S)$`, which does not yield any strong upper complexity bound. So far, there is only an Ackermannian upper bound and a `\PSPACE\` lower bound.
  >
  > Interesting open questions include determining the exact complexity of model checking GCS with respect to `\EF`.

## Gate 1 / Pre-Check Receipt (`2026-12-21T21:22–21:25Z`)

- **Local `targets/*/TARGET.md` topic grep** (`1307\.4207|gap-order|Mayr.{0,30}Totzke`): `0` hits.
- **`tools/novelty_grep.py`:** `0` hits (recorded earlier in session).
- **`tools/isitsolved_watch.py query --no-fail`:** `20` unrelated hits on `"gap-order constraint"` (no match).
- **DataCite (`api.datacite.org/dois`):** `1` hit (`10.48550/arxiv.1307.4207`, self).
- **Zenodo (`zenodo.org/api/records`):** `0` hits.
- **GitHub `search/issues` (unquoted & quoted):** `1307.4207` -> `0`; `"gap-order constraint system"` -> `0`; `gap-order Mayr` -> `7` unrelated (incl. `gap-system`, `atlas-lean`, `daily-arxiv-noti`, `arxiv-updates`, `tda-lib`).
- **CrossRef (`10.3233/fi-2016-1317` & bibliographic query):** *RP 2013* (`10.1007/978-3-642-41036-9_16`, `c=0`) and *Fund. Inf.* 143(3–4):339–353 (2016, `10.3233/fi-2016-1317`, `c=2`).
- **OpenCitations v2 (`-L`):** `10.1007/978-3-642-41036-9_16` -> `0`; `10.3233/fi-2016-1317` -> `2` (`10.23919/fmcad.2017.8102243` = `arXiv:1708.02801v1` Ganjei et al., `.src` checked, no complexity resolution; `10.1007/978-3-031-10769-6_4` = `arXiv:2205.08976v1` Felli–Montali–Winkler, `.src` checked, cites `MT16` only for undecidability/gap-order background).
- **OpenAlex single-work (`W2963502804`):** `cited_by_count=7` (`filter=cites:` in `HTTP 429` cooldown until `04:40 UTC`).
- **Semantic Scholar (`/citations`, `ARXIV:1307.4207`):** `HTTP 429` (residual — retry at Gate 2 / Step-0).
- **`tools/arxiv_fetch.py query`:** `all:"gap-order" AND (all:"constraint" OR all:"automata")` -> `1` (`1307.4207v2`); `au:"Totzke" AND all:"gap"` -> `2` (`1307.4207v2`, `2405.09406v2`); `au:"Mayr" AND all:"gap"` -> unrelated physics/ML.
- **`search_web`:** confirms `PSPACE`-complete for `EGCCTLS` / reachability (Bozzelli–Pinchinat *TCS 2014*, `10.1016/j.tcs.2013.12.002`) and `EG` undecidable / `EF` decidable (Mayr–Totzke *RP 2013* / *FI 2016*); no resolution of exact `EF` complexity surfaced.

## Settlement Summary (`PROOF.md`, `verify.py`)

- **Complete Resolution:** **`EF` model checking on Gap-Order Constraint Systems (GCS) is `EXPSPACE`-complete** (`PROOF.md`, Theorem 1), closing the 13.4-year gap between `PSPACE`-hardness and the Ackermannian Dickson's Lemma upper bound.
- **Upper Bound (`PROOF.md` §2, Lemmas U0–U4):** Holds even when all integers in $\mathcal{G}$, $\nu_0$, and $\psi$ are encoded in **binary**. Decoupling $\Delta_{\mathrm{Const}}$ from positive transition summaries (Lemma U1) and applying a 7-line Sorted-Entry Gap-Jump compression via $\mathrm{cap}_{B'}$ semiring homomorphisms (Lemma U2) yields $H(\mathcal{G}) \le C^{(2N)^N}$ without Dickson's Lemma. Lemma U3 bounds all subformula MG weights/degrees by $R^*$, and Lemma U4 evaluates $\nu_0 \models \psi$ top-down using $\mathrm{cap}_B$ summaries and leaf-only Savitch reachability in deterministic space $2^{O((m+r)^2\log(m+r))} \cdot \mathrm{poly}(|\psi|, \log(g + c_{\max} + A_\psi + K_0 + |\Delta| + 2)) \subseteq \mathrm{EXPSPACE}$ (collapsing to `PSPACE` for fixed $\mathcal{G}$).
- **Lower Bound (`PROOF.md` §3, Fact L0 & Lemmas L1–L3):** Deterministic polynomial-time many-one reduction from $2^{p(n)}$-space Turing machines via $K_d$-bounded 3-counter Minsky Machines ($K_0 = 2$, $K_{j+1} = K_j(K_j + 1) \ge 2^{2^j}$). Holds already in **unary** encoding with $\nu_0 \equiv 0$, transition gap weights in $\{0, 1, 2\}$, formula gap weight $0$, and flat `EF`-nesting depth $1$ under $\langle\mathrm{init}\rangle$ (or next-free depth $2$ over a unary alphabet).
- **Explicit Non-Claims:** No claims are made about `EG` (undecidable by [MT16]), next-free `CTL` (undecidable by [Cer94]), `EGCCTL*`/`AGCCTL*` (classified by [BP14]), or behavioral equivalence checking between two GCS processes (`m.tex` L1262–1264).
- **Computational Verification (`verify.py`):** Stdlib-only exact-integer script (`AST_BAD: []`, zero `float`/`complex`/`/`/`//`/`**`/`%`) passing `.venv/bin/python -B -W error -u targets/mayr-1307.4207-gcs-ef-complexity/verify.py` (`ALL SUITES PASS`): pure top-down `cap_B` evaluator (zero `eval_bottom_up` calls, 100/100 on Example 1) + 180 non-zero-constant checks, literal `build_gcs_from_3cm(d=1, mm)` symbolic MG `Pre*` (`Exact_1` unique `ba_1=7`, YES & NO 3CMs), literal Level-1 56/56 `INC`/`DEC` pairs, 4 negative mutations (incl. literal `allow_overflow` transition firing), and 12 TM$\to$3CM$\to$GCS compilations with a 7,141-step concrete positive GCS witness.
- **Updated Novelty Summary:** Step-0 and Gate 2 closed `Semantic Scholar` (`5/5 next=None` on `ARXIV:1307.4207` / `FI-2016-1317` `CorpusId:2286548`), `OpenCitations v2`, `DataCite`, `Zenodo`, unquoted `GitHub` issues/repos, `Palomar`, `HAL`, `HexagonMath`, `arXiv`, `WRS`, `novelty_grep.py`, and `isitsolved_watch.py` (`CLEAR`; Gate 3 residuals: `OA filter=cites:` `429` on `W2963502804 c=7`, `S2[RP'13]` `404`, `DBLP` PoW, paywalled VoRs).
