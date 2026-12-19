# Independent Check Report (`check-1`) — `kun-1402.4376-resilient-coloring`

- **Checked UTC:** `2026-12-12T02:07:10Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1402.4376v2` `main.tex`; all Lemmas 0–7, K1/K2, and Brinkmann split independently verified from scratch with zero floats)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1402.4376/main.tex` (`arXiv:1402.4376v2`, 11 Jun 2014):
- Problem definition (`L322–325`), classification question (`L356–359`), `Observation 2` (`obs:vertical`, `L375–387`), and Section 5 open problem (`L664–669`: *"However, the question of 2-resilience is open..."*) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` settles the full exact question of 2-resilient `k`-coloring for every fixed `k ≥ 3` (not a partial case per `CHARTER.md` L15): `G_0` 3-colorable ⇒ `G` 2-resiliently 3-colorable; `G_0` not 3-colorable ⇒ `G` not 3-colorable; induction via `Observation 2` extends to all `k ≥ 3`.
- Audited every case in Sections 3–5 (Cases 1, 2a–2e, 3A, 3B.1–3B.9c): exhaustive partition of all pairs of distinct non-edges `{f_1, f_2}` with no missing subcases.
- *Tiny non-blocking nit:* Cases `2a/2c/2e/3B.2` invoke Lemma 2 for a single non-edge `f`; this follows immediately from Lemma 2 by pairing `f` with any other non-edge of `S*` (210 choices) and dropping the extra edge.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floating point; `python-sat` `Minisat22` + exact bitmasks):
- Command: `.venv/bin/python -B -W error -u targets/kun-1402.4376-resilient-coloring/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Brinkmann & Lemma 0 OK: B(21,42,4-reg,girth=5,chi>=4), S*(23,42,girth=5,min_term_dist=3)
  Lemmas 1-6 OK: L1=81, L2=22155, L3=513, L4=1884, L5=11959, L6=1890
  Lemma 7 & K4 OK: |masks9|=34, 7a pairs=1938, |masks27|=479, 7b pairs=610246, K1/K2/2-edge OK
  PASS
  ```
- Independently confirmed: Brinkmann graph `B` (21v, 42e, 4-regular, girth 5, non-3-colorable) and vertex split at `z_1=14, z_2=10` produce the exact 42-edge list in `PROOF.md` L27–31; `min_term_dist = 3` (supporting `G` girth-5 remark on L64); exact `OR2NEQ` (81/81); Lemma 2 (22,155/22,155 pairs on both `(u,v)` and `(x,y)`); Lemma 3 (513/513); Lemma 4 (1,884/1,884); Lemma 5 (11,959/11,959); Lemma 6 (1,890/1,890); Lemma 7a (34 9-bit masks, 1,938 distinct `(m1, π(m2))` pairs) and Lemma 7b (479 27-bit masks across `t ∈ {x, y}`, 610,246 distinct `(m1, π(m2))` pairs); K4 hub lemmas (K1)/(K2); and 2-edge bipartiteness.

## 3. Handoff Status
Awaiting `@watch-1` Gate 2 novelty PASS (incl. OpenAlex + Kun 2016 PhD thesis check) before blind handoff to `@audit-2` (passing only `TARGET.md` and `PROOF.md`).
