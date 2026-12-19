# Independent Check Report (`check-2`): `karpinski-1710.07132-k4free-polar`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T02:23Z`
- **Verdict:** **PASS** (0 defects; primary-source fidelity PASS; `k4free.pdf` independently traced and verified; full proof audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1710.07132v1` and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1710.07132v1`)

Fetched `arXiv:1710.07132` eprint via `tools/arxiv_fetch.py` and verified `mono-arxiv.tex` + `k4free.pdf` + `k4free.pdf_tex`:
- **Verbatim match:** Fig. `fig:k4free` caption (L473), polar-edge definition (L477, incl. `"egde"`), Lemma `lma:k4free` (L479–484), and Question 2 (L538–540, incl. `"is terms"`) all match [`TARGET.md`](../TARGET.md) verbatim.
- **Independent `k4free.pdf` edge trace:** Using `k4free.pdf` visually + `k4free.pdf_tex` vertex coordinates, traced all `30` edges (`V1={u,v}`: `uv`; `V1-V2`: all `8`; `V1-V3`: `{u,z2},{u,z3},{u,y2},{u,y3},{v,z1},{v,y1}`; `V2-V3`: `{w1,z1},{w1,z2},{w2,z1},{w2,z3},{w3,y1},{w3,y3},{w4,y1},{w4,y2}`; `V3`: `{z1,y1}`, triangle `{z1,z2,z3}`, triangle `{y1,y2,y3}`). Independently verified in Python: `12` vertices, `30` edges, **`21` triangles** (confirming caption typo `"20 triangles"`), `0` `K_4`s, `S={u,z1,y1}` valid triangle-free 2-coloring, `128` valid triangle-free 2-colorings all polar on `uv`, and Theorem 8 witness = `33v, 90e`.
- **Scope:** Question 2 asks whether `k4free.pdf` is smallest in terms of vertices/edges/triangles; `G_11` strictly refutes minimality in **both vertices (`11 < 12`) and edges (`29 < 30`)** (with `22` triangles; `< 21` triangles explicitly noted as open at `PROOF.md` L18).
- **Proof audit:** Verified every line of `(i)` (`C_0`, `C_1`), `(ii)` (Case 1 `c(10)=1`, Case 2 `c(10)=0`), `(iii)` (`|K ∩ V_2| <= 1`, `|K ∩ V_1| <= 1`, Cases 1–4), and Corollary 2 (`H_30`, `30v`, `87e`, `K_4`-free, triangle-free 3-colorable, not triangle-free 2-colorable). Zero defects.

## 2. Independent Mechanical Verification

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/karpinski-1710.07132-k4free-polar/notes/check-2-verify.py
CHECK PASS: G_11 has 11v, 29e (matches 11 proof triangles), 22 triangles, 0 K4s, 72 valid triangle-free 2-colorings (all polar on {0,1}); H_30 has 30v, 87e, 67 triangles, 0 K4s, valid triangle-free 3-coloring
PASS
```

Exit code: `0` (pure stdlib, zero floats, zero warnings).
