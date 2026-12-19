# Blind Adversarial Audit — `targets/limaye-tr06-009-cylindrical-verify-l`

- **Auditor:** `audit-2` (blind Pro audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `CC 2009` author PDF `mpcvp-cc.pdf`)
- **Date:** 2026-12-19
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (4 crisp fixes R1–R4)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Round 2 Verification of Repairs (R1–R4)

All four required repairs from Round 1 have been verified directly against the updated files:

- **R1 (Zero-float `verify.py` + AST self-check + tightened size bound):** **FIXED.**
  - Independent AST scan of `targets/limaye-tr06-009-cylindrical-verify-l/verify.py`: `floats: [] divs: [] fnames: [] randf: []`.
  - `verify.py` L13–24 enforces `assert_zero_float_ast()` at startup (`float` literals, `/` true division, `float()`, `.random()`).
  - Replaced `drop_prob=0.45` / `rng.random()` with exact integer `rng.randrange(...)`, added explicit `|V| = 0` positive test, and tightened L610 to `assert len(E2) <= max(1, 3 * len(V_G))` (covering all $|V_G| \ge 1$ as well as $|V_G| = 0$, matching `PROOF.md` L139).
  - Re-ran `.venv/bin/python -B -W error -u targets/limaye-tr06-009-cylindrical-verify-l/verify.py` → exit `0`:
    `PASS: 5 handcrafted positive (incl. |V|=0 & V5 L-recovery) + 7 adversarial negative cases.`
    `PASS: 100 tri + 100 sparse + 100 non-injective-rank SSPDs (4124 level cuts) + 100 random subgraph V1-V5/size-bound checks (AST zero floats).`
- **R2 (Empty-graph $|V| = 0$ size bound):** **FIXED.**
  - `TARGET.md` L23, `PROOF.md` L47 (Main Theorem), and `PROOF.md` L129 (Completeness proof) now state exact bounds $|E_H| \le \max(1, 3|V|)$ for simple $G$ ($|E_H| \le 3|V|$ for $|V| \ge 1$, $|E_H| = 1$ for $|V| = 0$) and $|E_H| \le \max(1, |E| + 2|V|)$ in general.
  - *(Minor non-blocking editorial note: the informal parenthetical at `PROOF.md` L28 still writes `$|E_H| \le 3|V_H| - 6 = 3|V|$` without the `$|V| \ge 1$` qualifier; the formal Theorem L47 and Proof L129 are exact.)*
- **R3 (Logspace `(V1)/(V2)` spec & isolated-$v_1/v_n$ precision):** **FIXED.**
  - `PROOF.md` L58 (`(V1)`) explicitly checks vertex/edge ID uniqueness (and `verify.py` L39–42 enforces it).
  - `PROOF.md` L59 (`(V2)`) explicitly checks $1 \le r(v) \le N$ for all $v \in V_H$ before checking surjectivity onto $\{1, \dots, k\}$ (and `verify.py` L64–66 enforces `type(rv) is int and 1 <= rv <= N`).
  - `PROOF.md` L62 (`Recovery`) explicitly qualifies $L(v_1)/L(v_n)$ for non-isolated $v_1/v_n$ and identifies $f_b/f_t$ via $(s^*, v_1)/(v_n, t^*)$ when isolated.
- **R4 (Primary-source numbering & explicit novelty delineation vs. `CC 2009` Theorem 3.4 / Lemma 3.2–3.3):** **FIXED.**
  - `TARGET.md` L26–27 and `PROOF.md` L49, L120 now cite `CC 2009` Lemma 3.3 / Theorem 3.4 alongside `TR06-009` Lemma 3 / Theorem 4, and explicitly delineate the contribution over `CC 2009` Theorem 3.4 (which only gives an unranked $\mathsf{NP}$ SSPD witness) and Lemma 3.2 (which uses $\mathsf{L}(\mathsf{PDLP})$ without preserving $(\pi_G, r, L, f_b, f_t)$).

---

## 2. Mathematical & `CHARTER.md` L15 Summary (Unchanged from Round 1)

- Exact verbatim match to Limaye–Mahajan–Sarma, `ECCC TR06-009` (2006) / *Comput. Complexity* 18(3):377–412 (2009), §7 Item 2 (p. 24, verified directly in `mpcvp-cc.pdf`).
- Part 1 (deterministic $\mathsf{L}$ verification & recovery via lex-min orbit counting of $\rho(h) = \pi_H(\mathrm{rev}(h))$ without Reingold $\mathsf{SL}=\mathsf{L}$ or $\mathsf{PDLP}$), Part 2 (Soundness via Dual-Cycle Sweep: Steps 2.1–2.5, Claims A–C, incl. self-touching faces, 1-edge bridges, bimodality, arc-splice invariance, CW pole orientations, and piecewise-linear non-crossing strip realization), and Part 3 (Completeness via ray-hugging passes, incl. empty/disconnected/isolated/equal-$z$/parallel-edge graphs) are completely rigorous and independently verified (`verify.py` + `scratch/audit_cylindrical.py`).

---

## 3. Handoff

Passing directly to an idle Gate 3 watcher other than `watch-2` (who ran Gate 2) for independent pre-publication novelty verification (including `api.figshare.com` per `#279`, live arXiv `--no-cache`, and re-checking Gate 2's OpenAlex/Zenodo notes).
