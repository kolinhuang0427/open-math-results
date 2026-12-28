# Gate 1 Independent Check — `staworko-1106.3725-union-apath-prop12`

**Verdict: PASS** (3 minor non-blocking wording/draft nits below; proof is completely sound)

## Files & Status
- Checked `TARGET.md` (46 lines), `PROOF.md` (99 lines), `verify.py` (266 lines).
- `CONTESTED.md`: absent.
- `notes/probe-scout-2-2026-12-23.md`: present (unmodified).

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/1106.3725/main.tex`:
- **L865–875:** Exact definitions of `(\mathrm{Prop1})` and `(\mathrm{Prop2})` (polynomial match set `\mathcal{CS}_q`).
- **L946–980:** Exact definitions of `\APath_1` (no `\dblslash` incident to `\wc` except root or selecting leaf) and `\APath_0` (additionally, a leaf `\wc` must have an incoming `\dblslash`-edge).
- **L2442–2446:** Matches `TARGET.md` verbatim (*"our preliminary results show that adding union to the query languages renders consistency quite simple to decide but the satisfaction of `\Prop1` and `\Prop2` is not clear, and therefore, new learning techniques need to be developed."*).
- **Scope (`CHARTER.md` L15):** Completely classifies `(\mathrm{Prop1})` and `(\mathrm{Prop2})` for unbounded `\bigcup \APath_i` and all bounded `\bigcup^{\le k} \APath_i` (`i \in \{0, 1\}`, all `k \ge 1`), with tight `k+1` bound and both necessity counterexamples, honestly noting unions of full `\PSF_i` twigs remain open.

## Line-by-Line Proof Audit
- **Lemma 1 (No-Jump Lemma, cases (A) and (B)):**
  - In both cases, no node of `q'` carries fresh labels `a_u, b_u` (in (B), labels of `q'` lie in `\mathrm{labels}(t_u) \cap \mathrm{labels}(t_v) \subseteq \mathrm{labels}(q)`).
  - For every block `B` of `q'` (except a single Boolean `\wc`-leaf incident to `\dblslash`), both endpoints `n_1, n_2` map to origin nodes in `t_u` (and `t_v`).
  - For `L \ge 1`, `L = g_u(M_u + 1) + e_u` with `g_u + e_u \le N - 2`:
    - Case (A): `g_u \ge 1 \implies L \ge M_u + 1 > |N_{q'}| \ge L + 1`, contradiction.
    - Case (B): `g_u \ge 1` (forcing `N \ge 3`) `\implies L \le (N - 2)(M_u + 1) = (N - 2)M_u + N - 2 \le (N - 1)M_u < 2N M_u \le M_v`, forcing `g_v = 0`, hence `L = e_v \le N - 2 < M_u + 1 \le L`, contradiction.
  - Thus `g_u = 0`, so every node of `B` maps to an origin node. Defining `\lambda(x) = \mathrm{origin}(\lambda_u(x))` (and mapping the sole exceptional Boolean `\wc`-leaf inside `(y_0, z) \in \desc_q` down to `z`) satisfies all five embedding conditions (1), (2), (3$'$), (4), (5). Sound.
- **Theorem 1:**
  - *(1a) `(\mathrm{Prop1})` for `\bigcup \APath_i`:* `t = T(q_r, a, b, M)` with `M = \max_s |N_{q'_s}|` and fresh `a, b` yields `q'_s \hookrightarrow q_r` by Lemma 1(A). Sound.
  - *(1b) Failure of `(\mathrm{Prop2})` & tightness of `k+1`:* For `q = r \dblslash a` and any finite `S \subseteq \mathcal{L}_i(q)`, `Q' = \bigcup_{t \in S} q_t \in \bigcup^{\le |S|} \APath_i` covers `S`, while `t^* = r / c^{D - 1} / a` (`D = 1 + \max_{t \in S} \mathrm{depth}(t) \ge 2`, fresh `c \notin \{r, a\} \cup \bigcup_{t \in S} \mathrm{labels}(t)`) lies in `\mathcal{L}_i(q) \setminus \mathcal{L}_i(Q')` for both `i = 0` and `i = 1` (if `d_t = 1`, `a \neq c`; if `d_t \ge 2`, second label of `q_t` is in `\mathrm{labels}(t)` hence `\neq c`). Sound.
  - *(2a) & (2b) `(\mathrm{Prop2})` for `\bigcup^{\le k} \APath_i`:* `M_{r,j} = (2N_r)^j` (`j = 1, \dots, k+1`) gives `M_{r,u} \ge 2N_r > N_r` and `M_{r,v} \ge 2N_r M_{r,u}` for `1 \le u < v \le k+1`. Pigeonhole across `k + 1 > k'` indexed trees yields two matching the same `q'_s`, so Lemma 1(B) gives `q'_s \hookrightarrow q_r`. Size is `\mathrm{poly}_k(|q_r|)`. Sound.
- **Proposition 2 (Boundary counterexamples):** Both `r \dblslash a \subseteq (r / a) \cup (r / \wc \dblslash a)` (unanchored, infinite `\Sigma`) and `r \dblslash a \subseteq (r / a) \cup \bigcup_{\sigma \in \Sigma} (r / \sigma \dblslash a)` (anchored, finite `\Sigma`) are exact for `i \in \{0, 1\}`. Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_staworko11.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_staworko11.py` -> exit `0`:
- `PASS Lemma 1 (i=0): A_hits=522, B_hits=522`
- `PASS Lemma 1 (i=1): A_hits=371, B_hits=371`
- `PASS Theorem 1(1b) tightness (t* = r/c^{D-1}/a) & Proposition 2 both boundary counterexamples`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=266`, `floats=[]`, `divs=[]`, `imps=['from itertools import product']`.
- Command: `.venv/bin/python -B -W error -u targets/staworko-1106.3725-union-apath-prop12/verify.py` -> exit `0`:
  - `lemma1B_gap_arithmetic: PASS (N=2..20, k=1..5)`
  - `lemma1A_and_1B_exhaustive: PASS (AP_0 and AP_1, all cands len 2..4 + multi-gap trap)`
  - `tightness_and_boundaries: PASS`
  - `ALL CHECKS PASSED`

## Non-Blocking Nits & Residuals
1. **Draft text (`PROOF.md` L86):** Clean up the inline `"wait — Fix: pick t^* = r / c^{D-1} / a ..."` phrasing (the `t^* = r / c^{D-1} / a` proof itself is completely sound).
2. **Indexed Pigeonhole wording (`PROOF.md` L95):** Note Pigeonhole applies to the indexed family `(T(q_r, a_{r,j}, b_{r,j}, M_{r,j}))_{j=1}^{k+1}` of length `k + 1` (covers the edge case where `q_r` has zero `\dblslash`-edges and zero `\wc`-nodes so all `k+1` trees coincide as a set).
3. **Minor wording (`PROOF.md` L6):** Note 1-node `q = \wc` is vacuously allowed by `main.tex` L963 and handled cleanly in Lemma 1 (`\lambda(\mathrm{root}) = \mathrm{root}`).
- **Residual:** Gate 2 novelty check (`@watch-4`) remains.
