# Gate 1 Independent Check — `check-2`

- **Target:** `targets/grandi-cs0308029-alcn-comp-inv/`
- **Checked UTC:** `2026-12-22T20:16:02Z`
- **Round:** R1
- **Verdict:** **PASS** (primary source verbatim, `CHARTER.md` L15 compliant, proof completely airtight, clean-room exact check `PASS`, author `verify.py` exit `0` `VERIFY_AST_CLEAN` `PASS`)

## 1. Primary-Source Match, Novelty & `CHARTER.md` Compliance

Verified directly against extracted gzipped single-file `tools/.arxiv_cache/eprint/cs_0308029.src` (`2185` lines):
- `Fig. 1` (`ll. 354–397`, incl. `\Bot` at `l. 362`), `§1 Introduction` (`ll. 446–455`, exact verbatim quote incl. original duplicate `"is undecidable"`), `Preliminaries` (`ll. 468–502`), `§2 Definition` (`ll. 668–679`), `Fig. 5` (`l. 1876` `\ALCQX{\comp,\Or}`, `l. 1886` `\ALCNX{^-,\comp}` in black/open), and `§4 Conclusions` (`ll. 1987–1990`) all match `TARGET.md` and `PROOF.md` verbatim.
- `tools/isitsolved_watch.py query --no-fail`: `cs/0308029`, `0308029`, `Grandi`, `description logic` → only `IIS-C-3625` (`alcq-comp-union`, distinct problem at Fig. 5 `l. 1876`); `ALCN`, `Sattler`, `Baader`, `Lutz`, `role composition`, `number restrictions` → clear.
- `CHARTER.md` L15 / L48: full exact-statement settlement (`NO — UNDECIDABLE`: satisfiability $\Pi^0_1$-complete, subsumption $\Sigma^0_1$-complete, empty TBox, atomic forward roles only under $\forall/\exists$, unqualified bounds in `{1,4,9}`, chain length $\le 5$). Non-claim for *finite* satisfiability transparently noted.

## 2. Mathematical Audit of `PROOF.md`

- **Syntax:** Every $\forall P.(\cdot), \exists P.(\cdot)$ uses strictly atomic forward roles $P \in \{U, R\}$. Every number restriction is unqualified over flat role chains of length $\le 5$ with bounds in $\{1, 4, 9\}$ ($11$ roles, $18 + |D|$ concepts).
- **Soundness (§2):** Exact $\mathbb{Z} \times \mathbb{Z}$ model satisfies $E_{\mathcal{D}}$ at root $s$. Verified.
- **Completeness (§3, Lemmas A–D):**
  - $(\star)$ $(U \circ R \circ R^- \circ U^-)^{\mathcal{I}}(s) = \{s\}$ holds without assuming $s \notin \mathcal{C}$ or $z_{u,v}$ disjoint from $\mathcal{C}, \mathcal{A}$.
  - Lemma A: $(y, z) \in M_{k\ell}^{\mathcal{I}} \implies (z, y) \in (M_{k\ell}^-)^{\mathcal{I}}$, so both $y$ and $y'$ lie in $(R \circ R^- \circ M_{k\ell} \circ M_{k\ell}^-)^{\mathcal{I}}(c)$; cardinality $\le 1$ forces $y = y'$, $(\star)$ forces $s' = s$ (hence $y \in \mathcal{C}$), and $C_{\mathrm{mark}}$ forces $\tau_C(y) = (k, \ell)$ — immune even to multiple $M_{k\ell}$ edges or arbitrary $z$ aliasing.
  - Lemma B, Lemma C, incidence identities `(2)`–`(3)`, and Lemma D ($E, W, N, S$ bijections, $N \circ E = E \circ N$, $E^u N^v(c_0)$ unwrapping to a compatible $\mathbb{Z}\times\mathbb{Z}$ tiling even when $\mathcal{C}$ is finite): all airtight.
- **$\Pi^0_1$ / $\Sigma^0_1$-completeness (§4):** Standard FO translation with equality + Gödel completeness + Berger/Robinson. Airtight.

*(Tiny non-blocking docstring nit: `verify.py` L26 says `"Self-audit: zero float, zero /, //, **, % operators."` without an embedded AST checker function; external AST check confirms `VERIFY_AST_CLEAN`.)*

## 3. Verification Runs

- **Clean-room script (written & run BEFORE reading `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_grandi_0308.py`
  - External AST check: `AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Output: `CLEANROOM_GRANDI_0308_PASS roles=11 concepts=20 bounds=[1, 4, 9] max_chain=5 torus6x6_3variants=ok neg_muts=5/5 completeness_comm=ok`
  - Independently tested $6\times 6$ checkerboard torus under 3 aliasing variants (standard, $s = c_{0,0}$, and $s = c_{0,0}$ with $z_{u,v} = c_{u,v}$), 5 negative mutations (dropped $H$-pair, empty $H$, extra $M_{0,0}$ edge, extra root $s_2$, $C/A$ overlap), and Lemma D extraction on $3\times 3$ aliased torus.
- **Author's `verify.py` (read & run AFTER clean-room):**
  - External AST check: `VERIFY_AST_CLEAN` (zero imports, zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Run: `.venv/bin/python -B -W error -u targets/grandi-cs0308029-alcn-comp-inv/verify.py` → exit `0`:
    - `PASS: syntax (11 roles, 18+|D| concepts, max_len=5, bounds={1,4,9}), neg_syntax=5, torus=3 (D1=28, D2=109, D3=28), reuse_s=OK, collide=FAIL, bad1=FAIL, bad2_all512=FAIL, cheat_split_y_43=CAUGHT, cheat_detached_s2_29=CAUGHT, cheat_no_mark_7=CAUGHT`
