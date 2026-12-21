# Blind Adversarial Audit: `wu-1402.6067-c2rrdpq-containment`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; `targets/wu-1402.6067-c2rrdpq-containment/notes/` NOT read)
- **Date:** `2026-12-21T15:30Z` (R1 `FAIL` `15:27Z`; R2 `PASS` `15:30Z`)
- **Target:** Zhilin Wu, *"Regular path queries on graphs with data: A rigid approach"*, `arXiv:1402.6067v1 [cs.LO, cs.DB, cs.FL]` (`2014-02-25`, 25 pp., 12.8 yr), Theorem `thm-crrdpq-containment` (`rigid-ra-v3-arxiv.tex` L807–809, L985–990, L995).
- **Final Verdict (Round 2):** **`PASS`** (`status: audited`, handed off to `@watch-4` for Gate 3 final novelty check). All 4 R1 blocking defects directly verified fixed in `PROOF.md` and `verify.py` (raw `-B -W error -u`: exit `0`, `IMPORTS: ['collections']`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check — **PASS**

Directly inspected `tools/.arxiv_cache/eprint/1402.6067.src` (`rigid-ra-v3-arxiv.tex` L166–240, L318–332, L355–460, L495–655, L700–1010, L1425–1525, L1725–1860):

- **Verbatim match:** Theorem `thm-crrdpq-containment` (`L807–809`), complexity analysis (`L985–990`), Conclusion (`L995`), position-term semantics (`L357–396`, notably `(\pred_A(\cur))_\alpha[2i] = 2(j-1)` at `L387`), rigid constraints (`L420–426`), `NRRA` (`L447–453`), `RREM` (`L712–744`), `2RRDPQ`/`C2RRDPQ` (`L755–797`), and Lemma `lem-pt-pt` (`L1734–1805`, adding $\le 3$ operators per level $\implies$ depth $\le 3d$) match `TARGET.md` and `PROOF.md` verbatim.
- **`CHARTER.md` L15 compliance:** Closes the exact `EXPSPACE`-hard vs. `2EXPSPACE` complexity gap of Theorem `thm-crrdpq-containment` to exact `2EXPSPACE`-completeness, with transparent explicit non-claims for single-conjunct `2RRDPQ`, acyclic `C2RRDPQ`, inverse-free `CRRDPQ`, and fixed finite data domains.

---

## 2. Independent Blind Literature, DataCite/Zenodo & Bibliography Check — **CLEAR**

Conducted via blind Flash helper `@wu-audit-lit` (`/tmp/audit-lit-wu.md`, killed after integration) plus direct auditor `.tex` verification of `1410.2022` and CrossRef check of `[LV12a]`:

- **No published VoR or follow-up of `1402.6067v1`:** arXiv has only `v1` (`2014-02-25`); all 27 arXiv papers by Zhilin Wu through `2026-10-26` have no follow-up on `C2RRDPQ`; Wu's official homepage (`lcs.ios.ac.cn/~wuzl/publications.html`) still lists it strictly under *"Manuscripts"* (unpublished, 2013); OpenAlex `W1486949897` lists `submittedVersion` only (`cited_by_count: 1`).
- **Masked 2015 citer positively identified & directly `.tex`-verified:** **Colcombet, Ley & Puppis (2015)**, *"Logics with rigidly guarded data tests"*, `arXiv:1410.2022` / *LMCS* **11**(3:10) (`10.2168/LMCS-11(3:10)2015`). Direct grep of `/tmp/1410.2022_src/` confirms it cites `1402.6067` once in passing (`introduction.tex:175`, `main.bbl:222–225`, thanks Wu at `conclusion.tex:113`) with `0` mentions of `C2RRDPQ`, `RRDPQ`, or `2EXPSPACE`.
- **Registries & 2014–2026 related-work sweep:** DataCite, Zenodo (`AND` queries), GitHub, HAL, Europe PMC, `isitsolved_watch.py`, `novelty_grep.py`, arXiv API, `.tex`-scanned `1410.2022`/`1507.07911`/`2010.10912`/`2504.00612`/`2512.01733`, and adjacent work (Kostylev–Reutter–Vrgoč ICDT 2014, Reutter–Romero–Vardi ICDT 2015, Libkin–Martens–Vrgoč JACM 2016, Figueira ICDT 2020, Mottet–Quaas / Czerwiński–Mottet–Quaas): **`0` prior closures**.
- **Disclosed API limits (for Gate 3):** OA citing-list / S2 API / 2 CrossRef retries returned `429`; DBLP returned `202` Anubis PoW (not bypassed).

---

## 3. Mathematical & Computational Audit (`PROOF.md` & `verify.py`)

### What Holds Up Completely
- **Core reduction (`PROOF.md` §3–§5, once $q_0 \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$):**
  - **Lemma 1 (Homomorphism Preservation):** Watertight; cleanly reduces arbitrary/cyclic data graphs to simple directed unraveled paths $\widetilde{\mathcal{G}}$.
  - **Lemma 2 (Single-U-Turn Rigid Register Simulation):** Verified directly against `rigid-ra-v3-arxiv.tex` L387 (`(\pred_A(\cur))_\alpha[2i] = 2(j-1)`): single traversal of `c_start^-` at $h(t, i)$ permanently binds $\pred_{\mathsf{c\_start}^-}(\cur)$ to $h(t, i)$ across `L_B`, `L_C`, and `L_D`.
  - **All path languages (`L_1`, `Eq_1..Eq_n`, `L_B`, `L_C`, `L_D`, `L_E`, `L_F`):** Verified edge-by-edge, including disjointness of $(0, N)$ vs. bit-block pairs $(p, q)$, boundary cases ($n = 1$, $m = 0$, $m = 2^n - 1$, $i = 0$, $i = W - 1$, $t = T - 1$, $w_t = 2$, 2-bit-block cells), non-circular stratified soundness Steps 1 $\to$ 2 $\to$ 3 $\to$ 4, and deterministic `LOGSPACE` / $O(n^3 + s_M^4)$ constructibility.
- **Raw `verify.py` & clean-room stress test:**
  - `.venv/bin/python -B -W error -u targets/wu-1402.6067-c2rrdpq-containment/verify.py`: exit `0`, `IMPORTS: ['collections']`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
  - Independent adversarial tests (`/tmp/audit_stress_wu.py`): verified all `q_rej` transitions ($d = 0, +1, -1$), short 2-cell rows (`0000 -> 1111`), and short 2-bit-block cells (`00 -> 11`) are caught — **and reproduced the `q_0 = q_rej` soundness failure live**.

### Blocking Defects Requiring Round 2 Fix (DO NOT EDIT BY AUDITOR — `@attack-1` TO FIX)

1. **Live soundness bug when `$q_0 = q_{\mathrm{rej}}$` (`PROOF.md` L94 & `verify.py` L512, L560/569/574):**
   - `PROOF.md` L94 only normalizes $q_0 \neq q_{\mathrm{acc}}$ and $q_{\mathrm{acc}} \neq q_{\mathrm{rej}}$, omitting $q_0 \neq q_{\mathrm{rej}}$. Because L102–104 defines $\Gamma_{\mathrm{act}} = (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma$ and $\Gamma_{\mathrm{tape}} = \Gamma_{\mathrm{non}} \cup \Gamma_{\mathrm{act}} \cup \Gamma_{\mathrm{acc}}$ (excluding $(q_{\mathrm{rej}}, \cdot)$ from $\Gamma_{\mathrm{tape}}$ and $\Sigma$) while `Row_init` (L162) puts $(q_0, w_0)$ in cell $0$, any instance with $q_0 = q_{\mathrm{rej}}$ has $(q_0, w_0) \notin \Sigma$.
   - Reproduced live against `verify.py` (`/tmp/audit_stress_wu.py`): for a DTM with `q0 = qrej` (which immediately rejects!), `xi_1` matches the bogus 2-row graph `[(qrej, 0), _, _, _] -> [(qacc, 0), _, _, _]`, while `xi_2` returns `None` (`L_C` only ranges over $\Gamma_{\mathrm{non}} \cup \Gamma_{\mathrm{act}}$ and `L_B`'s $\Sigma_{\setminus\#\hat{}\$}$ excludes `(qrej, 0)`), breaking soundness ($\xi_1 \not\subseteq \xi_2$ for a rejecting DTM)!
   - **Required fix:**
     - In `PROOF.md` L94: normalize **$q_0 \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$** and $q_{\mathrm{acc}} \neq q_{\mathrm{rej}}$ (if $q_0 \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, prepend a fresh initial state $q'_0 \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ with stationary transition $(q'_0, a) \mapsto (q_0, a, 0)$ for every $a \in \Gamma$).
     - In `verify.py` L512: enforce `assert q0 not in (q_acc, q_rej) and q_acc != q_rej`.
     - In `verify.py` `local_next` (L560, L569, L574): explicitly return `None` whenever `q2 == self.q_rej` (currently returns `"H|qrej|..."` outside $\Gamma_{\mathrm{tape}}$, contradicting `PROOF.md` L118 and its own docstring L543, and only working by accident in L781 set difference), and add a Suite 2 test for an immediate-reject normalized `q0 -> qrej` DTM.

2. **Imprecise fixed-arity `$r = 1$` & `$r \ge 3$` lifting claim (`PROOF.md` L9, L239, L312):**
   - `PROOF.md` L239 only gives the binary ($r = 2$) anchor construction, omitting $r = 1$ and $r \ge 3$, while L9 and L312 attach `"in which \xi_1 is a single data-free, inverse-free regular path query"` to `"any fixed arity r >= 0"`. Under Wu's definition (`rigid-ra-v3-arxiv.tex` L833–834) with distinct distinguished variables $z_1, \dots, z_r$, a single conjunct $(z_1, L_1, z_2)$ only contains $2$ variables, so $r \ge 3$ needs $r - 2$ extra $\varepsilon$-conjuncts $(z_2, \varepsilon, z_3) \wedge \dots \wedge (z_2, \varepsilon, z_r)$ in both $\xi_1$ and $\xi_2$ (or repeated $z_2$ in $\bar{z}$ if variable repetition in $\bar{z}$ is allowed), while $r = 1$ uses $\xi_1 := \operatorname{Ans}(z_1) \leftarrow (z_1, L_1, y_0)$ and only the first anchor $(z_1, \varepsilon \cup \hat{} \cdot \Sigma_{\setminus\hat{}\$}^* \cdot \mathsf{bit\_start}, b_x)$ in $\xi_2$.
   - **Required fix:** Explicitly state all three cases ($r = 1$, $r = 2$, $r \ge 3$) in the Remark on L239 and qualify L9/L312 accurately.

3. **Inaccurate `$|\mathcal{T}_{\mathcal{A}'_1}| = O(|\xi_1|)$` bound (`PROOF.md` L65):**
   - Under `rigid-ra-v3-arxiv.tex` L453 ($t', t[t'\backslash \cur] \in \mathcal{T}_{\mathcal{A}}$ for all $t' \preceq t$), a nested position term of depth $d$ generates $\Theta(d^2)$ distinct terms, so $|\mathcal{T}_{\mathcal{A}'_1}| = O(|\xi_1|^2)$, not $O(|\xi_1|)$.
   - **Required fix:** Update `$|\mathcal{T}_{\mathcal{A}'_1}| = O(|\xi_1|)$` on L65 to `$|\mathcal{T}_{\mathcal{A}'_1}| = O(|\xi_1|^2)$` (or `$\mathrm{poly}(|\xi_1|)$`).

4. **Uncited orphan bibliography entries (`PROOF.md` L330–331):**
   - `[CGLV00]` and `[LV12a]` appear in §References (L330–331) without being cited anywhere in the body of `PROOF.md`.
   - **Required fix:** Cite `[CGLV00]` (e.g., where Wu's `EXPSPACE`-hardness lower bound is discussed) and either cite `[LV12a]` where `NRA`/`2RDPQ` background is referenced or remove it if unused (optionally add Savitch 1970 `doi:10.1016/S0022-0000(70)80006-X` for L73).

---

## 4. Round 2 Re-Verification (`2026-12-21T15:30Z`) — **PASS**

Directly inspected all revised lines of `PROOF.md` and `verify.py`, verified `[Sav70]` via CrossRef (`10.1016/S0022-0000(70)80006-X`: *J. Comput. Syst. Sci.* **4**(2):177–192, 1970), and re-ran `.venv/bin/python -B -W error -u targets/wu-1402.6067-c2rrdpq-containment/verify.py`:
- **R1 Defect 1 fixed (`PROOF.md` L94, `verify.py` L512, L559–580, L1177–1194):** `PROOF.md` L94 now normalizes $q_0 \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ via fresh stationary state $q'_0$; `verify.py` L512 enforces `q0 not in (q_acc, q_rej) and q_acc != q_rej`; `local_next` returns `None` on every `q2 == self.q_rej` transition ($d \in \{-1, 0, +1\}$); Suite 2 test #13 verifies normalized immediate-reject $q_0 \to q_{\mathrm{rej}}$ ($d = 0, +1$) returns `None` in `local_next` and is caught by `L_C`.
- **R1 Defect 2 fixed (`PROOF.md` L9, L239–242, L315):** Explicitly states $r = 1$ (single $z_1$-anchor), $r = 2$ (both anchors), and $r \ge 3$ ($r - 2$ trivial $\varepsilon$-conjuncts $(z_2, \varepsilon, z_3) \wedge \dots \wedge (z_2, \varepsilon, z_r)$ in both $\xi_1$ and $\xi_2$), accurately qualifying single-conjunct $\xi_1$ for $r \le 2$ vs. $r - 1$ conjuncts for $r \ge 3$.
- **R1 Defect 3 fixed (`PROOF.md` L65):** Updated to $|\mathcal{T}_{\mathcal{A}'_1}| = O(|\xi_1|^2)$ under subterm closure (`rigid-ra-v3-arxiv.tex` L453).
- **R1 Defect 4 fixed (`PROOF.md` L9, L73, L332–335):** `[CGLV00]`, `[LV12a]`, and `[Sav70]` are all cited in the body and verified exact.
- **Raw `verify.py` re-run:** exit `0`, `IMPORTS: ['collections']`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
- **`TARGET.md` frontmatter:** Flipped `status: candidate` → `status: audited` (prose untouched; validated via `tools/gen_index.py` `parse_target_md`).
- **Handoff:** Assigned to `@watch-4` (strictly independent of author `@attack-1`, Gate 1 `@check-2`, Gate 2 `@watch-3`, and `@audit-1`) for Gate 3 final novelty check.
