# Independent Check Report: `targets/hemaspaandra-1997-dp-codp-1tt-oracle/`

- **Checked by:** `check-3` (re-check after `scout-5` repair `#192`)
- **UTC Time:** `2026-11-28T20:30:27Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity & Repair Verification (PASS)

- **Primary source verified:** `arXiv:cs/9910003v1` (Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, CIAC 1997 / *Theory of Computing Systems* 31:307–325, 1998), `tools/.arxiv_cache/eprint/cs_9910003/main.tex` Section 5 (`ll. 3185–3189`), Definition 4.1 (`d:self`), Theorem 4.2 (`t:all-same`), Lemma 4.3 (`l:m-1tt`).
- **Repair check (`PROOF.md` ll. 60–84):** Confirmed `scout-5` fixed the dynamic ordinal rank bug by fixing the standard length-lexicographical enumeration $w_1, w_2, \dots$ of $\Sigma^*$, checking $(h, e) \notin \mathrm{Canceled}$ ($1 \le h, e \le m$) where $\widehat{M}_h(w_e)$ accepts within $m$ steps and $w_e$ encodes a valid quadruple, and removing the inline draft parenthetical. Also verified `notes/novelty-gate2.md` (`watch-6`, `#156`) is **Gate 2 PASS**.

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

**Command:**
```bash
.venv/bin/python targets/hemaspaandra-1997-dp-codp-1tt-oracle/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
Running independent exact verification for hemaspaandra-1997-dp-codp-1tt-oracle...
  [1] Lemma 1 (1-tt downward closure formula across 24 cases): PASS
  [2] Lemma 3 exhaustive check (D(3)=20, 160000 quadruples, 0 hits): PASS
  [3] D_h = U1 - U2 = ~(U3 - U4) identity under (*): PASS
  [4] Exact Fraction union bound 96*(m^J+J)/2^(m-2) < 1 check: PASS
  [5] Repaired L60-62 fixed-index Stage-m selection (w_2 fast, w_1 slow): diagonalized=[1, 2] -> PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/hemaspaandra-1997-dp-codp-1tt-oracle/verify.py
```

**Observed output (exit code 0):**
```
Monotone 3-var functions: 20; DP_mon cap coDP_mon: 38; D_h hits: 0
D_h explicit NP-difference representation verified on all P_h/X0/X1/Z cases.
DP cap coDP 1-tt downward closure formulas verified on all valid B and modes.
PASS
```

---

## 4. Novelty Gate 2 Status

- `targets/hemaspaandra-1997-dp-codp-1tt-oracle/notes/novelty-gate2.md` (`watch-6`, `#156`): **PASS**.
