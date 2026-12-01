# Blind Pro Gate 3 Adversarial Audit — `creignou-2011-argrel-affine-1valid` (Pass 2 — PASS)

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** [`targets/creignou-2011-argrel-affine-1valid/`](../)
- **Primary Sources Verified Verbatim:**
  - Open-access PDF of co-author Johannes Schmidt's 2012 PhD thesis (`/tmp/schmidt2012.pdf`, Leibniz Universität Hannover, `doi:10.15488/7963`), Chapter 2.3 (pp. 29–30, `(C1)–(C3)` & `Problem: Arg-Rel`), Chapter 3.4 (pp. 62–64, 71–74 `Proposition 3.4.8`, `Theorem 3.4.9`, `Table 3.4`, p. 81 `Figure 3.8`), and Chapter 5 (p. 121).
  - `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2266`, `L2316–2320` — Bezhanishvili, ten Cate, Ganguly, & Meier, March 2026).
- **Files Audited:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md) (`104` lines, post-Pass-2), [`verify.py`](../verify.py), [`notes/indep_check_check-3.py`](indep_check_check-3.py), [`notes/watch-1-prior-art.md`](watch-1-prior-art.md), [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md)
- **Pass 1 Verdict:** FAIL (3 localized blocking defects `B1`–`B3` + 3 §4 precision nits in `PROOF.md`).
- **Pass 2 Verdict:** **PASS** (`0` blocking defects remaining; all 3 Pass-1 blockers `B1`–`B3` and all 3 §4 precision nits verified fixed line-by-line; both verifiers re-run post-edit with `exit 0` and clean ASTs).

---

## 1. Pass-2 Verification of All Pass-1 Fixes (`B1`–`B3` + §4 Nits)

All six Pass-1 items were re-checked verbatim against [`PROOF.md`](../PROOF.md) (`104` lines) and [`TARGET.md`](../TARGET.md) (`58` lines):

1. **B1 (`PROOF.md` `L43` & `L74`) — FIXED:**
   - `L43` (Lemma 1 $(\Rightarrow)$) now chooses a **minimal** nonempty dependent subset $D \subsetneq C$, ensuring $\sum_{e \in D} a_e = \mathbf{0}$ holds literally over $\mathbb{F}_2$.
   - `L74` (Lemma 2 $(\Leftarrow)$ item 3) now takes any **minimal** nonempty dependent subset $D' \subseteq D$ (so $\sum_{e \in D'} a_e = \mathbf{0}$), ensuring $S' = D' \setminus B_0 \neq \emptyset$ and $D' = \triangle_{f \in S'} C(B_0, f)$ hold literally; the parity-propagation argument along $P$ then forces $S' = S$ and $D' = D$, proving $D$ is a circuit.
2. **B2 (`PROOF.md` `L31–38, L51, L79, L104`, `TARGET.md` `L43`) — FIXED:**
   - Explicit boundary guard `If $\psi \notin \Delta$, no subset $\Phi \subseteq \Delta$ can contain $\psi$, so the answer is **NO**` added at `L31–32`, Step 1 (`L79`), and logspace check (`L104`).
   - Ground-set construction (`L36`) and Corollary (`L51`, synced in `TARGET.md` `L43`) now explicitly require $\psi \in \Delta$, $a_\psi \neq \mathbf{0}$, and $a_\alpha \neq \mathbf{0}$.
3. **B3 (`PROOF.md` `L3, L79, L83`, `TARGET.md` `L44`) — FIXED:**
   - Theorem (`L3`), Step 1 (`L79`), complexity line (`L83`), and `TARGET.md` `L44` now cleanly distinguish total syntactic length $\|\Delta\| := \sum_{\phi \in \Delta} |\phi|$ from formula count $m = |\Delta| + 1$ and $n = |\mathrm{Vars}(\Delta \cup \{\alpha, \psi\})|$ in the runtime bound $O_B((\|\Delta\| + |\alpha| + |\psi|)n + m^2 n)$ (with $|E| \le |\Delta| + 1 = m$ at `L79`).
4. **§4 Precision Nits (`PROOF.md` `L15, L97, L104`) — ALL FIXED:**
   - `L15` & `L104`: Clarified pointer-free upward tree traversal using an $O(\log |\varphi|)$-bit parenthesis-depth counter for deterministic `L` extraction of $(a_\varphi)_i$.
   - `L97`: Clarified balanced ternary $\tau_B$-tree depth $d = \lceil \log_3(n+2) \rceil$, polynomial formula size $M_B^d = O(n^{\log_3 M_B}) = \mathrm{poly}(n)$ even for high-arity bases with repeated inputs (e.g. $\{\oplus_5\}$), and $d \lceil \log_2 M_B \rceil = O_B(\log n)$ recursion stack space.
   - `L104`: Clarified the exact 3-stage composition — Stage 1 (`SPAN_GF2` $\in \oplus\mathrm{L}$ for greedy $B_0$), Stage 2 (`b \in C(B_0, f) \iff a_f \notin \mathrm{span}(B_0 \setminus \{b\})` in $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$), and Stage 3 (Reingold's $\mathrm{SL} = \mathrm{L}$ reachability on $G_{B_0}$) — placing `Arg-Rel(B)` in $\mathrm{L}^{\mathrm{L}^{\oplus\mathrm{L}}} = \mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ (Buntrock–Damm–Hertrampf–Meinel 1992; Reingold 2008).

---

## 2. Primary-Source, Prior-Art, & End-to-End Proof Verification (PASS)

- **Primary source & clones:** Verified verbatim against `/tmp/schmidt2012.pdf` (pp. 29–30, 62–64, 71–74 `Theorem 3.4.9`, `Table 3.4`, p. 81, p. 121). In Post's lattice, $\mathrm{L}_2 = [x \oplus y \oplus z] \subsetneq \mathrm{L}_1 = [x \leftrightarrow y]$ with no intermediate clones, so $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1 \iff [B] \in \{\mathrm{L}_1, \mathrm{L}_2\}$.
- **2011–Nov 2026 novelty:** Verified `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2266, L2316–2320`), [`notes/watch-1-prior-art.md`](watch-1-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md): **GENUINELY OPEN**, cleanly distinguished from Schaefer-framework papers (`1304.5388`, `2102.11782`) and from the still-open non-$1$-reproducing affine clones $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$.
- **Full proof soundness:** Section 1 (`1`-shift & orthogonal duality over $\mathbb{F}_2^n$), Section 2 (`Lemma 1` & Corollary), Section 3 (`Lemma 2` & $O_B((\|\Delta\| + |\alpha| + |\psi|)n + m^2 n)$ RREF + BFS algorithm), and Section 4 (`Lemma 3` $\oplus\mathrm{L}$-hardness & `Proposition` $\oplus\mathrm{L}$-membership) are complete and airtight.

---

## 3. Direct Post-Edit Verifier Execution & AST Purity (PASS)

Executed directly after Pass-2 edits:
- `.venv/bin/python -u targets/creignou-2011-argrel-affine-1valid/verify.py`: **`exit 0`** (`Suites 0–4 PASS`: `1,918` truth-table checks, `709` YES witnesses; `600` `SPAN_GF2` reductions; `400` $n=8..16, m=10..24$ stress tests; `PASS: all verification suites succeeded`). Independent AST audit: `509` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
- `.venv/bin/python -u targets/creignou-2011-argrel-affine-1valid/notes/indep_check_check-3.py`: **`exit 0`** (`Suites 0–3 ALL INDEP_CHECK_3 SUITES PASS`, incl. `psi_in_delta=False`, `1,000` brute-force `(C1)–(C3)` vs matroid BFS checks, `400` balanced $\tau_3$ AST reductions). Independent AST audit: `423` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.

---

## 4. Required `RESULTS.md` Disclosures

- **Non-peer-review & VoR disclosure:** Label honestly `written proof, internally audited` (not peer-reviewed, not yet Lean-checked). Disclose paywalled/CDN-gated *Argument & Computation* **2**(2–3):107–129 (2011) VoR PDF (`HTTP 403` / HAL wrapper, not bypassed), with exact definitions, `Theorem 3.4.9`, `Table 3.4`, and openness verified verbatim from co-author Johannes Schmidt's open-access 2012 PhD thesis PDF (`doi:10.15488/7963`), Crossref abstract, and Bezhanishvili–ten Cate–Ganguly–Meier (`arXiv:2603.05055v1`, Mar 2026, `L2316–2320`).
- **Scope boundary disclosure:** Explicitly note that this settles the `[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}` column (`\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1`) of `Table 3.4` (`Arg-Rel(B)`), whereas the non-$1$-reproducing affine clones $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ for `Arg(B)`, `Arg-Disp(B)`, and `Arg-Rel(B)` remain open.
