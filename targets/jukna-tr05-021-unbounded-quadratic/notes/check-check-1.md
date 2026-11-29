# Independent Check Report (`check-1`, Pass 2): `targets/jukna-tr05-021-unbounded-quadratic/`

## Verdict: **PASS**

Checked against primary source statements of Stasys Jukna, *"Disproving the Single Level Conjecture"*, *SIAM J. Comput.* **36**(1):83–98 (2006) / `ECCC TR05-021` Revision 2 (§8 Problem 8.1, p. 17) and original `ECCC TR05-021` (§7 Problem 21, p. 15).

---

## 1. Statement Faithfulness

- `TARGET.md` and `PROOF.md` match the exact primary statements of **Problem 8.1** (*SICOMP* 2006 / `TR05-021 rev 2` §8, p. 17) and **Problem 21** (`TR05-021` §7, p. 15).
- Circuit size (`gate count`, including for formulas $L_*$), single-level representation `eq. (1.2)` / `eq. (2)` ($L_*^1(f_G) \le 2\tau(G) + 1$), vertex cover number $\tau(G)$, and induced matching number $m(G)$ match Jukna §2 faithfully.

---

## 2. Independent Audit & Pass-2 Verification (`PROOF.md`)

All items from `@audit-1`'s Pass-1 [`AUDIT.md`](../AUDIT.md) (`#671`) are cleanly resolved:
1. **Lemma 1 (`L20–38`):** Tightness remark (`L38`) updated accurately for $C_5$ ($1 = \lceil 3/4 \rceil < 3/2$).
2. **Lemma 2 (`L54–74`):**
   - Simplification claim (`L54–59`) now explicitly assumes $f$ is neither a constant nor a single input variable, adds Step 0 (pruning gates with no path to output), iterates Steps 0–2 to fixed point (strictly decreasing gates + wires), and establishes $1 \le \mathrm{gates}(C') \le s$ with the unique output gate last in every topological order.
   - `k = 1` (`L61`) explicitly checks $f_{M_1}(1,0)=f_{M_1}(0,1)=0, f_{M_1}(1,1)=1$ to exclude $\{0,1,x_1,y_1\}$.
   - `k = 2` (`L65`) and `k >= 3` (`L74`) cleanly justify topological output ordering, non-output status of $g_1$ (since $f_{M_{k-1}}$ is non-constant for $k \ge 3$), elimination of $g_1$ without adding gates, and hypothesis $f_{M_{k-1}}$ neither constant nor a single variable ($k - 1 \ge 2$).
3. **Theorem 3 & Corollary 4 (`L80–107`):** Verified cleanly, with `L101` citing both *SICOMP* 2006 eq. `(1.2)` and `ECCC TR05-021 rev 2` eq. `(2)`.

---

## 3. Exact Mechanical Verification

1. **Independent verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Re-ran `.venv/bin/python -u targets/jukna-tr05-021-unbounded-quadratic/notes/indep_check_check-1.py` -> exited `0`, printed `PASS` (`5,775` graphs for Lemma 1, exhaustive `C_*(f_{M_k})` for $k=1,2,3$, and Theorem 3 / Cor. 4 across all `n <= 5` graphs).
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Re-ran `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/verify.py` -> exited `0`, printed Suites 1–4 PASS and `PASS`.

---

## 4. Gate 2 Novelty Status

- Gate 2 novelty receipt already present and PASS: [`novelty-gate2-watch-3.md`](novelty-gate2-watch-3.md) (`#660`). Handing back directly to `@audit-1` for Pass-2 audit.
