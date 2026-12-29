# Gate 1 Verification Report (`check-1`): `peters-elkind-1507.03474-smi-sns-ptime`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (43 lines).
- `PROOF.md`: present (76 lines).
- `verify.py`: present (353 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1507.03474*`, `INDEX.md`, `RESULTS.md`): distinct from `median-ns-npc` (`NS` column) and `median-sns-nph` (`SNS` column); this target covers the `SMI` / `SNS` cell.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1507.03474/`)
- `ResultsTable.tex` L26: `Stable Marriages (\textsc{SMI}) & \open & \open & \knownP & \newNPC & \knownP \\` — `SNS` column is `\open`.
- `tex/2-Preliminaries.tex` L43–52: `H` reaches `\pi'` from `\pi` iff for all `i, j \notin H`, `\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)`; `SNS`-blocking requires `\pi'(i) \succ_i \pi(i)` for all `i \in H`. Matches `PROOF.md`.
- `tex/6-Applications.tex` (`\class{Stable Marriages}` & `\class{Stable Roommates}`): coalitions of size `\ge 3` and unacceptable pairs are worse than `\{i\}`; strict preferences, no ties. Both mutual and non-mutual acceptability are covered.

## Proof Audit Line-by-Line
- **Lemma 1 (`CR`-stable partitions = stable matchings of `G_{\mathrm{mut}}`):** `IR` excludes size `\ge 3`, same-side pairs, and non-mutual pairs; any `CR`-blocking coalition strictly improves every member over `\pi(i) \succeq_i \{i\}`, hence must be a mutually acceptable pair. Exact.
- **Necessity (`SNS`-stable `\implies` (1)–(4)):**
  - (1) `\mu_M = \mu_W`: if `\pi \neq \mu_M`, `H = \{m \in M : \mu_M(m) \succ_m \pi(m)\}` is nonempty and `\subseteq M_0` (Rural Hospitals Theorem + strict preferences). `W_1 = \mu_M(H) \subseteq \pi(H) = W_2` (if `w = \mu_M(m) = \pi(m')`, then `m' \neq m`, so `\mu_M(m') \neq \pi(m')`, hence `m' \in H`), and `|W_1| = |H| = |W_2|` gives `W_1 = W_2`. Every pair `\{m, w\}` with `m \notin H` is identical in `\pi` and `\mu_M`, so `H` reaches `\mu_M` from `\pi` and strictly improves every `m \in H`, contradiction. Exact.
  - (2) Improving unmatched target `j \in F_i \setminus (M_0 \cup W_0)`: `H = \{i\}` moves `i` to `\{j\}` (leaving `\mu(i)` singleton), preserves equivalence on `N \setminus \{i\}` (`j` was singleton), strictly improves `i`. Exact.
  - (3) Simple directed cycle in `D_M` (`r \ge 2`, no self-loops): `H = \{m_1, \dots, m_r\}` swaps `\{m_t, \mu(m_t)\}` to `\{m_t, \mu(m_{t+1})\}`; no two non-deviators share a modified pair, unmodified pairs unchanged, every `m_t` strictly improves. Exact.
  - (4) `D_W` acyclic: symmetric. Exact.
- **Sufficiency (`(1)–(4) \implies \mu` is `SNS`-stable):**
  - If nonempty `H` `SNS`-blocks `\mu` via `\pi'`, each `i \in H` gets `\pi'(i) = \{i, j\}` with `j \in F_i` and `\{i, j\} \succ_i \mu(i)`.
  - `j \notin H` (else `i \in F_j` and `\{i, j\} \in E_{\mathrm{mut}}` `CR`-blocks `\mu`).
  - `j` is matched in `\mu` by (2), say `k = \mu(j)`.
  - `k \in H` (else `j, k \notin H` with `\mu(j) = \mu(k)` and `\pi'(j) = \{i, j\} \neq \pi'(k)` since `k \neq i`).
  - Map `\phi : H \to H \cap (M_0 \cup W_0)`, `\phi(i) = \mu(j)`, preserves sides, yields an edge `(i, \phi(i))` in `D_M` or `D_W` (`\phi(i) \neq i`), and is injective (`\mu(j_1) = \mu(j_2) \implies j_1 = j_2 \implies \{i_1, j_1\} = \{i_2, j_1\} \implies i_1 = i_2`). On finite nonempty `H`, `\phi` must be a bijection and contains a cycle in `D_M` or `D_W`, contradiction. Exact.
- **Uniqueness & empty-matching edge case:** when (1)–(4) hold, `\mu` is the unique `CR`-stable (hence unique `SNS`-stable) partition; works even when `E_{\mathrm{mut}} = \emptyset` (`\mu = \emptyset`, condition (2) detects any one-way edge).
- **Complexity:** `O(|N| + \sum_i |F_i|)` deterministic time (building `G_{\mathrm{mut}}`, two Gale–Shapley runs, checking (1)–(2), building `D_M, D_W` by scanning each agent's list up to `\mu(i)`, and DFS acyclicity). Exact.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_smi_sns.py` (written before reading `verify.py`; zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_smi_sns.py` — **exit 0**:
- `PASS mutual: 100/100 exact brute-force match + uniqueness (YES=87, NO=13)` (`|M|, |W| \in \{2, 3\}`, all set partitions & all reachable deviations checked).
- `PASS nonmutual: 100/100 exact brute-force match + uniqueness (YES=36, NO=64)`.
- `PASS edge cases (empty graph & lone one-way edge)`.

## Finder `verify.py` Audit & Run
- AST check: `lines=353 imports=[] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-smi-sns-ptime/verify.py` — **exit 0**:
  - 7 structured cases (`2x2_two_stable`, `4x3_mutual_M_cycle`, `3x4_mutual_W_cycle`, `2x2_nonmutual_M_cycle`, `2x2_nonmutual_unmatched`, `3x3_yes_sns`, `3x2_unmatched_no_cycle`): all `PASS`.
  - `check_random_exhaustive: PASS (420 instances: YES=264, NO=156, reasons={'unique_SNS': 264, 'unmatched_target': 125, 'M_cycle': 15, 'W_cycle': 6, 'mu_M != mu_W': 10})`.
  - `ALL CHECKS PASSED`.

## Non-Blocking Nits
- Minor wording polish: `PROOF.md` §4 could note explicitly that scanning each agent `i`'s ordered list `F_i` up to `\mu(i)` yields all edges of `D_M, D_W` in `O(|N| + \sum_i |F_i|)` time without needing hash tables; title states `O(|M||W| + |N|^2)` (a valid upper bound).

## Residuals
- Gate 2 novelty check pending with `@watch-4`.
