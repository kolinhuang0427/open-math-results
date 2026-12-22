# Blind Adversarial Pro Audit — `targets/frochaux-1608.06130-mdatalog-unranked-empty/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** A. Frochaux and N. Schweikardt, *"Monadic Datalog Containment on Trees Using the Descendant-Axis"*, *Proc. AMW 2016*, CEUR-WS Vol. **1644**, Paper 35 (`arXiv:1608.06130v1`, `doi:10.48550/arXiv.1608.06130`), Section 5 (`main.tex` L892–918) and Table 1 (`tbl:results`). Age: 10.3 yrs.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@attack-1`)
- **Primary Sources Verified Directly:** `arXiv:1608.06130v1` (`main.tex`, `MonadicDatalogContainmentOnTreesUsingDesc.bbl`), `arXiv:1404.0606v1` (`appendix.tex` L2060–2260), DataCite full DE/EN abstract for Frochaux's 2017 PhD thesis (`doi:10.18452/17719`), CrossRef/DataCite/Springer records for all 9 cited references.
- **Round 1 Timestamp (UTC):** `2026-12-22T00:56:37Z` (`FAIL` — core math of Parts I & II sound; 2 blocking precision fixes + 3 minor polish items)
- **Round 2 / Final Timestamp (UTC):** `2026-12-22T01:00:31Z`
- **Final Verdict:** **`PASS`** (all 2 blocking + 3 minor R1 items verified closed directly on disk; `.venv/bin/python -B -W error -u verify.py` exit `0`, `AST_BAD: []`, Suites 1–5 `ALL SUITES PASS`; 9/9 DOIs verified HTTP `200` with LNCS vols `1443`/`5162`; `TARGET.md` flipped to `status: audited` and `parse_target_md` clean; ready for independent Gate 3 final novelty check).

---

## 1. Primary Statement, Semantics Match & Mathematical Audit

### 1.1 Verbatim Statement & Semantics Match (`PASS`)
- Verified verbatim against `arXiv:1608.06130v1/main.tex` L892–918 (`tbl:results`):
  - Emptiness on *unranked* finite labeled trees for $\tau_u^{N \cup \{\Desc\}}$ ($N \subseteq \{\Root, \Leaf\}$) and $\tau_o^{M \cup \{\Child, \Desc\}}$ ($M \subseteq \{\Root, \Leaf, \Ls, \Child\}$) is listed as **`EXPTIME`-h & in `2EXPTIME`** (prose L892–894: *"For unranked labeled trees, the emptiness problem for $\mathrm{mDatalog}(\tau_o^{\Child,\Desc})$ is in $\mathsf{2EXPTIME}$, but we currently do not have a matching $\mathsf{2EXPTIME}$-hardness result."*).
  - Exact semantics of unordered/ordered finite non-empty $\Sigma$-labeled trees, strict descendant $\Desc = E^{T+}$, unary/Boolean $\mathrm{mDatalog}$, and emptiness match `main.tex` L106–208 & L435–442 verbatim.
  - `CHARTER.md` L15 check (`PASS`): resolves **both** open Table 1 unranked emptiness columns completely (Boolean & unary, variable and fixed finite alphabet $\Sigma_0$).
  - `TARGET.md` YAML `identifiers:` (`['arXiv:1608.06130v1', 'doi:10.48550/arXiv.1608.06130', 'CEUR-WS:1644/paper35', 'doi:10.18452/17719']`) validates cleanly via `parse_target_md`.

### 1.2 Line-by-Line Mathematical Audit
- **Part I (§2–§3, Unified $\mathsf{2EXPTIME}$-Hardness in Pure $\mathrm{mDatalog}(\tau_u^{\Desc})$): `SOUND` (1 minor wording fix in Claim 3.2(3)–(4)).**
  - Lemma 1 (3-cell local window $F_d$): exact across all boundary/halting/multi-head cases.
  - Lemma 2 (`ValidBitPath_n`, 2-atom $\Desc$-sandwich, `SameBit_i`, `IncRules`, `PushRule`, `PopRule`): verified completely airtight against $(\texttt{1}, \texttt{1})$/`(\texttt{0}, \texttt{0})` spoofs, multiple duplicate `r`-subtrees under the same stack node, and nested counter-under-counter noise; depth equations $\mathrm{depth}(h(t_i)) = \mathrm{depth}(h(\mathrm{st})) + 3i - \mathrm{bit}_i(h(x))$ exact; minimum anchor depth in $T_{\mathrm{wit}}$ checked (`depth(st_p) >= 4` in `PopRule`, `depth(st) >= 2` in `PushRule`, `depth(v_bot) = 1`), so `parent` always exists for $z_i$.
  - Lemma 3 (Soundness — both Boolean and unary): Claim 3.1 (`PopVerify` offsets $2^n, 2^n+1, 2^n+2$), Claim 3.2 (universal branching sharing exact same `x` / `st(x)`, head-flag tracking, non-root unary invariance), and Claim 3.3 (`FillBlanks` for all $m \ge 0$ with $m' = \max(m, 1) < 2^n$) are mathematically sound. *(Minor wording issue in L224–234: see Minor #3 below.)*
  - Lemma 4 (Completeness) & Corollary 5 (unordered, ordered via child-order invariance, Boolean/unary, and fixed-alphabet $\Sigma_0$ via universal ATM $M_0$ with $p(m) = m + c_0$): `100% SOUND`.
- **Part II (§4, Self-Contained $\mathsf{2EXPTIME}$ Upper Bound): `SOUND` with 2 precision fixes required (Blocking #1 & #2).**
  - Lemma 6 (Canonical LCA+$\Ns$ acyclicization): verified sound & complete (even for disconnected rules, since pairwise LCA closure makes every skeleton $(W_1, E_{\mathcal{K}})$ a single connected rooted directed tree with $|W_1| \le 2k - 1$).
  - Step 3.2 (fresh-IDB $\Desc$- and $\Child$-elimination): all 4 rule families verified exact (genuinely fixing `arXiv:1404.0606v1` `Fact 24` L2096–2117 where reusing head IDB $X$ is unsound when $X$ heads another rule!).
  - **Blocking #1 (L285 & L321):** Incorrectly labels `arXiv:1404.0606v1` `appendix.tex` L2151 (`$Z(z)$`) a typo.
  - **Blocking #2 (L325):** Step 3.3 augments binary labels with `{root, left, right}` tags for upward 2ATA moves without intersecting the resulting NBTA $\mathcal{B}$ with the fixed $O(1)$-state FCNS-validity NBTA $\mathcal{B}_{\mathrm{FCNS}}$.

### 1.3 Independent Clean-Room Computational Verification (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py`: exit `0` (`16s`), `AST_BAD: []`, Suites 1–5 `ALL SUITES PASS`.
- Independent clean-room stress tests executed directly:
  1. **Lemma 6 canonical LCA+$\Ns$ skeletons:** `600` random cyclic/disconnected rules over $\{\Fc, \Ns, \Child, \Desc\}$ across `30` random ordered trees + `2,370` cross-tree soundness homomorphisms — **100% PASS**.
  2. **Step 3.2 fresh-IDB `Desc`/`Child` eliminations:** all 4 rule patterns with distractor rule `X(x) <- A(x)` across `50` random ordered trees — **100% PASS**.
  3. **Extra adversarial ATM attacks on literal $\PP_{M,w}$:** head stepping off **right** boundary (cell $2^n - 1$ moving `R`), 0-head & 2-head forged configs, universal-branch mismatch, wrong-length configs ($2^n \pm 1$), mid-computation `bot` insertion, and nested counter-under-counter noise — **ALL 100% REJECTED**.

---

## 2. Blind 5-Front Literature & Bibliography Audit (`CLEAR`)

Assisted by blind Flash helper `@frochaux-audit-lit` (now killed) with direct Pro inspection of DataCite `10.18452/17719`, CrossRef/DataCite records for all 9 references, and Springer HTML for LNCS volumes `1443` and `5162`:
- **Frochaux 2017 PhD thesis (`doi:10.18452/17719`):** DataCite HTTP `200` verbatim German and English abstracts confirm that across the three static analysis problems (emptiness, equivalence, QCP) with `Desc`, *"Eine passende untere Schranke wird für **fast alle** Schemata gezeigt"* / *"A matching lower bound is proven for **virtually all** schemas"* — directly corroborating Table 1 of `arXiv:1608.06130v1`. S2 (`2/2`: `1608.06130` itself + unrelated Triebel 2018 distributed-systems thesis `10.18452/19590`), OCv2 (`0`), OpenAlex (`cited_by_count: 1`). (`edoc.hu-berlin.de` handle/PDF sits behind Anubis PoW and was NOT accessed/bypassed — logged as Gate 3 residual.)
- **2016–2026 citers, author sweeps, synonym-shift & registries (`CLEAR`):** Checked S2/OCv2/OpenAlex on `1608.06130`, `1404.0606`, `10.18452/17719`, `10.1145/3344514` (BBGS TOCL 2019/2020: `5/5` S2, `3/3` OCv2), `10.1007/978-3-642-31585-5_11` (BBS ICALP 2012: `30/34` S2, `18` OCv2); arXiv sweeps (`au:Frochaux`, `monadic datalog` + `tree`/`emptiness`/`2EXPTIME`/`descendant`), DataCite, Zenodo, GitHub issues/repos, Palomar (`rev 3686`), HAL, HexagonMath, `novelty_grep.py`, `isitsolved_watch.py`, and web/synonym-shift sweeps (BFG 2008 DTDs, BMS 2008/2018 schemas, GK 2004, GKS 2006, CGKV 1988, Vardi 1998, ABMW 2013, MMW 2016/MOW 2015 data trees, Segoufin–ten Cate 2013, Bourhis–Lutz 2016, FKL 2019, KKPZ 2021). Zero prior proofs settling schema-free positive `mDatalog(Child, Desc)` emptiness on finite unranked unordered trees as `2EXPTIME`-complete.
- **All 9 cited DOIs in `PROOF.md` §7** resolve HTTP `200` via CrossRef/DataCite (with 2 missing Springer LNCS volume numbers: see Minor #4).

---

## 3. Required Fixes for Round 2 (2 Blocking + 3 Minor)

### Blocking #1: Fix Factually Inaccurate Typo Claim on `arXiv:1404.0606v1` `appendix.tex` L2151 (`PROOF.md` L285 & L321)
- `PROOF.md` L285 & L321 claim that `arXiv:1404.0606v1` Lemma 25 (`appendix.tex` L2151) *"has a typo `$Z(z)$` for `$Z(x)$`"*.
- **Direct check of `1404.0606/appendix.tex` L2151–2154:** `X(x) \leftarrow Y(x), Z(z)` is immediately followed by *"where $x$ (resp., $Y$) may but does not have to be different from $z$ (resp., $Z$)"* — it is **NOT a typo**, but deliberate (handling disconnected acyclic components as in Gottlob–Koch 2004 Lemma 5.8).
- **Fix:** Remove `L2151` from L285 and delete the false L2151 typo remark on L321 (keep the genuine typos `appendix.tex` L2220, L2229, L2245 `y=z` for `y=x`, and optionally note that `Fact 24` L2096–2117 omits fresh auxiliary IDBs $X_\rho$ while our Step 3.2 uses them; also note that Lemma 6's pairwise LCA closure already makes every canonical skeleton $(W, E_{\mathcal{K}})$ a **single connected** rooted directed tree, so no disconnected components remain!).

### Blocking #2: Add Explicit FCNS-Validity NBTA Intersection in Step 3.3 (`PROOF.md` L325) & Clarify Unary-Free Edges in Step 3.1 (L321)
- In Step 3.3 (`PROOF.md` L325), the 2ATA reads node tags in $\{\mathrm{root}, \mathrm{left}, \mathrm{right}\}$ to distinguish $\Fc^{-1}$ from $\Ns^{-1}$ on upward moves, and converts to an NBTA $\mathcal{B}$ of size $2^{O(M^2)}$. Testing emptiness of $\mathcal{B}$ over *all* $(\Sigma \times \{\mathrm{root}, \mathrm{left}, \mathrm{right}\})$-labeled binary trees without intersecting with a validity automaton would allow bogus binary trees (e.g., a root with a right child, or inconsistent tags on unvisited/visited nodes) to witness non-emptiness!
- **Fix:** Explicitly state that we intersect the resulting NBTA $\mathcal{B}$ with the fixed $O(1)$-state deterministic FCNS-validity NBTA $\mathcal{B}_{\mathrm{FCNS}}$ enforcing that the binary root is tagged `root` and has **no right child**, every left child is tagged `left`, and every right child is tagged `right` (preserving size $O(|\mathcal{B}|) = 2^{O(M^2)} = 2^{2^{O(N \log N)}}$ and polynomial-time emptiness in $|\mathcal{B}|$).
- Also add a 1-clause note in Step 3.1 (L321) that any skeleton vertex lacking a unary atom in $\rho_{\mathcal{K}}$ is decorated with the tautological IDB $\mathrm{True}(y)$ ($\mathrm{True}(y) \leftarrow \Label_\alpha(y)$ for all $\alpha \in \Sigma$) so every binary TMNF rule has the exact form $X(x) \leftarrow R(x, y), Y(y)$ or $X(x) \leftarrow R(y, x), Y(y)$.

### Minor #3: Tighten Premature Hypothesis Wording in Claim 3.2(3)–(4) (`PROOF.md` L224–234)
- L224–228 and Claim 3.2(3)–(4) (L233–234) write *"validly encodes the $(c+1)$-cell prefix of $C' = \mathrm{step}_d(C)$ above $C$"* before cell $2^n - 1$ has been checked (if $C$ tries to step off the right boundary at cell $2^n - 1$, $\mathrm{step}_d(C)$ does not exist!).
- **Fix:** Change L224–227 to *"validly encodes a $(c+1)$-cell $\delta_d$-successor prefix above $C$ with head-flag $h$"* (requiring $F_d(\sigma_{i-1}, \sigma_i, \sigma_{i+1})$ to be defined and equal to $\lambda^T(\mathrm{anc}_{c-i}(u))$ for $0 \le i \le c$), and write *"then $C' = \mathrm{step}_d(C)$ exists and $M$ has a finite accepting computation tree starting from $C'$"* in the conclusions of Claim 3.2(3)–(4) (matching Claim 3.2(2) and L246 via Lemma 1).

### Minor #4: Bibliography & Citation Polish (`PROOF.md` §7 L357–367 & Body)
- Add verified Springer LNCS volume numbers: Ref 8 (`Vardi 1998`, `doi:10.1007/bfb0055090`) $\to$ **LNCS 1443**; Ref 9 (`Björklund–Martens–Schwentick 2008`, `doi:10.1007/978-3-540-85238-4_10`) $\to$ **LNCS 5162**.
- Cite the 3 currently uncited entries of §7 cleanly in the body (`[3]` Frochaux 2017 thesis `10.18452/17719` noting the DataCite abstract corroboration + PoW-gated PDF residual; `[6]` Gottlob–Koch–Schulz 2006 in Part II Step 2 as the acyclicization precedent; `[9]` Björklund–Martens–Schwentick 2008 in §3.1 as the navigation-gadget precedent used by `[1]`).
- Optional `TARGET.md` polish: update L39 residual wording to note clearly that `edoc.hu-berlin.de` (`10.18452/17719`) sits behind Anubis PoW and was not bypassed (DataCite DE/EN abstracts verified; full thesis PDF remains a Gate 3 residual).

### Minor #5 (Optional): Remove Dead Scratchpad ATMs in `verify.py` Suite 4B (L1324–1404)
- `verify.py` L1324–1404 construct 4 intermediate unused ATMs (`atm_m4b`–`atm_m4b4`) before `atm_m4b5` (L1405–1419). All assertions pass and zero math is affected, so pruning is optional.

---

## 4. Verification Log & Gate 3 Residuals (Round 1 -> Round 2 PASS)
- **Round 2 Verification (`2026-12-22T01:00:31Z`):** Directly re-read updated `TARGET.md`, `PROOF.md`, and `verify.py` (never `notes/`):
  - Blocking #1 **CLOSED:** Removed inaccurate `1404.0606` L2151 typo claim (`PROOF.md` L285 & L321), retained genuine Lemma 26 `y=z` typos (L2220, L2229, L2245) + `Fact 24` fresh-IDB note, and noted on L291 & L321 that pairwise LCA closure yields single connected rooted directed trees.
  - Blocking #2 **CLOSED:** Added `True(y)` tautology note in Step 3.1 (L321) and explicit fixed $O(1)$-state deterministic FCNS-validity NBTA intersection $\mathcal{B} \cap \mathcal{B}_{\mathrm{FCNS}}$ in Step 3.3 (L325; root tagged `root` w/ no right child, consistent `left`/`right` tags).
  - Minor #3 **CLOSED:** Tightened Claim 3.2(3)–(4) and proof (L224–246) to *"validly encodes a $(c+1)$-cell $\delta_d$-successor prefix above $C$"* concluding existence of $C' = \mathrm{step}_d(C)$.
  - Minor #4 **CLOSED:** Added verified Springer LNCS volumes `1443` (Ref 8, Vardi 1998) and `5162` (Ref 9, BMS 2008), cited `[3]` (L13 w/ DataCite abstract & PoW note), `[6]` (L291), and `[9]` (L69) cleanly in body, and updated `TARGET.md` L39 & L56.
  - Minor #5 **CLOSED:** Pruned 4 unused scratchpad ATMs in `verify.py` Suite 4B; re-ran `.venv/bin/python -B -W error -u targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py`: exit `0` (`18s`), `AST_BAD: []`, Suites 1–5 `ALL SUITES PASS`.
- All 9 cited DOIs (`10.48550/arXiv.1608.06130`, `10.48550/arXiv.1404.0606`, `10.18452/17719`, `10.1145/322234.322243`, `10.1145/962446.962450`, `10.1145/1131342.1131345`, `10.1145/62212.62259`, `10.1007/bfb0055090`, `10.1007/978-3-540-85238-4_10`) verified HTTP `200` via DataCite/CrossRef/Springer.
- Blind Flash helper `@frochaux-audit-lit` completed 5-front audit (`/tmp/audit-lit-frochaux-1608.md`) and was killed (`swarm{action:"kill"}`).
- `TARGET.md` frontmatter flipped to `status: audited` (`updated: "2026-12-22T01:00:31Z"`) and validated via `tools.gen_index.parse_target_md`.
- **Gate 3 residuals to carry forward (`@watch-4`):** Frochaux 2017 PhD thesis PDF (`edoc.hu-berlin.de` Anubis PoW, not bypassed — DataCite DE/EN abstracts verified), DBLP API HTTP `202` Anubis PoW, S2 HTTP `429` on `ARXIV:1608.06130` & `ARXIV:1404.0606`, OpenAlex HTTP `429` on `cites:` & `search`, DNB SRU HTTP `429` on follow-up URN queries, ACM landing HTTP `403` WAF on Refs 4–7.
