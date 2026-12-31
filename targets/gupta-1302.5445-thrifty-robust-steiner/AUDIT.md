# Independent Adversarial Pro Audit — `gupta-1302.5445-thrifty-robust-steiner`

- **Verdict:** **`PASS`** (0 fatal flaws, 0 remaining blocking defects; all 2 blocking patches and 4 polish items from the initial blind audit [`notes/blind-audit-audit-5-20261231.md`](notes/blind-audit-audit-5-20261231.md) verified faithfully implemented with zero new gaps.)
- **Audited Files:**
  - [`PROOF.md`](PROOF.md) (`308` lines)
  - [`verify.py`](verify.py) (`1,219` lines)
- **Supporting Audit & Novelty Receipts:**
  - Initial strictly blind Pro audit: [`notes/blind-audit-audit-5-20261231.md`](notes/blind-audit-audit-5-20261231.md)
  - Independent zero-float adversarial probe: [`notes/audit5_probe_gupta.py`](notes/audit5_probe_gupta.py) (`RC=0`, `STRICT_AST_ZERO_FLOAT_AND_ZERO_DIV_OK`, `ALL_AUDIT5_GUPTA1302_PROBES_PASSED`)
  - Independent Gate 3 novelty receipt: [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md) (`G3_PASS`, `2026-12-31T01:54Z`)

---

## 1. Primary Source & Model Verification

Verified directly against the full LaTeX source `multistage-lncs.tex` (`1,636` lines) of `arXiv:1302.5445v1` (2013-02-21, sole version) and live CrossRef metadata for *IPCO 2013*, LNCS **7801**, pp. 217–228 (`doi:10.1007/978-3-642-36694-9_19`):
- Exact authors (**Anupam Gupta, Viswanath Nagarajan, Vijay V. Vazirani**), title, page range `217–228`, and verbatim open conjecture (Abstract `L252–255`, §1 `L331–338`) match `PROOF.md`.
- Full non-nested multistage $k$-robust model ($A_0 = U$, $|A_i| = k_i$, $\widehat{A}_i = \bigcap_{t \le i} A_t$, deterministic adaptive strategies $\Phi = (\phi_0, \dots, \phi_T)$, thrifty = acts on $\le 2$ stages) matches `multistage-lncs.tex` §§2–5 cleanly; lower bounds via uniform nested chains $\Omega$ are valid for the full non-nested model, and the algorithms cover $A_{j^*} \supseteq \widehat{A}_T$ on all non-nested scenario-sequences.

---

## 2. Final Sign-Off Verification of All Lemmas, Theorems, and Patches

1. **Lemma 1 (Master Lemma — Bayes-Conditioned Fractional Cover):** Line-by-line audit confirmed completely airtight across both $|S| \le k_T$ and $|S| > k_T$, respecting full adaptivity of $\phi_i^*(\mathbb{A}_i)$ on prefixes $\mathbb{A}_i$, exact cancellation of $k_T$ via $(\star)$, exact unrooted Steiner Tree bound $\Pr[\mathcal{E}_u] > \frac{k_T}{2|S|}$ for $k_T \ge 2$, interior $0 < j^* < T$, boundary $j^* = 0$, non-strict $k_i/\lambda_i$, $\mathrm{OPT} = 0$, and disconnected Min-Cut terminals.
2. **Lemma 2 (Undirected Flow Redistribution) & Theorem 1 (Min-Cut, $\le \frac{833}{16} < 53$) — Blocking Patch 1 Verified:**
   - The initial blind audit identified a genuine counterexample (`3`-cycle, $P = 7, q = 21, \ell = 3$, $W^{(7)} = \{u_0, v_0, z_5\}$ giving $\mathrm{in}_{f_P}(u) = -\frac{5}{28} < 0$) to un-pruned star collapse.
   - `PROOF.md` §3 now explicitly deletes from $f^{(P)}$ all directed flow paths whose start vertex lies in $\bigcup_{w \in W_P} C_w$ before collapsing stars $C_v$ onto $v \in X$ (re-assigning their supply as self-routed at $w \in W_P$ using zero edges of $H$). Verified gap-free: removing nonnegative paths preserves directed arc sums $f_P(a, b) + f_P(b, a) \le c(e)$, preserves $0 \le s_P(v) \le \varepsilon_v / 4$ and total supply $\sum_{v \in X} s_P(v)$, maintains exact net outflow $s_P(u)$ on $X \setminus W_P$ and $0$ on $V \setminus X$ (dropping leaf detours $(v, z), (z, v)$ leaves net flow unchanged), and guarantees $\mathrm{in}_{f_P}(w) \ge 0$ strictly for every $w \in W_P$.
   - The compactness polytope $\mathcal{K}_W \subseteq \mathbb{R}^{|X| + 2|E|}$ is now explicitly framed in nonnegative directed arc variables $(f(a,b), f(b,a))$ with $f(a,b) + f(b,a) \le c(e)$, which is closed and bounded, making the $P \to \infty$ limit completely rigorous.
   - Theorem 1 flow decomposition ($N_{\mathrm{big}}$ vs $S_{\mathrm{sm}}$), combined flow $h = \frac{1}{5}(\widetilde{g} + \widetilde{f})$, exact threshold snapping $\Theta$ ($|\Theta| \le n + 2$, $\min(k_{j^*}, |U \setminus N_\theta|)$), $j^* = 0$ merge, and exact arithmetic $\frac{17}{16} + 34 + 17 = \frac{833}{16} < 53$ are all verified airtight.
3. **Lemma 3 (Ball-Packing Dual) & Theorem 2 (Unrooted Steiner Tree, $\le 12$; Rooted $\le 8$):** Verified airtight including zero-cost edges, $\tilde{\theta} = 0$ snapping, $|N| = 1$, $k_T \le 1$, $\mathrm{OPT} = 0$, $j^* = 0$ merge, Goemans–Bertsimas (1993) Theorem 1 parsimonious property + Edmonds spanning-tree dominant, and the explicit rooted-remark initialization $N := \{r\}$ ensuring $2\tau_0$-balls exclude $r$.
4. **Lemma 4 (Witness Counting) & Theorem 3 (Steiner Forest, $\le 16(1+\varepsilon)$):** Verified airtight including indexed multiset pairs $P$ (duplicates & $s_p = t_p$), multiset/set $S_f$ ($|S_f| \le |S_r|$), pre-insertion residual distance wording ($d_G(s, t) > 8\widehat{\tau} > 2\widehat{\tau}$), disconnected graphs, $j^* = 0$ merge, unconditional $\mathrm{UB}(\widehat{\mathrm{OPT}}) = c(\phi_0(\widehat{\mathrm{OPT}})) + 8\widehat{\mathrm{OPT}}$ validity for every guess in $\mathcal{G}$, Goemans–Williamson $2$-approximation, and strongly polynomial $O(\log m)$-bit grid arithmetic + $O(T)$ scan for $j^*$.
5. **Citations & Hygiene (Blocking Patch 2 & Polish Verified):**
   - Verified `arXiv:0912.1045v3` (`k-rob-arxiv2.tex:1050`) **Lemma 4.5** (`lem:redistr`) and **Lemma 6.3** (`lem:num-fake`, `L1650`) directly in source; all 5 external DOIs (`10.1007/978-3-642-36694-9_19`, `10.1007/978-3-642-14165-2_23`, `10.1137/S0097539793242618`, `10.1137/S0097539792236237`, `10.1007/BF01580607`) verified live via CrossRef.
   - Internal-reference & `\opt`-macro grep across `PROOF.md` and `verify.py` returned **`0` hits**.

---

## 3. Verifier Execution

Direct execution of standalone `verify.py`:
- Command: `.venv/bin/python -B -W error -u targets/gupta-1302.5445-thrifty-robust-steiner/verify.py`
- Result: **`RC=0`**, `AST_ZERO_FLOAT_OK` (strictly bans float literals, `float` references, and `/` & `/=` true-division operators), `ALL_CHECKS_PASSED`:
  - Exact rational constants & `2,366` unrooted probability triples ($2 \le k_T < |S| \le 25$).
  - Exact minimax multistage `OPT` & Master Lemma checks across $j^* \in \{0, 1, 3\}$ for Min-Cut and Steiner Tree (including all-4-stage `OPT` `[0,1,2,3]`, zero-cost edges, disconnected terminal, and exhaustive non-nested scenario-sequence checks).
  - Full Theorem 3 guess-grid algorithm (`|G| = 31`, $\varepsilon = 1/4$) with exact primal-dual Goemans–Williamson $2$-approximation on a disconnected graph with zero-cost edge, $s_p = t_p$, duplicate pair, interior $j^* = 1$, and all `500` non-nested scenario-sequences.
  - Nontrivial Steiner Tree net (`|N| = 3`), Steiner Forest fake-pair blocking (`|W| = 5 >= |S_r| = 4 >= |S_f| = 3`), Lemma 2 path-pruning check (`3`-cycle un-pruned `-5/28` → pruned `>= 0` plus partial $W_P = \{0, 1\}$), and combined flow $h = \frac{1}{5}(\widetilde{g} + \widetilde{f})$ exact conservation.
- Independent probe [`notes/audit5_probe_gupta.py`](notes/audit5_probe_gupta.py) likewise exited `0` (`ALL_AUDIT5_GUPTA1302_PROBES_PASSED`).

---

## 4. Novelty & Prior-Art Summary (Gate 3 `G3_PASS`)

Per independent Gate 3 receipt [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md) (`2026-12-31T01:54Z`):
- **Target works:** **`0` OA citers in `2025–2026`** on both `arXiv:1302.5445` (`OA W2949148001 cbc=0`) and *IPCO 2013* (`OA W2111730091 cbc=2 [2015:1]`; `S2 DOI 1/1 next=None`, `OCv2 1/1`, `CR=1` = Hanasusanto–Kuhn–Wiesemann *OR* 2015 `10.1287/opre.2015.1392`, unrelated); `arXiv:1302.5445v1` sole version, no journal version; `DC`/`HAL`/`ZN`/`HX`/`FS`/`arXiv query`/`targets/`/`../open-conjectures`/`novelty_grep`/`isitsolved`/read-only `gh`/`search_web` clean.
- **Disclosed residuals:** Predecessor `arXiv:0912.1045` (`OA W1975162826`) has `2` unenumerated `2026` OA citers (`OA filter=cites:` `429` until `~2026-12-31T04:40Z`, queued for re-check; `S2 ARXIV:0912.1045` returned `0/0`); `W2111730091` has `1` pre-2015/undated OA slot; `S2 ARXIV:1302.5445` `429` (prior `0/0`); `3` broad DataCite timeouts (`1302.5445` itself returned `200`, `0` hits).
