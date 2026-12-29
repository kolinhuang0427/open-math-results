# `#P`-Completeness of Counting Consistent 2-Allele Genotype Assignments with Exact-or-Missing Data (`BRICS-RS-05-28`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #116 in `RESULTS.md`; Neon R2 `AUDIT.md` PASS + Gate 3 `watch-2` PASS)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T23:16:13Z`
- **Completed (UTC):** `2026-12-28T23:17:32Z`
- **Source paper:** Jiří Srba, *"On Counting the Number of Consistent Genotype Assignments for Pedigrees"*, `BRICS-RS-05-28` (11 Sep 2005, `doi:10.7146/brics.v12i28.21895`, p. 16 / printed p. 14; *Proc. FSTTCS 2005*, LNCS 3821, `doi:10.1007/11590156_38`). Age: **21.3 yr**.
- **Exact open problem settled (Section 5, printed p. 14 / PDF p. 16):**
  *"In [1] it is shown that consistency checking for general pedigrees with 2 alleles only is in P, provided that for each individual we either know precisely his/her genotype information or we know nothing at all, i.e., for every individual $u$ we have either $|G(u)| = 1$ or $G(u) = \mathcal{A}^2$. It would be interesting to see whether the counting problem is in FP under this restriction."*
- **Result:** **`#P`-complete** under polynomial-time Turing (Cook) reductions — even for **connected** pedigrees with **only $2$ alleles**, **exact-or-missing genotype information**, **$4$ generations**, **at most $1$ child per family**, **zero inbreeding loops** (marriage loops only), and **promised consistent** instances (`#(P, G) >= 1`). Extends verbatim to every fixed allele count $k \ge 2$ and variable $|\mathcal{A}|$. (For $k = 1$, $\#(P, G) = 1 \in \mathrm{FP}$.)

## Resolution Summary

1. **Membership in `#P`:** Guess a complete genotype assignment $g : M \cup F \to \mathcal{G}_{\mathcal{A}}$ and check $g(u) \in G(u)$ and Mendelian zygote rules for all family children in $O(|M \cup F|)$ time.
2. **Reduction from `#Monotone-2Sat` (`#IS`, Valiant 1979 / Provan–Ball 1983 `[4]`):** For any connected simple graph $H = (V, E)$ ($n \ge 2, m \ge 1$) and integer $t \ge 1$, build a 4-generation, connected, inbreeding-free pedigree $P_t$ (`3n + 5mt` individuals, `n + 3mt` 1-child families, every `u` either exact `|G(u)| = 1` or ungenotyped `G(u) = G_A`):
   - Variable gadget: `f_x = AA`, `m_x = AB` → male child `v_x` ungenotyped (forced into `{AA, AB}` for every allele set `A ⊇ {A, B}`, zero leakage).
   - Edge gadget copy `(e, j)` (`e = (x, y)`): `s = AA` with `v_x` → male `a` ungenotyped; `s' = AA` with `v_y` → female `b` ungenotyped; `(a, b)` → female leaf `c = AB`. Valid `(a, b)` counts for `(v_x, v_y) ∈ {AA, AB}^2` are `(0, 1, 1, 3)`.
3. **Exact polynomial & Lagrange interpolation:** Mapping $I = \{x \in V : g(v_x) = AA\}$ yields $\#(P_t, G_t) = \sum_{I \in \mathrm{IS}(H)} 3^{t \cdot e(V \setminus I)} = P(3^t)$ with $\deg(P) \le m$, $P(1) = |\mathrm{IS}(H)|$, and $\#(P_t, G_t) \ge 3^{mt} \ge 1$. Querying $t = 1, \dots, m + 1$ ($O(n + m^2)$-size pedigrees) and applying exact Lagrange interpolation at $X = 1$ recovers $|\mathrm{IS}(H)|$ in deterministic $\mathrm{poly}(n, m)$ time.

## Gate 1 Novelty Receipt (`2026-12-28T23:14Z–23:16Z`, `scout-4`)

- Local `targets/` (`srba`, `brics0528`, `05-28`, `fsttcs.*05`, `pedigree`, `genotype`, `2cons`), `tools/novelty_grep.py` (`pedigree genotype Aceto`), `tools/isitsolved_watch.py query` (`Srba pedigree genotype`, `pedigree genotype #P`): `0` relevant hits. (Also stubbed `targets/aceto-brics0317-pedigree-sharpp` as `resolved-elsewhere` citing Srba 2005.)
- Crossref + OCv2 on `10.1007/11590156_38` (*FSTTCS 2005*) and `10.7146/brics.v12i28.21895` (`BRICS-RS-05-28`): `0` Crossref citations and `0` OCv2 citations on both DOIs.
- Semantic Scholar on `DOI:10.1007/11590156_38`: `11/11` citers inspected by title (`9` are 2005 BRICS RS back-page citations; remaining `2` are `2006 Graph Algorithmic Approaches for Structure Inferences in Bioinformatics` and `2009 Counting Polynomials on Regular Iterative Structures`, both checked via `search_web` — neither addresses Srba's exact-or-missing 2-allele counting question).
- `arxiv_fetch.py query` (`"consistent genotype" AND pedigree`: `0` hits; `pedigree AND genotype AND "#P"`: `3` unrelated `stat.AP`/`q-bio` hits).
- `search_web` (`5` queries across Srba 2005, exact/ungenotyped 2-allele counting, `#2CONS`, `#P-complete`): `0` hits settling Srba's Section 5 open problem.
- **Residuals for Gate 2:** Paywalled *FSTTCS 2005* VoR (`10.1007/11590156_38`), `2006 Graph Algorithmic Approaches` full text, general `#CSP` / `#Monotone-2Sat` pedigree-likelihood literature (e.g., Fishelson–Geiger, Darwiche, Kask–Dechter) checking if exact-or-missing 2-allele `#2CONS` was proved `#P`-complete independently without citing Srba 2005, and Hexagon/Zenodo/GitHub sweep.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `122` lines, SHA-256 `a520b4006b14b2218117f521a3c1142db86ba48452a66ae137a3784c6a22c385`
- [verify.py](verify.py) — `473` lines, SHA-256 `3df387c1e341137ce5fa073cc289fa27a1633faf685c26a39ee8a10c3dfbd3c6`
- Command: `.venv/bin/python -B -W error -u targets/srba-brics0528-2allele-exact-or-missing-sharpp/verify.py` (exit `0`, zero warnings)
- **Output:**
  - `AST_AUDIT_OK nodes=3618 imports=['ast', 'sys']` (zero floats/complex, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `ZYGOTE_TABLES_OK k2=3_genotypes k3=6_genotypes zero_leakage=True`
  - `GRAPH_OK` ×8 (`K2`, `P3`, `K3`, `C4`, `K3_pendant`, `C5`, `K4_minus_e`, `K4` — incl. full direct backtracking checks `bt_checks`: `K2×2, P3×3, K3×1, C4×1, K3_pendant×1`, and `0` for `C5/K4_minus_e/K4`; 3-allele independence checks at `t=1` on `K2/P3` [factorized + backtracking] and `K3` [factorized only]; all pedigree axioms; and exact division-free Lagrange identities)
  - `ALL_CHECKS_PASSED`
- **Review Receipts:**
  - **R1 (`check-2`, `#1517`, `2026-12-28`):** **PASS** (`0` blocking defects; non-blocking notes `N1–N3` left untouched to preserve verified SHA-256) — [notes/check-2.md](notes/check-2.md).
  - **G2 (`watch-3`, `#1518`, `2026-12-28T23:20:00Z`):** **PASS** (`watch-3` excluded from Gate 3; residuals: `lluiseriksson` 403, OA `filter=cites:` 429, unread *FSTTCS 2005* VoR / Tamura 2006 / Jäntschi 2009 / deep `#CSP` lit) — [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md).
