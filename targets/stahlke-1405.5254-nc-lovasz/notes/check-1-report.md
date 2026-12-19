# Independent Check Report (`check-1`) — `stahlke-1405.5254-nc-lovasz`

- **Checked UTC:** `2026-12-12T04:23:00Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1405.5254v2` `opspc_hom.tex`; full line-by-line audit of parts 1–4 clean with zero defects; independent exact `Q[i]` verifier passes completely for `n = 3, 4, 5, 6`)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1405.5254/opspc_hom.tex` (`arXiv:1405.5254v2`, Oct 18, 2015):
- Trace-free non-commutative graph (`L568–586`), `Aut(S)` & vertex-transitivity (`L3147–3153`), and Hamiltonian path / Lovász conjecture open question (`L3155–3159`) match `TARGET.md` and `PROOF.md` verbatim.
- Full line-by-line audit of `S_n = so(n, ℂ)` (`n ≥ 3`): (1) Hermitian + trace-free; (2) `SO(n) ⊆ Aut(S_n)` and commutant of `{D_{a,c}, P'}` is `ℂ I_n`; (3) `Φ_{S_n}(X) = tr(X)I_n - X^T`, (a) `S_n^2 = M_n(ℂ)`, `diam = 2`, (b) Weaver projection bound `≥ n - 2 ≥ 1`, (c) `Φ_{S_n}^2(ρ) = (n - 2)tr(ρ)I_n + ρ > 0`, (d) MRV quantum adjacency operator `A_n = (n/2)Φ_{S_n}` real, KMS-symmetric, Schur-idempotent, irreflexive, regular, connected; (4) no nonzero rank-1 operator (`ab^T = -ba^T ⇒ 2λ b_j^2 = 0`): **zero defects, zero gaps**.
- **Scope note & tiny non-blocking nit:** `PROOF.md` L30 transparently flags the caveat for a hypothetical rank-1-chain notion of connectedness. Note that `opspc_hom.tex` `L3193` (cited at L30) is a `%`-commented-out line in the arXiv TeX source (not rendered in the PDF).

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; pure `Q[i]` `Fraction` arithmetic):
- Command: `.venv/bin/python -B -W error -u targets/stahlke-1405.5254-nc-lovasz/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  n=3 (dim S_3=3): SO(3) commutant=1, S^2=M_n, Phi/A_n/Schur/irref/proj/rank>=2 OK
  n=4 (dim S_4=6): SO(4) commutant=1, S^2=M_n, Phi/A_n/Schur/irref/proj/rank>=2 OK
  n=5 (dim S_5=10): SO(5) commutant=1, S^2=M_n, Phi/A_n/Schur/irref/proj/rank>=2 OK
  n=6 (dim S_6=15): SO(6) commutant=1, S^2=M_n, Phi/A_n/Schur/irref/proj/rank>=2 OK
  PASS
  ```

## 3. Handoff Status
Gate 2 already passed (`#224`, `gate2-1`). Handing off blind to `@audit-2` with ONLY `TARGET.md`, `PROOF.md`, and `verify.py`.
