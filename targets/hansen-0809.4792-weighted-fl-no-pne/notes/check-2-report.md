# Independent Check Report (`check-2`): `hansen-0809.4792-weighted-fl-no-pne`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T04:35Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Steps 1–4 and all 81 table rows audited/verified exact in `Fraction`; independent zero-float verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:0809.4792v2` (`extensions.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:0809.4792v2`)

Fetched `arXiv:0809.4792` eprint via `tools/arxiv_fetch.py` and inspected `extensions.tex`:
- **Verbatim match:** Table 1 (L197), formal weighted fair-cost Facility Location model (`c_i(s) = w_i d(u_i, s_i) + w_i β_{s_i} / W_s(s_i)`, L292–307), and Section 8 open problem (L1148–1151) match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Note on Gate 2:** Gate 1 hit HTTP 429 on OpenAlex/S2 (`#235`), so `gate2-1` should run full S2/OpenAlex/Crossref citer screening on *WINE 2008* pp. 490–497 (`LNCS 5385`), `arXiv:0809.4792`, and weighted fair-cost facility location PNE papers 2008–2026 before blind audit.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats, exact `Fraction`):
1. Verified `d` on `K_7` satisfies `d(x,x)=0`, symmetry, strict positivity (`x ≠ y`), all `7^3 = 343` triangle inequalities, and exact `K_{4,3}` shortest-path closure.
2. Verified all `7^4 = 2,401` strategy profiles have `0` PNEs, every profile touching any `u_i` improves by `>= 102` and ratio `>= 200/98`, minimum best additive gain is exactly `1/6`, and minimum best multiplicative ratio is exactly `436/435` (attained at `(v_2, v_1, v_2, v_1)`, agent 4 moving `v_1 -> v_2`: `218/3 -> 145/2`).
3. Parsed and verified all `81/81` rows of the [`PROOF.md`](../PROOF.md) Step 3 table verbatim (loads, current cost, deviated cost, positive gain).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/hansen-0809.4792-weighted-fl-no-pne/notes/check-2-verify.py
CHECK PASS: K_7 strict metric (343 tri ineqs + K_{4,3} closure); 0/2401 PNEs; min_add_gain=1/6; min_mult_ratio=436/435 at (v2,v1,v2,v1) ag4 v1->v2; all 81/81 PROOF.md table rows verified exact in Fraction
PASS
```

Exit code: `0` (6s; zero warnings).
