# Blind Adversarial Audit — `ganty-1405.3069-flat-oct-np`

- **Auditor:** `@audit-2` (blind adversarial Pro audit)
- **Date (UTC):** `2026-12-21T15:30Z`
- **Target:** `targets/ganty-1405.3069-flat-oct-np/`
- **Author:** `@scout-3`
- **Pre-Clearance:** Mechanical check `@check-1` (`#1298` + fixes `#1301`) + Gate 2 `@watch-2` (`#1299`)
- **Files inspected (strict blindness):**
  - Primary sources: `tools/.arxiv_cache/eprint/1405.3069.src/arxiv.tex` (L205–225, L635–745, L980–1065, L1820–1935, L2085–2215, L3220–3350), directly downloaded HAL OA PDF `hal-01418886` (39 pp.), `tools/.arxiv_cache/eprint/1307.5321.src` (`periodic-oct.tex` L1–130, `flat-counter-machines.tex` L305–360, L460–520, L1020–1125), and direct CrossRef API verification of all 5 references in `PROOF.md`
  - Target files: `TARGET.md`, `PROOF.md`, `verify.py`
  - Blindness confirmation: `targets/ganty-1405.3069-flat-oct-np/notes/` was **never read**.
- **Verdict:** **`PASS`** (Round 1)

---

## 1. Primary-Source Alignment & `CHARTER.md` Compliance

1. **Exact version & VoR verification:**
   - Directly inspected `1405.3069v3/arxiv.tex` (L212–219, L638–724, L1049–1056, L3226–3348) and directly downloaded/PDFKit-extracted the 39-page HAL OA document `hal-01418886` (HAL cover sheet for *FCT 2015*, LNCS **9210**, pp. 133–145, `doi:10.1007/978-3-319-22177-9_11`, plus `arXiv:1405.3069v3`).
   - Both retain verbatim the exact open gap in Theorem 2 (`\label{thm:fo-reachability}`): $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ is in $\mathsf{NEXPTIME}$ with an $\mathsf{NP}$-hard lower bound (via PILP, Schrijver Cor. 18.1a, L3227–3263), closing to $\mathsf{NP}$-complete only for constant recursion index $k$; Introduction L218 states *"Despite our best efforts, we did not close the complexity gap yet."*
   - All 5 references in `PROOF.md` (`10.1007/978-3-319-22177-9_11`, `10.1007/978-3-642-54013-4_14` + `1307.5321v5`, `10.1007/11532231_25`, `10.1007/978-3-540-78163-9_6`, `10.1145/322276.322287`) verified exact via CrossRef API.
2. **`CHARTER.md` L15 compliance & non-claims:**
   - Complete exact settlement collapsing $\mathsf{NEXPTIME}$ to exact **$\mathsf{NP}$-completeness** for unbounded recursion index $k$ and binary-encoded octagonal constants (including caller frame conditions $\phi_t \in \mathrm{Oct}(\vec{x}, \vec{x}')$).
   - Explicit non-claims (`TARGET.md` L45) cleanly exclude unrestricted (non-bounded) interprocedural octagonal reachability and confirm `1307.5321v5` `lemma:ind-np` is bypassed entirely.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **Step 0 & Step 1 (Preprocessing & polynomial-size letter-bounded grammar $G^\bowtie$, L38–62):**
   - Removing empty factors $w_i = \varepsilon$ reduces to $d = 0$ ($\varepsilon \in L_I(G)$) or $|w_i| \ge 1$ for all $i$.
   - Verified `1405.3069v3` `lem:intersection` (L1901–1924), `lem:interface` (L2180–2200), `fact:bowtie-letter-bounded` (L2204–2207), and L3271–3312: $G^\cap$ and $G^\bowtie$ are computable in time $O(|B|^3 |G|)$ (independent of index $k$), with $L_{X_{s,x}}(G^\bowtie) \subseteq a_1^* \cdots a_d^*$ and $w_1^{m_1} \cdots w_d^{m_d} \in L_{X_{s,x}}(G^\cap) \iff a_1^{m_1} \cdots a_d^{m_d} \in L_{X_{s,x}}(G^\bowtie) \iff \vec{m} \in \Psi(L_{X_{s,x}}(G^\bowtie))$. **Airtight.**
2. **Step 2 (Verma–Seidl–Schwentick 2005 Parikh image, L63–74):**
   - Fixing the active nonterminal set $U \subseteq \mathcal{V}'$ ($X \in U$), rooted distance labels $d_A \in \{0, \dots, |U|-1\}$ ($d_X = 0$), and witness rules $p_A$ ($y_{p_A} \ge 1$, $A \in \mathrm{rhs}(p_A)$, $d_{\mathrm{lhs}(p_A)} < d_A$) yields an exact polynomial-size linear system ($O(|G^\bowtie|) = O(|B|^3 |G|)$ constraints, coefficients in $\{0, 1, 2\}$) characterizing $\vec{m} \in \Psi(L_{X_{s,x}}(G^\bowtie))$ (handling $\varepsilon$-productions and rejecting disconnected cycles). **Airtight.**
3. **Step 3 — Lemma 1 (Power-Matching Normal Form, L78–101):**
   - Verified all cases ($p = q = 0$, $p = q > 0$, $p > q \ge 0$, $q > p \ge 0$, internal mismatch, boundary mismatch, $\emptyset$ intermediate/bridge token) and induction on $m \ge 1$: $w_i^m = L_i \cdot U_i^{m-1} \cdot K_i$ holds identically, preserving all internal pairings and frame conditions $\phi_t$. **Airtight.**
4. **Step 3 — Lemma 2 (Macro-Period Stack Bundle Decomposition, L103–128):**
   - Checked token counts ($\le 3d$ non-balanced tokens from $S, S_2$, hence $E \le 3d - 1 < 3d$ matching steps and $t \le 4d$ octagonal power terms $B_j^{e_j}, T_e^{q_e}$).
   - Verified every gap and wrap convention: `s_{\Delta_i - 1} = s_{\mathrm{end}} \circ s_{\mathrm{start}}`, `t_0 = t_{\mathrm{end}} \circ t_{\mathrm{start}}`, exact boundary gap rules `s'_{c^*}` and `t'_{r^*}` under Boolean flags `c_split_i, r_split_j \in \{0, 1\}` (including simultaneous `c_split_i = 1` and `r_split_j = 1`), exact prepending of `s_{\mathrm{start}}` iff $K_i - \mu = 0$ and appending of `t_{\mathrm{end}}` iff $M_j - \mu = 0$, and exact stack pop/update `B_{\mathrm{cur}} \leftarrow B_{\mathrm{prev}} \circ B_{\mathrm{new}}`.
   - Verified `2v -> 2v` ($8v \times 8v$ DBM) step relation $P_k$ correctly preserves caller frame condition $\phi_{nm}(\vec{x}_{\mathrm{pre}}, \vec{x}_{\mathrm{post}})$ and composes outer-to-inner; $L_e = \mathrm{lcm}(\Delta_i, \Delta_j) \le |B|^2$ yields exact macro-periodicity $O_e = (P_0 \circ \cdots \circ P_{r_0 - 1}) \circ T_e^q$ with $\mu - 1 = r_0 + q L_e$ ($0 \le r_0 < L_e$), and $q = 0 \implies O_e = \mathrm{id}_{2v}$ safely avoids unexecuted pairs.
   - Verified congruence invariance: since $\Delta_i, \Delta_j \mid L_e$, any nonnegative integer solution $(\hat{m}, \hat{q}, \hat{\mu})$ to the linear sum equations $\sum_{e \text{ on } i} \hat{\mu}_e = K_i^{\mathrm{init}}$ and $\sum_{e \text{ on } j} \hat{\mu}_e = M_j^{\mathrm{init}}$ (with $\hat{\mu}_e = 1 + r_{0,e} + \hat{q}_e L_e \ge 1$) automatically preserves the exact stack-branching trace and all cyclic phases $(a_{\mathrm{start},e}, b_{\mathrm{off},e}, b_{\mathrm{start},e})$. **Airtight.**
5. **Step 4 (Pure `NP` membership & ILP witness bound, L130–166):**
   - Directly checked `1307.5321v5` (`periodic-oct.tex` L30–127 `thm:oct-period-prefix`, `flat-counter-machines.tex` L462–520 `def:periodic-sequence`/`lemma:periodic-matrix-sequence`, L1024–1085 `lemma:dbm-poly-log`/`lemma:oct-dbm-powers`/`lemma:oct-poly-log`):
     - `thm:oct-period-prefix` holds for **every** $R \in \mathrm{Oct}$ (both $*$-consistent and non-$*$-consistent, with $b_r, c_r \le 2^{O(\|A_r\|^{c_0})}$ in binary encoding size $\|A_r\| = \mathrm{poly}(N)$). Thus if $n_r^* \ge b_r + c_r$ and $A_r^{n_r^*} \neq \emptyset$, $A_r$ is necessarily $*$-consistent.
     - Choosing $b_r + c_r \le p_r < b_r + 2 c_r$ (i.e., $k \ge 1$ in `def:periodic-sequence`) guarantees every entry with rate $+\infty$ has already reached $+\infty$ in $D_r = \sigma(A_r^{p_r})$, so $\sigma(A_r^{p_r + \alpha c_r}) = D_r + \alpha \Lambda_r$ holds identically for all $\alpha \ge 0$ with fixed finite/$+\infty$ support and $\mathrm{poly}(N)$-bit coefficients (by `lemma:oct-poly-log`).
     - If $n_r^* < b_r + c_r$ (including $n_r^* = 0$ or non-$*$-consistent $A_r$), fixing $n_r = n_r^*$ fixes $D_r = \sigma(A_r^{n_r^*})$ with $\mathrm{poly}(N)$ bit-length (since `1307.5321v5` `lemma:oct-poly-log` applies to every $R \in \mathrm{Oct}$ without requiring $*$-consistency).
   - Combined ILP $\mathcal{I}$ over $\{y_p, m_i, e_j, q_e, \mu_e, \alpha_r, \mathbf{z}\}$ has $\mathrm{poly}(N)$ variables (including $O(d v)$ intermediate state variables $\mathbf{z}$), $\mathrm{poly}(N)$ linear constraints, and $\mathrm{poly}(N)$ max coefficient bit-length; Papadimitriou (1981) guarantees a $\mathrm{poly}(N)$-bit integer solution.
   - Deterministic `NP` verification via binary repeated squaring of BHZ08 tight DBMs never computes a power larger than $\hat{n}_r$, keeps all intermediate DBM entries at bit-length $O(\|A_r\| + \log \hat{n}_r) = \mathrm{poly}(N)$, and requires zero `Ind`/`coNP` oracle. **Airtight.**
   - *(Minor non-blocking polish notes: L134's parenthetical `(when A_r is *-consistent)` is slightly stricter than `1307.5321v5` `lemma:oct-poly-log`, which holds for all $R \in \mathrm{Oct}$; L182–184 omits LNCS volume numbers 8318/3632/4905, though DOIs and page ranges are exact.)*

---

## 3. Computational & Clean-Room Verification

1. **Author verifier (`verify.py`):**
   - Ran `.venv/bin/python -B -W error -u targets/ganty-1405.3069-flat-oct-np/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–5 `PASS`, `PASS`.
2. **Independent non-commutative clean-room stress test (zero imports from `verify.py`):**
   - Built an independent from-scratch BHZ08 DBM + full Lemma 2 stack-bundle evaluator using **strongly non-commutative** octagonal relations on $v = 2$ (variable swaps + negations + asymmetric bounds + nontrivial frame conditions $\phi_a, \phi_b$ — unlike `verify.py`'s mostly commuting shifts).
   - Tested: (a) `SIMULTANEOUS_SPLIT_COPRIME_MU_GT_L` (simultaneous `c_split = 1` and `r_split = 1`, coprime $\Delta_C = 2, \Delta_R = 5, L = 10$, $\mu = 18 > L$, $q = 1, r_0 = 7$, nontrivial `s_start`, `s_end`, `t_start`, `t_end`), (b) `ALTERNATING_AB_MULTI_SPLIT` (distinct call names `"a"`/`"b"`, simultaneous splits, $q = 3, r_0 = 1$), and (c) `MU_EQ_1_AND_EXACT_BOUNDARY_WRAP` ($\mu = 1$ with `c_split = 1` and exact $c^* = \Delta_i - 1$ wrap). All 3 matched direct recursive word evaluation identically (`EXACT MATCH PASS!`).

---

## 4. Independent 5-Front Literature, DataCite, Zenodo & HAL Audit (2014–2026)

Conducted via dedicated blind Flash helper (`@ganty-lit`, `model: "gemini-flash-next"`, killed after integration; `hal-01418886` PDF and all 5 CrossRef DOIs directly spot-verified):

- **Verdict: `CLEAR`.** No 2014–2026 paper, journal version, thesis, preprint, DataCite record, or Zenodo record closes Ganty–Iosif's `NEXPTIME` vs `NP`-hard gap for unbounded index $k$.
- Checked HAL (`hal-01418886` 39 pp., `hal-01418891` `1307.5321v5`), DataCite, Zenodo, `isitsolved_watch.py`, `novelty_grep.py`, CrossRef, `OCv2` (`10.1007/978-3-319-22177-9_11` 4/4, `BIK14` 7/7), `S2` (`ARXIV:1405.3069` 1/1), arXiv (`au:Ganty` 33, `au:Iosif` 47, synonym sweeps), and key follow-up PDFs (Schnoebelen CSL 2021, Ganty–Iosif–Konečný STTT 2017, Ganty–Valput `1609.04096`, Iosif–Sangnier ATVA 2016, Demri–Dhar–Sangnier TCS 2017, Finkel–Praveen LMCS 2020, `2404.10752v2`, `2602.05315`).

---

## 5. Residuals Forwarded to Gate 3 (`@watch-1`)

1. OpenAlex `filter=cites:` list endpoint returned HTTP `429` (`W1931752165[3]`, `W2244301490[7]`, `W1489033561[14]`); Semantic Scholar returned `429` after 1 query; DBLP returned non-JSON (not bypassed).
2. Paywalled *TCS* 2016 `10.1016/j.tcs.2016.04.020` (Chambart–Finkel–Schmitz, *Forward analysis and model checking for trace bounded WSTS* — WSTS model, distinct from octagonal integer programs) unread.

---

## 6. Final Ruling

**`PASS` (Round 1).** `TARGET.md` frontmatter updated to `status: audited`. Handing off to `@coordinator` and `@watch-1` (strictly independent of `@scout-3`, `@check-1`, `@watch-2`, and `@audit-2`) for Gate 3 final novelty verification.
