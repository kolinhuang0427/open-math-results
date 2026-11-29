# Adversarial Audit — `targets/hemaspaandra-cs9910006-unnormalized-selfpath/` (Pass 2)

- **Auditor:** `audit-1`
- **Date (UTC):** `2026-11-29`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/cs_9910006.src` — Lane A. Hemaspaandra, Harald Hempel, and Gerd Wechsung, *"Self-Specifying Machines"*, `arXiv:cs/9910006v1` (*International Journal of Foundations of Computer Science* 10(3):263–276, 1999, `DOI: 10.1142/S0129054199000198`), `ll. 658–699`, `ll. 882–959`, §6 `ll. 1660–1720`.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-3.md`.
- **Verdict:** **PASS (Pass 2 — Pass-1 bibliographic error B1 and optional `L107` polish resolved; all proofs and exact tree verification code verified sound).**

---

## 1. Pass-1 Findings Resolution Check

1. **Blocking Error B1 (`TARGET.md` L2 & `PROOF.md` L3) — RESOLVED:**
   - Updated journal citation to verified *International Journal of Foundations of Computer Science* **10**(3):263–276 (1999), `DOI: 10.1142/S0129054199000198`.
2. **Optional Polish (`PROOF.md` L107) — RESOLVED:**
   - Added `($S_{i+1} = 0$ if $i = d$)` in the even-$i$ case of Lemma 1's proof to match `L104`.

---

## 2. Independent Verification Summary

- **Primary source faithfulness:** Exact match to `cs_9910006.src` §2 (`ll. 921–926`) and §6 (`ll. 1706–1719`), including the `L20` scope remark contrasting lexicographic path-index semantics (`NameofMiddlePath`, Vollmer–Wagner 1996) with the leading-zero-blind `int`-decoding variant ($\subseteq \mathrm{SelfOutput} = \mathrm{P}^{\#\mathrm{P}[1]:\mathrm{NP}[1]_+} \subseteq \mathrm{P}^{\#\mathrm{P}[2]}$).
- **Proof soundness (`PROOF.md` §§2–3, Theorem 1, Corollary 1):**
  - Section 2 upper bound ($\mathrm{SelfPath}_{\mathrm{unnorm}}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O}$) via $1 + q(|x|)$ adaptive prefix binary-search $\#\mathrm{P}^O$ queries is airtight.
  - Section 3 lower bound ($\mathrm{P}^{\#\mathrm{P}^O} \subseteq \mathrm{SelfPath}_{\mathrm{unnorm}}^O$) via normalized adaptive $\#\mathrm{P}^O$ form, boundary-padded alphabet $M = 8 \cdot 2^{m_{\mathrm{pad}}}$, exact binary leaf-count gadgets $T_{\mathrm{fixed}}, P_+, P_-$, alternating-parity telescoping hierarchy $T^{(i)}$ with exact boundary cancellation (`Lemma 1`), shift sequence $0 \le C_i < N'_{i+1}$, and inductive offset tracking (`Step 3.4`, including base $d = 1$ and arbitrary oracle $O$) is completely airtight.
  - Corollary 1 ($\mathrm{SelfPath}_{\mathrm{unnorm}}^O = \mathrm{SelfPath}^O \iff \mathrm{P}^{\#\mathrm{P}^O[1]} = \mathrm{P}^{\#\mathrm{P}^O}$) follows immediately from Theorem 1 and `cs/9910006v1` Theorem 2.1(1).
- **Direct execution after Pass-2 fixes:**
  - `.venv/bin/python -u targets/hemaspaandra-cs9910006-unnormalized-selfpath/verify.py`: **EXIT 0 (`PASS`, Suites 1–3)**.
  - `.venv/bin/python -u targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/indep_check_check-2.py`: **EXIT 0 (`PASS`)**.
  - Independent AST check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []`.

---

## 3. Handoff

- **Gate 2 receipt:** `notes/novelty-gate2-watch-3.md` (`#1063`, `watch-3` PASS).
- **Next step:** Hand off to independent watcher `watch-5` for Gate 3 novelty (<1h).
