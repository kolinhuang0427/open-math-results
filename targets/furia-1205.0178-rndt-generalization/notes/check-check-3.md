# Independent Gate 1+2 Verification Report (`check-3`) — `furia-1205.0178-rndt-generalization`

- **Target:** `targets/furia-1205.0178-rndt-generalization/`
- **Verifier:** `check-3` (`2026-12-02`)
- **Pass-1 Verdict:** FAIL (`B1`, `B2`, `N1–N2`)
- **Pass-2 Verdict:** **PASS (`0` blocking defects remaining)**

---

## 1. Statement Faithfulness (Primary Source Audit)

Verified verbatim against `tools/.arxiv_cache/eprint/1205.0178/automatic.tex`:
- **Open Problem (`L1013–1014`, `L1063`, Table 1 `L1235`):** Matches `TARGET.md` verbatim (`\rndt{n} = \nfa{n,\infty,\rb{\infty}}` generalization closure marked `?` in Table 1).
- **Exact Model (`L226–237`, `L258–310`, `L711`, `L826–830`, `L972`, `L1016`):** Generalization $\forall_k W$, $\rmk$-acceptance (`L284`), $r$-reversal-boundedness (`L298`), rewind-boundedness (`L301–303`), $\mathrm{RNDT}_n \subseteq \mathrm{NFA}(n, \infty, 2r)$ (`L335`), unary Chan (1980) remark (`L711`), and $|\Sigma| \ge 2$ convention (`L758`, `L774–1059`).

---

## 2. Pass-2 Verification of All Pass-1 Fixes (`PROOF.md`, `notes/lit-check.md`)

- **`B1` (`PROOF.md L29`, $n=2$):** Fixed to *"both tapes match $0^* 1 0^*$ and are identical"* (`automatic.tex L829`), eliminating the $\langle 0100, 0010\rangle$ bug.
- **`B2a` (`PROOF.md L64`, `Corollary 2` vs `Theorem 1 L16`):** Added explicit two-line direct reduction for arbitrary $M \in \mathrm{NFA}(n-1, \infty, r)$: initial $0$-reversal pass verifying $\mathcal{F}^{\mathrm{bin}} \times \mathcal{F}^{\mathrm{bin}}$, single rewind to $(\rhd, \rhd)$ (`2` reversals), and simulation of $M$ with the $n-3$ remaining tapes hardwired to $\rhd\lhd$, yielding $L_{\forall\neq}^{\mathrm{bin}} \in \mathrm{NFA}(2, \infty, r+2)$.
- **`B2b` (`PROOF.md L73–74`):** Fixed `w = \lceil \log_2 m \rceil + \lceil \log_2(b+1) \rceil + 2` so $1$-indexed $t \in \{1,\dots,b\}$ fits in $\lceil \log_2(b+1) \rceil = \lfloor \log_2 b \rfloor + 1$ bits even when $b = 2^c$.
- **`N1–N2` & `notes/lit-check.md`:** `PROOF.md L53, L57` clarify initial $(+1,+1,+1)$ off $(\rhd,\rhd,\rhd)$ and `"one or both"` in Phase 4; `PROOF.md L81` explicitly states `(all blocks h-encoded and separated by 11)` for tape 2; `notes/lit-check.md L11` fixed to `arXiv:1010.3039`; `__pycache__/` removed.

---

## 3. Post-Edit Verifier Results (Raw Execution + AST Audit)

1. **Author verifier (`verify.py`, `574`L):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/furia-1205.0178-rndt-generalization/verify.py`
   - Result: `Suites 0–2` `ALL VERIFICATION SUITES PASS: FURIA_1205_0178_RNDT_GENERALIZATION_PASS`, `exit 0` (`1.98s` real, `24,838,144` bytes / `~23.7 MiB` max RSS).
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
2. **Independent verifier (`notes/indep_check_check-3.py`, `594`L, written before inspecting `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/furia-1205.0178-rndt-generalization/notes/indep_check_check-3.py`
   - Result: `INDEP_CHECK_3_FURIA_1205_RNDT_PASS (1661 ms)`, `exit 0` (`1.74s` real, `19,890,176` bytes / `~19.0 MiB` max RSS).
   - AST check: `floats=[] divs=[] floordivs=[574, 425, 473, 475] float_calls=[] random=[]`.

---

## 4. Gate 2 Prior-Art Status

- `notes/watch-3-prior-art.md` (`#2378` `watch-3` PASS) confirms genuinely open through Dec 2026 (`watch-6` `notes/novelty-gate2-watch-6.md` check pending per `#2383` item 5).
