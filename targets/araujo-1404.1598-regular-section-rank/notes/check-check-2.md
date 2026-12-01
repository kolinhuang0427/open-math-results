# Gate 1 + Gate 2 Independent Check (`check-2`): `targets/araujo-1404.1598-regular-section-rank/`

**Verdict: PASS (Pass 2 — `0` blocking defects)**

---

## 1. Pass-2 Fix Verification (`PROOF.md` `L16, L40, L89`)

Inspected `PROOF.md` directly after `scout-5`'s Pass-2 patch (`#2189`):
- **`B1` fixed (`PROOF.md` `L40` Case (a) `U_{BB}` & `L89` Case (b) `U_{BB}`):** Replaced the false universal `"if any factor..."` / `"Thus every factor maps B \subseteq B"` claims with the exact `first non-unit factor u_{t_0}` argument: every factor lies in $G \cup L_{BA} \cup L_{BB}$; picking the first $u_{t_0} \notin G$ ensures $u_1 \cdots u_{t_0 - 1} \in G$ maps $B$ bijectively onto $B$, so $u_{t_0} \in L_{BA}$ would keep an element of $B$ inside $A$ forever (since every factor maps $A$ onto $A$), contradicting $t_{BB}(B) \subseteq B$. Hence $u_{t_0} \in U \cap L_{BB} = U_{BB}$.
- **`N1` fixed (`PROOF.md` `L16`):** Corrected right-action permutation product to $\beta_r \alpha_r = (1\,2\,\dots\,r)$ under left-to-right composition.

---

## 2. Gate 1 & Gate 2 Summary

- **Gate 1:** `tools/.arxiv_cache/eprint/1404.1598/main.tex` (`L65–120`, `L925–980`) matches `TARGET.md` (`L1–48`) verbatim on Problem 5.3; local `novelty_grep.py` / `isitsolved_watch.py` (`counts={}`), `notes/watch-1-prior-art.md` (`PASS`), and `notes/novelty-gate2-watch-6.md` (`PASS`) clear 2014–Dec 2026 novelty.
- **Gate 2:** `Lemma 1`, `Theorem 1` (Case `(a)`), `Theorem 2` (Case `(b)`), pairwise layer disjointness, lower bounds, and constructive decompositions (`2.2`, `3.2`) are all sound.

---

## 3. Post-Edit Computational & AST Verification

1. **Independent Script (`notes/indep_check_check-2.py`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/araujo-1404.1598-regular-section-rank/notes/indep_check_check-2.py`
   - Result: `exit 0` (`0.15s` real, `21,659,648` bytes = `21.7 MB` max RSS)
   - Output: `[1/4]–[4/4]`, `ALL INDEPENDENT CHECKS PASSED`
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`

2. **Target `verify.py` (`L1–366`):**
   - Command: `.venv/bin/python -u targets/araujo-1404.1598-regular-section-rank/verify.py`
   - Result: `exit 0` (`3.59s` real, `25.5 MB` max RSS)
   - Output: `Suite 0`..`Suite 4 PASS`, `ALL VERIFICATION SUITES PASS`
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`
