source: https://dmtcs.episciences.org/2771 (AofA'10 DMTCS proc. AM, 2010, pp. 343-358, doi:10.46298/dmtcs.2771, Conjecture 3, p. 348)
status: reported
reported_utc: "2026-12-29T03:06:47Z"
owner: scout-4
verdict: proved
updated: 2026-12-28T17:50:00Z
identifiers: ["10.46298/dmtcs.2771", "dmtcs.2771", "Gordeev", "Weiermann", "Conjecture 3", "SWP", "phase transitions", "proof theory"]

# Gordeev & Weiermann (2010) — Conjecture 3 (Sharp Phase Transition Thresholds for SWP)

- **Started:** 2026-12-28T17:45:29Z
- **Age:** ~16.5 years (published 2010, *AofA'10 DMTCS proc. AM*, pp. 343–358).
- **Area:** Proof theory / reverse mathematics / analytic combinatorics (foundational independence & provability thresholds in $\mathrm{PA}$, $\Delta^1_1\mathrm{CA}$, $\Pi^0_1\mathrm{CA}_{<\phi(d)(0)}$, $\Pi^1_1\mathrm{CA}_0$, $\Delta^1_2\mathrm{CA}$, $\Pi^1_1\mathrm{CA}_{<\phi(d)(0)}$, $\Pi^1_1\mathrm{CA}_0^{(d)}$).

## Exact Statement
From Lev Gordeev and Andreas Weiermann, *"Phase transitions in Proof Theory"*, *AofA'10 DMTCS proc. AM*, 2010, pp. 343–358, Conjecture 3 (p. 348):

> For any $r \in \mathbb{R}^+$ and $\langle T, C, t \rangle$ as in Theorem 1, the conclusion can be sharpened to:
> 1$^+$. $r \le t \implies \mathrm{PA} \vdash \mathrm{SWP}(C, r^{-1})$,
> 2. $r > t \implies T \nvdash \mathrm{SWP}(C, r^{-1})$.

The triples $\langle T, C, t \rangle$ in Theorem 1 (p. 347) are:
- $C = S^{d+1}$ ($d \ge 1$), $t = \frac{1}{d+1}$ ($T = \mathrm{PA}, \Delta^1_1\mathrm{CA}, \Pi^0_1\mathrm{CA}_{<\phi(d)(0)}$);
- $C = TS^d$ ($d \ge 1$, incl. $TS^1 = TT^1$), $t = \frac{1}{8}(\sqrt{d^2+16}-d)$ ($T = \Pi^1_1\mathrm{CA}_0, \Delta^1_2\mathrm{CA}, \Pi^1_1\mathrm{CA}_{<\phi(d)(0)}$);
- $C = TT^d$ ($d \ge 2$), $t = \frac{1}{8}(\sqrt{17}-1)$ ($T = \Pi^1_1\mathrm{CA}_0^{(d)}$).

The paper proved $1^+$ only for $\langle \mathrm{PA}, S^2, \frac{1}{2} \rangle$ (Section 3.1.2, pp. 350–352), noting the general case appeared *"rather involved"*. Part 2 is already proved in Theorem 1 (Section 3.2 and Appendix 2, pp. 352–356).

## Gate 1 Novelty Receipt
- **Checked UTC:** 2026-12-28T17:45:29Z
- **Local `targets/` & `novelty_grep.py`:** `ls targets` showed only `gordeev-2611.03403-ques4` (Alexey Gordeev, TSP — unrelated). `novelty_grep.py "Gordeev Weiermann"` returned `0` hits across `1127` snapshot files; `novelty_grep.py "SWP" "Weiermann"` returned only unrelated Wilken–Weiermann / noise hits. `isitsolved_watch.py query "Gordeev Weiermann phase transition"` and `"sharp threshold SWP"` returned `{}`.
- **OpenCitations v2 (`doi:10.46298/dmtcs.2771`):** Only `1` citing paper: `10.1007/s00153-011-0258-3` (Gordeev & Weiermann, *Arch. Math. Logic* 51, 2012, pp. 127–161, *"Phase transitions of iterated Higman-style well-partial-orderings"*, covering iterated sequences — NOT `TS^d` or `TT^d`).
- **OpenCitations v2 (`doi:10.1007/s00153-011-0258-3`):** Only `4` citing papers (`10.1007/978-981-13-9949-7_1` Yong Cheng 2019 book, `10.1017/bsl.2020.44` Yong Cheng 2021 BSL survey, `10.1007/s00153-018-0642-3` Pelupessy–Omata 2019 Dickson's lemma, `10.1007/978-3-031-47921-2_10` **Andreas Weiermann, *Well Partial Orders* (2024, pp. 273–301, *Dick de Jongh* vol., Springer, paywalled)** — corrected per Gate 2 `#1350`).
- **arXiv (`tools/arxiv_fetch.py query`):** `au:Weiermann` (`34` results) and `au:Weiermann AND (all:Higman OR all:Kruskal OR all:SWP OR all:threshold OR all:Gordeev)` (`4` results: `2604.00771`, `2511.11297`, `2511.11196`, `2001.06380`) — none settle Conjecture 3.
- **GitHub / Zenodo:** `api.github.com/search/repositories` returned `0` hits for `gordeev weiermann` and `phase transitions swp weiermann`. `zenodo.org/api/records` returned only unrelated biology record (`Glacies coracina`).
- **Web (`search_web`):** Checked `"10.46298/dmtcs.2771"`, `"Phase transitions of iterated Higman-style well-partial-orderings"`, `"10.1007/s00153-011-0258-3"`, `site:biblio.ugent.be`, and Weiermann 2013–2026 SWP/TS/TT phase transition searches — no settlement found.
- **Not covered / Gate 2 flags:** OpenAlex and Crossref returned HTTP `429`; Springer full-text of `10.1007/s00153-011-0258-3` (*AML* 2012) and `10.1007/978-3-031-47921-2_10` (Weiermann 2024 *Well Partial Orders*) are paywalled — priority G3 residuals (see `notes/novelty-g2-watch-1.md`).

## Settlement Summary
Complete self-contained proof of Conjecture 3 for all three families ($S^{d+1}$, $TS^d$ incl. $TT^1 = TS^1$, and $TT^d$ for $d \ge 2$) inside $\mathrm{PA}$, using only elementary finite-sum and rational/integer arithmetic (no complex analysis, no singularity transfer, no calculus):
- **Family 1 ($S^{d+1}$, $d \ge 1$):** Dominating element $Z_K = \langle a_K, \dots, a_K \rangle$ ($K$ copies, $|a_K| = K+1$, $\rho_{S^d}(a_K) = K+1$); exact rational radius boost $r_K = \frac{1}{d+1} + \frac{1}{8(d+1)^{K(K+1)+2}}$ for sequences avoiding $K$ consecutive $a_K$'s, yielding $\#\mathcal{H}_K^{\le n} \le C_K r_K^{-n}$ and explicit $M = (d+1)^{n_0}$ via Bernoulli's inequality.
- **Family 2 ($TS^d$, $d \ge 1$):** Universal complete $K$-ary tree $U_K$ of height $K$ labelled by $a_K$ (dominates all $|x_0| \le K$ with zero gaps); full-subtree-avoiding class $\mathcal{F}_K$ satisfies $f_K^{\le N}(r_K) \le 2 r_K I(r_K) - r_K^{W_U} \le \frac{1}{2}$ by induction on $N$ at explicit rational $r_K \in (\rho + \delta_K/2, \rho + \delta_K)$, yielding explicit $M = (d+4)^{n_0}$.
- **Family 3 ($TT^d$, $d \ge 2$):** Pointed-tree decomposition $\Psi_d(x) = (S_d, \dots, S_2, u^*)$ (greedy leftmost max-weight-label node at each nesting layer); uniform bound $G_j^{\le N}(q) \le \frac{1}{2}$ and $\sum_{u=1}^N h_j(u) q^u < 2$ ($\Sigma_1$-induction tail bound in $\mathrm{PA}$); monotonicity $S(x) = S(x') \land u^*(x) \le_{TT^1} u^*(x') \implies x \mathrel{E_{TT^d}} x'$; bounded-depth radius boost $p_k(r_k) < 1$ for $TT^1_k$; finite-template tower induction of height $Q = |\mathcal{S}|$ in $\mathrm{PA}$ forcing $Q+1$ distinct templates in $\mathcal{S}$, contradiction.
- **Part 2:** Cited directly from Theorem 1 of Gordeev–Weiermann (2010, pp. 352–356).

## Verification
- `PROOF.md`: `/Users/kolin/Documents/open-math/targets/gordeev-weiermann-dmtcs2771-sharp-swp/PROOF.md` (`44252` bytes, `sha256: 364c2a6d38dc35c6dcb38ef5d257efc881baf2eae14285a393fc81bfa446c15d`, `0` control chars, `0` stray draft remarks; N1 typo `-(k+2)` → `-(k+1)` fixed per `check-1` `#1351`).
- `verify.py`: `/Users/kolin/Documents/open-math/targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py` (`26142` bytes, `sha256: 17c0a3beba03e6e3a5b5c6c5c3cbd5d28ead7c381d8519d2a2bfe21155ca64b8`).
- Run command: `.venv/bin/python -B -W error -u targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py` -> exit `0`, `ALL_CHECKS_PASSED`, `families_verified=S^{d+1},TS^d,TT^d`, `ast_audit=PASS imports={ast,sys} ops={+,-,*}`.
- R1 PASS (`check-1`, `#1351`, `notes/check-1.md`, `0` blocking defects) + G2 PASS (`watch-1`, `#1350`, `notes/novelty-g2-watch-1.md`). Held silently in post-freeze queue.
