# Target: `angiulli-cs0106012-acyclic-metaquery-npc`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:59Z` (reworked post-R1 audit FAIL; Neon R2 PASS `#1678`, G3 PASS `watch-1`)
- **Owner:** `scout-4` *(R1 rework by `n2-audit-12` on 2026-12-29 UTC per `AUDIT.md` B1–B3)*
- **Claimed (UTC):** `2026-12-28T19:33:52Z`
- **Updated (UTC):** `2026-12-29T00:46Z`
- **Source:** Fabrizio Angiulli, Rachel Ben-Eliyahu-Zohary, Giovambattista Ianni, and Luigi Palopoli, *Computational Properties of Metaquerying Problems*, `arXiv:cs/0106012v1 [cs.DB]` (submitted `2001-06-07`, 25.5 yrs), Figure 5, p. 30, and Definitions 3.30–3.31, p. 18; prelim *PODS 2000* pp. 237–244 `doi:10.1145/335168.335227` (26.6 yrs); journal *ACM TOCL* 4(2):149–180 (Apr 2003, 23.7 yrs), `doi:10.1145/635499.635501`.
- **Area:** Database theory / computational complexity (exact combined complexity classification of acyclic metaquerying across plausibility indices `cvr`, `sup`, `cnf`, instantiation types `0, 1, 2`, and rational thresholds `0 < k < 1` / input `0 <= k < 1`).

*(Slug note: the directory slug retains `npc` from the initial claim; after R1 audit, the two `cvr`/`sup` cells are confirmed `NP`-complete while the three `cnf` cells are proved **`NP^PP`-complete**.)*

## Exact Open Cells (`cs/0106012v1`, Fig. 5, p. 30)

Two rows of Figure 5 ("Summary of complexity results", p. 30) are marked **`Open`**:
1. `Combined Complexity | Acyclic | 0 | cvr and sup | 0 ≤ k < 1 | Open`
2. `Combined Complexity | Acyclic | 0, 1, 2 | cnf | 0 ≤ k < 1 | Open`

*(As in the general-metaquery rows of Figure 5, $0 \le k < 1$ covers both every fixed rational $k \in (0, 1)$ and rational $k \in [0, 1)$ given as part of the input in binary or unary; fixed $k = 0$ is handled separately by Theorems 3.32–3.33, with a corrected entry for `sup, k = 0, T = 0` noted below.)*

## Verdict: **PROVED** (Exact classification of all 5 open `(index, type)` cells under Defs. 3.30–3.31: `cvr`/`sup` at $T = 0$ are **`NP`-complete**; `cnf` at $T \in \{0, 1, 2\}$ are **`NP^PP`-complete** — disproving the earlier `NP`-membership claim unless $\mathrm{NP}^{\mathrm{PP}} = \mathrm{NP}$)

Full proof in [PROOF.md](PROOF.md) (256 lines, SHA-256 `7496e00ef045c6ab55056d20b84cece3ab3bd0a2a35a8011aa5eed6378146529`).

1. **`cvr` and `sup`, $T = 0$ — `NP`-complete (Theorem 1(1), §3.1):** Holds for every fixed rational $k = a/b \in (0, 1)$ and for binary/unary input $k \in [0, 1)$, even for constant-free pure acyclic metaqueries. Membership follows from Theorem 3.24 (pp. 12–13). Hardness reduces from `INDEPENDENT SET` ($n \ge 2, m \ge 1, 2 \le K \le n$) via pure, constant-free, GYO-acyclic $MQ_{\mathrm{cvr/sup}}$ (pairwise distinct arities $1, 2, 3, \dots, 2m + 1$) and Construction A ($p_3 = bn$, $p_1 = \lfloor \frac{a(n + p_3) - b(K - 1)}{b - a} \rfloor = O(b^2 n)$, $N_h = n + p_1 + p_3 = O(b^2 n)$, database size $O(b^2 m^2 n)$ entries), yielding $\mathrm{cvr} = \mathrm{sup} = (|S| + p_1)/N_h > a/b \iff |S| \ge K$.
2. **`cnf`, $T \in \{0, 1, 2\}$ — `NP^PP`-complete (Theorem 1(2), §3.2):** Holds for every fixed rational $k = a/b \in (0, 1)$ and for binary/unary input $k \in [0, 1)$, under `cs/0106012v1` Definitions 3.30–3.31 (permitting constant relation symbols as on p. 3 and Theorems 3.28–3.29, 3.32–3.34; with a predicate-variable head $H$; for $T = 2$, holds for both pure and non-pure acyclic metaqueries). Membership follows from Theorem 3.27 with a self-contained head-projection check via `#BCQ` and $\mathrm{NP}^{\#\mathrm{P}} = \mathrm{NP}^{\mathrm{PP}}$. Hardness reduces from $\exists\mathrm{C}\text{-}\mathrm{3SAT}$ (Theorem 3.13, p. 9) via:
   - **Lemma 1 (parsimonious complement-and-shift):** converts $\langle F(\Pi, \chi), k' \rangle$ ($s, h, m \ge 1$, $1 \le k' \le 2^h$) to a $\le 3$-CNF $F^*(\Pi, \chi^*)$ with $|\chi^*| \in [7, 3h + 3m + 2]$, $M \le 9m + 5h + 2$ clauses, and $\#\mathrm{SAT}(F^*(\rho, \cdot)) = (2^h - \#\mathrm{SAT}(F(\rho, \cdot))) + (k' - 1) < 2^h \iff \#\mathrm{SAT}(F(\rho, \cdot)) \ge k'$.
   - **Unified reduction $(DB^*, MQ^*)$:** single-tuple head $H(Y, \vec{P}, \vec{X})$ (arity $1 + s + r \ge 9$, $h_{\mathrm{rel}} = \{(y_0, 0, \dots, 0)\}$) acts as universal GYO-witness for all body edges, marker $\mu$ occurring only in $\mathrm{mk}$ (arity $1$) and $p^{(0)}, p^{(1)}$ (arity $3$) locks every $S_i(Y, P_i, W_i)$ to $p^{(c_i)}(Y, P_i, W_i)$ with identity permutation and zero padding for **all** $T \in \{0, 1, 2\}$, $r_0(Y, U)$ weights $y_0$ by $a$ and $y_1$ by $b - a$, and $h$ copies of $\mathrm{cnt}(Y, B_q)$ weight $y_0$ by $2^h$, giving $\mathrm{cnf} = \frac{a 2^h}{a 2^h + (b - a)\#\mathrm{SAT}(F^*(\rho, \cdot))} > \frac{a}{b} \iff \#\mathrm{SAT}(F(\rho, \cdot)) \ge k'$.
   - **Constant-free strengthening (Theorem 1(3), §3.3):** For $T = 0$ (arity padding) and $T = 1$ (arity padding + disjoint per-variable semantic domains + globally distinct per-column padding constants + unary domain guards), `<DB, MQ, cnf, k, T>` remains `NP^PP`-complete even without any constant relation symbols.
3. **Companion erratum to `cs/0106012v1` Theorem 3.32 (Proposition 2, §4):** Theorem 3.32's proof drops the head atom when $I = \mathrm{sup}$, which breaks GYO-acyclicity (as illustrated by $MQ_0 = H(X,Y,Z) \leftarrow B_1(X,Y), B_2(Y,Z), B_3(Z,X)$). Under Defs. 3.30–3.31, $\langle DB, MQ, \mathrm{sup}, 0, 0 \rangle$ is **`NP`-complete** (even constant-free, via `3-COLORING`), not `LOGCFL`-complete unless `LOGCFL = NP`. Theorem 3.32 remains valid for $I \in \{\mathrm{cvr}, \mathrm{cnf}\}$.
4. **Contrast — body-semi-acyclic restriction (Proposition 3, §5):** If one additionally requires $SH(b(MQ))$ to be GYO-acyclic (strictly stronger than Def. 3.31), `cnf` collapses to `NP`-complete (via join-tree DP for membership; `MQ_ham` for $T \in \{1, 2\}, k \in [0, 1)$; and Construction B for constant-free $T \in \{0, 1\}, k \in (0, 1)$, with corrected $T = 1$ permutation proof via $\mathrm{tag}_i$ invariance and $\varepsilon_i \notin U$).

## Gate 1 Novelty Receipt (`2026-12-28T19:33:52Z`, OCv2/Zenodo/GH `2026-12-28T19:34:41Z`)

- `tools/novelty_grep.py "acyclic metaquery" "Angiulli" "metaquerying" "cvr"`: 0 matching hits (only unrelated `CvRDT`/`ECVRF`).
- `tools/isitsolved_watch.py query "metaquery"`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:metaquery OR all:metaquerying'`: 7 hits (all unrelated 2026 MLLM "MetaQueries").
- Crossref: `10.1145/635499.635501` (*ACM TOCL* Apr 2003, cit: 6); `10.1145/335168.335227` (PODS 2000, cit: 2).
- OpenCitations v2: `10.1145/635499.635501` (**6/6 citers resolved via Crossref**: `2003` AIJ `10.1016/s0004-3702(03)00073-0`, `2003` FlexiMine, `2008` outlier detection, `2015` restricted default theories, `2017` Tour from Regularities to Exceptions, `2021` Metamodeling and metaquerying in OWL2QL); `10.1145/335168.335227` (**2/2 citers resolved**: `2004` VidaMine, `2004` Understanding Data in Industrial Environments).
- Semantic Scholar (`ARXIV:cs/0106012`): **12/12 citers fetched** (includes Ben-Eliyahu-Zohary–Gudes–Ianni AIJ 2003, 2005 enumerating consistent metaquery instantiations, outlier detection, higher-order DLs, FlexiMine).
- Zenodo (`"metaquerying" OR "acyclic metaquery"`): 1 hit (*Evaluating Datalog Tools for Meta-reasoning over OWL 2 QL*).
- GitHub (`"metaquerying" OR "acyclic metaquery"`): 1 hit (`ValerioBaldi/MetaqueryingBenchmarkGenerator`).
- `search_web` (4 queries, incl. AIJ 2003 + Angiulli acyclic `cvr`/`sup`/`cnf`, plus 2 follow-up queries on 2026-12-29 for `NP^PP`/`LOGCFL`/`sup`/body-acyclic): 0 hits resolving the open Figure 5 cells.
- **Gate 2/3 residuals:** Paywalled *ACM TOCL* 2003 (`10.1145/635499.635501`) PDF (verify Def. 3.31, Thm. 3.32, and Fig. 5 in the journal VoR), *AIJ* 2003 (`10.1016/s0004-3702(03)00073-0`) full text, *AI Communications* 2005 (`18(2):117–141`), OpenAlex HTTP `429` (`filter=cites:`), and DBLP/zbMATH. *(See `notes/novelty-g2-watch-4.md` for the prior Gate 2 receipt; note Gate 3 should also check specifically for any prior `NP^PP`-completeness or Thm. 3.32 `sup` erratum in the 2003 TOCL VoR and citers.)*

## Non-Claims

- Does **not** verify the paywalled *ACM TOCL* 4(2):149–180 (Apr 2003) or *PODS 2000* VoR PDFs directly; all citations and definitions are anchored to `arXiv:cs/0106012v1` (Jun 2001).
- Does **not** claim constant-free hardness for `cnf` at $T = 2$ (Theorem 1(2) and Proposition 3(2) use constant relation symbols for $T = 2$, matching `cs/0106012v1` Theorems 3.28–3.29 and 3.33).
- Does **not** claim `NP`- or `NP^PP`-hardness at fixed $k = 0$ for `cvr` or `cnf` at $T = 0$ (both are `LOGCFL`-complete by Theorem 3.32).
- Does **not** claim formal proof-assistant mechanization (e.g., Lean) or external peer review; this is a written proof backed by bounded exact integer verification.

## Verification Receipt (`2026-12-29T00:45Z`, post-R1 rework)

- Command: `.venv/bin/python -B -W error -u targets/angiulli-cs0106012-acyclic-metaquery-npc/verify.py`
- Script: [verify.py](verify.py) (1,530 lines, SHA-256 `84a3d9507b3bbf834906b774b957ac43ffc8051238fa50d4e1afdd82e63fdad7`)
- Exit code: `0`
- Verbatim stdout:
  ```text
  AST_AUDIT_OK nodes=15168
  MQ0_AND_THM332_SLIP_OK graphs=5 mq0_cnf=1/4
  LEMMA1_PARSIMONIOUS_OK cmp_checks=30 full_checks=64
  CNF_NPPP_OK exhaustive_t012=38 e2e=12
  CNF_CONSTFREE_T01_OK db0_rels=18 db1_rels=29
  STAR_REDUCTIONS_OK cvr_sup_triples=55 cnf_body_acyc_triples=102 t1_k2=24 t1_p3_single=152
  BODY_ACYC_DP_AND_HAM_OK concrete=5 random=20 ham_graphs=5
  ALL_CHECKS_PASSED
  ```

## Hashes (SHA-256)

- `PROOF.md`: `7496e00ef045c6ab55056d20b84cece3ab3bd0a2a35a8011aa5eed6378146529`
- `verify.py`: `84a3d9507b3bbf834906b774b957ac43ffc8051238fa50d4e1afdd82e63fdad7`
