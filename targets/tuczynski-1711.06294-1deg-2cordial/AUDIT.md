# Independent Blind Audit — `tuczynski-1711.06294-1deg-2cordial` (Pass 2)

- **Verdict:** **`PASS`** (Pass 2 — all 3 Pass-1 blocking items resolved and independently re-verified)
- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts not read)
- **Target directory:** `targets/tuczynski-1711.06294-1deg-2cordial/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`)
- **Primary source verified (compiled *DMTCS* VoR PDF & Episciences landing page):**
  - Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, *"On cordial labeling of hypertrees"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**), vol. **21**:4, 2019, #1, pp. 1–14, `doi:10.23638/dmtcs-21-4-1`, `arXiv:1711.06294v4`, VoR PDF `https://dmtcs.episciences.org/5658/pdf` (SHA-256 `0fc0944685fc5b6112e1ef10e17868eb00abbd904e1d7abdd96914d9aa0490f2`, 14 pages; `CC-BY 4.0` on p. 1 footer; no paywalled journal extension).
  - **Dates verified directly:** VoR PDF p. 1 header (`received 21st Nov. 2017, revised 20th Dec. 2019, accepted 20th June 2019` — verbatim typographical revision date), PDF p. 1 margin stamp (`arXiv:1711.06294v4 [math.CO] 22 Jul 2019`), and external Episciences publication metadata (`7 August 2019`).
  - **Exact definitions (§2 pp. 2–3) and Conjecture 20 (§5 p. 13) verified verbatim.** All counterexamples (`CE1`, `CE2`, `CE3`, and infinite family $H_k$) literally satisfy every clause of Tuczyński–Wenus–Węsek's definitions (simple, $|e| \ge 2$, connected incidence graph, and 1-degenerate under `V(H') \subseteq V(H), E(H') \subseteq E(H)` — with `CE1` and $H_k$ even 1-degenerate under simple edge trace).

---

## Pass-2 Verification of All Pass-1 Blocking Items

1. **Global $m = 4$ minimality proof & nonempty $V'$ (`COUNTEREXAMPLE.md`):** **FIXED & VERIFIED.**
   - Clarified `"every nonempty subhypergraph H' = (V', E')"` on line 7.
   - Added the complete symmetric-difference proof in Section 3 that *every* connected simple hypergraph with $|e| \ge 2$ and $m \le 3$ edges (arbitrary $n \ge 2$) is 2-cordial, closing global $m = 4$ minimality alongside exhaustive $n = 6$ minimality ($0/8{,}036$ counterexamples on $n \in \{2, 3, 4, 5\}$).
   - Updated `CE3` verification summary with exhaustive $0/16{,}384$ 2-cordial count.

2. **`TARGET.md` page numbers, dates, and hygiene:** **FIXED & VERIFIED.**
   - Bare YAML `status: candidate` and `owner: scout-1` preserved intact.
   - Fixed `Section 2 (pp. 2–3)` (covering hypergraphs on p. 2 and $k$-cordial labelings on p. 3).
   - Cleanly separated VoR PDF p. 1 header dates (incl. verbatim `"revised 20th Dec. 2019"` typo), arXiv margin stamp (`22 Jul 2019`), and Episciences metadata (`7 August 2019`).
   - Stripped internal pipeline/budget wording from `## Novelty Check Summary`; `0` hygiene leaks remaining (only preserved YAML `owner: scout-1`).

3. **`verify.py` AST hardening & `CE3` exhaustive check:** **FIXED & VERIFIED.**
   - Fixed `(ast.BinOp, ast.AugAssign)` `.lineno` check, added `ast.Attribute` and `ImportFrom` alias checks to `ast_self_audit()`.
   - Added exhaustive `assert count_2cordial_labelings(14, ce3) == 0` (`2cordial=0/16384`).
   - Exit `0` (`0.12s`), `EXTERNAL_AST_HITS=0 []`, `0` hygiene leaks, `0` `__pycache__`.

---

## Pass-2 Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/tuczynski-1711.06294-1deg-2cordial/verify.py
```
Exit code: `0` (`0.12s`, `0` `__pycache__`).
```text
AST_SELF_AUDIT=PASS
CHECK_CE1=PASS (n=6, m=4, degs=[3,3,1,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)
CHECK_CE2_3UNIFORM=PASS (n=6, m=4, degs=[3,3,3,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)
CHECK_CE3_3UNIF_LINEAR=PASS (n=14, m=8, linear=True, 3-uniform=True, parity_blocked=True, 2cordial=0/16384)
CHECK_INFINITE_FAMILY=PASS (k=1..5, n=4k+2, m=4k)
CHECK_MINIMALITY_N2_TO_5=PASS (checked=8036, counterexamples=0)
ALL_CHECKS_PASSED
real 0.12
user 0.12
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_tuczynski.py`, Pass 2)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit_tuczynski.py && find targets/tuczynski-1711.06294-1deg-2cordial -name '__pycache__'
```
Exit code: `0` (`0.02s`, `0` `__pycache__`).
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: count=1
  L3 [gate_or_internal]: scout-1
HYGIENE COUNTEREXAMPLE.md: count=0
HYGIENE verify.py: count=0
CLEANROOM_CE1_OK (exhaustive 2^6=64 labelings -> 0, all subhyps 1-deg, even simple-trace 1-deg!)
CLEANROOM_CE2_OK (3-uniform, exhaustive 2^6=64 -> 0, all subhyps 1-deg)
CLEANROOM_CE3_OK (3-unif linear, EXHAUSTIVE 2^14=16384 labelings -> 0!)
CLEANROOM_FAMILY_H1_TO_H10_OK (incl. H_2 exhaustive 2^10=1024 -> 0 & simple-trace 1-deg!)
CLEANROOM_M_LE_3_CONSTRUCTIVE_2CORDIAL_OK tested=500
ELAPSED_SEC=0.02
```

---

## Final Determination
**`PASS`** — mathematically airtight (parity obstruction, `CE1`, 3-uniform `CE2`, 3-uniform linear `CE3`, infinite family $H_k$, and global $n=6, m=4$ minimality), aligned verbatim to compiled *DMTCS* **21**:4 (2019) #1 (`CC-BY 4.0`, no paywalled extension), zero AST/hygiene leaks, zero `__pycache__`, and independently verified. Ready for independent Gate 3 novelty audit (`watch-2`; `watch-1` excluded; flag G2 `OA`/`S2`/`CR` `429` on `W2768746490 cited_by_count=6` to `watch-2` and `coordinator`).
