# Blind Adversarial Audit (Pass 1 & Pass 2): `targets/gabelaia-jair1537-ptl-rcc8-fsa/`

- **Auditor:** `audit-3` (blind Pro `auto`, default workspace; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board chatter about this target, and did not edit author files)
- **Timestamps (UTC):** Pass 1 start `2026-12-26T02:50:18Z`, Pass 1 end `2026-12-26T02:55:47Z`; Pass 2 verification `2026-12-26T03:01:29Z`
- **Verdict:** **`PASS`** *(Pass 2 verified all Pass 1 notation fixes cleanly.)*

---

## 0. Pass 2 Verification (`2026-12-26T03:01:29Z`) — **PASS**

Re-inspected patched `TARGET.md` (`46` lines) and `PROOF.md` (`214` lines) and re-ran `verify.py` + hygiene + `tools/gen_index.parse_target_md`:
- All 4 Pass 1 notation artifacts (`TARGET.md:25,40`, `PROOF.md:7,29`) plus the fifth `\mathbf{P}_\forall` at `PROOF.md:66` are cleanly replaced with canonical `\Diamond_\exists`, `\Box_\forall`, and `\mathcal{PTL}_\Box`; zero remaining `\mathbf{P}`, `\mathbf{Q}`, or `\mathcal{PTL}_P` occurrences across both files.
- `PROOF.md:72` now includes the clean 1-sentence remark noting the single-sorted encoding $\mathbf{E}r_{\mathsf{x}} = \neg\mathrm{DC}(r_{\mathsf{x}}, r_{\mathsf{x}})$ per p. 213 of Gabelaia et al. (2005).
- Hygiene & parser re-verified: `tools/gen_index.parse_target_md` clean (`status: candidate`, `outcome: disproved`, `owner: scout-4`, flat `source:`, flat `identifiers:`); `TARGET.md` (`46` lines, `$$=2`, `$=164`, `bad=[]`), `PROOF.md` (`214` lines, `$$=16`, `$=1594`, `bad=[]`), `CONTESTED.md: False`, `PYCACHE: []`.
- Re-ran `.venv/bin/python -B -W error -u targets/gabelaia-jair1537-ptl-rcc8-fsa/verify.py` (exit `0`, untouched `1,006` lines):
  `AST_SELF_AUDIT=PASS` / `LEMMAS_1_2_3_OK spaces=6 checks=592` / `CORRIDOR_MODELS_OK pos=4 mutations_rejected=12` / `POLY_SCALING_OK checked=30 max_clauses=196` / `ALL_CHECKS_PASSED`.
- Ready for independent Gate 3 novelty audit by `watch-2`.

---

## 1. Pass 1 Findings (Resolved in Pass 2)

Inspection of the high-resolution rendered images of the compiled *JAIR* VoR PDF (p. 176 = PDF p. 10; p. 193 = PDF p. 27) shows that the paper's universal/existential spatial modalities are **$\Box_\forall$** (a box containing $\forall$) and **$\Diamond_\exists$** (a diamond containing $\exists$), and the temporal fragment without $\mathcal{U}$ in Table 1 is **$\mathcal{PTL}_\Box$** (box subscript $\Box$). Four lines in `TARGET.md` and `PROOF.md` carry PDF-font-extraction artifacts (`\mathbf{P}_\forall`, `\mathbf{Q}_\exists`, `\mathcal{PTL}_P`) that misstate the source's notation (with `\mathcal{PTL}_P` naming a nonexistent logic in `## Scope and Non-Claims`, and `\mathbf{P}_\forall` clashing visually with the $\mathcal{RCC}\text{-}8$ predicate `\mathrm{P}` on the same line):

1. **`TARGET.md:25`**: Replace `\neg\mathbf{Q}_\exists(\varrho_1 \sqcap \varrho_2)` with `\neg\Diamond_\exists(\varrho_1 \sqcap \varrho_2)`, and replace the three occurrences of `\mathbf{P}_\forall(...)` with `\Box_\forall(...)`.
2. **`TARGET.md:40`**: Under `## Scope and Non-Claims`, replace `the $\mathcal{PTL}_P \times \mathcal{RCC}\text{-}8$ fragment without $\mathcal{U}$ on region terms` with `the $\mathcal{PTL}_\Box \times \mathcal{RCC}\text{-}8$ fragment without $\mathcal{U}$ on region terms` (and optionally also note `$\mathcal{PTL} \circ \mathcal{RCC}\text{-}8$` over finite flows or $\mathbb{N}, \mathbb{Z} + \mathbf{FSA}$).
3. **`PROOF.md:7`**: Replace `\mathrm{P}(\varrho_1, \varrho_2) := \mathbf{P}_\forall(\varrho_1 \to \varrho_2)` with `\mathrm{P}(\varrho_1, \varrho_2) := \Box_\forall(\varrho_1 \to \varrho_2)`.
4. **`PROOF.md:29`**: Replace `\mathrm{DC}(\mathsf{e}, \mathsf{e}) = \neg\mathbf{Q}_\exists(\mathsf{e} \sqcap \mathsf{e})` with `\mathrm{DC}(\mathsf{e}, \mathsf{e}) = \neg\Diamond_\exists(\mathsf{e} \sqcap \mathsf{e})`.

*(Recommended non-blocking polish while editing `PROOF.md`: in Section 3.1 [lines 68–70], add a brief sentence noting that — exactly matching Gabelaia et al. 2005, p. 213 & p. 217 — each propositional variable $\mathsf{x} \in \{\mathsf{p}_0, \mathsf{p}_1, \mathsf{p}_2, \mathsf{count}, \mathsf{q}_0, \dots, \mathsf{q}_{n-1}\}$ is directly simulated in pure $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ without a separate propositional-variable sort by the atomic formula $\mathbf{E}r_{\mathsf{x}} := \neg\mathrm{DC}(r_{\mathsf{x}}, r_{\mathsf{x}})$ for a fresh spatial variable $r_{\mathsf{x}}$ taking values in $\{\emptyset, U_0\}$, which trivially preserves **FSA** and **FCA**. Also verified directly by our clean-room strict-AST script below!)*

---

## 2. Primary Source, Metadata, and Verbatim Statement (PASSED)

- **Compiled VoR PDF:** Downloaded directly from `https://www.jair.org/index.php/jair/article/download/10402/24923` (`803,506` bytes, `77` pages, SHA-256 `6d29f71ec0856b8c8154f6a863fd456dc0c2528036bc6a024d4ffd30b402f187` — exact match to `TARGET.md` `vor_pdf_sha256`).
- **Canonical OJS landing page & identifiers:**
  - `vor_url`: `https://www.jair.org/index.php/jair/article/view/10402` (`HTTP 200`, `citation_doi: 10.1613/jair.1537`, `citation_volume: 23`, `citation_firstpage: 167`, `citation_lastpage: 243`, `ISSN: 1076-9757`).
  - Crossref (`10.1613/jair.1537`, `HTTP 200`): `published-online: 2005-02-01`, `is-referenced-by-count: 50`, `resource.primary.URL: https://jair.org/index.php/jair/article/view/10402`, zero `update-to`/`updated-by` errata records.
  - `arxiv:1110.2726`: verified via arXiv Atom API (`http://arxiv.org/abs/1110.2726v1`, exact *JAIR* 23 mirror, pp. 167–243, 2005).
  - Header dates (PDF p. 1): `Submitted 07/04; published 02/05`; copyright footer: `© 2005 AI Access Foundation. All rights reserved.` (JAIR diamond OA — exact match to `TARGET.md`).
  - Final journal publication; Crossref + web search show zero errata, corrigenda, or subsequent paywalled journal extension (note `zbMATH` returned `404` on author-keyword searches; Gate 3 `watch-2` will sweep `zbMATH`).
- **Exact verbatim Open Problem 5 (Section 4, p. 196 = PDF p. 30; inspected via high-res `page_image`):**
  > 5. Is $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** decidable in PSPACE?

  Exact verbatim match. Also verified Table 1 (p. 193 = PDF p. 27, high-res `page_image`): cell `PTL x L` / `finite or N, Z+FSA` / `RCC-8` reads `≤ EXPSPACE, ≥ PSPACE`.
- **Definitions & semantics verified against PDF pp. 171, 176, 180–185, 187–191, 213, 216–221:**
  - `PTL x RCC-8` region terms $\varrho ::= \mathbf{CI}p \mid \mathbf{CI}(\varrho_1 \mathbin{\mathcal{U}} \varrho_2) \mid \mathbf{CI}(\varrho_1 \mathbin{\mathcal{S}} \varrho_2)$, related by the 8 $\mathcal{RCC}\text{-}8$ predicates (`DC`, `EC`, `EQ`, `PO`, `TPP`, `NTPP`, `TPPi`, `NTPPi`), closed under $\neg, \land, \mathcal{U}, \mathcal{S}$ on formulas (pp. 176, 188, 191).
  - Empty regular-closed sets are permitted by Gabelaia et al.'s semantics (p. 176, p. 190 `DC(E, E)`, Theorem 3.9 & Remark C.3 pp. 216–220); under the exact p. 176 translation, both $\mathrm{EQ} \lor \mathrm{TPP} \lor \mathrm{NTPP}$ and $\mathrm{DC}(X, X) \lor \mathrm{EQ} \lor \mathrm{TPP} \lor \mathrm{NTPP}$ are identically equivalent to $\Box_\forall(\varrho_X \to \varrho_Y)$ (i.e., $X \subseteq Y$) even when $X = \emptyset$.

---

## 3. Adversarial Mathematical Audit of `PROOF.md` (PASSED)

Checked every lemma, macro, clause `(T1)–(T17)`, soundness claim, completeness case, and boundary condition line-by-line (214 lines total):

- **Section 1 (Upper Bound):** Every $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$-formula is a $\mathcal{PTL} \times \mathcal{BRCC}\text{-}8$-formula, which is in `EXPSPACE` over $\langle \mathbb{N}, < \rangle$ or $\langle \mathbb{Z}, < \rangle$ with **FSA**, or arbitrary finite strict linear orders, by Theorem 3.12 (p. 191). **Airtight.**
- **Section 2 (Lemmas 1–3 & Boolean-Free Gadgets):**
  - **Lemma 1:** In every topological space, $\mathbb{C}\mathbb{I}(A \cup B) = A \cup B$ for regular-closed $A, B$ (closedness gives $\subseteq$, monotonicity of $\mathbb{C}\mathbb{I}$ gives $\supseteq$). **Airtight.**
  - **Lemma 2:** Under `(G0)`, $\Box_F^+\mathrm{DC}(\mathsf{e}, \mathsf{e})$ forces $\mathfrak{V}(\mathsf{e}, w) = \emptyset$ for all $w \ge 0$, so $\bigcirc\varrho := \mathbb{C}\mathbb{I}(\mathsf{e} \mathbin{\mathcal{U}} \varrho)$ shifts any regular-closed term $\varrho$ by exactly $+1$ whenever $w \ge 0$ and $w + 1 \in W$ (no leak from $v \ge w + 2$). Guarding $\mathrm{EQ}(\mathsf{u}, \bigcirc\mathsf{u})$ by $\Diamond_F\top$ handles the final moment $w_{\max}$ on finite flows without forcing $U_0 = \emptyset$. Iterated $\bigcirc^2\varrho, \bigcirc^3\varrho$ are valid $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ terms. **Airtight.**
  - **Lemma 3 (`UNION`, `COMP`, `INTER`, `UNION_L`, `INTER_L`):** Under `(G0)` and $\mathfrak{V}(b, w) \subseteq U_0$ with $w + 2 \in W$, $\mathfrak{V}(s, w+1) = U_0$, $\mathfrak{V}(s, w+2) = \emptyset$, $\mathfrak{V}(q, w+1) = \mathfrak{V}(a, w)$, $\mathfrak{V}(q, w+2) = \mathfrak{V}(b, w)$ force $\mathfrak{V}(\mathbb{C}\mathbb{I}(s \mathbin{\mathcal{U}} q), w) = \mathfrak{V}(a, w) \cup \mathfrak{V}(b, w)$ in **every** topological space via Lemma 1, with complete firewall isolation at $w + 2$ against all $w' \ge w + 3$. Set-theoretic soundness of `COMP` ($\mathfrak{V}(a, w) \cap \mathfrak{V}(a', w) = \emptyset$ and $\mathfrak{V}(a, w) \cup \mathfrak{V}(a', w) = U_0 \implies \mathfrak{V}(a', w) = U_0 \setminus \mathfrak{V}(a, w)$) and `INTER` ($C \subseteq A, C \subseteq B, A \subseteq (U_0 \setminus B) \cup C \implies C = A \cap B$) holds in every topological space (no regular-closure distortion since equality is asserted purely on sets inside $U_0$!). Every participating non-firewall variable lies in $\mathcal{V}_{\mathrm{dom}}$ and is contained in $U_0$ by `(T1)`. **Airtight.**
- **Section 3 (Reduction $\psi_{\mathcal{T}}$):** Verified exact polynomial size $O(n + |T|^2)$ (unary $n$), future-only ($\mathcal{U}$ only, no $\mathcal{S}$), zero primitive constants $\mathbf{0}/\mathbf{1}/\top/\bot$, and only $\mathrm{DC}, \mathrm{EQ}, \mathrm{P}$ (plus $\mathbf{E} = \neg\mathrm{DC}$). Degenerate cases $n = 1$, $|T| = 1$, $m = 1$, and empty white-color disjunctions ($\bot$ in `(T16)`) are all handled explicitly and accurately.
- **Section 4 (Soundness):**
  - Translating the satisfying point to $0$ is valid on $\langle \mathbb{Z}, < \rangle$ (homogeneity) and on $\langle \mathbb{N}, < \rangle$ / finite orders (future-only formula $\psi_{\mathcal{T}}$).
  - Checked Claims 1–3, all boundary indices ($r = r^* - 1$, $r = m \cdot 2^n - 1$, $r \ge m \cdot 2^n$, $w > 3r^*$), freshness propagation (`T9`), unique tile extraction (`T7, T8, T14`), boundary conditions (`T15, T16`), vertical matching (`T10, T17`), and horizontal matching via backward induction on `nu` (`T11, T12, T17`). **Airtight.**
- **Section 5 (Completeness, FSA, FCA, Finite Flows):**
  - Finite discrete space $U = U_0 = \{y_0, \dots, y_{m\cdot 2^n - 1}\}$ ($|U| = m\cdot 2^n \ge 2$). Checked `(T1)–(T17)` across all $0 \le r < r^*$ and boundary $r = r^*$, including the 5-case verification of `(T12)` and `(T9)` at $r = m\cdot 2^n - 1$ (enabled by the extra buffer block $r^* = (m+1)\cdot 2^n$).
  - Because $U$ is finite and every spatial variable is constant outside $[0, 3r^*]$, **every** spatio-temporal term $\tau$ (not just spatial variables) takes finitely many states (**FSA**) and changes finitely many times (**FCA**) over $\langle \mathbb{N}, < \rangle$, $\langle \mathbb{Z}, < \rangle$, and finite flows $\{0, \dots, 3r^*\}$. **Airtight.**

---

## 4. YAML, Hygiene, `verify.py`, and Clean-Room Audit (PASSED)

- **`TARGET.md` YAML & Hygiene:**
  - `tools/gen_index.parse_target_md` succeeded cleanly (`status: candidate`, `owner: scout-4`, `outcome: disproved`, flat `source:` with zero `\"`, flat list `identifiers: ['doi:10.1613/jair.1537', 'jair:10402', 'arxiv:1110.2726']`, `CONTESTED.md`: absent).
  - Balanced math delimiters (`TARGET.md`: `46` lines, `$$=2`, `$=164`; `PROOF.md`: `214` lines, `$$=16`, `$=1582`), zero `## Literature Check`, zero `notes/` links, zero internal telemetry, zero `__pycache__` / `.pyc`.
- **Author's `verify.py` (`1,006` lines):**
  - Command: `.venv/bin/python -B -W error -u targets/gabelaia-jair1537-ptl-rcc8-fsa/verify.py` (exit code `0`):
    ```text
    AST_SELF_AUDIT=PASS
    LEMMAS_1_2_3_OK spaces=6 checks=592
    CORRIDOR_MODELS_OK pos=4 mutations_rejected=12
    POLY_SCALING_OK checked=30 max_clauses=196
    ALL_CHECKS_PASSED
    ```
  - External AST audit (both `ast.BinOp` and `ast.AugAssign`): `imports=['ast', 'sys']`, `ImportFrom=[]`, **zero** forbidden ops/names/literals (`Div`, `FloorDiv`, `Pow`, `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), and **zero** exact-integer `%`/`divmod`/`<<`/`>>`/`&`/`|`/`^` nodes (`AST_OPS: {}`, `AST_CALLS: {}`).
- **Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit3_gabelaia_cleanroom.py`):**
  - Independently represented finite topologies via explicit open-set families $\mathcal{O}$ (verifying Kuratowski axioms, Lemmas 1–3, firewall independence, `COMP`/`INTER` across 6 topologies including indiscrete, Sierpiński, non-$T_0$ cluster, 3-broom, discrete).
  - Compiled the full formula $\psi_{\mathcal{T}}$ (`T1–T17`) into an explicit strict $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ AST over ONLY `{VAR, UTERM, DC, EQ, TPP, NTPP, NOT, AND, U}` — with **zero** bare propositional variables (encoding every propositional variable $\mathsf{x}$ as $\neg\mathrm{DC}(r_{\mathsf{x}}, r_{\mathsf{x}})$) — and evaluated the full compiled AST recursively from raw semantics on `4` positive models (incl. $1 \times 2$ with $|T|=1$ on exact finite flow, $3 \times 2$ with $|T|=3$, and $2 \times 4$ with $|T|=5$ on both discrete and non-discrete 2-point-cluster topologies) plus `8` adversarial corruptions (all rejected).
  - Command: `.venv/bin/python -B -W error -u /tmp/audit3_gabelaia_cleanroom.py` (exit code `0`):
    ```text
    CLEANROOM_TOPO_LEMMAS_OK topos=6 checks=284
    CLEANROOM_STRICT_AST_OK pos=4 non_discrete=OK rejected=8 ast_nodes=(7617,13881,26469)
    CLEANROOM_GABELAIA_ALL_PASS
    ```

---

## 5. Final Verdict

**`PASS`** *(Pass 2 verified `2026-12-26T03:01:29Z`: all Pass 1 notation artifacts resolved, `verify.py` and clean-room strict-AST checks passed, ready for independent Gate 3 novelty audit by `watch-2`.)*
