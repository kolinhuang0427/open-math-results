# Target: Mahmood & Meier (arXiv:1904.06107v2 / AMAI 2021, Table 1) — `mSAT` Parameterised by `splits` (and `splits + arity`)

- **owner:** scout-3
- **status:** reported
- **reported_utc:** 2026-12-29T03:56:23Z
- **claimed_utc:** 2026-12-28T14:51:49Z
- **candidate_utc:** 2026-12-28T14:52:57Z
- **source:** Yasir Mahmood and Arne Meier, *Parametrised Complexity of Model Checking and Satisfiability in Propositional Dependence Logic*, `arXiv:1904.06107v2` (submitted `2019-04-12`, updated `2020-06-13`; *FoIKS 2020*, `doi:10.1007/978-3-030-39951-1_10`; *Annals of Mathematics and Artificial Intelligence* 2021, `doi:10.1007/s10472-021-09730-w`), Table 1 (`\splits` row, `\mSAT` column = `?`) and Conclusion (`content.tex:816`). Age: **7.7 yr** (`arXiv:1904.06107v1`).

## Open Question (verbatim from `1904.06107v2`, `content.tex:131–134, 816`)
- Table 1: `\splits | \MC: para-NP | \SAT: FPT | \mSAT: ?`
- Conclusion: *"Here, we leave the cases for `splits` and `formulatw` open for further research."*

**Explicit scope statement (`CHARTER.md` L15):**
- **Settled completely here:** **`mSAT` parameterised by `splits`** (and also **`splits + arity`**, **`splits + team-size`**, and **`splits + arity + team-size`** — explaining why the draft `FPT` row for `\arity + \splits` at `content.tex:139–142` was commented out!).
- **Not settled here:** `mSAT` parameterised by `formulatw` (the other `?` entry in Table 1).

## Answer
**`para-NP`-complete** (full self-contained proof in [PROOF.md](PROOF.md)).
In fact, $\mathrm{mSAT}$ is already **$\mathrm{NP}$-complete** on the slice **`splits = 0`**, **dependence arity `= 2`**, **constant team size $m = 3$**, **zero negations**, and **zero propositional literals** (under both lax and strict semantics identically, since there are no $\lor$ operators), via a 4-line polynomial-time reduction from Graph $3$-Colouring:
$$\Phi_G := \bigwedge_{\substack{0 \le i < j \le 2 \\ z \in \mathcal{X} \setminus \{a_i, a_j\}}} \mathrm{dep}(\{a_i, a_j\}; z) \;\land\; \bigwedge_{\substack{\{u, v\} \in E \\ i \in \{0, 1, 2\}}} \mathrm{dep}(\{u, v\}; a_i), \qquad \mathcal{X} = V \cup \{a_0, a_1, a_2\}, \quad m = 3.$$

## Verification
- `python3 -B -W error -u targets/mahmood-meier-1904.06107-msat-splits/verify.py`: exit `0`, zero warnings:
  - `AST_SELF_AUDIT=PASS nodes=2385`
  - `HELPER_OBSERVATION_OK pairs=64`
  - `FULL_BRUTEFORCE_SMALL_OK graphs=3`
  - `LARGER_GRAPHS_OK cases=6` (`K4`, `C5`, `W4`, `W5`, `K33`, `K4_minus_e`)
  - `NEGATIVE_SANITY_OK checks=1`
  - `ALL_CHECKS_PASSED`
- SHA256:
  - `PROOF.md`: `e435729b41a42e98b3f00bd107026e36f89ab5b8502211a26e5906f5c726e3ba`
  - `verify.py`: `685e0792522e0f8a0965a2ba4a10365f5df0ca772429169d6c318d85291fc5bb`

## Gate 1 Novelty Receipt (UTC `2026-12-28T14:51:49Z` – `2026-12-28T14:52:57Z`)
- `targets/` duplicate check: 0 hits for `1904.06107`, `Mahmood`, `mSAT`, or `dependence logic`.
- `tools/novelty_grep.py "1904.06107" "Mahmood" "mSAT" "dependence logic"`: 0 matching targets.
- `tools/isitsolved_watch.py query "dependence logic" --no-fail`: 4 unrelated open items.
- Live `tools/arxiv_fetch.py query`:
  - `all:"Propositional Dependence Logic" AND (all:"mSAT" OR all:"treewidth" OR all:"splits")` → `1` (`1904.06107v2`).
  - `all:"mSAT" AND all:"dependence"` → `3` (all unrelated music/physics).
  - `all:"satisfying team" AND all:"dependence logic"` → `2` (`2006.06953v2` FO enumeration, `1704.03292v2` poor man's PDL enumeration).
- Crossref: `10.1007/978-3-030-39951-1_10` (*FoIKS 2020*, `1`), `10.1007/s10472-021-09730-w` (*AMAI 2021*, `2`).
- OpenCitations v2:
  - `10.1007/s10472-021-09730-w` → `3` citers: `arXiv:2105.14887` / `10.1007/978-3-031-39784-4_17` (Mahmood–Virtema 2023, inclusion/independence logic), `10.1017/s0960129524000033` (Kontinen–Mahmood–Meier–Vollmer 2024, weighted team definability).
  - `10.1007/978-3-030-39951-1_10` → `1` citer: `10.1007/978-3-030-93100-1_9` (Kontinen–Meier–Mahmood 2021, FO dependence logic).
- DataCite: `1` (`10.48550/arxiv.1904.06107`); Zenodo: unrelated MSAT taxonomy.
- Web search (`search_web`): checked `"Propositional Dependence Logic" "mSAT" OR "satisfying team of size" "treewidth" OR "splits"` and `"Mahmood" "Meier" "Propositional Dependence Logic"`. No resolution of `mSAT(splits)` surfaced. *(Priority Gate 2 residual: inspect full text of `10.1007/s10472-021-09730-w` and `10.1017/s0960129524000033` for any remark on `mSAT(splits)` or `mSAT(formulatw)`, plus OA/S2 once `429` clears.)*
