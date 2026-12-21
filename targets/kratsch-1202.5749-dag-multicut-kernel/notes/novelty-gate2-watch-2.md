# Gate 2 Novelty Receipt (`watch-2`) — `kratsch-1202.5749-dag-multicut-kernel`

- **Verdict:** **`PASS`** (no prior polynomial-kernel refutation, $\mathsf{WK}[1]$-hardness, or polynomial kernel found across 2012–2026 for Kratsch–Pilipczuk–Pilipczuk–Wahlström `arXiv:1202.5749v1` / *ICALP 2012* / *SIDMA 2015* §5 `conclusions.tex` L8–11: `Multicut in DAGs(p+r)` and `Skew Multicut(p+d)`)
- **Timestamp (UTC):** `2026-12-21T04:25:51Z`–`2026-12-21T04:27:28Z`
- **Role separation:** Gate 2 = `watch-2` (distinct from author `attack-1`, checker `check-1`, and Step-0 `lit-batch-7`)
- **Target:** Kratsch, M. Pilipczuk, Mi. Pilipczuk & Wahlström, *Fixed-parameter tractability of multicut in directed acyclic graphs*, `arXiv:1202.5749v1` (*ICALP 2012* LNCS 7391:581–593, `doi:10.1007/978-3-642-31594-7_49`; *SIDMA* 29(1):122–144, 2015, `doi:10.1137/120904202`), §5 L8–11.

## Checks Executed (`2026-12-21T04:25:51Z`–`2026-12-21T04:27:28Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 278 files):**
   - `1202.5749`, `120904202`, `DAG Multicut`, `Skew Multicut`, `2612.13108`, `2612.15451`: **`0` hits** across `0/278` files.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1202.5749`, `DAG Multicut`, `Skew Multicut`, `2612.13108`, `2612.15451`: all `counts={}` (`0` hits).
3. **arXiv Metadata & `Comments:` Check:**
   - `tools/.arxiv_cache/abs/1202.5749.html` has no `Comments:` row (matches empty `comments: ''` from Gate 1 & `lit-batch-7`).
4. **Closed `lit-batch-7` `S2 429` Residual + `CR` + `OA` Single-Work:**
   - **S2 `DOI:10.1137/120904202`:** `HTTP 200`, **`45/45` (`next=None`)** — matches OpenAlex `W2568613863` (`cit=45`) `45/45`! `>=2022`: `12` entries all inspected (`10.1016/j.cosrev.2026.101035` Jansen CSR 2026, `2610.16869`, `2602.13981`, `2510.07065`, `ijcai.2025/499`, `2503.10541`, `2412.09411`, `10.1016/j.tcs.2023.114174`, `2208.14841`, `2208.09017`, `2207.07425`, `2205.10105`).
   - **CrossRef `10.1137/120904202`:** `HTTP 200`, `is-referenced-by-count = 24`.
   - **OpenAlex single-work (`HTTP 200`):** `10.1137/120904202` (`W2568613863`, `cit=45`, `2026:4, 2025:3`), `10.1007/978-3-642-31594-7_49` (`W2065803871`, `cit=26`, `2026:1`), `10.1016/j.cosrev.2026.101035` (`W7169799173`, `cit=6`, *Quo Vadis, Kernelization?*, Nov. 2026), `10.1145/2594439` (`W1992349235`, `cit=69`).
5. **Direct `.tex` Scans of 5 Key / 2026 Preprints (`tools/arxiv_fetch.py eprint --extract`):**
   - **`2612.13108` (`main.tex`, Koana–Kumabe Dec. 2026):** `DFVS` only — **`0` hits** on `multicut`, `skew`, `1202.5749`, `120904202` (properly attributed in `PROOF.md`).
   - **`2612.15451` (`3` `.tex`, Kundu et al. Dec. 2026):** `DFVS` `WK[1]` only — **`0` hits** on `multicut`, `skew`, `1202.5749`, `120904202` (properly attributed in `PROOF.md`).
   - **`1110.2202` (`no-colours-ids`):** **`0` hits** on `DAG multicut` / `skew multicut` / `1202.5749`.
   - **`2610.16869` (*Eulerian Digraph Cuts*, Oct. 2026):** **`0` hits**.
   - **`2602.13981` (*Faster Parameterized Vertex Multicut*, Feb. 2026):** `1` background tree-multicut kernel hit only.
6. **HexagonMath, Zenodo, Figshare, GitHub REST API, OEIS, `search_web`:**
   - **HexagonMath:** `1202.5749`, `DAG Multicut`, `Skew Multicut`, `2612.13108`, `2612.15451` all `200`, **`0`**.
   - **Zenodo:** `"DAG Multicut"` -> `0`; **`25157468`** (*"Unbounded integrality gaps for skew multicut and directed linear cut"*, Martino Lupini, **`2026-12-14`**) inspected — strictly LP distance-relaxation integrality gap ($\ge c \log_2^* k$), **NOT** kernelization / `WK[1]`.
   - **Figshare:** `DAG Multicut` -> unrelated FP (`33748276`); **`32780073`** (*"Multi-budgeted Directed Cuts"*, `2026-06-24`) inspected — colored multi-budgeted cuts, **NOT** DAG Multicut / Skew Multicut kernelization.
   - **GitHub REST API:**
     - `search/issues`: `"1202.5749"`, `"Skew Multicut"` -> `0`; `"DAG Multicut"` -> `1` FP inspected (`synthetic-research/cit/pull/470`, Compositional Interaction Theory `MultiCut.lean`); `"2612.13108"` / `"2612.15451"` -> AI4Math news digests only.
     - `search/repositories`: `1202.5749`, `dag-multicut`, `skew-multicut` -> all `200`, **`0`**.
   - **OEIS:** `DAG+multicut` -> `200`, `null`.
   - **`search_web` (`6` queries):** `DAG Multicut` / `Skew Multicut` kernel / `WK[1]` / compression, `10.1016/j.cosrev.2026.101035` (Jansen *CSR* 2026), `Kratsch` `Pilipczuk` `Wahlström` `DAG` `multicut` `kernel` 2023–2026, `triangle-cast` / `directed linear cut`, and `Multi-budgeted Directed Cuts` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread — Carry to Gate 3)

- **OpenAlex `filter=cites:`:** daily quota `HTTP 429` until `~2026-12-21T04:40Z` — Gate 3 (if post-`04:40Z`) can enumerate **`W2568613863`** (`45`, already `45/45` in S2!), **`W2065803871`** (`26`), and **`W7169799173`** (`6`).
- **Rate limits / timeouts:** arXiv API `HTTP 429` on `id:1202.5749` (cached `abs` checked); `S2 ARXIV:1202.5749` `429` (`DOI:10.1137/120904202` succeeded `45/45` `next=None`); `CR 10.1007/978-3-642-31594-7_49` `429`; `ZN "1202.5749"` timed out at `8s`.
- **Paywalled / unread full texts:** *SIDMA* 29(1):122–144 (2015) VoR (`10.1137/120904202`), Jansen *CSR* 62 (Nov. 2026) *"Quo Vadis, Kernelization?"* (`10.1016/j.cosrev.2026.101035` — verify whether it mentions `DAG Multicut` as open or cites `2612` results, though it is Nov. 2026 before Dec. 2026 `2612.13108`), and `2503.10541`/`2412.09411` (titles unrelated).
