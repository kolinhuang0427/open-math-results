# Adversarial Audit Report (Pass 1, Blind) — `santhanam-jair3339-interval-order-weak`

**Auditor:** `audit-1` (`auto`, strictly blind: read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *JAIR* VoR + `arXiv:1401.3899v1`; no files in `notes/` or prior board commentary were read)  
**Target:** `targets/santhanam-jair3339-interval-order-weak/`  
**Verdict:** **`PASS`** (Exact 3-attribute binary counterexample, Ferrers-failure observation, complete necessary-and-sufficient characterization theorem, `TARGET.md`, and `verify.py` are all mathematically sound and independently verified; two minor non-blocking metadata/notation polish notes are recorded in §2.2 and §4.)

---

## 1. Canonical Primary-Source (VoR) & DOI Metadata Verification — PASS

Fetched directly from *JAIR*, Crossref API, `doi.org`, and arXiv:

- **Canonical *JAIR* landing page:** `https://www.jair.org/index.php/jair/article/view/10726` — HTTP `200`, `0` errata / corrigenda / retractions / addenda on *JAIR*.
- **True DOI investigation (explicit metadata check):**
  - *JAIR*'s own OJS landing page declares **`10.1613/jair.3339`** in `<meta name="DC.Identifier.DOI" content="10.1613/jair.3339"/>`, `<meta name="citation_doi" content="10.1613/jair.3339"/>`, and `<a href="https://doi.org/10.1613/jair.3339">`.
  - However, `https://doi.org/10.1613/jair.3339` returns **HTTP `404`**, and querying the Crossref API (`api.crossref.org/works`) for the exact title confirms **no** registered Crossref DOI exists for the *JAIR* 2011 article (only Santhanam's Iowa State dissertation `10.31274/etd-180810-1245` and the 2016 Synthesis Lectures monograph `10.1007/978-3-031-01573-1`).
  - Thus **`10.1613/jair.3339`** is indeed the official publisher-assigned DOI printed on *JAIR*'s article page, which was never registered/deposited with Crossref (explaining the `doi.org` `404`).
- **PDF byte-identity (`jair:10726/25623` vs. `arXiv:1401.3899v1`):**
  - *JAIR* PDF `https://www.jair.org/index.php/jair/article/download/10726/25623`: HTTP `200`, `8,778,115` bytes, `64` pages, SHA-256 `8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf`.
  - arXiv PDF `https://arxiv.org/pdf/1401.3899v1.pdf`: HTTP `200`, `8,778,115` bytes, SHA-256 `8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf`.
  - `cmp -s` confirms **100% byte-identity** (`PDF_BYTE_IDENTICAL=YES`), matching `TARGET.md` line 11.
- **Visual & text inspection of VoR PDF pages 1, 7, 13–18, and 21–26 (journal pp. 211, 217, 223–228, 231–236):**
  - **Metadata (p. 211, PDF p. 1):** Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar, *Representing and Reasoning with Qualitative Preferences for Compositional Systems*, *Journal of Artificial Intelligence Research* **42** (2011), 211–274 (`Submitted 03/11; published 10/11`, `© 2011 AI Access Foundation. All rights reserved.`). Exact match.
  - **Table 2 (p. 217, PDF p. 7):** `po` = irreflexive, asymmetric, transitive; `io` = `po` + Ferrers; `wo` = `io` + negatively transitive ($x \succ y \implies x \succ z \lor z \succ y$); `to` = `wo` + total/complete. Exact match.
  - **Definition 8 (p. 223, PDF p. 13) & Definition 9 (p. 224, PDF p. 14):** Worst-frontier preference $A \succ'_i B \iff \forall b \in B\,\exists a \in A : a \succ_i b$ and $A \succeq'_i B \iff A = B \lor A \succ'_i B$. For total orders $\succ_i$, worst frontiers are singletons $\{\min_{\succ_i}(S)\}$ so $\succ'_i$ is a total order isomorphic to $\succ_i$. Exact match.
  - **Definition 11 (p. 225, PDF p. 15):** $\mathcal{U} \succ_d \mathcal{V} \iff \exists X_i : \mathcal{U}(X_i) \succ'_i \mathcal{V}(X_i) \land \forall X_k : (X_k \triangleright X_i \lor X_k \sim_\triangleright X_i) \implies \mathcal{U}(X_k) \succeq'_k \mathcal{V}(X_k)$. Exact match.
  - **Definition 12 & Remarks 1–2 (p. 228, PDF p. 18):** Visually confirms the paper's typographical slip `"which is reflexive"` in Definition 12, immediately clarified by Remark 1 (strict partial order + Ferrers = interval order, Fishburn 1985), and Remark 2 literally presenting $\mathcal{X} = \{X_1, X_2, X_3\}$ with $\triangleright = \{(X_1, X_2)\}$ as an interval order failing transitivity of $\sim_\triangleright$. Exact match.
  - **Theorem 1 (p. 231, PDF p. 21) & Theorem 3 (p. 233, PDF p. 23):** Exact match.
  - **Conjecture 1, Remark, & Table 5 (p. 235, PDF p. 25):** Verbatim match to `TARGET.md` line 25 and `COUNTEREXAMPLE.md` line 5: *"If $\{\succ_i\}$ are total orders and $\triangleright$ is an arbitrary interval order, then $\succ_d$ is a weak order."* Table 5 row 2 summarizes `io | to | wo | Conjecture 1`. The Remark on p. 235 extends Conjecture 1 to arbitrary total orders $\{\succ'_i\}$, which is likewise refuted.

---

## 2. Adversarial Line-by-Line Audit of `COUNTEREXAMPLE.md`

### 2.1 Counterexample & Exact IFF Theorem — ALL SOUND

- **Section 2 — 3-Attribute Binary Counterexample (`COUNTEREXAMPLE.md` lines 22–46):**
  - $\mathcal{X} = \{X_1, X_2, X_3\}$, $\triangleright = \{(X_1, X_2)\}$ (Remark 2, p. 228): irreflexive, vacuously transitive, Ferrers (only pair in $\triangleright$ is $(X_1, X_2)$), and strictly more general than a weak order ($X_1 \triangleright X_2$ while $X_1 \sim_\triangleright X_3$ and $X_3 \sim_\triangleright X_2$).
  - Binary total orders $D_i = \{0, 1\}$ with $1 \succ_i 0$ induce total orders $\{1\} \succ'_i \{0\}$ on $F(X_i)$. Compositional system $R = \{c_1, c_2, c_3\}$ with $\varphi = \top$ and singleton feasible compositions $\mathcal{U} = (1, 0, 0)$, $\mathcal{V} = (0, 0, 1)$, $\mathcal{W} = (0, 1, 0)$ satisfies Definition 1 (p. 217).
  - Direct check of Definition 11:
    - $\mathcal{U} \succ_d \mathcal{W}$ via witness $X_1$ ($1 > 0$; $X_3 \sim_\triangleright X_1$ ties $0 = 0$; $X_2$ is strictly less important than $X_1$).
    - $\mathcal{U} \not\succ_d \mathcal{V}$ (only candidate $X_1$ fails at $X_3 \sim_\triangleright X_1$ where $0 < 1$).
    - $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_3$ fails at $X_2 \sim_\triangleright X_3$ where $0 < 1$).
  - Negative transitivity (Table 2, row 7) fails, refuting Conjecture 1.
  - Parenthetical remarks (line 46): $\mathcal{V} \not\succ_d \mathcal{U}$ and $\mathcal{W} \not\succ_d \mathcal{V}$ (so incomparability is not transitive), and Ferrers fails via $(1, 1, 0) \succ_d (1, 0, 0)$ (witness $X_2$) and $(0, 1, 1) \succ_d (0, 0, 1)$ (witness $X_2$), with $(1, 1, 0) \not\succ_d (0, 0, 1)$ (candidates $X_1, X_2$ fail at $X_3$) and $(0, 1, 1) \not\succ_d (1, 0, 0)$ (candidates $X_2, X_3$ fail at $X_1$). Thus $\succ_d$ is not even an interval order. Airtight.
- **Section 3 — Exact Necessary and Sufficient Characterization (`COUNTEREXAMPLE.md` lines 50–75):**
  - Assumptions: finite $\mathcal{X} = \{X_1, \dots, X_m\}$, interval order $\triangleright$, finite total orders $\succ'_i$ on $F(X_i)$ with $d_i = |F(X_i)| \ge 2$ (noting $d_i = 1$ coordinates are constant and removable). Edge cases $m = 0, 1, 2$ hold cleanly.
  - **($\Leftarrow$) direction (lines 58–65):** Case (1) is Theorem 3 (p. 233). For Case (2) (tiers $\{X_1\}, \dots, \{X_{m-2}\}, \{X_{m-1}, X_m\}$ with $d_{m-1} = d_m = 2$, including $m = 2$ where the singleton prefix is empty), $\mathcal{U} \succ_d \mathcal{V} \iff \phi(\mathcal{U}) >_{\mathrm{lex}} \phi(\mathcal{V})$ for $\phi(\mathcal{U}) = (\mathcal{U}(X_1), \dots, \mathcal{U}(X_{m-2}), \mathcal{U}(X_{m-1}) + \mathcal{U}(X_m))$: if $\mathcal{U}, \mathcal{V}$ differ on $\{X_1, \dots, X_{m-2}\}$, the first differing coordinate $j^*$ decides dominance (asymmetry of $\succ_d$ rules out the reverse); if they agree on $\{X_1, \dots, X_{m-2}\}$, strict Pareto dominance on $\{0, 1\}^2$ coincides exactly with strict inequality on the coordinate sum $\mathcal{U}(X_{m-1}) + \mathcal{U}(X_m)$. Pullback of the strict weak order $>_{\mathrm{lex}}$ on $\mathbb{Z}^{m-1}$ is a weak order. Airtight.
  - **($\Rightarrow$) direction (lines 67–75):** Fixing all unlisted attributes to $0$ ensures they tie and neither witness nor block any comparison.
    - *Case A* ($\triangleright$ not a weak order): failure of negative transitivity for a strict partial order gives $X_1 \triangleright X_2$, $X_1 \not\triangleright X_3$, $X_3 \not\triangleright X_2$; irreflexivity and transitivity force $X_1, X_2, X_3$ distinct with $X_1 \sim_\triangleright X_3$ and $X_2 \sim_\triangleright X_3$, reducing to the Section 2 triple $((1, 0, 0), (0, 0, 1), (0, 1, 0))$.
    - *Case B* ($\triangleright$ weak order with a non-singleton tier that is not least — which also covers any weak order with $\ge 2$ non-singleton tiers): $((1, 0, 1), (0, 1, 0), (1, 0, 0))$ on $(X_a, X_b, X_c)$ gives $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_c$), $\mathcal{U} \not\succ_d \mathcal{V}$ (blocked by $X_b$), $\mathcal{V} \not\succ_d \mathcal{W}$ (blocked by $X_a$).
    - *Case C* (sole non-singleton tier is least, size $\ge 3$): $((1, 1, 0), (0, 0, 1), (1, 0, 0))$ on $(X_a, X_b, X_c)$ fails negative transitivity.
    - *Case D* (sole non-singleton tier is least $\{X_a, X_b\}$, $\max(d_a, d_b) \ge 3$, WLOG $d_b \ge 3$): $((1, 1), (0, 2), (1, 0))$ on $(X_a, X_b)$ fails negative transitivity.
    - Cases A–D exhaust all interval orders outside (1)–(2). Completely airtight.

### 2.2 Minor Non-Blocking Polish Notes

1. **`COUNTEREXAMPLE.md` line 31 (set-builder nit):** Line 14 defines $X_k \sim_\triangleright X_i$ irreflexively ($X_k \neq X_i \land \dots$), whereas line 31 writes $C(X_i) := \{X_k \in \mathcal{X} : X_k \triangleright X_i \lor X_k \sim_\triangleright X_i\}$ and line 32 includes $X_i \in C(X_i)$. Line 33 already flags this transparently (*"we include $X_i$ in $C(X_i)$ for compactness"*); writing `\lor X_k = X_i` inside line 31 would make the set-builder literally match line 32.
2. **`TARGET.md` lines 9–13 (VoR URL metadata note):** `vor_url` and `vor_pdf_url` currently point to the byte-identical arXiv mirror (`https://arxiv.org/abs/1401.3899v1` / `https://arxiv.org/pdf/1401.3899v1`) and `identifiers` omits `"jair:10726"`. Updating `vor_url` / `vor_pdf_url` to the canonical *JAIR* URLs (`https://www.jair.org/index.php/jair/article/view/10726` and `https://www.jair.org/index.php/jair/article/download/10726/25623`) and noting that `10.1613/jair.3339` is printed on JAIR's OJS page but unregistered (`404`) at `doi.org` would make provenance even cleaner (not blocking since the PDFs are 100% byte-identical).

---

## 3. Verification Script (`verify.py`) & Independent Clean-Room Checks — PASS

### 3.1 Existing Verifier Execution & Independent AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/santhanam-jair3339-interval-order-weak/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2240
  COUNTEREXAMPLE_OK neg_trans=False incomp_trans=False ferrers=False thm3_sanity=OK
  IFF_EXHAUSTIVE_OK stats(n,io,domain_tuples,wo_hits)=[(2, 3, 3, 7), (3, 19, 4, 30), (4, 207, 1, 36)]
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:**
  - Total AST nodes: `2240`.
  - Exact imports: `['ast', 'itertools', 'pathlib']`.
  - Zero `float` / `complex` literals; zero `Div`, `FloorDiv`, `Pow`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` operators; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, or `divmod`. (The only `ast.Name` tokens matching `float`/`complex` occur at line 34 inside `ast_self_audit`'s own `isinstance(node.value, (float, complex))` check.)
  - Code review confirms exact implementation of Definitions 8 & 11, counterexample checks, Ferrers witness, Theorem 3 sanity, and exhaustive IFF verification across all interval orders for $n = 2, 3, 4$.

### 3.2 Zero-Shared-Code Clean-Room Verification

Wrote and executed an independent clean-room script in `/tmp/audit_santhanam/clean_room.py` (deleted after verification) checking:
- Direct Definition 8 + Definition 11 evaluation of the 3-attribute counterexample across all $8$ valuations (`22` dominance edges, strict partial order = `True`, negative transitivity = `False`, indifference transitivity = `False`, Ferrers = `False`), plus the 3-composition system $\{\mathcal{U}, \mathcal{V}, \mathcal{W}\}$ and Ferrers witness quadruple.
- Independent exhaustive IFF verification across:
  - $n = 1$: all `1` interval order $\times$ `2` domains (`(2,), (3,)`), `2` weak-order hits;
  - $n = 2$: all `3` interval orders $\times$ all `9` domain pairs in $\{2, 3, 4\}^2$, `19` weak-order hits;
  - $n = 3$: all `19` interval orders $\times$ all `8` domain triples in $\{2, 3\}^3$, `54` weak-order hits;
  - $n = 4$: all `207` interval orders on `(2, 2, 2, 2)` (`36` weak-order hits), plus all `75` weak orders on $n = 4$ with asymmetric non-binary tuples `(3, 2, 2, 2)` and `(2, 2, 2, 3)` (`60` weak-order hits).

**Verbatim clean-room stdout:**
```text
CLEAN_CE_OK full_edges=22 po=True neg_trans=False indiff_trans=False ferrers=False
CLEAN_IFF_OK summary=[(1, 1, 2, 2), (2, 3, 9, 19), (3, 19, 8, 54), (4, 207, 1, 36)] wo4_count=75 wo4_mixed_hits=60
CLEAN_ROOM_ALL_OK
```

---

## 4. Metadata, Repository & Hygiene Checks — PASS

- **`tools.gen_index.parse_target_md` on `TARGET.md`:** Clean parse with non-empty flat `source:` (`Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar, Representing and Reasoning with Qualitative Preferences for Compositional Systems, Journal of Artificial Intelligence Research 42 (2011), 211-274, Section 3.6 (p. 235, Conjecture 1)`), `status: 'candidate'`, `owner: 'scout-3'`, `identifiers: ['doi:10.1613/jair.3339', 'arxiv:1401.3899']`.
- **Leak checks (`TARGET.md`, `COUNTEREXAMPLE.md`):** `0` occurrences of `## Literature Check`, `notes/`, `file://`, `AUDIT_SHORTLIST`, swarm telemetry, or `TODO`/`FIXME`.
- **LaTeX delimiter parity:**
  - `TARGET.md`: `$$` = `2` (even), `$` = `102` (even), `0` odd-`$` lines.
  - `COUNTEREXAMPLE.md`: `$$` = `10` (even), `$` = `476` (even), `0` odd-`$` lines.
- **`## Scope and Non-Claims`:** Present in `TARGET.md` (lines 53–57) with `"not externally peer-reviewed"` and `"not formalized in Lean 4"`.
- **Sibling target scan across `targets/*/TARGET.md`:** `0` sibling targets.
- **Workspace hygiene:** `0` `__pycache__` directories; `/tmp/audit_santhanam` removed; `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` left untouched.
