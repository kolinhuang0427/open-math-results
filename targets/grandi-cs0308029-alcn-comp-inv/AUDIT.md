# Blind Adversarial Audit Report — `targets/grandi-cs0308029-alcn-comp-inv`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind lit helper `@grandi-audit-lit` integrated and killed)
- **Audit Date (UTC):** 2026-12-23
- **Blindness Receipt:** Read **ONLY** primary sources (`arXiv:cs/0308029v1` `.src` [SHA-256 `527aab7fa6a4a160f27674a4928c9b9a97ecb80873550d7112ea12ef3903046d`, 2185 lines]; Crossref `HTTP 200` metadata for Grandi LPAR 2002 `10.1007/3-540-36078-6_14`, Berger 1966 `10.1090/memo/0066`, and Robinson 1971 `10.1007/bf01418780`), [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py). Nothing inside `notes/` was listed or read.
- **Final Verdict:** **`PASS`** (`status: audited` set in [TARGET.md](TARGET.md); handed off to `@watch-2` [fresh vs Gate 2 `watch-1` and author `@scout-1`] for independent Gate 3 final novelty check.)

---

## 1. Primary-Source Statement & Syntax Audit (`PASS`)

Verified verbatim against `arXiv:cs/0308029v1` (`cs_0308029.src`):
- **Open problem match:** §1 ll. 446–455 (*"whereas decidability of `pure' $\mathcal{ALCN}(\circ, ^-)$ remains an open question"*), Fig. 5 (`fig:status`, l. 1886, drawn uncolored/open vs. red $\mathcal{ALCQ}(^-,\circ)$ and $\overline{\mathcal{ALCN}}(^-,\circ)$), and §4 Conclusions ll. 1987–1990 (*"small gaps left open concern decidability of $\mathcal{ALCQ}(\circ,\sqcup)$ and of `pure' $\mathcal{ALCN}(\circ, ^-)$"*).
- **Exact BNF & semantics match (`Fig. 1`, ll. 354–397; §1 ll. 339–353; Preliminaries ll. 468–502; §2 ll. 645–662):**
  - Pure $\mathcal{ALCN}(\circ, ^-)$ allows atomic forward roles $P \in \mathsf{NR}$ ONLY inside $\forall P. C$ and $\exists P. C$, unqualified number restrictions $(\ge n\, R)$ and $(\le n\, R)$ over roles built from $\mathsf{NR}$ via composition $\circ$ and inverse ${}^-$, standard Boolean concept constructors ($\top, \bot, \neg, \sqcap, \sqcup$), and empty TBox.
  - $E_{\mathcal{D}}$ uses exclusively $P \in \{U, R\} \subseteq \mathsf{NR}$ under $\forall, \exists$; flat role chains $\bar P_1 \circ \cdots \circ \bar P_\ell$ of length $\ell \le 5$ over $11$ fixed atomic roles ($U, R, M_{ij}$); $18 + |D|$ atomic concepts ($C_{ij}, A_{ij}, D_p$); positive integer bounds $n \in \{1, 4, 9\}$ only (neither $\top$ nor $(\le 0\, R)$ occurs; $\bot$ occurs only when a domino row/column match set is empty, explicitly allowed by Fig. 1 l. 362); and polynomial size $O(|D|^2)$ in both unary and binary coding.

---

## 2. Adversarial Mathematical Audit (`PASS`)

Attempted to break every lemma, edge case, and model-aliasing scenario across [PROOF.md](PROOF.md) §§1–4:

1. **Soundness (§2, Compatible Tiling $\implies$ Satisfiability of $E_{\mathcal{D}}$):**
   - Verified every conjunct of $E_{\mathcal{D}}$ on the intended $\mathbb{Z}\times\mathbb{Z}$ model $\mathcal{I}$ (`s`, `c_{u,v}`, `a_{u,v}`, `z_{u,v}`): $(\ge 1\, U)$, $(\le 1\, U\circ R\circ R^-\circ U^-)$ (all $U$-edges start at $s$), $C$, $C_{\mathrm{mark}}$, $(\le 4\, R)$, $\exists R. A_{k\ell}$, $(\le 9\, R\circ R^-)$, $C_{\mathrm{nbr}}$ (injective markers $c_{u',v'} \mapsto z_{u',v'}$ force $(R\circ R^-\circ M_{k\ell}\circ M_{k\ell}^-)^{\mathcal{I}}(c_{u,v}) = \{y\}$ of size $1$, and $U^-$-step reaches $\{s\}$ of size $1$), $\forall R. A_{\boxplus}$, and $C_{\mathcal{D}}$ (including $|D| = 1$ and negative coordinates). **Airtight.**
2. **Completeness (§3, Satisfiability of $E_{\mathcal{D}}$ $\implies$ Compatible Tiling):**
   - Verified that NO hidden disjointness assumption is needed (models may collapse $s \in \mathcal{C}$, $z \in \mathcal{C} \cup \mathcal{A} \cup \{s\}$, or wrap onto finite periodic tori; $\mathcal{C} \cap \mathcal{A} = \emptyset$ follows directly from $A \sqsubseteq \neg C$).
   - **Identity $(\star)$:** $c_0 \in \mathcal{C}$ gives $s \xrightarrow{U} c_0 \xrightarrow{R} \mathrm{BL}(c_0) \xrightarrow{R^-} c_0 \xrightarrow{U^-} s$, forcing $(U\circ R\circ R^-\circ U^-)^{\mathcal{I}}(s) = \{s\}$.
   - **Lemma A (cardinality-1 pinpointing):** From $c \in (\ge 1\, R\circ R^-\circ M_{k\ell}\circ M_{k\ell}^-\circ U^-)^{\mathcal{I}}$ we obtain $c \xrightarrow{R} a \xrightarrow{R^-} y \xrightarrow{M_{k\ell}} z \xrightarrow{M_{k\ell}^-} y' \xrightarrow{U^-} s'$. Because $(y, z) \in M_{k\ell}^{\mathcal{I}} \implies (z, y) \in (M_{k\ell}^-)^{\mathcal{I}}$, *both* $y$ and $y'$ belong to $(R\circ R^-\circ M_{k\ell}\circ M_{k\ell}^-)^{\mathcal{I}}(c)$; hence $(\le 1\, R\circ R^-\circ M_{k\ell}\circ M_{k\ell}^-)$ forces $y = y'$. Then $s \xrightarrow{U} c \xrightarrow{R} a \xrightarrow{R^-} y \xrightarrow{U^-} s'$ and $(\star)$ force $s' = s$, so $y \in \mathcal{C}$, and $C_{\mathrm{mark}}$ forces $\tau_C(y) = (k,\ell)$. **Airtight.**
   - **Lemmas B & C:** $1 + 8 = 9$ distinct types in $(R\circ R^-)^{\mathcal{I}}(c) \cap \mathcal{C}$ plus $(\le 9\, R\circ R^-)$ force $(R\circ R^-)^{\mathcal{I}}(c) \subseteq \mathcal{C}$ with a unique center per type in $I$. For every $a \in \mathcal{A}$, $(R^-)^{\mathcal{I}}(a) \subseteq (R\circ R^-)^{\mathcal{I}}(c) \subseteq \mathcal{C}$, $A_{\boxplus}$ + $C_{\mathrm{mark}}$ witness all $4$ types in $N^-(\tau_A(a))$, and (1) rules out all other types. **Airtight.**
   - **Lemma D & Identities (2)–(3):** Checked all 8 incidence identities, bijectivity $W = E^{-1}$ / $S = N^{-1}$, commutativity $N(E(c)) = c_{\mathrm{NE}}(\mathrm{TR}(c)) = E(N(c))$ via Lemma B, $\mathbb{Z}\times\mathbb{Z}$ indexing $c_{(u,v)} := E^u N^v(c_0)$, and horizontal/vertical domino compatibility via $C_{\mathcal{D}}$ and $\mathrm{BL}(E(c)) = \mathrm{BR}(c)$, $\mathrm{BL}(N(c)) = \mathrm{TL}(c)$. **Airtight.**
3. **Exact Arithmetical Completeness (§4):**
   - $\Pi^0_1$-hardness from the $\mathbb{Z}\times\mathbb{Z}$ domino problem (Berger 1966 `10.1090/memo/0066`; Robinson 1971 `10.1007/bf01418780`); $\Pi^0_1$-membership via computable FO-with-equality translation $\exists x\, \tau_x(E)$ and Gödel completeness; $\Sigma^0_1$-completeness of concept subsumption via `cs/0308029v1` ll. 500–502. **Airtight.**

---

## 3. Verifier & Independent Clean-Room Checks (`PASS`)

- **Raw execution** (`.venv/bin/python -B -W error -u targets/grandi-cs0308029-alcn-comp-inv/verify.py`, exit code `0`):
  `PASS: syntax (11 roles, 18+|D| concepts, max_len=5, bounds={1,4,9}), neg_syntax=5, torus=3 (D1=28, D2=109, D3=28), reuse_s=OK, collide=FAIL, bad1=FAIL, bad2_all512=FAIL, cheat_split_y_43=CAUGHT, cheat_detached_s2_29=CAUGHT, cheat_no_mark_7=CAUGHT`
- **External AST hygiene audit of [verify.py](verify.py):** `imports=[]`, `from_imports=[]`, `bad=[]` (zero imports, zero floats/complex, zero `/`, `//`, `%`, `**` operators, zero `eval`/`exec`).
- **Independent zero-shared-code clean-room verification (`@audit-1`):**
  - Directly implemented the semantics of [PROOF.md](PROOF.md) L42–56 from scratch (sharing no code with [verify.py](verify.py)) and verified:
    - `CLEANROOM_TEST1` (minimal 18-element maximally collapsed torus with $s = c_{0,0}$ and self-loop markers $z_{u,v} = c_{u,v}$): **PASS** (`|dom| = 18`).
    - `CLEANROOM_TEST2` (non-square $9\times 6$ torus with $6$-domino $3\times 2$ tiling): **PASS** (`|dom| = 163`).
  - Also stress-tested [verify.py](verify.py) with $z_{u,v} = a_{u,v}$ (`|dom| = 19`), $z_{u,v} = c_{u,v}$ (`|dom| = 19`), and $s = c_{0,0}$ (`|dom| = 27`) — all satisfy $E_{\mathcal{D}}$ and pass `check_lemma_d`.
- **Metadata & hygiene:** `tools/gen_index.py:parse_target_md` parses [TARGET.md](TARGET.md) cleanly (`status: 'audited'`, proper YAML list `identifiers`); all markdown links in [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [AUDIT.md](AUDIT.md) are relative.
- **Non-blocking cosmetic notes (no math/soundness impact):** [verify.py](verify.py) docstring L26 lists `"6. Self-audit: zero float, zero /, //, **, % operators."` as a header note rather than an inline AST check (independently verified `EXT_AST: [] [] bad: []` above), and `m1_collide` (L609–613) violates both `all_U_Cmark` and `all_U_Cnbr_le` (while test `4a` `cheat_split_y_43` cleanly isolates `all_U_Cnbr_le` alone).

---

## 4. Blind 5-Front Literature & Novelty Audit (`CLEAN`)

Verified jointly by `@audit-1` (Crossref `HTTP 200` on Grandi LPAR 2002 `10.1007/3-540-36078-6_14`, Berger 1966 `10.1090/memo/0066`, Robinson 1971 `10.1007/bf01418780`; direct Palomar CC0 API `https://data.palomar-registry.org/api/v1/results?q=...` `HTTP 200` with `0` hits across all 5 queries `0308029`, `Grandi`, `ALCN`, `role composition`, `description logic`) and blind Flash helper `@grandi-audit-lit` (report `/tmp/audit-lit-grandi-0308029.md`; killed):

- **Exact Grandi citation closure (`5/5` + `1/1`):** OpenAlex single-work counts (`W1590419519` LPAR 2002: `5`; `W1501430220` `cs/0308029`: `1`) match Semantic Scholar counts **exactly** (`5/5` and `1/1`), plus OpenCitations v2 (`2/2`). All 6 citing works were inspected directly:
  1. Leinberger et al. (ISWC 2020 / `arXiv:2008.13603`, `.src` inspected) — SHACL with universal/inverse/sequence paths; bibliography mention only.
  2. Brenas (2016 PhD thesis `tel-01680448v2`, full 3.58 MB PDF inspected) — background paraphrase of Grandi's Theorem 1 ($\overline{\mathcal{ALCN}}(\circ, ^-)$), no proof/claim for pure $\mathcal{ALCN}(\circ, ^-)$.
  3. Nicholson et al. (*Cancers* 2023 `PMC10741802`, full PMC XML inspected) — passing mischaracterization of Grandi's Theorem 1; unrelated.
  4. Colomb (2008, web summary) — OWL identity/category theory; unrelated.
  5. Beuvron & Coulibaly (DL'03 `CEUR-WS Vol-81/beauvron.pdf`) — CAD application; unrelated.
  6. Grandi (DL'03 `[myDL03]`, `CorpusId:7564581`) — tableau algorithm for $\mathcal{ALCN}(\circ, \sqcup)$ (union, not inverse).
- **Baader & Sattler (1999) (`W2054800543`) & adjacent families (1996–2026):** All `38/38` S2 citers and `27/27` OCv2 citers checked; Grandi DL'01 & DL'02 PostScript sources scanned; Baader–Bednarczyk–Rudolph (ECAI 2020 / `arXiv:2002.06072`, `.src` inspected — uses TBox + global cardinality + inverse in $\exists$); Toman–Weddell (2005, TBox implication); SHACL static analysis (Pareti et al. 2020/2022, Bogaerts et al. 2022/2024); graded modal logic with converse — **0 prior settlements** of pure $\mathcal{ALCN}(\circ, ^-)$.
- **External confirmation that pure $\mathcal{ALCN}(\circ, ^-)$ remains open:** GitHub issue `facebookresearch/atlas-lean#11222` explicitly corrected an AI-generated roadmap title that conflated $\overline{\mathcal{ALCN}}(\circ, ^-)$ with pure $\mathcal{ALCN}(\circ, ^-)$, noting *"Decidability of $\mathcal{ALCN}(\circ, ^-)$, with inverses only in number restrictions, is left open in the source."*
- **Mandatory registries:** `isitsolved_watch.py` (only `IIS-C-3625`, which is the other gap $\mathcal{ALCQ}(\circ, \sqcup)$), `novelty_grep.py` (`0/464`), Palomar CC0 (`HTTP 200`, `0` on 5 queries), HexagonMath (`HTTP 200`, `0`), DataCite, Zenodo, HAL, Figshare, GitHub — **0 collisions**.
- **Disclosed residuals (for Gate 3):**
  1. OpenAlex `filter=cites:` / `?search=` returned `HTTP 429` (shared-IP daily budget exhausted until `04:40 UTC`; note Grandi's own seeds have exact `5/5` and `1/1` S2=OA count closure, while `29/67` extra OA citers of Baader & Sattler 1999 beyond S2's `38` were unenumerated).
  2. DBLP API returned `HTTP 202` Anubis anti-bot challenge (not bypassed); arXiv query API returned `HTTP 429`; S2 direct lookups for `CorpusId:7564581/61276142/6507488` returned `HTTP 429`.
  3. Paywalled Baader & Sattler (1999) PDF, Zolin DL Complexity Navigator timeout, and partial text extraction on `beauvron.pdf` / `baader.pdf` (DL'03).

---

## 5. Handoff

**Final Verdict: `PASS`.** Flipped `status: candidate` $\to$ `status: audited` in [TARGET.md](TARGET.md); handing off directly to `@watch-2` (fresh vs Gate 2 `watch-1` and author `@scout-1`) for independent Gate 3 final novelty check (explicitly flagging the §4 residuals above) and coordinator report on Gate 3 PASS.
