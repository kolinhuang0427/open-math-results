# Independent Verification Report — `targets/gopalan-2006-sat-diameter-exponent/`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-2 — verified all `AUDIT.md` Pass-1 fixes)**
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_0609072.src` (`jsiam.tex`, Gopalan–Kolaitis–Maneva–Papadimitriou, *The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies*, `arXiv:cs/0609072v2` / *SIAM J. Comput.* **38**(6):2330–2366, 2009: §2 L348–374, L495–501, L636–668; §3 `lem:red` L831–884, `cor:red` L886–899, `lem:expr` L913–934, `lem:longpath` L1590–1640; §5 `\label{sec:disc}` L2237–2281, conjecture L2266–2267)
- **Secondary Source Verified (`PROOF.md` L85, L93):** `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (Schwerdtfeger, *Connectivity of Boolean Satisfiability*, `lem:l32` L1149–1202, `cor:c33` L1214–1230, `thm:se` L1555–1559, `lem:iso` L2593–2632, `lem:red` L2803–2830)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-6.md`, `#953` by `watch-6`)

---

## 1. Statement Faithfulness & Citation Verification

- `TARGET.md` L1–11 quotes `jsiam.tex` §5 (`\label{sec:disc}`, L2266–2267) verbatim; `PROOF.md` L1, L7, L13 accurately reference §5 and `Lemma \ref{lem:longpath}` (`jsiam.tex` §3 *"Hardness Results for $3$-CNF formulas"*, L1590–1640).
- Checked `tools/.arxiv_cache/eprint/1510.06700/diss.tex` directly against `PROOF.md` L85 and L93:
  - L85 accurately notes Schwerdtfeger's repeated-variable observation (`diss.tex` L1149–1160) and confirms $\psi_{2K}$ has no constants and distinct variables per clause (`Lemma 1`).
  - L93 accurately cites Corollary 2.4.5 (`\label{cor:c33}`, L1214–1230) and Theorem 2.4.8 (`\label{thm:se}`, L1555–1559) for $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$, and Lemma 3.1.5 (`\label{lem:red}`, L2803–2830) + $0$-/$1$-isolating gadgets (`\label{lem:iso}`, L2593–2632) for no-constants $\mathrm{CNF}(\mathcal{S})$ (with variable identifications allowed, explicitly excluding $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$).

---

## 2. Verification of `AUDIT.md` Fixes & Core Proof

- **Blocking Issue 1 (`PROOF.md` L64–76 & `verify.py` L144):** Removed the false *"inside the subspace where $z_{K-2} = 0$"* claim from L64 and `verify.py` L144 docstring, standardized the coordinate ordering $(\mathbf{x}_{1..2K-2}, x_{2K-1}, x_{2K};\, \mathbf{z}_{1..K-3}, z_{K-2})$ throughout L66–76, and explicitly noted in Step 4 (`L70`) that Group 3 remains satisfied while unwinding $z_{K-2},\dots,z_1$ because $(\mathbf{t}_{2K-2}, 1, 1) = (0^{2K-4}, 1, 1, 1, 1)$ avoids $(0, 1)$ on all pairs.
- **Blocking Issue 2 (`PROOF.md` L93):** Fixed Schwerdtfeger theorem numbers and scoped the no-constants lift strictly to $\mathrm{CNF}(\mathcal{S})$ (explicitly excluding $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$).
- **Main Proof (`Lemmas 1–3` & `§5`):** Sound.

---

## 3. Re-executed Script Outputs (`2026-11-29T22:28Z`)

- **Independent check (`targets/gopalan-2006-sat-diameter-exponent/notes/indep_check_check-1.py`):**
  - Output (`exit 0`, zero floats):
    ```text
    [indep] Lemma 1 (N_K=3K-2, m_K=7K-11, distinct vars, K=2..50) passed
    [indep] Lemmas 2 & 3 (exhaustive projection, connectivity, diam>=2^{K+1}-2 for K=2..5) passed
    [indep] Lemma 3 constructive paths (K=2..9, up to N=25 vars) passed
    [indep] Concrete faithful gadget reduction sanity check passed
    PASS
    ```
- **Target verifier (`targets/gopalan-2006-sat-diameter-exponent/verify.py`):**
  - AST check confirmed `0` float literals, `0` `float()` calls, and `0` true divisions (`/`).
  - Output (`exit 0`):
    ```text
    Suite 1 (Lemma 1 exact variable/clause counts & distinct variables for K=2..25): PASS
    Suite 2 (Lemma 2 & 3 exhaustive BFS K=2..5: projection soundness, connectivity, dist >= 2^{K+1}-2): PASS
    Suite 3 (Explicit inductive Lemma 3 witness paths for K=2..8, length >= 2^{K+1}-2): PASS
    Suite 4 (Exact R_NAE Corollary 3.3 translation K=2,3 globally connected & min_dist >= 2^{K+1}-2): PASS
    PASS
    ```
