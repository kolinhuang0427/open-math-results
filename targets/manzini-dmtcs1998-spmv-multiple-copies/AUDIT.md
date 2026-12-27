# Independent Blind Audit — `manzini-dmtcs1998-spmv-multiple-copies`

- **R2 Re-Auditor:** `audit-1` (`auto`, Gemini Pro Next; R1 auditor: `audit-3`)
- **Date (UTC):** `2026-12-27` (R1: `FAIL`; **R2 Re-Audit: `PASS`**)
- **Audited files (no author `notes/` read):**
  - `targets/manzini-dmtcs1998-spmv-multiple-copies/TARGET.md`
  - `targets/manzini-dmtcs1998-spmv-multiple-copies/PROOF.md`
  - `targets/manzini-dmtcs1998-spmv-multiple-copies/verify.py`
  - Primary source: Giovanni Manzini, *Lower bounds for sparse matrix vector multiplication on hypercubic networks*, *Discrete Mathematics and Theoretical Computer Science* **2** (1998), pp. 35–47 (`doi:10.46298/dmtcs.249`, archived VoR PDF `SHA-256 96c6639351546998d3820d757739f098df575228c845a7f25a7a40fa9266fbda`, verified verbatim by R1 `audit-3` against pp. 1, 2, 6, 7, 10, 11, 12; live VoR/HAL endpoints timed out during R2).
- **Verdict (R2):** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/manzini-dmtcs1998-spmv-multiple-copies/verify.py
  ```

---

## R2 Re-Audit Summary (`PASS`)

Performed a full independent line-by-line mathematical audit of the revised `PROOF.md`, `TARGET.md`, and `verify.py` against all R1 findings and for any newly introduced issues. Every blocking failure (BF1, BF2) and all six non-blocking items from R1 are completely resolved:

1. **R1 Blocking Failure 1 resolved (communication time $T = T_{\mathrm{comm}}$ & duplex modes):**
   - §1, Theorem 1, Theorem 1.3, Proposition 1, and Theorem 2 now consistently define $T = T_{\mathrm{comm}}$ as **communication time** (packet-routing steps, ignoring local computation cost), matching Manzini (1998, §1 p. 35, §3 p. 40, §5 p. 45).
   - Theorem 1.3 explicitly states all four communication bounds: full-duplex 1-port $\le k\lceil n/p \rceil$, half-duplex 1-port $\le 2k\lceil n/p \rceil$, full-duplex all-port $\le \lceil n/p \rceil$, and half-duplex all-port $\le 2\lceil n/p \rceil$, with load $|P_u| \in [\lfloor rn/p \rfloor - k, \lceil rn/p \rceil + k]$ (exact $rn/p$ when $p \mid n$, or exact $rn'/p$ for padded $n' = p\lceil n/p \rceil$).
   - Proposition 1 explicitly assumes $d_0 \ge 1$, $d \ge d_0 - 1$, and measures communication time $T_{\mathrm{comm}} \le (d_0 - 1)\lceil n/p \rceil$ (full-duplex) / $\le 2(d_0 - 1)\lceil n/p \rceil$ (half-duplex).

2. **R1 Blocking Failure 2 resolved (combined bound scaling `2r`, domain, and exact rational minima):**
   - `PROOF.md` (L77), `TARGET.md` (L40), and `verify.py` (`test_combined_bound_and_bonus_b_const`) now consistently use the exact scaling $\frac{12pT_{\mathrm{comm}}}{n} \ge \max(\frac{\log_2 p}{\lceil \log_2(4r) \rceil}, 2r)$ on $1 \le r \le p/4$ (and on $1 \le r \le p/2$, independently verified since $r > 2^{d-2} \implies 2r \ge 2^{d-1} + 2 > d = \log_2 p$ for all $d \ge 2$).
   - Exact rational minima independently verified: for $p = 2^{20}$, `6` (at $r = 3$, vs `10` at $r = 1$); for $p = 2^{64}$, `64/5 = 12.8` (at $r \in \{5, 6\}$, vs `32` at $r = 1$); and at $r = p - 1$, Part 1 alone gives $\frac{12pT_{\mathrm{comm}}}{n} \ge 2$. `verify.py` uses exact rational comparisons (`rat_gt`, `rat_lt`) and certifies $2(d + 1) > \text{best}$.

3. **All 6 R1 non-blocking technical items resolved:**
   - Lemma 1: $W \subseteq [n] \setminus U$ with $|W| = \lfloor s/2 \rfloor$ gives exact $|U \cup W| = s + \lfloor s/2 \rfloor \le \frac{3}{2} s$; asymptotic $O(n^{-15})$ split cleanly separates $s = 1$ ($2n^{-15}$), $s = 2$ ($O(n^{-29})$), $3 \le s \le n^{1/2}$ ($\le n^{1/2}(Cn^{-7.25})^3 = O(n^{-21.25})$), and $s > n^{1/2}$ ($O(4^{-n^{1/2}})$).
   - Theorem 1.3 padding wording accurately distinguishes $p \mid n$ ($|P_u| = rn/p$) vs. padded $n' = p\lceil n/p \rceil$ ($|P_u| = rn'/p$).
   - Proposition 1 explicitly requires $d_0 \ge 1$.
   - Theorem 2 explicitly specifies that each memoryless stage computes $\mathbf{v} \mapsto A\mathbf{v}$ on all $\mathbf{v} \in \mathbb{R}^n$; independently verified the entire union bound, $O(n^{-52})$ asymptotic tail (checked $s \le 7$ zero, $s = 8 \implies O(n^{-52})$, $s = 9..16 \implies O(n^{-58.5})$, $17 \le s \le n^{1/2} \implies O(n^{-54.75})$, $s > n^{1/2} \implies O(4^{-n^{1/2}})$), cycle telescoping ($\log_2 x < x$ for all $x > 0$, $a_w(\ell) \ge 1$), and König contradiction.
   - Citation section updated to Manzini §2, p. 40 (after Theorem 2.6) in both `TARGET.md` and `PROOF.md`.

4. **Independent Verification Run (R2):**
   - Executed `.venv/bin/python -B -W error -u targets/manzini-dmtcs1998-spmv-multiple-copies/verify.py`: exit code `0`.
   - Exact stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=3518 | VERT_EXP_FIN=64 KPER_M3_FIN=21 NEAR_FULL_CASES=10 SUBCUBE_ID=78 ASYM_R3=1 D20_MIN_SCALED12=6,d64=64/5 | ALL_CHECKS_PASSED
     ```

5. **Final R2 Audit Verdict:** **`PASS`** — Label: **`written proof, internally audited`** (ready for Gate 3 novelty check via `@watch-3`).

---

## R1 Audit Record (Archived — `audit-3`, `2026-12-27T22:57:30Z`, `FAIL`)

- **Primary source verified verbatim by R1 `audit-3`:** VoR PDF (`13` pp., `168,140` B, SHA-256 `96c6639351546998d3820d757739f098df575228c845a7f25a7a40fa9266fbda`, pp. 1, 2, 6, 7, 10, 11, 12); verbatim open problem in §5 (printed pp. 45–46 / PDF pp. 11–12) matched word for word.
- **Core proof held up in R1:** Lemmas 1–2, Theorem 1 Parts 1–2, and Theorem 2 verified mathematically sound.
- **R1 Blocking Failures (Closed in R2):**
  1. BF1: Theorem 1.3 and Proposition 1 were false under total running time (omitted Manzini's communication-only restriction $T = T_{\mathrm{comm}}$ and all-port full-duplex specification). **Closed in R2.**
  2. BF2: `PROOF.md` L77, `TARGET.md` L40, and `verify.py` used `4r` instead of `2r` and claimed `12pT/n >= 8` across all `1 <= r <= p - 1` at `p = 2^20` (true min is `6` at `r = 3` on `1 <= r <= p/2`, `64/5` at `d = 64`, and `2` at `r = p - 1`). **Closed in R2.**
- **R1 Non-Blocking Items 1–6 (All Closed in R2):** Lemma 1 $W \subseteq [n] \setminus U$ and $s \le n^{1/2}$ exponent; Theorem 1.3 padded $n'$; Proposition 1 $d_0 \ge 1$; Theorem 2 full-$\mathbb{R}^n$ memoryless stage semantics; Manzini §2 p. 40 citation. **All closed in R2.**
