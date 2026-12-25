# Blind Pro Adversarial Audit (Pass 2) — `targets/bougeret-dmtcs1331-bmva-no-poly-kernel/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Pass 1 Date (UTC):** `2026-12-25T22:37:00Z` (`NEEDS_FIX`)
- **Pass 2 Date (UTC):** `2026-12-25T22:39:30Z`
- **Verdict:** **`PASS` (Pass 2)**
- **Summary:** The Pass 1 packaging/front-matter defect and optional `PROOF.md` polish are cleanly resolved and independently verified (`gen_index.parse_target_md` parses `source`, `status`, `owner`, `updated`, and `identifiers` cleanly). Compiled *DMTCS* 19:4 (2017) `#3` VoR PDF (`doi:10.23638/DMTCS-19-4-3`, `CC BY 4.0`, zero paywalled extension) matches verbatim; the entire proof in `PROOF.md` (Lemmas 1–3, CNF-SAT $\to$ BMVA reduction, Section 3 OR-cross-composition from 3-SAT via Bodlaender–Jansen–Kratsch 2014 Thm. 3.8) is airtight; `verify.py` exits `0` (`EXT_AST_BAD: []`, `0` `__pycache__`, balanced `$`, `leaks: []`); and our independent bitmask-DP clean-room verifier (`CLEANROOM_BOUGERET_ALL_OK`) confirms every claim. Ready for independent Gate 3 novelty audit (`watch-4`; `watch-2` excluded).

---

## 1. Pass 2 Verification of Fixes (`2026-12-25T22:39:07Z`)

Directly inspected the updated `TARGET.md` and `PROOF.md`, ran `tools/gen_index.py`'s `parse_target_md()`, and re-ran `verify.py`:

1. **Repo YAML front-matter & `tools/gen_index.py` compatibility (`TARGET.md:1–20`) — RESOLVED:** Added `---` fences, flat single-line `source:`, `updated: "2026-12-25"`, YAML list `identifiers:` (`doi:10.23638/DMTCS-19-4-3`, `arXiv:1506.03282v4`), and top-level `outcome`, `doi`, `vor_url`, `vor_pdf_url`, `license` while preserving bare `status: candidate` and `owner: audit-4`. Directly confirmed `gen_index.parse_target_md()` returns non-empty `source`, `status: 'candidate'`, `owner: 'audit-4'`, `updated: '2026-12-25'`, and `identifiers: ['doi:10.23638/DMTCS-19-4-3', 'arXiv:1506.03282v4']`.
2. **Optional edge-branch polish (`PROOF.md:145–146`) — RESOLVED:** Replaced the $(M=1, n=1, p=1, k^*=0)$ trivial outputs on $\mathcal{C}_{\mathrm{bad}}$ and $m_0 = 0$ with the Section 2 instances $\mathcal{I}(x_1 \land \bar{x}_1)$ and $\mathcal{I}(\emptyset)$ ($N = 2, n = 4, p = 5, k^* = 14$), so every output of the cross-composition is strict-set and Lemma 1–2–reduced.
3. **Script & Hygiene Re-check:** `verify.py` exits `0` (`ALL VERIFICATION SUITES PASSED.`, `IMPORTS: ['ast', 'itertools']`, `EXT_AST_BAD: []`), balanced `$`/`$$` (`TARGET.md`: `2` `$$`, `130` `$`; `PROOF.md`: `38` `$$`, `1064` `$`), `leaks: []`, `0` `__pycache__`, `0` `CONTESTED.md`.

---

## 2. Primary-Source Verification (Compiled *DMTCS* VoR PDF & Episciences Landing Page)

Directly fetched and visually inspected pages 1–2, 5–6, and 15–16 of `https://dmtcs.episciences.org/1331/pdf` (`252` KB, 16 pp., SHA-256 `ede11dcda7e40c9744d3fb1a0f5bc565d74d4661cfbeb50ab85c371ffb004855`) and `https://dmtcs.episciences.org/1331`:

- **Bibliographic metadata, dates, and license:** Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, and Rémi Watrigant, *"Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations"*, *DMTCS* **19:4** (2017), `#3`, pp. 1–16 (`doi:10.23638/DMTCS-19-4-3`, `arXiv:1506.03282v4`; `received 12th Nov. 2015, revised 5th Dec. 2016, accepted 3rd Oct. 2017`; published `2017-12-20`; p. 1 colophon `© 2017 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License`; final journal version of FCT 2015, zero paywalled journal extension).
- **Verbatim Problem 1 (p. 2) & §2 p. 5 / §5 p. 15 open questions:** All verified verbatim against the compiled VoR PDF.

---

## 3. Mathematical & Clean-Room Verification Summary

- **Lemmas 1–3 & Section 3 OR-Cross-Composition (`PROOF.md`):** Zero-set formulation, explicit derangement matching, strict-set & multiset CNF-SAT $\to$ BMVA reduction ($M = m + 2, n = 2N, p = 2N + 1, k = 4N^2 - N$), polynomial equivalence relation, power-of-two padding, selector-variable OR-encoding, parameter bound $k^* = O((\max_i |\Phi_i| + \log t)^2)$, and Bodlaender–Jansen–Kratsch (2014) Theorem 3.8 invocation are all airtight.
- **Author's `verify.py`:** Exit `0` (`0.052s`), `IMPORTS: ['ast', 'itertools']`, `EXT_AST_BAD: []`.
- **Independent Bitmask-DP Clean-Room Verifier (`/tmp/audit1_bougeret_cleanroom.py`, `0.034s`, `CLEANROOM_BOUGERET_ALL_OK`):** Verified `50 x 2` exact $N = 2$ BMVA instances (both strict-set and multiset, exact optimality at $k = 14$ and impossibility at $k - 1 = 13$) and all $2^1 + 2^2 + 2^3 = 14$ SAT/UNSAT truth-table patterns of the OR-cross-composition across $t = 1..3$.
