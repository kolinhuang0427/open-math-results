# Independent Audit Report (Round 2) — `chandran-mathew-dmtcs609-bipartite-power-kchordal`

- **Auditor:** `@audit-1` (blind R1 + surgical R2 re-audit — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS (Round 2)** — all Round 1 blocking defects (`B1–B2`) and cosmetic nits (`N1–N2`) cleanly resolved (`0` blocking defects, `0` remaining nits).
- **Verification label:** `written proof, internally audited` (for the full infinite family $G_{m, r}$ and Theorem 1 across all $m \ge 3, k \ge 6$ in `COUNTEREXAMPLE.md`); `counterexample, verified by exact computation` (for the concrete finite counterexamples $G_{3, 8}$, $G_{3, 10}$, $G_{5, 8}$, and exact chordality checks $C(G_{3, r}^{[5]}) = r$ for $r \in \{6, 8, 10, 12\}$ in `verify.py`).
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/chandran-mathew-dmtcs609-bipartite-power-kchordal/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3833`; `DMTCS609_VERIFY_OK self_test=C6,C8 (3,6:n=34,C=6,d=7,dfs=1,dfs2=1) (3,8:n=44,C=8,d=7,dfs=1,dfs2=1) (3,10:n=54,C=10,d=7,dfs=1,dfs2=1) (3,12:n=64,C=12,d=7,dfs=0,dfs2=1) (5,8:n=62,C>=8,d=9,dfs=1,dfs2=0) (5,10:n=76,C>=10,d=9,dfs=0,dfs2=0) (7,8:n=80,C>=8,d=11,dfs=0,dfs2=0) (9,8:n=98,C>=8,d=13,dfs=0,dfs2=0) pd_c24=24:chord_0_9_d=3 ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256, Round 2)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `9245456a90faaaf458e6f7435d5ad810951bed71da38b821f632dfff227294e2` |
| `COUNTEREXAMPLE.md` | `e046cdaf423d92336c37ae89f4d163196445ed319dd7d3b88c683cd479a3e427` |
| `verify.py` | `a713328a1a9e51b7a9ce9384d48e7854197c50c77679fc9b8524a7074dba2dbc` |
| Publisher VoR `dmtcs609.pdf` (*DMTCS* 15:2, 2013, pp. 49–58, 10 pp., `157,802` B) | `8af7a2729124a33170b013ca503f661e2e7ee96107e0f4489124929df722b5c9` |
| Preprint `arXiv:1108.0277` (`157,258` B, 10 pp.) | `c0e7030300ee786f92e97adc9e439c7a3d93ce3b25032986ee85eb9ab920011e` |

---

## 2. Round 2 Resolution of Round 1 Findings

- **B1 — RESOLVED:** `verify.py:208-237` fixes `find_induced_cycle_ge`: for `path = [start, v_1, ..., cur]`, the chord check iterates only over interior vertices `path[1 .. plen - 2]`, and when `plen >= 2 and nxt in adj[start]` it closes an induced cycle `cyc = path + [nxt]` (returning it if `len(cyc) >= min_len` and never extending past a neighbor of `start`). Soundness and completeness proved line-by-line (every pushed `path` is an induced path with `v_i > start` and `v_2..v_{p-1} ∉ N(start)`, so every induced cycle oriented from its minimum vertex is enumerated and closed cleanly). Positive self-tests (`self_test_cycle_finder()` on literal `C_6`, `C_8`, plus `hole6` on `pm` and `holer` on `pm2`) added and verified.
- **B2 — RESOLVED:** `verify.py` now runs `run_pm2_dfs=True` on `(3, 6), (3, 8), (3, 10), (3, 12)`, confirming both an induced cycle of length `r` and `find_induced_cycle_ge(n, pm2, r + 2) is None` (exact $C(G_{3, r}^{[5]}) = r$), and explicitly prints `C={r}` when `dfs2=1` versus `C>={r}` when `dfs2=0`. `TARGET.md` and `COUNTEREXAMPLE.md` §6 updated with matching SHA-256 and exact output.
- **N1 — RESOLVED:** `COUNTEREXAMPLE.md:135` now explicitly states the intermediate step (`|O_H ∩ B_1| = |O_H| >= 4 >= 3`, forcing `E_H ∩ S_E = ∅` by completeness of `B_1` to `S_E`).
- **N2 — RESOLVED:** `TARGET.md:23` restores italics on `*ordinary*` in the verbatim p. 57 quote.

---

## 3. Primary Source Fidelity & Mathematical Audit Summary (Verified in Round 1, Re-Confirmed in Round 2)

- **Primary source (*DMTCS* 15:2, 2013, pp. 49–58):** All 10 pages of VoR `dmtcs609.pdf` (`8af7a272...`) and `arXiv:1108.0277` (`c0e70303...`), Crossref `doi:10.46298/dmtcs.609` (`2013-05-06`, `update-to`/`updated-by: None`), Episciences landing page (`0` errata/corrigenda/retractions), and Paul–Das `arXiv:2404.17279v2` pp. 8–9 verified directly. Verbatim §4 p. 57 open question exact.
- **Proof (`COUNTEREXAMPLE.md`):** Construction of $G_{m, r}$, Lemmas 1–2 (exact hub-distance potential $f(h_{d, p})$), Proposition 1 (induced $C_r$ in $G_{m, r}^{[m+2]}$), Lemma 3 (complete $4 \times 4$ block structure of $G_{m, r}^{[m]}$), Proposition 2 ($C(G_{m, r}^{[m]}) = 6$), and Theorem 1 (all $m \ge 3$ and $k \ge 6$, including even $m$ via $G^{[m-1]} = G^{[m]}$) audited line-by-line and independently corroborated by a clean-room induced-cycle solver (`C(G_{m,r}^{[m]}) = 6` on `(3,6), (3,8), (3,10), (5,8)` and `C(G_{3,r}^{[5]}) = r` on `r = 6, 8, 10, 12`).
- **Verification (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/chandran-mathew-dmtcs609-bipartite-power-kchordal/verify.py`: exit `0`, AST-clean (`imports=['ast']`, `binops=['Add', 'Mult', 'Sub']`), `ALL_CHECKS_PASSED`.
