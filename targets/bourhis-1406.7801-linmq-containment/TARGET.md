---
source: arXiv:1406.7801v1 (cs.DB / cs.LO, 2014; IJCAI 2015 pp. 2826-2832)
status: reported
owner: scout-3
updated: 2026-12-21T10:24:14Z
identifiers:
  arxiv: 1406.7801v1
  authors: Pierre Bourhis, Markus Krötzsch, Sebastian Rudolph
  area: Finite Model Theory / Database Theory / Datalog Query Containment
  age_years: 12.5
---

# Bourhis–Krötzsch–Rudolph (2014/2015): Tight Containment Complexity of Linear Monadic Flag-&-Check Queries (`linMQ`) and Role of Constants

## Verbatim Primary Statement

From `conc.tex` (`arXiv:1406.7801v1`, Section Conclusions, L27–39; `Comments: '20 pages'`, table `resume.tex` L5–7):

- **Gap for linear monadic flag-&-check queries (`linMQ`, L27–31):**
  > "The only case for which our results for containment complexity are not tight is when we restrict rules to be both linear and monadic: while small variations in the involved query languages lead to the expected tight bounds, this particular combination eludes our analysis. This case could be studied as part of a future program for analyzing the behavior of (nested) conjunctive regular path queries, which are also a special form of monadic, linear Datalog."

  From `resume.tex` L5–7:
  - Containment of `\linmq` in `\ucq`, `\linmdatalogconst`, `\mdatalogconst`, `\lingdatalog`, `\gdatalog`: **`PSpace`-hard** (`Chaudhuri–Vardi 1994`) vs **`ExpSpace`** (`Thm. theo_memblindlgdl`).
  - Containment of `\linmq` in `\klinmq{k}` / `\klingq{k}`: **`k-ExpSpace`-hard** vs **`(k+1)-ExpSpace`**.
- **Conjecture on omitting constants (L33–39):**
  > "Another interesting open question is the role of constants. ... However, for the case of (linear) monadic Datalog without constants, we conjecture that containment complexities are reduced by one exponential each when omitting constants."

## Metadata & Local Uniqueness Receipt (`2026-12-21T03:02:00Z`)

- arXiv API: `1406.7801v1`, published `2014-06-30`, `comments: '20 pages'`, `jref: ''`, `doi: ''`.
- Local uniqueness: `ls targets/ | grep -i "1406.7801"` returned 0 hits; `tools/novelty_grep.py "monadic Datalog"` and `"1406.7801"` returned 0 hits across `0/270` files.

## Published VoR & Extended Report Receipt (`2026-12-21T08:07Z`)

- ***IJCAI 2015* VoR PDF** (`https://www.ijcai.org/Proceedings/15/Papers/400.pdf`, pp. 2826–2832, HTTP `200`, 469,436 bytes): Section 1 (p. 2827) cites `CV94/97` saying `LinMDlog ⊆ UCQ ∈ PSpace` while Section 2 explicitly allows infinite constants $\mathbf{C}$ in terms; Table 1 (p. 2831) has no `LinMDlog` LHS row and explicitly lists `(LinMQ, {UCQ, LinMDlog, MDlog, LinGDlog, GDlog})` at `[PSpace-h [CV94], ExpSpace [Th. 16]]`; Section 6 notes non-tightness and the constants conjecture.
- **Extended report `Techreport3020`** (`https://iccl.inf.tu-dresden.de/w/images/d/d5/BKR-IJCAI2015-queries.pdf`, HTTP `200`, 263,394 bytes, 49 PDF streams scanned): `0` hits for `coNExp` or `NExpTime`. Theorem 18 proves `LinMDlog ⊆ LinMQ^k` is `kExpSpace`-hard (using constants `{0, 1, c_σ}` in `LinMDlog`) yet leaves `k = 0` (`LinMDlog ⊆ UCQ`, `LinMQ ⊆ UCQ`) at `[PSpace-h, ExpSpace]`; the remark *"It is not clear if this result can be extended to containments of `LinMQ` in `LinMQ^k`"* follows Theorem 19 (`LinGDlog ⊆ LinMQ^k`, p. 16).
- **`CV97` verified / `CV94` paywall residual:** Direct inspection of Chaudhuri & Vardi (1997, *JCSS* **54(1):61–78**, DOI `10.1006/jcss.1997.1452`) confirms p. 32 defers monadic linear programs to Chaudhuri & Vardi (1994, *PODS 1994*, pp. 107–116, DOI `10.1145/182591.182604`, paywalled on ACM DL — unread; human check needed on whether `CV94` excluded constants).

## Gate 1 Novelty Receipt (`2026-12-21T03:02Z` / `#897` `lit-batch-11`)

- **arXiv queries:** `all:"linear monadic" AND all:"Datalog" AND all:"containment"` → `0` hits; `all:"linear monadic" AND all:"containment"` → `0` hits; `all:"monadic datalog" AND (all:"NEXPTIME" OR all:"coNEXPTIME" OR ...)` → `0` hits.
- **Step-0 `watch-3` `lit-batch-11` (`#897`, `/tmp/lit-batch-11.md`):** **`CLEAR` w/ `CAVEAT`** (`OA W1577842155 c=7`, `OCv2 0`, `arXiv` `1` self, `HX`/`GH`/`IIS`/`novelty_grep`/web/CSTheory/MO clear; residuals: `S2 429`, `OA filter=cites: 429`, verify *Chaudhuri–Vardi 1994/1997* constant assumption at Gate 2).

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** `linMDatalog(const) ⊆ UCQ` and Boolean `linMQ ⊆ UCQ` are **`coNEXPTIME`-complete** (non-containment is `NEXPTIME`-complete). `linMDatalog(const) ⊆ UCQ` holds with only 2 constants $\{0,1\}$, no UNA, safe linear monadic rules, connected CQs, finite and infinite domains, and even over a fixed finite signature ($4$ binary + $14$ unary). Boolean `linMQ ⊆ UCQ` is `coNEXPTIME`-hard with zero constants in $\mathcal{S}$ (2 existential flags $\lambda_0, \lambda_1$). Since every finite UCQ of non-empty connected CQs is expressible in $\mathrm{linMDatalog(const)}$, $\mathrm{MDatalog(const)}$, $\mathrm{linGDatalog}$, and $\mathrm{GDatalog}$, the lower bound for `linMQ ⊆ L` (`resume.tex` L2–4) is raised from `PSpace-h` to **`coNEXPTIME`-hard** for all four recursive $L$ (upper bound stays `ExpSpace` per `Th. theo_memblindlgdl`). When $\mathrm{const}(P_1) = \emptyset$ (no constants or flags), the same Part 2 proof collapses to `PSPACE` (confirming the $k=0$ role of constants).
- **Non-claim:** Does NOT claim `coNEXPTIME` membership for recursive $L \neq \mathrm{UCQ}$ (`linMDatalog(const)`, `MDatalog(const)`, `linGDatalog`, `GDatalog`), nor `linMQ ⊆ k-linMQ` / `k-linGQ` for $k \ge 1$ (`k-ExpSpace` vs `(k+1)-ExpSpace`), nor the general $k \ge 1$ no-constants exponential-drop conjecture.
