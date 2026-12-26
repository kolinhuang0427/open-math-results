# Independent Blind Pro Audit — `dorbec-mollard-ejc1962-z4-q2-perfect-code`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T02:39:49Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The proof of Theorem 1 (unconditional nonexistence of perfect codes — periodic or aperiodic — on $\mathbb{Z}^4 \square Q_2$) and Corollary 2 (nonexistence of perfect codes on $\mathbb{Z}^3 \square Q_4$ and of $i$-periodic period-$4$ perfect codes on $\mathbb{Z}^5$), settling the first two blank even-$k$ entries $(4, 2)$ and $(3, 4)$ in Table 1 (pp. 8–9) of Paul Dorbec and Michel Mollard (*Electron. J. Combin.* **12** (2005), `#R65`), is mathematically airtight, matches the compiled *E-JC* Version of Record PDF verbatim in statement and definitions, passes pure-integer verification (`verify.py`, zero division/modulo/shift/bitwise/float ops), and is independently verified from scratch by a zero-shared-code clean-room CNF soundness auditor and pure-LRUP proof checker in `/tmp/audit_dorbec.py`.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r65/pdf`, HTTP `200`, `114,769` bytes, `9` pages, SHA-256 `007293e62d57776ceb15ba75bc951ad5bc028a28b0ba28c4e4536098d700004e`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65`, HTTP `200`), and Crossref (`doi:10.37236/1962`, HTTP `200`):

- **Citation & dates:** Paul Dorbec and Michel Mollard, *"Perfect codes in Cartesian products of 2-paths and infinite paths"*, *The Electronic Journal of Combinatorics* **12** (2005), `#R65`, 9 pp. (`Submitted: Feb 24, 2005; Accepted: Nov 22, 2005; Published: Nov 29, 2005`). Exact match.
- **Canonical `vor_url`, DOI, license, and superseding status:** Canonical OJS `vor_url` is `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65`; DOI `10.37236/1962`; Diamond OA (*E-JC*). Crossref title search confirms zero subsequent errata or paywalled journal extension of this paper. *(Note for Gate 3 novelty watcher: Crossref returned a later 2011 European J. Combin. paper `doi:10.1016/j.ejc.2010.11.007` "On perfect codes in Cartesian products of graphs", which Gate 3 should inspect alongside all standard registries.)*
- **Exact verbatim statement, Table 1, and definitions (checked against high-resolution PDF page images pp. 8–9 and full text pp. 1–9):**
  - Section 6 quote (p. 8) matches verbatim (including original wording *"this table suggest that there are no perfect code"*).
  - Table 1 (p. 9) explicitly shows $(2, 2)$ and $(3, 2)$ as $-_f$ (Proposition 12) and leaves **$(4, 2)$** and **$(3, 4)$** blank (open).
  - Graph distance $d((x_1, \dots, x_{n+k}), (y_1, \dots, y_{n+k})) = \sum_{i=1}^{n+k} |x_i - y_i|$ (p. 2), single-error-correcting perfect code definition (pp. 2–3, pairwise distance $\ge 3$ and every vertex at distance $\le 1$ from a codeword; no periodicity assumed), Theorem 3 (p. 3), and Proposition 8 (p. 7) all match verbatim.

---

## 2. YAML Front Matter & Hygiene Verification (`PASS`)

- `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly: `status='candidate'`, `owner='scout-1'`, `updated='2026-12-26T02:31:00Z'`, flat string `source` with zero `\"`, flat YAML list `identifiers=['doi:10.37236/1962', 'zbl:1081.05091', 'eudml:125584', 'emis:7016']`, `contested=False`; `outcome: proved` is present.
- Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`.
- Accurate `## Scope and Non-Claims`: scopes claims to Table 1 entries $(4, 2)$ and $(3, 4)$ (unconditional, no periodicity assumed) plus period-$4$ codes on $\mathbb{Z}^5$, explicitly disclaiming $\mathbb{Z}^n \square Q_2$ for $n \ge 5$, the full even-$k$ conjecture, and odd-$k$ entries.

---

## 3. Adversarial Mathematical, CNF & Symmetry-Breaking Audit (`PASS`)

- **Step 1 (Matched pair & finite ball CNF $\Phi$):**
  - Every fiber $Q_2(p)$ contains $\le 1$ codeword (since $\operatorname{diam}(Q_2) = 2 < 3$). Since $C \neq \emptyset$, picking any $(p_0, c_0) \in C$ leaves $(p_0, \bar{c}_0)$ uncovered inside $Q_2(p_0)$, forcing a unique neighbor $(p_1, \bar{c}_0) \in C$. Automorphism of $\mathbb{Z}^4 \square Q_2$ moves this pair to $(0, 00)$ and $(e_1, 11)$.
  - $|B_2| = 41$, $|B_3| = 129$, $|B_3 \times Q_2| = 516$. Every vertex $w \in B_2 \times Q_2$ has its complete $11$-vertex closed radius-$1$ ball $N_{\le 1}(w)$ contained inside $B_3 \times Q_2$.
  - Every packing clause $(\neg y \lor \neg z)$ links two distinct vertices $w_1, w_2 \in B_3 \times Q_2$ with raw $\ell_1$ distance $1 \le d(w_1, w_2) \le 2 < 3$ (independently checked clause-by-clause on all axioms in `/tmp/audit_dorbec.py`), and every covering clause is the exact $11$-vertex closed ball $N_{\le 1}(w)$ of a vertex $w \in B_2 \times Q_2$ ($41 \times 4 = 164$ covering clauses). Therefore every perfect code on $\mathbb{Z}^4 \square Q_2$ containing $(0, 00)$ and $(e_1, 11)$ MUST satisfy $\Phi$. Airtight.
- **Step 2 (`PROOF.md:40` & exhaustive symmetry breaking into $7$ cases):**
  - At $u = -e_1 \in B_2$: $d((-e_1, 00), (0, 00)) = 1$, $d((-e_1, 01), (0, 00)) = 2$, $d((-e_1, 10), (0, 00)) = 2$, and $d((-e_1, 11), (e_1, 11)) = 2$ (common neighbor $(0, 11)$), so $Q_2(-e_1) \cap C = \emptyset$.
  - $(0, 00)$ covers $(-e_1, 00)$ and no other vertex of $Q_2(-e_1)$, and no other vertex of $Q_2(0)$ can belong to $C$. Thus each $(-e_1, c)$ ($c \in \{1, 2, 3\}$) must be covered by a unique $(p_c, c) \in C$ with $p_c \in N(-e_1) \setminus \{0\} \subseteq B_2$ ($7$ points), and $p_1, p_2, p_3$ are pairwise distinct since each fiber holds $\le 1$ codeword.
  - In Cases `C3a`–`C3d` ($-2e_1 \notin \{p_1, p_2, p_3\}$), $(-2e_1, 00)$ is at distance $2$ from $(0, 00)$ and each $(-2e_1, c)$ ($c \in \{1, 2, 3\}$) is at distance $2$ from $(p_c, c)$ (common neighbor $(-e_1, c)$), validly forcing all $4$ negated units $(\neg x_{-2e_1, c})$.
  - The stabilizer $G$ ($|G| = 6 \cdot 8 \cdot 2 = 96$) preserves $\ell_1$ distance, fixes $(0, 00)$ and $(e_1, 11)$, and partitions all $7 \cdot 6 \cdot 5 = 210$ ordered distinct triples into $7$ pairwise disjoint orbits of sizes $6 + 24 + 12 + 48 + 24 + 48 + 48 = 210$. Airtight.
- **Step 3 (Pure-LRUP refutations of all $7$ cases):** Every one of the $2{,}221$ derived steps across all $7$ cases is strictly RUP (unit propagation over strictly earlier listed hint IDs reaching conflict on the exact final hint, $0$ deletions, $0$ RAT, $0$ tautologies, $0$ redundant satisfied hints) and derives the literal empty clause $\bot$. Airtight.
- **Corollary 2 ($\mathbb{Z}^3 \square Q_4$ and period-$4$ codes on $\mathbb{Z}^5$):** Both the explicit $Q_4 \cong C_4 \square Q_2$ Gray isomorphism + local $1$-ball bijection of the period-$4$ covering map $\pi$ and the Proposition 8 / Theorem 3 equivalence for $i$-periodic period-$4$ codes on $\mathbb{Z}^5$ are completely airtight. *(Minor non-blocking phrasing note on `PROOF.md:111`: the verification summary loosely mentions "`build_cnf` packing/covering logic ... verified on $B_2, B_3$" for the $\mathbb{Z}^2 \square Q_1$ sanity check, whereas `verify.py` checks exact $1$-ball covering/packing directly over $[-5, 5]^2 \times \{0, 1\}$; this is outside the proof of Theorem 1 and Corollary 2.)*

---

## 4. Certificate, Verifier, AST Audit & Clean-Room Check (`PASS`)

- **Certificate `certificate.lrup`:**
  - Exact size: **`302,051` bytes** (`294.97 KiB` $\approx 295\,\mathrm{KB}$).
  - Exact lines/steps: **`2,228` lines** (`7` `CASE` headers + **`2,221` derived pure-LRUP steps**, `0` deletions, `0` RAT).
  - Exact SHA-256: **`9d53826a9c1942c4c8c3e9b31adc58edbf9d7e627cca3faea391bc2e92f0cf34`** (matches `PROOF.md:113`).
- **Author verifier:** `.venv/bin/python -B -W error -u targets/dorbec-mollard-ejc1962-z4-q2-perfect-code/verify.py` exited with code `0` and verbatim stdout:
  ```text
  VERIFIED C1a: axioms=13221 lrup_steps=238 derived=EMPTY
  VERIFIED C1b: axioms=13221 lrup_steps=294 derived=EMPTY
  VERIFIED C2a: axioms=13221 lrup_steps=249 derived=EMPTY
  VERIFIED C2b: axioms=13221 lrup_steps=341 derived=EMPTY
  VERIFIED C3a: axioms=13225 lrup_steps=358 derived=EMPTY
  VERIFIED C3b: axioms=13225 lrup_steps=369 derived=EMPTY
  VERIFIED C3d: axioms=13225 lrup_steps=372 derived=EMPTY
  SYMMETRY_210_OF_210=OK COROLLARY_2_Q4_C4Q2=OK TOTAL_LRUP_STEPS=2221
  ALL_CHECKS_PASSED
  ```
  Zero `__pycache__` / `.pyc` artifacts created.
- **External AST audit of `verify.py`:**
  - `imports=['ast', 'sys']` (zero `ImportFrom`, zero disallowed modules).
  - Zero `float`/`complex` constants, zero banned names (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, `divmod`), zero banned ops (`Div`, `FloorDiv`, `Pow`).
  - Exact-integer `%`/`divmod`/`<<`/`>>`/`&`/`|`/`^` op count: **`0` nodes (`exact_int_ops=[]`)** — pure integer `+`, `-`, `*` only.
- **Independent zero-shared-code clean-room CNF + pure-LRUP checker (`/tmp/audit_dorbec.py`):** Exited with code `0` and verbatim stdout tokens:
  - `DORBEC_EXT_AST_OK imports=['ast', 'sys'] exact_int_ops_count=0 exact_int_ops=[]`
  - `DORBEC_HYGIENE_OK`
  - `DORBEC_CLEAN_SYMMETRY_OK aut=96 orbits={'C1a': 6, 'C1b': 24, 'C2a': 12, 'C2b': 48, 'C3a': 24, 'C3b': 48, 'C3d': 48} sum=210 disjoint=True`
  - `DORBEC_CLEAN_LRUP_OK cases=7 steps=2221 taut=0 sat_hints=0 all_axioms_sound=True all_empty_derived=True cert_sha256=9d53826a9c1942c4c8c3e9b31adc58edbf9d7e627cca3faea391bc2e92f0cf34`
  - `DORBEC_CLEAN_COR2_OK q4_iso_c4q2_edges=64`
