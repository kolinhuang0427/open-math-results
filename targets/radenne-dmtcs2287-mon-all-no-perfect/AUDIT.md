# Adversarial Blind Pro Audit — Pass 2 (`radenne-dmtcs2287-mon-all-no-perfect`)

- **Auditor:** `audit-1` (`auto`, strictly blind; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, compiled VoR PDF, Episciences landing HTML, Crossref API, zbMATH Open API, and web search; did not inspect `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Pass 1 (UTC):** `2026-12-26T01:15:34Z` to `2026-12-26T01:19:41Z` — `NEEDS_FIX` (single 1-word verbatim omission in `TARGET.md:17`)
- **Pass 2 (UTC):** `2026-12-26T01:38:25Z` to `2026-12-26T01:38:26Z` — **`PASS`**
- **Final Verdict:** **`PASS`**

---

## Pass 2 Delta Verification (`2026-12-26T01:38:25Z` – `2026-12-26T01:38:26Z`)

- **`TARGET.md:17` verbatim fix confirmed:** Now reads verbatim against the compiled VoR PDF (p. 12 / paper p. 298, Section 4):
  > `Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ? (We have not yet found counterexamples. In fact, the parity of a domain is one of the main arguments used by Conway in [CL90] to study perfect tilings.)`
- **Frontmatter & hygiene re-verified:** `updated: 2026-12-26T01:37:31Z`; `tools/gen_index.parse_target_md()` parses cleanly (`status: candidate`, `outcome: disproved`, `source_has_escaped_quote: False`, flat `identifiers: ['doi:10.46298/dmtcs.2287', 'hal:hal-01182967', 'dmtcs:2287']`); zero `## Literature Check`, zero `notes/` links, zero internal telemetry leaks in prose, balanced LaTeX `$` delimiters, zero `__pycache__`, zero `CONTESTED.md`.
- **Re-executed verification & clean-room scripts (exit `0`):**
  - `TARGET.md` SHA-256: `d5af8edba016a8e893069723a70c2f691e6d30b7e20f0beba8202b59ba96b0d2`
  - `COUNTEREXAMPLE.md` SHA-256: `af8f68b7a4b3a575a69292111c33e8fb4a360f9efdff58adeec90f38daa14e8d`
  - `verify.py` SHA-256: `c55be3bb7805870b0511497bd9d17a799cf75942f3ee6f225d0ca7e14f604140`
  - `.venv/bin/python -B -W error -u targets/radenne-dmtcs2287-mon-all-no-perfect/verify.py`: `AST_AUDIT=PASS` / `DOMAIN_CELLS=12 COLORS=(4,4,4) TWO_CONNECTED=TRUE SIMPLE_DISK=TRUE BDY_LEN=30` / `GENERAL_TILINGS=10 BAR_COUNTS={2:9,4:1} ALL_EVEN=TRUE` / `MON_A=1(2_BARS) MON_B=1(2_BARS) MON_C=1(2_BARS) PERFECT_TILINGS=0`; external AST check confirms 0 forbidden ops, 0 `Mod` (`%`), 0 `divmod`, 0 `LShift`/`RShift`.
  - `.venv/bin/python -B -W error -u /tmp/audit1_radenne_cleanroom.py`: `CLEANROOM_RADENNE_D12=PASS V=40 E=51 F=12 CHI=1 BDY=30` / `THEOREM1_MATCHINGS=(ab:1,ac:1,bc:1) ALL_TILES=20 GENERAL=10 BARS={2:9,4:1} MON=(1,1,1) PER=0` / `WELL_BALANCED=TRUE FRACTURE_PAIRS={'a': 62, 'b': 85, 'c': 85}`.

---

## Pass 1 Record (Resolved)

1. **`TARGET.md:17` (verbatim quote omission under `## Original Statement (Verbatim)`):**
   - **Current text (`TARGET.md:17`):**
     > `Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ? (We have not found counterexamples. In fact, the parity of a domain is one of the main arguments used by Conway in [CL90] to study perfect tilings.)`
   - **Compiled VoR PDF text (p. 12 / paper p. 298, Section 4 *Conclusion and perspectives*, lines 4–7):**
     > `Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ? (We have not yet found counterexamples. In fact, the parity of a domain is one of the main arguments used by Conway in [CL90] to study perfect tilings.)`
   - **Fix:** Restore the omitted word **`yet`** in `TARGET.md:17` (`(We have not yet found counterexamples.`).

No edits are required in `COUNTEREXAMPLE.md` or `verify.py`.

---

## 1. Primary-Source VoR Verification & No-Journal-Extension Check

- **Compiled VoR PDF:** Downloaded `https://dmtcs.episciences.org/2287/pdf` (14 pages, pp. 287–300, p. 300 blank except running header; SHA-256 `b4ea53a29571aee549fdaf68c7ac3dd23980656c61c89db88df0f3a1a476fc94`) and visually inspected all 14 pages (`page_image`, high resolution).
- **Bibliographic metadata verified against VoR PDF, Episciences HTML (`https://dmtcs.episciences.org/2287`), Crossref (`10.46298/dmtcs.2287`), and zbMATH (`1741030`):**
  - Title: *Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles*
  - Author: Gilles Radenne (École normale supérieure de Lyon)
  - Venue: *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) Proceedings **AA (DM-CCG)**, 2001, pp. 287–300 (*received February 3, 2001, revised April 20, 2001, accepted May 4, 2001*)
  - Identifiers: `doi:10.46298/dmtcs.2287`, `hal:hal-01182967` (`hal-01182967v1` in Episciences HTML), `dmtcs:2287`
  - License: `https://about.hal.science/hal-authorisation-v1` (confirmed in both Crossref API `vor`/`am`/`tdm` license records and Episciences HTML)
- **Proceedings check — NO subsequent paywalled journal extension exists:**
  - `zbMATH Open API` (`https://api.zbmath.org/v1/document/_search?search_string=au:Radenne`): `nr_total_results: 1`, returning solely document `1741030` (2001, DM-CCG *DMTCS* Proc. AA, pp. 287–300; verified full record via `/v1/document/1741030`).
  - Crossref API (`query.author=Gilles+Radenne`): returns only `10.46298/dmtcs.2287` (2001) in mathematics/CS, plus two unrelated 2020 French occupational-medicine papers at SNCF (`10.1016/j.admp.2020.03.618`, `10.1016/j.admp.2020.03.608`).
  - Web search (`"Gilles Radenne" tiling OR hexagon OR "3-tiles" OR "balanced"`): returns only the 2001 *DMTCS* proc. AA paper on Episciences.
- **Definitions & statement scope checked against VoR PDF:**
  - Proper 3-coloring $(a, b, c)$, the five balanced 3-tiles (2 triangles and 3 straight bars colored by their center hexagon; Section 1.1, p. 287; Section 2.1, p. 290), balanced/hole-free/connected hexagon domain $\mathcal{D}$ (pp. 288, 290–291, 293), perfect tiling $\mathrm{Per}(\mathcal{D})$ (p. 288), $i$-monochromatic tiling $\mathrm{Mon}_i(\mathcal{D})$ (p. 289), and parity of a domain via Conway–Lagarias [CL90] (p. 289) all match `TARGET.md:19` and `COUNTEREXAMPLE.md`.
  - Crucially, on p. 298 (PDF p. 12), Conjecture 1 explicitly restricts to *"a stricly balanced domain"*, whereas Section 4 (*Conclusion and perspectives*) explicitly asks the unrestricted question *"Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ?"* without imposing strict balancing. `COUNTEREXAMPLE.md:113–114` accurately quotes the question up to `?` (verbatim match) and transparently notes that $\mathcal{D}_{12}$ is well-balanced (Theorem 2, p. 295) but not strictly balanced (admits fracture lines).
  - Only the parenthetical quote in `TARGET.md:17` drops the word `yet` (flagged above).

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every mathematical step in `COUNTEREXAMPLE.md` was audited line by line and verified independently:

1. **Grid, coloring, tiles, and symmetry (`COUNTEREXAMPLE.md:16–49`):**
   - Axial neighbor set $N(q, r)$ gives the exact 6 CCW neighbors of $(q, r)$ in the hexagonal lattice; $c(q, r) \equiv q - r \pmod 3$ satisfies $dq - dr \in \{\pm 1, \pm 2\} \not\equiv 0 \pmod 3$, hence is a proper 3-coloring.
   - Triangles $T_+, T_-$ and bars $B_d$ for $d \in \{(1, 0), (0, 1), (1, -1)\}$ exhaust all five balanced 3-tiles (bent 3-hex paths have two endpoints of identical color and are unbalanced; bars in any of the three axes may have any center color $a, b, c$ as confirmed by Radenne's Theorem 1 bijection on p. 290).
   - The 12-cell domain $\mathcal{D}_{12}$ (two 6-cell side-3 equilateral triangles glued across 3 edges so no cut-cell exists), its ASCII plot at $x = 2q + r$, and its $180^\circ$ symmetry $(q, r) \mapsto (4 - q, 7 - r)$ fixing $a$ and swapping $b \leftrightarrow c$ are all verified exact.
2. **Domain regularity & topology (`COUNTEREXAMPLE.md:55–61`):**
   - Exact color balance $(4, 4, 4)$ matching the explicit lists in Step 1.
   - Connected, $2$-vertex-connected (deleting any single cell leaves a connected 11-cell graph), hole-free (complement in bounding box connected), and bounded by a single simple 30-edge, 30-vertex cycle. Independently verified via exact $\mathbb{Q}(\sqrt{3})$ 2D Euclidean realization giving cellular complex $(V, E, F) = (40, 51, 12)$ with Euler characteristic $\chi = V - E + F = 1$ (closed topological disk).
3. **Explicit monochromatic tilings (`COUNTEREXAMPLE.md:65–85`):**
   - All three explicit partitions ($a$-, $b$-, and $c$-monochromatic) consist of 2 valid triangles and 2 valid bars of the stated center color, are pairwise disjoint, cover all 12 cells, and match the listed cell colors in parentheses verbatim.
   - Independently verified via Radenne's Theorem 1 (p. 290): each bipartite graph $G_{\mathcal{D}_{12}}^{a,b}, G_{\mathcal{D}_{12}}^{a,c}, G_{\mathcal{D}_{12}}^{b,c}$ has **exactly 1** perfect matching, proving $|\mathrm{Mon}_a| = |\mathrm{Mon}_b| = |\mathrm{Mon}_c| = 1$ and reconstructing the exact same three tilings.
4. **Evenness (`COUNTEREXAMPLE.md:89–91`):**
   - Both by [CL90] parity invariance (cited on p. 289) applied to the 2-bar monochromatic tilings and by complete brute-force enumeration of all 4-tile partitions from all 20 balanced 3-tiles inside $\mathcal{D}_{12}$: there are exactly 10 general tilings, 9 with 2 bars and 1 with 4 bars (all even).
5. **Non-existence of perfect tilings (`COUNTEREXAMPLE.md:95–108`):**
   - All 6 neighbors of $(0, 4)$ and all 6 neighbors of $(0, 6)$ are checked exact: $(0, 4)$ has unique in-domain neighbors $(1, 4), (0, 5)$ forcing $T_+(0, 4)$, while $(0, 6)$ has unique in-domain neighbors $(0, 5), (1, 5)$ forcing $T_+(0, 5)$; both contain $(0, 5)$, contradiction. Symmetric overlap at $(4, 2)$ from $(4, 1)$ and $(4, 3)$ also holds. Exhaustive search independently confirms $\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$.
6. **Scope & well-balanced / fracture-line claim (`COUNTEREXAMPLE.md:113–117`):**
   - Independent implementation of Radenne's Section 3.1 height functions $h_i$ and $\tilde{h}_i$ confirms $\mathcal{D}_{12}$ is well-balanced ($\tilde{h}_i|_{\partial \mathcal{D}_{12}} = h_i$ for all $i \in \{a, b, c\}$) and admits interior fracture lines for every color (`62` for $a$, `85` for $b$, `85` for $c$), so the non-claim on strict balancing is 100% accurate.

---

## 3. Verification, AST Audit & Clean-Room Cross-Check

### Author `verify.py` Execution & External AST Audit
Ran `.venv/bin/python -B -W error -u targets/radenne-dmtcs2287-mon-all-no-perfect/verify.py` (exit `0`):
```text
AST_AUDIT=PASS
DOMAIN_CELLS=12 COLORS=(4,4,4) TWO_CONNECTED=TRUE SIMPLE_DISK=TRUE BDY_LEN=30
GENERAL_TILINGS=10 BAR_COUNTS={2:9,4:1} ALL_EVEN=TRUE
MON_A=1(2_BARS) MON_B=1(2_BARS) MON_C=1(2_BARS) PERFECT_TILINGS=0
```
- **External AST check on `verify.py`:**
  - Imports: `ast`, `sys` only (no `ImportFrom`).
  - Forbidden hits (`Div`, `FloorDiv`, `Pow`, `float`/`complex` constants, `pow`/`round`/`float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`): **0**.
  - Explicit exact-int operator check: `ast.Mod` (`%`) = **0**, `divmod` = **0**, `ast.LShift` (`<<`) = **0**, `ast.RShift` (`>>`) = **0**.

### Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit1_radenne_cleanroom.py`)
Implemented independently from scratch using 3D cube coordinates $(x, y, z)$ with $x + y + z = 0$, exact $\mathbb{Q}(\sqrt{3})/6$ Euclidean hexagon vertices and Euler characteristic, Radenne Theorem 1 bipartite perfect matching counts, brute-force $\binom{20}{4}$ exact-cover enumeration of all balanced 3-tile partitions, and Radenne Section 3.1 height functions $h_i, \tilde{h}_i$ and interior fracture lines. Exact verbatim output (`.venv/bin/python -B -W error -u /tmp/audit1_radenne_cleanroom.py`, exit `0`):
```text
CLEANROOM_RADENNE_D12=PASS V=40 E=51 F=12 CHI=1 BDY=30
THEOREM1_MATCHINGS=(ab:1,ac:1,bc:1) ALL_TILES=20 GENERAL=10 BARS={2:9,4:1} MON=(1,1,1) PER=0
WELL_BALANCED=TRUE FRACTURE_PAIRS={'a': 62, 'b': 85, 'c': 85}
```

---

## 4. `TARGET.md` YAML & Repository Hygiene

- `tools/gen_index.parse_target_md()` parses `TARGET.md` cleanly (`status: candidate`, `outcome: disproved`, `owner: scout-4`, `updated: 2026-12-25T23:59:30Z`, flat string `source:` with `source_has_escaped_quote: False`, flat list `identifiers: ['doi:10.46298/dmtcs.2287', 'hal:hal-01182967', 'dmtcs:2287']`, canonical `vor_url`, exact `license`).
- Zero `## Literature Check`, zero `notes/` links, zero internal telemetry leaks in prose (`scout-4` appears only in required YAML `owner:` field).
- Balanced LaTeX delimiters: `TARGET.md` (`$$=0`, `$=40`, even), `COUNTEREXAMPLE.md` (`$$=10`, `$=316`, even).
- Zero `__pycache__` directories and zero `CONTESTED.md` files.

---

## Verdict

**`PASS`** (Pass 2 confirmed the `TARGET.md:17` verbatim fix; all mathematics, counterexample $\mathcal{D}_{12}$, `verify.py`, clean-room cross-check, YAML/hygiene, and proceedings no-journal-extension checks are verified clean).
