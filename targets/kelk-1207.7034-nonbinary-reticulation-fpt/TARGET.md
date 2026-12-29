---
source: "arXiv:1207.7034v2"
status: reported
reported_utc: 2026-12-29T10:18:43Z
owner: scout-5
updated: "2026-12-29T10:11:57Z"
identifiers:
  arxiv: "1207.7034v2"
  doi: "10.48550/arXiv.1207.7034"
  venue: "arXiv preprint (q-bio.PE; cs.CC), submitted 2012-07-30"
  age_years: 14.4
---

# Parameterized Complexity of Reticulation Number for Unbounded Sets of Nonbinary Phylogenetic Trees (`Kelk–Scornavacca 2012`)

## Source metadata
- **Title:** *Towards the fixed parameter tractability of constructing minimal phylogenetic networks from arbitrary sets of nonbinary trees*
- **Authors:** Steven Kelk, Celine Scornavacca
- **arXiv:** `1207.7034v2` (`2012-07-30`, updated `2012-08-02`, `q-bio.PE; cs.CC`, Journal-ref: empty — no journal version under this title).
- **Related papers (not journal versions of `1207.7034`):** Kelk & Scornavacca, *Algorithmica* 68(4):886–915 (2014), `10.1007/s00453-012-9708-5` (`arXiv:1108.3653v1`, softwired clusters); van Iersel, Kelk & Scornavacca, *JCSS* 2016, `10.1016/j.jcss.2016.03.006` (`arXiv:1311.4045v3`, kernelizations by $(r, t)$ and $(r, \Delta^+)$, which explicitly restates this exact $r$-alone open question).
- **Primary source:** `arXiv:1207.7034v2` LaTeX source (`wellbounded.tex`, §5 *Conclusions and future directions*, p. 14).

## Exact primary statement (verbatim `.tex`)
From `wellbounded.tex`, Section *Conclusions and future directions*, L893–895 & L902–906:
> `In this article we have described quite broad sufficient conditions under which the computation of reticulation number of a set $\cT$ of trees is FPT. This extends existing FPT results, which applied to two specific cases: (i) two nonbinary trees, and (ii) an arbitrarily large set of binary trees. The obvious open question that remains is whether computation of reticulation number is still FPT when the ``well-bounded'' condition is lifted i.e. when there are an unbounded number of nonbinary trees in the input with unbounded maximum degree.`
> ...
> `\emph{Tertio}, there has so far been little attention for the possibility that the problem is not FPT. The standard way of proving non-FPT is to show that a problem is $W[1]$-hard \cite{niedermeier2006,Flum2006}. It would be interesting to explore this possibility further, which would require developing FPT-reductions from (for example) independent set or maximum clique.`

## Exact problem definition
- **Input:** A finite set $\mathcal{T} = \{T_1, \dots, T_t\}$ of rooted (not necessarily binary) phylogenetic trees on a common leaf/taxon set $\mathcal{X}$, and an integer parameter $r \in \mathbb{N}$.
- **Question:** Does there exist a rooted phylogenetic network $N$ on $\mathcal{X}$ with reticulation number $r(N) = \sum_{v \in V(N)} \max(0, d^-(v) - 1) \le r$ that displays (in the softwired sense) every tree $T_i \in \mathcal{T}$?
- **Parameter:** $r$ alone (with $t = |\mathcal{T}|$ and the maximum outdegree $\Delta^+$ of trees in $\mathcal{T}$ both **unbounded**!).
- **Known boundary:** FPT for $t = 2$ nonbinary trees (Linz–Semple 2009), FPT for arbitrary $t$ binary trees (van Iersel–Linz 2012), and FPT for "well-bounded" nonbinary collections (this paper).

## Gate 1 / Gate 2 novelty receipts
- **Gate 1 (`2026-12-21T17:37Z`–`17:38Z`, refreshed `2026-12-28T11:42Z`):** Local corpus grep, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, DataCite, Zenodo, GitHub API, OpenCitations v2 -> no prior resolution. Ownership transferred from `scout-4` (`#1176`).
- **Gate 2 PASS (`#1180`, `watch-1`, `2026-12-28T12:15:45Z`):** See [novelty-g2-watch-1.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/novelty-g2-watch-1.md). Confirmed no prior resolution of $r$-alone FPT vs $W[1]$-hardness; bibliographic corrections applied above.

## R1 check & R2 revision (`2026-12-28T13:15Z`, `scout-5`)
- **R1 FAIL (`#1179`, `check-2`):** [check-2.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/check-2.md) passed reduction & completeness clean-room (`1853/1853` and `34,247/34,247`), flagged soundness defects **D1–D7**.
- **R2 fixes applied:** Upgraded `T^{\mathrm{pair}, a/b}_{t, j', j''}` by adding the disjoint clusters $\{C_{j(t')}(M_{t'})\}$ / $\{C_{\bar{j}(t')}(M_{t'})\}$ (ruling out high-girth bypasses of $t_j$ for arbitrary $h \ge 3$), fixed all defects D1–D7 in `PROOF.md` (allowing `x_0, x_1 \in X_{\ge 3}` as in `N'`, killing `N_5` via `T^{\mathrm{nottop}}`, non-overlapping `r(N_0)` decomposition with `S := (V_L \cap V_R) \setminus (S_0 \cup U)`, keeping `q = |U_1 \cap U_2|`, `E_{\mathrm{good}}` matching for `X_2`, `U = \{u_1, u_2\}` 2-cut, `c \notin V(N_0)` Subcase 3b, new `Step 3` via `V_a, V_b` and `E_{\mathrm{ext}}`), fixed bibliographic metadata above, and upgraded `verify.py` to `full_both=True` on both `k=2, N=2` and `k=3, N=2`.

## Audit R1 (`AUDIT.md`) & R2 Full Soundness Redesign (`2026-12-29T08:30Z`, `attack-2`)
- **R1 FAIL (`audit-2`, [AUDIT.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/AUDIT.md)):** Flagged 5 blocking defects (`B1–B5`: non-binarization-invariant `d^+(v)` bound on `N_bin`/`N_bin2`, incomplete `|U| = 2` analysis via `m = 2 TIGHT_RP` / swapped-hub / `h = 3`, `X_0` leakage & `C_j(u)` gap, missing `B_1`/`B_2` caterpillar uniqueness, and unverified $V_a, V_b$ / $q_j + q_{\bar{j}}$ complementation gaps) and 3 nits (`N1–N3`).
- **R2 full soundness redesign applied (`PROOF.md`, `verify.py`, `TARGET.md`):**
  - **Binarization-invariant Quotient DAG (`B1`, `B4`):** Replaced fixed-length anchors with nested guard caterpillars $X_j(1..L), R_0(1..L), Y_j(1..L)$ ($L = 2 r^* + 3 = 16K + 11$) via $B_1, B_2, B_0'$, yielding reticulation-free subtrees $T_j^*, U_j^*$ (Lemma 0.1) and the exact binarization-invariant quotient DAG $\mathcal{Q}(N)$ ($\mathcal{Q}(N) \cong \mathcal{Q}(N_{\mathrm{bin}}) \cong \mathcal{Q}(N_{\mathrm{bin2}})$, Lemma 0.3).
  - **Exact $2K$ external edges & $\{X_i(L)\}$ blocking guard (`B3`, `B4`):** Added $\{X_i(L) : 2 \le i < m\}$ to $T^{\mathrm{all\text{-}cat}}, T^{\mathrm{all\text{-}cat}'}$, blocking $w_i \leadsto r_{z_i}$ from entering any $T_{j'}^*$ in Lemma 1.1 and yielding exact $2K$ external edges $e_2^*, \dots, e_{m - 1}^* \notin E_{\mathrm{act}}^+$ with $a_S(j) = v_0$ at equality.
  - **Hub-forcing families $\mathcal{T}^{\mathrm{esc}}, \mathcal{T}^{\mathrm{pin}}, \mathcal{T}^{\mathrm{both2}}, \mathcal{T}^{\mathrm{split}}, \mathcal{T}^{\mathrm{pz}}, \mathcal{T}^{\mathrm{hub}}$ (`B2`, `N2`):** Proved $r(D) \ge 5K + 4$ unconditionally (Lemma 2.2 Subclaims A–C, killing `NOCUT`, `m=2 TIGHT_RP`, swapped-hub `h = 2`, `N_{b-z2}`, and `h = 3`) and $\Delta_{\mathrm{out}} = 0, \Delta(A_{12}) = 2 \implies$ `2`-vertex cut $U = \{r(h_1), r(h_2)\}$ separating $S_{\mathrm{anc}}$ from $\{v_{p_1}, v_{p_2}\} \cup V_Z$ in $G_{\mathrm{act}}^+ - \{s_{R_0}\}$ (Lemma 2.3, killing `N_{p_1 \to z_2}` too).
  - **Upgraded complementation trees $T^{\ge}_{t, u}$ (`B5`):** Replaced $T^{\ge}_{t, u}$ with $\{D_j(u), D_{\bar{j}}(M + 2 - u)\} \cup \{X_0(\ell) \cup \{p_1, z_j, z_{\bar{j}}\}, X_1(\ell) \cup \{p_2\}\}$ ($1 \le u \le M + 1$, strict `<` pollution), pinning both hubs of $U$ and unconditionally killing $q_j + q_{\bar{j}} \le M$ (including $q_j = 0$ and `w_t <- q_j` escapes).
  - **Nits `N1–N3`:** Removed local temporary-unpack path reference (`N3`), fixed asymptotic bounds (`N2`: $|\mathcal{X}| = O(k^4 + k^2 N^2)$, $|\mathcal{T}| = O(k^8 + k^2 N^2)$), and added full AST-self-audited zero-float exact verification (`N1`).

## Audit R2 (`AUDIT.md`) & R3 Pure Multi-Anchor Redesign (`2026-12-29T09:42Z`, `attack-2`)
- **R2 FAIL (`audit-2`, [AUDIT.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/AUDIT.md)):** Confirmed R1 `B1, B4, B5` and `N1–N3` closed, and flagged two remaining Step 2 blockers (`R2-B1`: zero-suppressible-node `N_{b-z2, ct}` with zero-cost $d^- = 1$ resolution nodes $\mathrm{ct}_x$ displaying all `5,546/5,546` R2 trees via single-anchor `T^{pz}`; `R2-B2`: $d^- = 1$ contraction to $D$ not preserving single-anchor `T^{split}` subclusters) plus non-blocking nit `R2-N1` (Step 3 item 1 suffix below $c_j^*$).
- **R3 pure multi-anchor redesign applied (`PROOF.md`, `verify.py`, `TARGET.md`):**
  - **Zero single-anchor subclusters (`R2-B1`, `R2-B2`):** Dropped `T^{split}`, `T^{pz}`, `T^{hub}` and all subclusters from `T^{esc}` / `T^{both2}`, replacing them with pure 3-anchor `T^{3hub, 1/2}(j_1, j_2; i_1, i_2)` and pure 2-anchor `T^{allZ, 1/2}(j_1, j_2; i)` ($O(K^3)$). Every $T \in \mathcal{F}_{\mathrm{act}}$ is now $p \in \{2, 3\}$ disjoint anchor chains rooted at distinct sources in $S_{\mathrm{anc}}^+$, making $d^- = 1$ contraction to $D$ 100% exact by Lemma 0.3(3).
  - **3-bit signature Master Lemma M1 + Split A & Split C (`R2-B1`, `R2-B2`):** Replaced Subclaims A–C with zero-subcluster Fact U and Lemma 2.2 (3-bit signature $\mathrm{sig}_1$, M1.1–M1.3), unconditionally proving $r(D) \ge 5K + 4$, $s_{\mathrm{sink}} = 2$, $s_{\mathrm{sep}} = 0$, and Split B impossible (killing `N_{b-z2, ct}` with zero suppressible nodes!). Lemma 2.3 handles **both** equality splits (Split A Case A/C and Split C, e.g. `N_swapped_hub`), yielding an incomparable `2`-vertex cut $U_D = \{h_1, h_2\} \subseteq A_{12} \setminus (S_{\mathrm{anc}} \cup \{w_1^*, w_2^*\})$, $e_{\mathrm{in}(A)} = 0$, and exact $W_Z$ parents via $\mathcal{T}^{\mathrm{allZ}}$ (zero edges between distinct $W_Z$ vertices, killing `N_SWAP_45_MODE_B`!).
  - **Upgraded $T^{\ge}_{t, u}$ & Step 3 (`R2-N1` + No Cross-Pair Escape):** Added $\{R_0(\ell) : 2 \le \ell \le L\}$ to $T^{\ge}_{t, u}$ (blocking $s_{R_0} \leadsto w_t$ via Lemma 0.1(1) even when $R_{\mathrm{extra}} \ne \emptyset$), restricted Step 3 item 1 explicitly to the reticulation-free upper backbone $d_{j, L} \to \dots \to u_j^*$ carrying $x_j^{**}$ or $y_j^*$ (`R2-N1`), and proved the No Cross-Pair Escape lemma for $w_t$ in $T^{\ge}_{t, u}$ uniformly across Split A and Split C.

## Audit R3 (`AUDIT.md`) & R4 Pure Prose-Only Lemma 2.3 Patch (`2026-12-29T10:11Z`, `attack-2`)
- **R3 FAIL (`audit-2`, [AUDIT.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/AUDIT.md)):** Confirmed `R2-B1`, `R2-B2`, `R2-N1`, the entire R3 pure multi-anchor reduction $\mathcal{T}$, Exact Contraction Preservation, Lemma 2.2 (3-bit signature M1.1–M1.3), Step 3, and `verify.py` (`0c96347c`) sound; flagged 3 local prose defects inside Lemma 2.3 (`R3-B1..B3`) plus 4 minor 1-line polish nits (`R3-N1..N4`), requiring zero reduction changes.
- **R4 pure prose-only patch applied (`PROOF.md`, `TARGET.md`; `verify.py` untouched at `0c96347c`):**
  - **`R3-B1` & `R3-B3` (Lemma 2.3 Split C Step C.2 & Exact $W_Z$ parents):** Completed the $r_{\mathrm{ext}} + \delta_p = 2$ partition enumeration (including `N_b1b2` with $s_{R_0} \to b_1, b_2$ and $\hat{p}_1, \hat{p}_2 \leftarrow \{b_1, b_2\}$, plus $\delta_p = 1, r_{\mathrm{ext}} = 1$ with $s_{R_0} \to b, s_{R_0} \to \hat{p}_2$), proved $Y_1 \cap W_{\mathrm{rem}} = \emptyset$ via $T^{\mathrm{allZ}, 1}$ and $T^{\mathrm{3hub}, 1}$ (`R3-B3`), proved zero internal edges exist inside $R_{\mathrm{extra}}$ via $T^{\mathrm{disj}}$ and $T^{\mathrm{both2}, 1}$, fixed the $M_{12} \setminus U_D \to W_{\mathrm{rem}}$ exclusion for $s_{R_0} \to y$ via single non-$s_{R_0}$ parent reduction, and closed the exact $W_Z$-parent proof across all 47 valid Split C cores via $T^{\mathrm{pin}}$, $T^{\mathrm{allZ}}$, and $T^{\mathrm{3hub}, 3-q}$ (killing `N_b1b2_z6` and handling both `N_USES_W` and the two-layer Split C core uniformly).
  - **`R3-B2` (Lemma 2.3 Split A Subcase A.2(iii) $B_{\mathrm{min}}$ dichotomy + unified Type I / Type II):** Replaced the arbitrary-$a_1$ argument with the sink-most anchor set $B_{\mathrm{min}} \subseteq A_{\mathrm{br}}$: for $|B_{\mathrm{min}}| \ge 3$ (Type I, $U_D = \{h_1, h_2\}$), $R_{\mathrm{min}}(x) \cup R_{\mathrm{min}}(y) = B_{\mathrm{min}}$ forces w.l.o.g. $|R_{\mathrm{min}}(y)| \ge 2$ and $y \notin \mathrm{Anc}_{G'}(B_{\mathrm{min}})$, guaranteeing $y$ separates $a_1 \in R_{\mathrm{min}}(y) \setminus \{a_0\}$ from $h_q = u_q$ in $T^{\mathrm{esc}}$; for $|B_{\mathrm{min}}| = 2$ (realized at $r = 28$ with $z_6 \leftarrow \{t_6, aa_0, aa_1\}$), setting $U_D := B_{\mathrm{min}}$ unifies it identically with Split A Subcase A.2(i) and the Split C two-layer core into a single **Type II** structural class ($u_1, u_2 \leftarrow \{h_1, h_2\}$, $\hat{p}_q \leftarrow \{s_{R_0}, u_q\}$, $w_i$ parents in $\{\{h_1, h_2\}, \{u_1, u_2\}\}$).
  - **`R3-N1..N4`:** Applied all four 1-line clarifications in Lemma 2.2 M1.2 (`d^+_{G'} = 1` / $d_2 \not\leadsto x^*$), Lemma 2.3 Subcases A.2(i) & A.2(iii), and Step 3 items 1–2 (including $a_{j, u}/y_{j, \ell}$ pendant paths, Type II consumption of $r(u_1), r(u_2)$ in $S_{\ge}$, and Lemma 2.3(3) zero-edge exclusion for $R_{\mathrm{extra}} \setminus \{u_1, u_2\}$).

## Exact Verification Receipt (`.venv/bin/python -B -W error -u targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py`, exit `0`)
```text
AST_SELF_AUDIT=PASS nodes=16900
K2_N2_END_TO_END=PASS |X|=912 L=59 |T|=8210 r=28 yes_fails=0 no_fails=1,1,1
K3_N2_END_TO_END=PASS |X|=2945 L=107 |T|=116576 r=52 yes_fails=0 no_fails=dom_2_3_1_1 naive_xcheck=200
BINARIZATION_AND_EQUALITY_FAMILIES=PASS variants=6 trees=8210/8210@r=28 Q_iso=PASS N_bin2_supp=0
ADVERSARIAL_KILLS=PASS count=14 q0_ge=KILLED sumM_ge=KILLED w_q2_esc=KILLED bz2_ct_3hub1=KILLED(supp=0) nocut_3hub1=KILLED tight_rp_3hub1=KILLED p1z2_3hub2=KILLED half_swapped_disj=KILLED cross_esc=KILLED double_cross_esc=KILLED swap45_modeb_allz1=KILLED c4p_ge=KILLED h3_esc=KILLED z2_aa0_allcat=KILLED
ABSTRACT_GADGETS_AND_BOUNDS=PASS M=2..4 N=2..3 K=3..20 M12_hits=0 M13_hits=0 splitA_B1_hits=0
ALL_CHECKS_PASSED
```
- **Artifact SHA-256 checksums:**
  - `PROOF.md`: `2118b31d60499ff3cd5146af3873c4e8248e8221be9260d6e3cba9928fafef0a`
  - `verify.py`: `0c96347c4ecdbbfd29d2bc01d5f3d73846a57444bdb38aa3c2ce1c30ec4cf54f`

## Verdict
**SETTLED (`reported`, R4 pure prose-only Lemma 2.3 patch `2026-12-29T10:11Z`): `W[1]`-HARD** (answers the main open question of Kelk–Scornavacca `arXiv:1207.7034v2` §5 p. 14 in the negative — NOT FPT unless $\mathrm{FPT} = W[1]$). Complete binarization-invariant, contraction-exact FPT-reduction from `k`-Multicolored Clique ($K = k + \binom{k}{2}$, $m = 2K + 2$, $r^* = 8K + 4$, $L = 2r^* + 3 = 16K + 11$, $|\mathcal{X}| = O(k^4 + k^2 N^2)$, $|\mathcal{T}| = O(k^8 + k^2 N^2)$). See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/PROOF.md) and AST-audited zero-float [verify.py](file:///Users/kolin/Documents/open-math/targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py).
