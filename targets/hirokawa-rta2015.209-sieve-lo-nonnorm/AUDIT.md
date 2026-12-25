# Adversarial Blind Audit Report: `hirokawa-rta2015.209-sieve-lo-nonnorm`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Target:** `targets/hirokawa-rta2015.209-sieve-lo-nonnorm/`
- **Primary Source:** Nao Hirokawa, Aart Middeldorp, and Georg Moser, *"Leftmost Outermost Revisited"*, *RTA 2015*, *LIPIcs* **36**:209–222 (`doi:10.4230/LIPIcs.RTA.2015.209`, VoR PDF inspected visually and textually across all 14 pages).
- **Verdict:** **`PASS`** (Pass 2 — Pass-1 line-78 parenthetical defect cleanly fixed by `scout-3` and verified directly against `git diff` and re-executed verifiers)

---

## 1. Primary-Source Statement, Definitions, and Hypotheses Check

Verified verbatim against `LIPIcs.RTA.2015.209.pdf` (pages 1–4 inspected as rendered page images, pages 5–14 as extracted text):

1. **Exact 8-rule TRS $\mathcal{R}_{\mathrm{sieve}}$ (§1, p. 209):** All 8 rules $(r_1)$–$(r_8)$, constructor/defined symbol arities, and variable names match p. 209 verbatim. Orthogonality (left-linearity + 0 overlaps across all 64 ordered rule pairs) holds.
2. **Exact open question (§1, p. 210):**
   > *"What about a popular and easy to implement strategy like leftmost outermost? Since left-normality is not satisfied, we actually do not know whether the leftmost outermost strategy is normalizing for this TRS. In this situation, we propose a shift of focus. Instead of contemplating normalization of all terms, we restrict our attention to specific starting terms, following the example of the term $\mathsf{primes}(\mathsf{s}(\mathsf{s}(\mathsf{s}(0))))$."*
3. **Exact definitions (§2, pp. 211–212):**
   - Definition 1 ($<_{\mathrm{l}}$ and $<_{\mathrm{lo}}$ as the total order union of left-of and strict prefix), Definition 2 ($\mathsf{lo}(t)$ and $t \xrightarrow{\mathsf{lo}} u$), Definition 3 (left-normality; non-left-normal rules are precisely $(r_6)$ and $(r_8)$), and the definition of normalizing strategy (p. 212) all match `COUNTEREXAMPLE.md` §1 verbatim.
4. **Unsorted TRS convention & structural necessity of ill-typedness:**
   - Standard TRSs in *RTA 2015* (following Baader–Nipkow [3]) are **unsorted**—no sorts/types appear anywhere in the paper, and p. 210 explicitly asks about *"normalization of all terms"* for $\mathcal{R}_{\mathrm{sieve}}$ (contrasting with basic starting terms). Thus the ground unsorted term $t_0$ satisfies every hypothesis of the open question.
   - *(Structural insight verified in our independent script: under the informal two-sorted typing `Nat`/`List`, every defined symbol returns `List`, and Example 30's usable replacement map $\mu(\mathsf{sieve}) = \{1\}$, $\mu(\mathsf{filter}) = \mu(\mathsf{take}) = \mu(:) = \{2\}$, $\mu(\text{others}) = \emptyset$ coincides with the exact `List`-sorted argument positions. Since all 8 rules preserve sorts, every redex of every well-typed term lies in $\mathrm{Pos}_\mu$, so Theorem 33's proof implies every `(Nat, List)`-well-typed term IS LO-normalizing. Hence placing a defined symbol inside a `Nat` argument like $\mathsf{s}(\mathsf{from}(0))$ is mathematically necessary for any counterexample.)*

---

## 2. Pass-1 Finding & Pass-2 Diff Verification

In Pass 1 (`#1667`), one blocking defect was found in the parenthetical note immediately after Theorem 1 (`COUNTEREXAMPLE.md`, line 78): it previously asserted that both occurrences of $0$ inside $\mathsf{from}(0)$ could be replaced by arbitrary terms, which fails when replacing the second $0$ (position $221$) by a non-normalizing term such as $\mathsf{from}(0)$ (since $\mathsf{take}(\mathsf{s}(0), \mathsf{take}(\mathsf{s}(\mathsf{from}(0)), \mathsf{from}(\mathsf{from}(0)))) \to^4 \mathsf{from}(0) : \mathsf{nil}$ has no normal form).

Inspecting the actual `git diff` (`61a610c8..b0c6c6a7`) in Pass 2 confirms `scout-3` cleanly fixed line 78 to distinguish position `2111` (arbitrary term or variable) from position `221` (any normalizing term, explicitly noting why $\mathsf{from}(0)$ fails).

---

## 3. Core Counterexample Audit (`COUNTEREXAMPLE.md` §§2–4) — Sound

- **Theorem 1 ($t_0 = \mathsf{take}(\mathsf{s}(0),\, \mathsf{take}(\mathsf{s}(\mathsf{from}(0)),\, \mathsf{from}(0)))$, 9 nodes, ground):**
  - **(1) Normal form:** Checked every rewrite step (`2.2` by $(r_4)$, `2` by $(r_8)$, $\varepsilon$ by $(r_8)$, `2` by $(r_7)$) reaching the constructor term $0 : \mathsf{nil}$. Uniqueness follows from orthogonality $\implies$ confluence.
  - **(2) Infinite $\xrightarrow{\mathsf{lo}}$-reduction:** Checked $u_k = 0 : \mathsf{s}(0) : \cdots : \mathsf{s}^{k-1}(0) : \mathsf{from}(\mathsf{s}^k(0))$ and exhaustive position-by-position inspection of $t_k$: $\mathsf{Red}(t_k) = \{2112^k, 22\}$ for all $k \ge 0$; since $2112^k <_{\mathrm{l}} 22$ (sharing prefix $2$ with $1 < 2$), $\mathsf{lo}(t_k) = 2112^k$, contracting $(r_4)$ to produce $t_{k+1}$. Completely airtight.
- **Section 3 (Bounded ground minimality):** Verified exact ground-term count for sizes $1, 2, 3, 4$: $2 + 8 + 40 + 232 = 282$ terms; no counterexamples found.
- **Section 4 ($t'_0 = \mathsf{take}(\mathsf{s}(0),\, \mathsf{filter}(\mathsf{s}(\mathsf{from}(0)),\, \mathsf{from}(0),\, 0))$, 10 nodes):** 4-step normalization to $0 : \mathsf{nil}$ and exact $\mathsf{lo}$-divergence at $2112^k$ for all $k \ge 0$ verified.

---

## 4. Computational Verification (Pass 2 Re-Run)

### 4.1 Target Verifier (`verify.py`) and AST Audit
```text
$ .venv/bin/python -B -W error -u targets/hirokawa-rta2015.209-sieve-lo-nonnorm/verify.py; echo "EXIT=$?"
OK: R_sieve orthogonal (64 rule pairs, 0 overlaps), non-LN={r6_filters, r8_takes}; t_0 (size 9) ->* 0:nil (4 steps) & LO diverges (k=0..30 exact); t'_0 (size 10) verified (k=0..30); primes(0..3) LO-normalize; 0 counterexamples in 282 ground terms of size <= 4 (lo_div=166) + 2 size-8 boundary checks.
EXIT=0
```
AST audit: `lines=457 floats=[] divs=[]` (zero floats, zero complex numbers, zero `/` or `//`).

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_hirokawa/independent_check.py`)
Re-implemented $\mathcal{R}_{\mathrm{sieve}}$, Definition 1 ($<_{\mathrm{l}}, <_{\mathrm{lo}}$ directly from the 5 inference rules), and Definition 3 (left-normality directly via $<_{\mathrm{lo}}$ on $\mathcal{P}\mathrm{os}_{\mathcal{V}}$ vs $\mathcal{P}\mathrm{os}$) from scratch using frozen dataclasses:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_hirokawa/independent_check.py; echo "EXIT=$?"
[OK] Def 3 non-LN={r6,r8}, <lo strict total order, t0 (9 nodes) & t'0 (10 nodes) exact for k=0..50
[OK] Line-76 edge case confirmed: replacing 2nd '0' by from(0) ->^4 from(0):nil (no normal form)
[OK] Example 30 mu == exact List-sorted positions (explains why unsorted term is necessary)
[OK] Independent ground count size<=4 verified: 282
INDEPENDENT_HIROKAWA_AUDIT_DONE
EXIT=0
```

---

## 5. Final Verdict

**`PASS`** — Verbatim *RTA 2015* match, completely airtight 9-node ground counterexample $t_0$ and 10-node variant $t'_0$, Pass-1 line-78 parenthetical defect cleanly fixed and verified against the diff, and both `verify.py` (AST-clean) and the independent zero-shared-code verifier (`k=0..50`, 282 ground terms) pass with `EXIT=0`. Ready for Gate 3 novelty check.
