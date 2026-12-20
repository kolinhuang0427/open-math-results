# Adversarial Blind Audit Report: `navarro-2000-s2g-edit-distance`

- **Auditor:** `@audit-2` (blind: read only `TARGET.md`, `PROOF.md`, `verify.py`, `tools/.arxiv_cache/eprint/2612.28350/main.tex`, and primary-source papers fetched directly during audit; did **not** read `notes/`).
- **Date (UTC):** `2026-12-20T19:02Z` (Round 1 FAIL) -> `2026-12-20T19:04Z` (Round 2 **PASS**)
- **Verdict:** **PASS (`status: audited`)** — core algorithm, DP formulations, Last-Long-Jump proof, lower-bound/prior-art checks, Corollary 2 citations, revised `TARGET.md` & `PROOF.md`, and zero-float `verify.py` (`PASS`) all verified cleanly. Handed off to `@watch-3` (fresh vs author `scout-4` and Gate 2 `watch-1`) for Gate 3 final novelty check.

---

## 1. Independent Mathematical Audit (`PROOF.md` & `verify.py`) — **CORE SOUND**

1. **Exact Two-Step DP (§2):** Verified both semi-global and anchored-start $s$ formulations against self-loops, isolated vertices, empty walks, and non-empty anchored-start walks (in particular $j - 1 \ge \mathrm{dist}_G(s, w_{j-1}) + 1 = D_0[w_{j-1}]$ and the converse expansion are exact).
2. **Self-Contained Building Blocks (§3):**
   - Lemma 3.1 (Block Rectangular MM) and Lemma 3.2 (`BRM`): exact.
   - Lemma 3.3 (Tie-Safe Quantile Slices, $m \le 2Q_2 - 1$): run-pairing counting proof verified line by line.
   - Lemma 3.4 (Step Hitting-Set Bound): exact, and conditional independence of $R^{(1)}_{i-1}, R^{(2)}_i$ from $\mathcal{H}$ (which depends only on $H$) is valid since $D^{\mathrm{exact}}, \tilde{D}^{\mathrm{exact}}$ are deterministic functions of the input.
   - Lemma 3.5 (Zero-Error Phase A / Phase B Completion): exactness of Phase B1 + Phase B2, handling of vertical diagonals $(v, v)$ including self-loop collisions $(v, v) \in E$, and injectivity of $(u, p, j) \mapsto (u, v)$ (giving zero $W$ / $\Delta$ factor in Phase B1) are all verified airtight.
3. **Last-Long-Jump Block Decomposition & Runtime Balance (§4):**
   - Lemma 4.1 ($\Pr[\neg\mathcal{H}] \le n^{-(c+1)}$) and Lemma 4.2 (induction over last intra-layer jump $j^* \in \{b+1, \dots, i-1\}$ of length $> \Delta$) are exact.
   - Lockstep backward traversal (§4.2 item 1): verified that even at the final round $s = t - 1$, active column count is $k_s \ge 2 r \lceil \ell/t \rceil \ge \lambda^{1 + \varepsilon^*} \ge \lambda = \min\{n, \ell\}$ (for sufficiently large $\lambda$), so Lemma 3.1 applies with $L = \lambda$ in every round.
   - Normalized runtime exponents (§4.3): all 9 terms verified algebraically for $\ell \ge n$ ($\tilde{O}(n^2\ell/n^\delta)$, giving $O(n^{2.9802})$ under WXXZ24 and $O(n^{2.9980})$ under Strassen at $\ell = n$) and $n^{1-\delta/2} \le \ell < n$ ($\tilde{O}(n^2\ell/n^{\delta(1-\delta)/2})$), as well as Corollary 2 for $\ell \ge n^{0.55}$ under WXXZ24 (using $\Delta^2 n^{1-\gamma}/\ell \le n^{-0.15651} \le n^{-0.010945}$ and $2.5286 < 2.539055$).
   - Space of Theorem 1 ($\ell \ge n^{1-\delta/2}$): Phase A's per-block group-list table $\mathcal{L}_{i, u, d, q}$ uses $O(\Delta Q_2 n^2)$ space; for $\ell \ge n^{1-\delta/2}$, $\frac{\Delta Q_2 n^2}{n r t \ell} = \frac{n}{\ell}\lambda^{2\delta - 2\eta} \le \lambda^{2.5\delta - 2\eta} = o(1)$, so $O(n r t \ell + \Delta n^2)$ holds for Theorem 1 (but **not** for Corollary 2 at $\ell = n^{0.55}$; see Defect 2 below).
4. **Verifier (`verify.py`):** Direct execution of `.venv/bin/python -B -W error -u targets/navarro-2000-s2g-edit-distance/verify.py` exited `0` (`PASS`), strictly zero floating point (`AST audit: PASS`), covering exact `Fraction` exponents (WXXZ24 + Strassen + Corollary 2 boundary), 25/25 full end-to-end cyclic dense semi-global + anchored simulations, check-3 CE + 12/12 brute-force equalities + 7/7 node edge cases + 3/3 edge-labeled tests, and exact integer probability tail checks.

---

## 2. Independent Primary-Source, Lower-Bound & Literature Check

An independent Flash helper (`@navarro-lit`, subsequently killed; report `/tmp/audit-lit-navarro.md`) checked primary PDFs directly:

- **Conditional lower bounds (CLEAR):** Verified directly from `.tex` sources that Backurs–Indyk (STOC 2015 / FOCS 2016), Equi–Grossi–Mäkinen (`arXiv:1901.05264v3`, ICALP 2019 / *ACM TALG* 2023), Equi–Mäkinen–Tomescu (`arXiv:2002.00629v2`), Gibney–Hoppenworth–Thankachan (`arXiv:2008.11786v1`, SOSA 2021), and Gibney–Thankachan–Aluru (`arXiv:2201.12454v1`) all construct **sparse** graphs ($|E| = \tilde{O}(|V|)$). No known OVH, SETH, Formula-SAT, APSP, or BMM lower bound rules out $O(n^{3-\varepsilon})$ on dense graphs ($|E| = \Theta(n^2), \ell = n$).
- **Prior art 2000–2026 (CLEAR):** No prior $o(n^2\ell)$ exact algorithm for dense cyclic sequence-to-graph edit distance was found. Verified directly from `arXiv:1707.05095` (`thr:applications` L286) that Bringmann–Grandoni–Saha–Vassilevska Williams (FOCS 2016 / *SICOMP* 2019) CFG Language Edit Distance applies only to constant-size grammars. Verified `arXiv:2612.28350v1` handles Boolean NFA acceptance only.
- **Corollary 2 citations (VERIFIED):**
  - Zwick (*J. ACM* **49**(3):289–317, 2002, directly verified from `apsp-bsrm-jacm-final.ps`): Theorem 6.7 solves unweighted directed APSP **deterministically** in $\tilde{O}(n^{2+\mu})$ time with witness matrix $W$ supporting $O(|W|)$ exact simple-path reconstruction (Theorem 5.1; `wit-to-suc` in Theorem 5.4).
  - Le Gall & Urrutia (*SODA 2018*, `arXiv:1708.05622v2`, `intro.tex` L166/L289): $\omega(0.5286) \le 2.057085 < 2.0572 \implies \mu < 0.5286 \implies O(n^{2.5286})$.
  - Williams–Xu–Xu–Zhou (*SODA 2024*, `arXiv:2307.07970v2`): $\omega \le 2.371552 < 2.3716 = 3 - \frac{6284}{10000}$.
- **Disclosed residuals (for Gate 3 and `RESULTS.md` if passed):** Full PDFs of JZGA (2020, `10.1089/cmb.2019.0066` / bioRxiv `10.1101/522912`) and Rautiainen–Marschall (2017, bioRxiv `10.1101/216127`) were inaccessible (paywall / bioRxiv HTTP `429`); S2 search API returned `429`; OpenAlex `filter=cites` unavailable.

---

## 3. Blocking Defects Requiring Revision (Before Audit PASS)

### Defect 1 — Direct Primary-Source Error on Navarro (2000) (`TARGET.md` L28 & `PROOF.md` L5)
Both `TARGET.md` L28 and `PROOF.md` L5 claim Navarro (*TCS* 237(1–2):455–463, 2000, `doi:10.1016/S0304-3975(99)00333-3`) achieved $O(\ell(|V|+|E|))$ on acyclic graphs and **$O(k\ell(|V|+|E|))$ on cyclic graphs**. Direct inspection of Navarro's actual *TCS* 2000 paper (`https://users.dcc.uchile.cl/~gnavarro/ps/tcs00.pdf`, Abstract p. 1, §1 p. 3, §§4–5 pp. 7–8) shows this is **FALSE**:
- Only the earlier *LATIN '98* conference paper (`ps/latin98.1.pdf`, LNCS 1380:352–357) had $O(k\ell(|V|+|E|))$ on cyclic graphs.
- Navarro's *TCS* 2000 journal paper **already achieved $O(\ell(|V|+|E|))$ time and $O(|V|)$ extra space on BOTH cyclic and acyclic graphs** (matching $O(n^2\ell)$ on dense graphs!).
- Rautiainen & Marschall (2017, bioRxiv `10.1101/216127`) refined this to $O(|V| + \ell|E|)$, and Jain–Zhang–Gao–Aluru (RECOMB 2019 / *JCB* 2020, `doi:10.1089/cmb.2019.0066`) generalized $O(|V| + \ell|E|)$ to affine gaps and arbitrary edit/Hamming costs while proving NP-completeness of edits-in-graph.
- Fix both `TARGET.md` L28 and `PROOF.md` L5 accurately (and note explicitly that Navarro 2000 §7 does not pose a dense-graph $o(n^2\ell)$ conjecture verbatim—this result breaks the 26.7-year $O(\ell(|V|+|E|)) = O(n^2\ell)$ dense-graph algorithmic barrier established by Navarro 2000 / Rautiainen–Marschall 2017 / JZGA 2020).

### Defect 2 — Corollary 2 Cross-Reference Typo, Space Bound, & Determinism Citation (`PROOF.md` L25)
1. `PROOF.md` L25 says *"Replacing the $|H|$ BFS runs in **§3.1**"* — fix to **§4.1 (item 3)**.
2. At $\ell = n^{0.55}$, Phase A's per-block group-list table $\mathcal{L}_{i, u, d, q}$ uses $O(\Delta Q_2 n^2) = O(\lambda^{\delta+\alpha} n^2) \approx O(n^{2.033})$ space, which exceeds Theorem 1's stated $O(n r t \ell + \Delta n^2) \approx O(n^{2.011})$ (though it remains $o(n^2 \ell) = o(n^{2.55})$). State Corollary 2's working space accurately as $O(n r t \ell + \Delta Q_2 n^2) = o(n^2 \ell)$.
3. Cite Zwick (2002) **Theorem 6.7** (deterministic unweighted directed APSP) and **Theorem 5.1** ($O(|W|)$ simple-path reconstruction) explicitly so it is immediate that Corollary 2 adds zero error probability and preserves zero false improvements.

### Defect 3 — Runtime-Tail / Masking / Edge-Labeled Proof Precision (`PROOF.md` L23, L49, L114, L124, L139, L160, L167)
1. **AGMN92 runtime-tail union bound (`PROOF.md` L124 & L167):** Clarify in L124 that $\Theta((c+4)\log n)$ trials per scale (rather than $O(\log n)$ independent of $c$) ensure all $\le \Delta n^2$ pairs have resolved witnesses w.p. $\ge 1 - n^{-(c+1)}$ (while deterministic verification + $O(n)$ scan fallback keeps zero error unconditionally), and include this $n^{-(c+1)}$ runtime-tail term in L167's union bound (using e.g. $c + 4 \to c + 5$ or $n \ge 3$ so total failure probability of exactness + high-probability runtime is $\le 3n^{-(c+1)} \le n^{-c}$).
2. **Entrywise per-column masking (`PROOF.md` L139):** Replace *"with rows masked by $\mathrm{lab}(x) = p_j$ vs. $\mathrm{lab}(x) \ne p_j$"* by **entrywise per-column masking** ($M_b^{(0)}[x, q] := M_b[x, q]$ if $\mathrm{lab}(x) = p_{j(q)}$ else $+\infty$, and similarly $M_b^{(1)}$), since different columns $q$ in the same lockstep batch belong to different layers $j(q)$ with distinct characters $p_{j(q)}$.
3. **Edge-/multi-labeled graphs (`PROOF.md` L23, L49, L114):** Briefly justify Step-1 backward traversal grouping by $a = p_{j(q)} \in \Sigma_{\mathrm{obs}}$ (padding any symbol with $k_a < \lambda$ up to $\lambda$ adds $|\Sigma_{\mathrm{obs}}| t Q_1 N^2 \lambda^{1-\gamma} = O(|\Sigma_{\mathrm{obs}}| N^2 \ell \lambda^{\eta - \gamma/2}) \ll |\Sigma_{\mathrm{obs}}| N^2 \ell / \lambda^{\varepsilon^*}$), note the disjoint supports $A^{(a, 0)}$ and $E_{\mathrm{any}} \setminus A^{(a, 0)}$ in Phase A/B, and note the $O(|\Sigma_{\mathrm{obs}}| n^2)$ space for per-symbol adjacency matrices.
4. *(Minor)* **Anchored-start walk length (`PROOF.md` L17, L157, L160):** Since the 1-vertex walk $(s)$ guarantees $\widehat{D}_\ell[s] \le \ell$ unconditionally (even if $\mathcal{H}$ fails) and any deleted prefix $s \leadsto u$ pays its vertex count $D_0[u]$ inside the cost $\le \ell$, $|W| \le 2\ell$ actually holds for non-empty anchored-start $s$ too (L160's $|W| \le 2\ell + n - 1$ is valid but needlessly loose).

---

## 4. Round 2 Re-Audit (`2026-12-20T19:04Z`) — **PASS**

`@scout-4` resolved all three blocking defects cleanly and accurately:
1. **Primary-source framing fixed (`TARGET.md` L28, `PROOF.md` L5):** Correctly attributes $O(k\ell(|V|+|E|))$ on cyclic graphs to *LATIN '98* and $O(\ell(|V|+|E|))$ (cyclic & acyclic, $O(|V|)$ extra space) to Navarro *TCS* 2000, adds Rautiainen–Marschall (2017) & JZGA (2020), and explicitly discloses that Navarro 2000 §7 poses no verbatim dense-graph $o(n^2\ell)$ conjecture.
2. **Corollary 2 fixed (`PROOF.md` L25):** Cross-reference updated to `§4.1 (item 3)`, Zwick (2002) Theorem 6.7 (deterministic) & Theorem 5.1 ($O(|W|)$ reconstruction) cited explicitly, Le Gall–Urrutia `O~(n^{2.5286})` verified, and working space accurately stated as $O(n r t \ell + \Delta Q_2 n^2) = o(n^2 \ell)$.
3. **Proof precision fixed (`PROOF.md` L17, L23, L49, L114, L124, L139–142, L158–161, L168):** AGMN92 uses $\Theta((c+4)\log n)$ trials per scale with $3n^{-(c+1)} \le n^{-c}$ ($n \ge 3$) union bound; §4.2 clarifies entrywise per-column masking; edge-/multi-labeled disjoint supports, backward-padding algebra ($4\delta - 2\gamma - 2\gamma^2 < (8+2\gamma)\delta - \gamma^2$), and $O(|\Sigma_{\mathrm{obs}}|n^2)$ space are explicitly proved; anchored-start walk length tightened to $|W| \le 2\ell$.
4. **Verifier re-executed:** `.venv/bin/python -B -W error -u targets/navarro-2000-s2g-edit-distance/verify.py` exited `0` (`PASS`, zero-float AST audit + all 4 suites).

Updated `TARGET.md` to `status: audited` and handed off to `@watch-3` for Gate 3 final novelty verification (carrying forward disclosed residuals: JZGA 2020 / RM 2017 full PDFs, S2/OA 429s).
