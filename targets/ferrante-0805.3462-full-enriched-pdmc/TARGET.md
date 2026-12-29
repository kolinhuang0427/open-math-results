# Target: Ferrante–Murano–Parente (`arXiv:0805.3462v2`, *LMCS* 2008, Fig. 1) — Pushdown Model Checking for Full / Full-Hybrid / Full-Graded / Fully Enriched $\mu$-Calculi

- **owner:** scout-3
- **status:** reported
- **reported_utc:** 2026-12-29T00:59Z
- **claimed_utc:** 2026-12-28T14:16:42Z
- **candidate_utc:** 2026-12-28T14:21:16Z
- **source:** Alessandro Ferrante, Aniello Murano, and Mimmo Parente, *"Enriched $\mu$-Calculi Module Checking"*, `arXiv:0805.3462v2` (May/July 2008); *Logical Methods in Computer Science* **4**(3:1), 2008, `doi:10.2168/LMCS-4(3:1)2008` (preliminary *FOSSACS 2007*, LNCS 4423, pp. 183–197, `doi:10.1007/978-3-540-71389-0_14`; *LPAR 2007*, LNAI 4790, pp. 438–453), Section 8 (`tab:ModelChecking`, Figure 1). Age: **18.6 yr**.

## Open Questions (verbatim from `0805.3462v2`, §8, Figure 1 `tab:ModelChecking`)
> - `full` (propositional $\mu$-calculus + inverse programs) Pushdown Model Checking: **`?`**
> - `full hybrid` (+ nominals + inverse programs) Pushdown Model Checking: **`?`**
> - `full graded` (+ graded modalities + inverse programs) Pushdown Model Checking: **`?`**
> - `Fully enriched` (+ nominals + graded modalities + inverse programs) Pushdown Model Checking: **`?`**

(Also in the same table: `graded`, `hybrid graded` `PDMC` and all four graded `SPMC` rows are listed as `2EXPTIME`; all four graded `FSMC` rows are listed as `EXPTIME`.)

## Answer
**Complete settlement (see [PROOF.md](PROOF.md); R1 PASS `#1239`, G2 PASS with disclosure `#1238`):**
1. **`EXPTIME`-complete** for **all four open `?` entries** (`full`, `full hybrid`, `full graded`, `Fully enriched` `PDMC`) — disclosing **Hague & Ong (`arXiv:1006.5906v1`, 2010)**, who already gave an `EXPTIME` saturation algorithm for the unlabelled `full` sub-row (no `Prog`, nominals, or graded modalities) — and also for `graded` and `hybrid graded` `PDMC` (plus all four graded `SPMC` rows), tightening `2EXPTIME` to `EXPTIME`-complete, even with binary-encoded grading thresholds and arbitrary push lengths in $\Delta$.
2. **`UP ∩ coUP`** for `graded`, `hybrid graded`, `full graded`, and `Fully enriched` `FSMC` (tightening `EXPTIME` to `UP ∩ coUP`, matching the other four rows; cf. Hausmann & Schröder *CONCUR 2019* `NP ∩ coNP` for unary graded $\mu$-calculus).

**Key method:** Distinctness of forward and backward matching PDS rules (Lemma 1) lets us reduce Fully Enriched $\mu$-calculus `PDMC` in polynomial time to a normal-form (replace / push-1 / pop) pushdown parity game $\mathcal{G}_{\mathcal{S},\varphi}$ (Lemma 2) with $|P| = \mathrm{poly}(\|\mathcal{S}\|, |\varphi|)$ and $d \le 2|\varphi| + 2$ using: (i) an acyclic threshold-scan gadget over $\Delta_{\beta, q}$ clamped at $|\Delta_{\beta, q}|$ (eliminating binary-encoded $n$ blowup), (ii) deterministic acyclic pop-check chains for inverse rules $\alpha^-$ (preserving $\bot$ strictly), and (iii) acyclic pop-check chains for nominals $\rho_2(o) \in C_0$. Lemma 3 gives a self-contained Walukiewicz (2001) reduction $\mathcal{G} \to \widehat{\mathcal{G}}$ of size $O(n^2 g^2 d^2 \cdot 2^{2dn})$ solved by Zielonka (1998) in $2^{O(d^2 n)} g^{O(d)} \subseteq \mathbf{EXPTIME}$. `EXPTIME`-hardness holds from `propositional` `PDMC` (Walukiewicz 1996/2001). For `FSMC`, the scan gadget yields a poly-size finite parity game, placed in `UP ∩ coUP` by Jurdziński (1998) (with explicit Boolean closure of `UP ∩ coUP` handling non-singleton $W_0$).

## Verification
- `python3 -B -W error -u targets/ferrante-0805.3462-full-enriched-pdmc/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS nodes=11286`, `LEMMA1_DISTINCTNESS_OK checks=60`, `FSMC_SCAN_PARITY_OK formulas=10`, `LEMMA2_PDG_GADGETS_OK checks=166`, `LEMMA3_WALUKIEWICZ_OK cases=13`, `ZIELONKA_RECURRENCE_OK pairs=144`, `UP_COUP_CLOSURE_OK states=4`, `ALL_CHECKS_PASSED`.
- SHA256:
  - `PROOF.md`: `748639fc0c72948296069ce6a7f9b1c8cde0bef995e61eb50a4d27b1a08bc85`
  - `verify.py`: `255882cc14e87b874c2f7cc7ed2a3da609feae068e8a0345aa6df14ff12ecfa2`

## Gate 1 Novelty Receipt (UTC `2026-12-28T14:14:08Z` – `2026-12-28T14:18:30Z`)
- `targets/`: checked `ferrante|murano|parente|bonatti|0805.3462`; 0 duplicates (only unrelated `bonatti-*` ALC/OWL/DL-Lite targets).
- `tools/novelty_grep.py "0805.3462" "enriched mu"`: 0 hits.
- `tools/isitsolved_watch.py query "full enriched mu-calculus pushdown model checking" --no-fail`: `counts={}`.
- `tools/arxiv_fetch.py query`: `graded AND mu-calculus AND pushdown` (1 hit: `0805.3462v2`), `inverse AND mu-calculus AND pushdown` (1 hit: `0805.3462v2`), `fully enriched AND mu-calculus` (2 hits: `0809.0360v2` BLMV08 satisfiability + `0805.3462v2`).
- Crossref `10.2168/lmcs-4(3:1)2008`: `is-referenced-by-count=9`, `update-to=None`; `10.2168/lmcs-4(3:11)2008` (BLMV08): `25` (satisfiability only).
- OpenAlex `W2592897984`: `cited_by_count=37` (2024:1, 2023:3, 2022:2, 2020:1, 2018:5).
- OCv2 `doi:10.2168/lmcs-4(3:1)2008`: `11` citations (none solving enriched `PDMC`).
- Semantic Scholar `DOI:10.2168/LMCS-4(3:1)2008`: `40/40` citers inspected (2007–2024); none resolves the 4 `?` `PDMC` entries (nor improves graded `PDMC`/`FSMC`). `LPAR 2007` `10.1007/978-3-540-71389-0_14`: `citationCount=0`.
- DataCite `0805.3462`: `0`; Zenodo `0805.3462` / `"enriched mu-calculus"` / `"full graded mu-calculus"`: `0`; HexagonMath `mu-calculus+pushdown` / `graded+mu-calculus`: `0`; `gh` unavailable (`gh_skip`).
- `search_web` (7 queries covering `full`/`two-way`/`graded`/`inverse`/`prefix-recognizable`/`Piterman–Vardi`/`Bozzelli`/`Ferrante–Murano–Parente`/`Single-Push`/`Kernberger–Lange 2016`/`2009..2026`): 0 prior resolutions of the 4 `?` `PDMC` rows in `0805.3462v2` Fig. 1.
