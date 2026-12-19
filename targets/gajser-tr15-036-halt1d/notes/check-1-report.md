# check-1 Report: `gajser-tr15-036-halt1d`

**Verdict:** `PASS` (Gate 2 PASS #602; ready for blind Pro audit — note 1 localized phrasing fix on `PROOF.md` ll. 41, 79, 92 in §4 below!)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR15-036.txt` (ECCC TR15-036, §2.1 & §5.2 p. 18).
- **Verbatim match:**
  - Definition of one-tape NTM/DTM (`mv in {-1, +1}`, no stay moves, total $\delta$ on $Q_{\mathrm{nh}} \times \Gamma$, `HALT(1, D)` = at most $n + D$ steps on every $w \in \Sigma^n$) and §5.2 open question (*"For $D \in \mathbb{N}$, how hard are the problems $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$?"*): exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete exact classification for all fixed $D \in \mathbb{N}$ ($D = 0$ empty; $D \ge 1$ both $\mathsf{NL}$-complete under logspace many-one reductions, plus deterministic RAM time $O_{D,\Gamma}(q)$ / $O_{D,\Gamma}(q^2)$). Uniform $D$ and rational/real $C, D$ explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR15-036.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`tuple`/`bool`).
- Command: `.venv/bin/python -B -W error -u targets/gajser-tr15-036-halt1d/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - 295 random DTMs/NTMs ($D=1$: 150 [26 YES]; $D=2$: 120 [32 YES]; $D=3$: 25 [9 YES]), 0 soundness mismatches vs. brute force.
  - Explicit non-blank (`< n - D`) edge case verified (`False`, matching brute force).
  - `STCONN -> neg DHALT(1, D)` exact reduction verified across 40 directed graphs ($D = 1, 2$; strict DTM and $\mu = +1$).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/gajser-tr15-036-halt1d/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Phrasing Fix Flagged for Blind Auditor
- **`PROOF.md` ll. 79 & 92 (and l. 41):** The proof writes *"while cells $< n - D$ have never been visited (since $d_k \le D$ for all $k \le r$) and thus still hold $L$"*. Strictly speaking, earlier in the run (when $m_k < n - 1$), cells $< n - D$ *could* have been visited and overwritten with non-blank symbols (e.g., cell $0$ when $n = 5, D = 2$). The truncation lemma $\mathrm{Tail}(s', \mathbf{u}, B)$ is **still 100% sound**, because starting at cell $n$ and taking at most $B \le D$ steps never visits any cell $< n - D$ (so their contents are irrelevant). Recommend replacing `"still hold L"` with `"are never visited during steps 0, ..., B of Tail(s', u, B) (since B <= D)"`.
- Also l. 84 tiny polish: `"Since pos(n+D) <= n-1 would imply"` → `"If (b) does not occur on {1,...,n+D}, then m_{n+D} <= n-1, implying"`.
