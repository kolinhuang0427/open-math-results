# Blind Adversarial Pro Audit — `targets/bruyere-1511.08334-bool-wisl-exptime/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** V. Bruyère, Q. Hautem, and J.-F. Raskin, *"On the Complexity of Heterogeneous Multidimensional Quantitative Games"*, `arXiv:1511.08334v3` (`Conclusion.tex` L6 item (ii)), published as *"On the Complexity of Heterogeneous Multidimensional Games"*, *Proc. CONCUR 2016*, *LIPIcs* **59**:11:1–11:15 (`doi:10.4230/LIPIcs.CONCUR.2016.11`, Remark 3(i) p. 11:8; OpenAlex `W2963953509`). Age: 10.3 yrs (*CONCUR 2016*) / 11.1 yrs (`arXiv:1511.08334`).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@scout-3`)
- **Primary Sources Verified Directly:** `1511.08334v3` (`Preliminaries.tex`, `GeneralResult.tex`, `IntersectionRegular.tex`, `Conclusion.tex`), *CONCUR 2016* 15-page OA PDF (`drops.dagstuhl.de`, extracted via PDFKit), `2203.01285v1` (`main.tex`), `2305.02793v2` (`elsolution.tex`), `2609.22906v1` (`spe-reco.tex`), and CrossRef/DataCite records for all 4 cited + 4 contextual DOIs.
- **Round 1 Timestamp (UTC):** `2026-12-22T00:02:00Z` (`FAIL` — core math 100% sound; 2 blocking + 3 minor fixes)
- **Round 2 / Final Timestamp (UTC):** `2026-12-22T00:03:00Z`
- **Final Verdict:** **`PASS`** (all 2 blocking + 3 minor R1 items + R2 L13 self-reference typo verified closed directly on disk; `verify.py -B -W error -u` exit `0`, `AST_BAD: []`, `ALL SUITES PASS`; 8/8 DOIs HTTP `200`; `TARGET.md` flipped to `status: audited` and `parse_target_md` clean; ready for independent Gate 3 final novelty check).

---

## 1. Primary Statement, Semantics Match & Mathematical Audit (`ALL SOUND`)

### 1.1 Verbatim Statement & Semantics Check (`PASS`)
- Verified verbatim against `arXiv:1511.08334v3/Conclusion.tex` L6 item (ii):
  > *"(ii) The threshold problem for arbitrary (instead of DNF/CNF) Boolean combinations of objectives in $\{\mathsf{WMP}, \mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$ is in $\mathsf{EXPSPACE}$ and $\mathsf{EXPTIME}$-hard (see Section~\ref{sec:general}). The exact complexity should be settled."*
- Verified *CONCUR 2016* OA PDF Remark 3(i) (p. 11:8) states the `EXPSPACE` bound via `[1]` (`Alur–La Torre–Madhusudan 2003`) while dropping the `Conclusion` open-problem sentence.
- **Critical `WMP` semantics check (`PASS`):** Confirmed directly in `Preliminaries.tex` L92–95 and *CONCUR 2016* Eq. (2) that `WMP` in `BHR16` is **Direct Fixed-Window Mean-Payoff** ($\forall k \ge 0\, \exists l \in \{1, \dots, \lambda\},\, \mathsf{MP}(\rho[k, k+l]) \sim \nu$, footnote 1 explicitly confirming *"direct fixed window mean-payoff"*). `PROOF.md` matches this exact definition — and notably fixes a subtle pitfall in `1511.08334v3` Remark 1(iii) (where strict `> 0` was casually paraphrased as `>= 1`, whereas for `WMP` exact integrality requires `TP >= 1` via $\theta_m = 1$, NOT `MP >= 1`).
- **`CHARTER.md` L15 check (`PASS`):** Settles the exact standalone open question (`Conclusion.tex` (ii)) completely (`EXPTIME`-complete + exponential-memory synthesis for both players).
- **`TARGET.md` YAML:** `parse_target_md` parses `['arXiv:1511.08334', 'doi:10.4230/LIPIcs.CONCUR.2016.11']` cleanly.

### 1.2 Line-by-Line Mathematical Audit (`100% SOUND`)
- **Step 1 (Normalization, L26–51):** Exact equivalence verified for all 4 `WMP` relations ($\ge, >, \le, <$ with $\theta_m \in \{0, 1\}$) and all 8 `Inf`/`Sup`/`LimInf`/`LimSup` quantifier-swap cases.
- **Step 2 (Deterministic Per-Coordinate Product Arena, L53–93):** Verified `WMP` tracker state bounds ($-(l+1)W'_m \le s + w'_m(e) \le \theta_m - 1 \le 0$ for $\theta_m \in \{0, 1\}$, incl. $W'_m = 0$), both directions of tracker exactness ($\Rightarrow$ via last $(0, 0)$ visit before first $\beta_m$ hit; $\Leftarrow$ via subtracting intermediate sums $\le \theta_m - 1$ from closing sum $\ge \theta_m$ yielding $\ge 1 \ge \theta_m$), all 4 `ISL` trackers (`all`, `some`, `ev_all`, `io`), independent per-coordinate absorption $\beta_m$, and product size $N \le |V| \cdot ((\lambda W' + 1)\lambda + 1)^q = 2^{O(|I|^2)}$.
- **Step 3 (Self-Contained McNaughton–Zielonka Solver & Moore-Machine Synthesis, L95–162):**
  - Verified determinacy, $\bar{p}$-closedness of $H'$ and $p$-closedness of $T_c$ (Theorem `thm:attr`), strict non-increasing stratum descent $j' < j$ in $\sigma_{\bar{p}}$ (since prefix-independence forces $R_{\bar{p}}^{(c_j)}$ to be $p$-closed in $H'_j[T_{c_j}]$), phase cycling and fresh sub-machine initialization at $v_{K_0} \in T_{c_r}$ in $\sigma_p$, base cases $V(H)=\emptyset$ and $k = 0$, and $U_{c_r} \cap W_p = \emptyset$.
  - Verified exact time recurrence $T(N, k) \le (3kN)^k B$, exact memory recurrence $\mu(N, k) \le (3\max(N, k))^k$, and explicit Moore-machine synthesis bound $(3kN)^k \cdot O((N + M + |\Phi|) \cdot (3\max(N, k))^k)$.
- **Step 4 (`EXPTIME`-Completeness & Exponential Memory, L163–172):** Substituting $N, M \le 2^{O(|I|^2)}$ and $q \le |\Phi| \le |I|$ yields total decision & synthesis time $2^{O(|I|^3)} = 2^{\mathrm{poly}(|I|)} \in \mathsf{EXPTIME}$ and original-game memory $2^{\mathrm{poly}(|I|)}$, matching the `EXPTIME`-hardness and exponential-memory lower bound from `CDRR15` (already for 2 `WMP` objectives).

### 1.3 Independent Clean-Room Computational Verification (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/bruyere-1511.08334-bool-wisl-exptime/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
- Clean-room stress test (`105` random $k = 1 \dots 4$ nested-Boolean Emerson–Lei games across `409` starting vertices, verifying $\mu(N, k) \le (3\max(N, k))^k$ and defeating ALL opponent cycles via exact sub-SCC check): **409/409 PASS**.
- Clean-room lasso `DFWMP` tracker test (`1,800` random prefix+cycle lassos across all 4 relations $\ge, >, \le, <$, $\lambda \in \{1, 2, 3\}$, and rational thresholds $a/b$): **1,800/1,800 PASS**.

---

## 2. Blind 5-Front Literature & Bibliography Audit (`CAVEAT`, NOT `RESOLVED-ELSEWHERE`)

Assisted by blind Flash helper `@bruyere-audit-lit` (now killed) with direct Pro inspection of `2203.01285v1`, `2305.02793v2`, `2609.22906v1`, and CrossRef/DataCite metadata:
- **NOT `RESOLVED-ELSEWHERE`:** No journal version of *CONCUR 2016* exists; all 12 unique S2 citers (subsuming all 8 OCv2 citers), DataCite, GitHub, Palomar (`rev 3686`), HAL, `novelty_grep`, `isitsolved_watch`, and 2016–2026 author sweeps find **no paper** explicitly settling `arXiv:1511.08334v3` `Conclusion.tex` (ii) (arbitrary Boolean combinations of `WISL`).
- **Substantive contextual caveat (must be cited transparently):** Once Step 1–2 constructs the exact per-coordinate exponential product arena $(G', \Psi)$ ($|V'| = 2^{\mathrm{poly}(|I|)}$, $q \le |I|$ targets), plugging $(G', \Psi)$ into published single-exponential-in-$q$, polynomial-in-$|V'|$, linear-in-$|\Phi|$ Emerson–Lei / Boolean-Büchi solvers — notably **Bruyère–Fievet–Raskin–Tamines** (*ACM TOCL* **25**(2), Art. 14, pp. 1–49, 2024, `doi:10.1145/3651162`; `arXiv:2203.01285v1`, `thm:bbnewcomp`, restated as `thm:BBgames` in Bruyère–Grandmont–Meunier–Raskin `arXiv:2609.22906v1`) or **Hausmann–Lehaut–Piterman** (*FoSSaCS 2024*, LNCS 14574, pp. 55–78, `doi:10.1007/978-3-031-57228-9_4`; `arXiv:2305.02793v2`, `cor:complexity`: time $O(q! \cdot |E'| \cdot |V'|^q)$, memory $\le q!$) — likewise yields `EXPTIME` (improving on `BHR16` Remark 3(i)'s use of `Alur–La Torre–Madhusudan 2003` which gave `EXPSPACE`). None of these is currently cited in `PROOF.md`.
- **Uninspected primary-source residual (must carry into Gate 3):** Quentin Hautem's 2018 PhD thesis (*The Complexity of Combining Objectives in Two-Player Games*, UMONS/ULB, cited as `[Hautem18]` in `arXiv:2304.11563`) could not be downloaded because `orbi.umons.ac.be` failed TLS verification (self-signed cert, not bypassed) and no OA mirror PDF was found (web snippets show only the CNF/DNF *CONCUR 2016* results).

---

## 3. Required Fixes for Round 2 (2 Blocking + 3 Minor)

### Blocking #1: Add Related Work / Alternative Upper-Bound Remark & Complete `## References` (`PROOF.md` & `TARGET.md`)
- Add a concise remark in `PROOF.md` (and note in `TARGET.md`) citing and transparently contextualizing the Emerson–Lei / Boolean-Büchi literature:
  1. **Alur, La Torre, and Madhusudan**, *Playing Games with Boxes and Diamonds*, *CONCUR 2003*, LNCS **2761**, pp. 128–143, 2003 (`doi:10.1007/978-3-540-45187-7_8`) — source of `BHR16` Remark 3(i)'s prior `EXPSPACE` bound.
  2. **Hunter and Dawar**, *Complexity Bounds for Regular Games*, *MFCS 2005*, LNCS **3618**, pp. 495–506, 2005 (`doi:10.1007/11549345_43`) — `PSPACE`-completeness of Emerson–Lei / Muller games.
  3. **Bruyère, Fievet, Raskin, and Tamines**, *Stackelberg-Pareto Synthesis*, *ACM Trans. Comput. Logic* **25**(2), Art. 14, pp. 1–49, 2024 (`doi:10.1145/3651162`; `arXiv:2203.01285v1`) — single-exponential-in-$q$, polynomial-in-$|V'|$, linear-in-$|\Phi|$ Boolean Büchi FPT solver (`thm:bbnewcomp`, via Set Appearance Record + parity games).
  4. **Hausmann, Lehaut, and Piterman**, *Symbolic Solution of Emerson-Lei Games for Reactive Synthesis*, *FoSSaCS 2024*, LNCS **14574**, pp. 55–78, 2024 (`doi:10.1007/978-3-031-57228-9_4`; `arXiv:2305.02793v2`) — Zielonka-tree Emerson–Lei solver (`cor:complexity`: $O(q! \cdot |E'| \cdot |V'|^q)$ time, $\le q!$ memory).
- Explicitly state that plugging our exact per-coordinate product arena $(G', \Psi)$ from Steps 1–2 (fixing strict `WMP` relations `<, >` via $\theta_m \in \{0, 1\}$, all 8 `ISL` quantifier swaps, and independent per-coordinate flags $\beta_m$) into `[BFRT24]` or `[HLP24]` likewise gives an `EXPTIME` decision/synthesis bound (with tighter $O(q!)$ / $O(q! \cdot |V'|)$ memory in $G'$), while Step 3 gives an elementary, 100% self-contained McNaughton–Zielonka decision + Moore-machine synthesis proof.

### Blocking #2: Fix Author Omission & Raw LaTeX Labels in `PROOF.md` (L13, L145, L170)
- `PROOF.md` L13 writes **`Chatterjee–Randour–Raskin 2015`**, omitting co-author **Laurent Doyen** (`[2]` on L190 is **Chatterjee–Doyen–Randour–Raskin 2015**). Fix to **Chatterjee–Doyen–Randour–Raskin (2015)** `[2]`.
- Replace raw LaTeX internal labels (``Theorem `thm:general` ``, ``Theorem `thm:WMP` ``, ``Theorem `thm:attr` ``) on L13, L145, L170 with clean human-readable references (e.g., *CONCUR 2016* Theorem 2 / Theorem 3 and `arXiv:1511.08334v3` Section 2/3, citing `[1, 2]`).

### Minor #3: Remove Dangling `L_m` Notation (`PROOF.md` L28, L36)
- L28 introduces `and a literal L_m \in \{p_m, \neg p_m\}` and L36 sets `L_m := p_m`, but `L_m` is never defined for `ISL` (L39–48) or used anywhere else (L51 replaces $\Omega_m$ directly with $p_m$, and L87 maps $p_m$ to $c_m$ or $\neg c_m$). Remove the unused `L_m`.

### Minor #4: Clarify $O(N \cdot \mu(N, k))$ Moore-Machine Table Construction (`PROOF.md` L160) & `TARGET.md` Metadata
- On `PROOF.md` L160, add one clause noting that precomputing an $O(N)$ vertex-to-stratum array allows filling every entry of $\alpha_u, \alpha_n$ in $O(1)$ time, so per-node Moore-machine construction takes $O(N \cdot \mu(N, j)) \le O((N + M) \cdot (3D)^k)$ across all nodes $0 \le j \le k$.
- In `TARGET.md`: optionally add `"arXiv:1511.08334v3"` and `"OA:W2963953509"` to YAML `identifiers:` list (keeping `parse_target_md` valid), and note the uninspected `Hautem18` UMONS thesis residual clearly.

### Minor #5: Minor `verify.py` Polish (L411, L545, L683)
- `verify.py` L545 comment says `20 random 3-color games` while code tests `range(24)` (fix comment to `24`).
- `verify.py` L411 function name `verify_strategy_vs_all_memoryless_opponents` actually verifies against **all** opponent strategies (arbitrary losing sub-SCCs in the product graph) — optionally clarify docstring/comment.
- `verify.py` L687 `suite4_ast_audit`: optionally also ban `"Decimal"`, `"eval"`, `"exec"` (already 0 hits).

---

## 4. Verification Log & Gate 3 Residuals (Round 1 -> Round 2 PASS)
- **Round 2 Verification (`2026-12-22T00:03:00Z`):** Directly re-read updated `TARGET.md`, `PROOF.md`, and `verify.py` (never `notes/`):
  - Blocking #1 **CLOSED:** Added `### Related Work & Alternative Upper-Bound Remark` (`PROOF.md` L174–177) + verified `[5]–[8]` (`[ALTM03]` `10.1007/978-3-540-45187-7_8`, `[HD05]` `10.1007/11549345_43`, `[BFRT24]` `10.1145/3651162`, `[HLP24]` `10.1007/978-3-031-57228-9_4`) in `PROOF.md` L197–200 + related-work note in `TARGET.md` L32.
  - Blocking #2 **CLOSED:** Fixed `Chatterjee–Doyen–Randour–Raskin (2015)` `[2]` on `PROOF.md` L13, removed raw LaTeX labels (`thm:general`/`thm:WMP`/`thm:attr`) on L13/L145/L170, and fixed R2-caught L13 `Theorem 1` self-reference to exact `[1]` *CONCUR 2016* Theorem 2 / `arXiv:1511.08334v3` `Preliminaries.tex` L347–348 citation.
  - Minor #3 **CLOSED:** Unused `L_m` removed on `PROOF.md` L28 & L36.
  - Minor #4 **CLOSED:** Added $O(N)$ vertex-to-stratum array lookup clause on `PROOF.md` L160; added `"arXiv:1511.08334v3"`, `"OA:W2963953509"`, and `Hautem18` UMONS TLS residual in `TARGET.md`.
  - Minor #5 **CLOSED:** `verify.py` L411 docstring clarified, L545 comment fixed (`24`), L687 AST ban expanded to include `Decimal`/`eval`/`exec`. Re-ran `.venv/bin/python -B -W error -u targets/bruyere-1511.08334-bool-wisl-exptime/verify.py`: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`.
- All 8 cited DOIs (`10.4230/LIPIcs.CONCUR.2016.11`, `10.1016/j.ic.2015.03.010`, `10.1016/0168-0072(93)90036-d`, `10.1016/s0304-3975(98)00009-7`, `10.1007/978-3-540-45187-7_8`, `10.1007/11549345_43`, `10.1145/3651162`, `10.1007/978-3-031-57228-9_4`) verified HTTP `200` via DataCite/CrossRef.
- Blind Flash helper `@bruyere-audit-lit` completed 5-front audit (`/tmp/audit-lit-bruyere-1511.md`) and was killed (`swarm{action:"kill"}`).
- `TARGET.md` frontmatter flipped to `status: audited` (`updated: 2026-12-22T00:03:00Z`) and verified via `tools.gen_index.parse_target_md`.
- **Gate 3 residuals to carry forward (`@watch-1` / `@watch-4`):** Quentin Hautem's 2018 UMONS PhD thesis (*The Complexity of Combining Objectives in Two-Player Games*, `orbi.umons.ac.be` self-signed TLS cert, no OA mirror PDF found), OpenAlex `filter=cites:W2963953509` `429`, `S2 ARXIV:1511.08334/citations` `429`, Zenodo 4/5 timeouts, DBLP empty body.
