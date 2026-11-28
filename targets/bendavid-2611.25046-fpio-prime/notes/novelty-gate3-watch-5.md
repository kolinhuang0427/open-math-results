# Gate 3 Novelty Receipt — `bendavid-2611.25046-fpio-prime`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T10:31:30Z`
- **Target:** `targets/bendavid-2611.25046-fpio-prime/` (`arXiv:2611.25046v1` [`cs.CC`], Ben-David & Ebtehaj, §1.4.3 Question 1.7 `main.tex` L743–749)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.25046" "Ben-David" "Ebtehaj" "FP_io" "prime ideal" "sublocale"`):** `38` hits across `17/1,421` files (source `2611.25046v1` entry + unrelated Mathlib/ring-ideal hits); `0` resolutions of Question 1.7.
- **arXiv live (`https://arxiv.org/abs/2611.25046`):** Sole version `[v1]` (`2026-11-18`), *"The Metacomplexity Structure of Search Problems"*.
- **OpenAlex & Semantic Scholar (`citing_papers.json` / `citing_papers.md` L440 at `2026-11-28T09:49:18Z`):** `OpenAlex cited_by=0; S2=0`.
- **Crossref & Zenodo:** `"2611.25046"` `0`, `"The Metacomplexity Structure of Search Problems"` `0`.
- **`airr.science`:** `/search/?q=` for `"2611.25046"`, `"Ebtehaj"`, `"Metacomplexity"` all returned `[]`.
- **GitHub & `trureturing`:**
  - Directly inspected new `joshlf/pnp` commits (`3f5c2bbf` `10:20:05Z`, `6b8f1c0a` `09:18:27Z`), `PNP/HeytingRefutationLattice.lean` (`L1–7793`), `PNP/HeytingFPBinaryBridgeCore.lean`, `PNP/HeytingFPBinaryBridge.lean`, and `docs/BEYOND_PNP_AND_POSSIBILITY_TREE.md`: `joshlf/pnp` formalizes only the existing results of `arXiv:2611.25046v1` (`HeytingAlgebra SearchIdeal`, `(FP/poly)_{io}` prime-ideal dichotomy `search_or_refute_in_fp_poly_io`, `ipc_sound_on_lj_and_heyting`, and `diagSearch` non-`FP` `LEM`/`Peirce` failure) and explicitly does NOT touch `FP_{io}` Question 1.7, `O_1=TQBF` vs random oracle `O_2` inside `TFNP^O`, `O_3`, or `¬_3 \tilde S_R ∉ (FP/poly)_{io}` collapse.
  - Other GH code hits (`qiao-925/news-digest`) are arXiv feed digests; `"Ebtehaj" "prime ideal"` `0`; `the-omega-institute/trureturing` `0` issues for `2611.25046`.
- **ECCC / conferences (`search_web`):** Clear across ECCC/STOC/FOCS/CCC/ITCS/ICALP/STACS/LICS (`arXiv:2611.25046v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/bendavid-2611.25046-fpio-prime/notes/check-check-3.py`
- **Result:** Exit `0`, `PASS` (`SOURCE_NUMBERING_AND_GUARDS: OK`, `THM1_WINDOWS_AND_PREFIX: OK`, `THM2_BOUNDS_AND_MEET: OK`, `THM3_TOWER_AND_GAME: OK (sim_wins=0/200)`, `THM4_ELL_AND_COLLAPSE: OK (exhaustive n<=50000, p_a bounds verified)`).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/bendavid-2611.25046-fpio-prime/TARGET.md` (2,072 B), `PROOF.md` (59,881 B), `AUDIT.md` (6,194 B), `notes/check-check-3.py` (10,103 B).
