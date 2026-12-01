# Gate 1 + Gate 2 Independent Check (`check-2`): `targets/maletti-2011-optimal-hyper-minimization/`

**Verdict: PASS** (`0` blocking defects)

---

## 1. Gate 1 Verification (Target Fidelity & Local Novelty Tools)

- **Primary Source (`tools/.arxiv_cache/eprint/1104.3007/hyper.tex`):**
  - Verbatim match to `L141–144` (*"$O(n \log n)$"* open problem), `L236–268` (`Theorem \ref{thm:Struc}`), `L339–342` (hyper-optimality definition), `L408–428` (`E_{q,p}` metric), `L585–621` (`Lemma \ref{lm:Part}`), `L794–886` (`Lemma \ref{lm:Trans}` & `Algorithm \ref{alg:OptMerge}`), and `Corollary \ref{cor:Main}` (`L911–915`).
- **Local Novelty Tools:**
  - `.venv/bin/python tools/novelty_grep.py "1104.3007" "hyper-minimization" "maletti" "optimal-hyper"` -> only `briquel-0902.2300-partial-permanent-many-one` citing `1104.3007` (no prior resolution).
  - `.venv/bin/python tools/isitsolved_watch.py query "1104.3007"` -> `counts={}` (`exit 0`).

---

## 2. Gate 2 Proof Audit (`PROOF.md` `L1–92`)

Line-by-line review confirmed soundness of Theorem 1, Step 1, Step 2, Lemmas 1–3, Section 4, and word-RAM complexity:
- **Step 1 (`L17–30`):** Collision-free sentinel padding $a_i' = (a_i, 1, 0)$, $b_j' = (b_j, 0, 1)$, $b^* = (0^d, 1, 1)$ and lift $\tilde{a}_i = (a_i', 0^{d'})$, $\tilde{b}_j = (\overline{b_j'}, 1^{|b_j'|} 0^{d' - |b_j'|})$ satisfy $\mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) = d' - |a_i'| + 2\langle a_i', b_j'\rangle \le D$ and $\tilde{a}_i[d'] = 0 \neq 1 = \tilde{b}_j[d']$ even when $a_i = 1^d, b_j = 0^d$.
- **Step 2 & Lemmas 1–3 (`L32–78`):** Every state in $M$ is reachable from $q_0$; Hopcroft minimization preserves `[q_0]`, all tree nodes `[v_\pi]`, and all cycle states `[r_j]` pairwise non-almost-equivalent with $w_{[p_i]} = 1$ and $K_{[q_0]} = \emptyset$; `K = {[s(\tilde{b}_j)]} \cup \dots` separates `s(\tilde{b}_j)` ($\le D$ errors) from all other kernel states ($\ge W = D+1$ errors).
  - *Minor non-blocking clarity nit (`PROOF.md L70`):* Writes *"Every $v_\pi$ has infinite $0^+$-part (since $0^{h-|\pi|}1$ reaches $r_m$), separating it from all finite-language states and $u_0$"*. For leaves $|\pi| = h$ ($v_\pi = p_i$), $0^{h - |\pi|} 1 = 1$ has no leading $0$ and $L(p_i) \cap 0\Sigma^* = 0 L(s(\tilde{a}_i))$ is finite; $p_i$ is instead separated from finite states and $u_0$ via $1 \to r_i \not\sim \top \leftarrow 1 \leftarrow u_0$.
- **Section 4 (`L82–92`):** Both full optimal-DFA partner readout (`0 bin_h(i) 0 00 0^t 1`) and scalar $e^*(M_{\min}) = S_0 + 2 \sum_i \min_j \langle a_i', b_j' \rangle$ give $\Omega(n^{2-o(1)})$ lower bounds in $O(\log n)$-bit word-RAM under OVC/SETH.

---

## 3. Computational & AST Verification

1. **Independent From-Scratch Script (`notes/indep_check_check-2.py`, written and run before inspecting `verify.py`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/maletti-2011-optimal-hyper-minimization/notes/indep_check_check-2.py`
   - Result: `exit 0` (`0.71s` real, `27,000,832` bytes = `27.0 MB` max RSS)
   - Output:
     - `[1/4] PASS (all adversarial cases including 1^d vs 0^d)`
     - `[2/4] PASS (all Hopcroft minimizations, Lemmas 1-3, OptMerge & b_j recovery)`
     - `[3/4] PASS (exact empirical |L(M) ^ L(N)| = 5 == e_opt on all 32,767 strings len<=14)`
     - `[4/4] PASS (N=5/Np=8, d=4 Hopcroft + OptMerge exact match)`
     - `ALL INDEPENDENT CHECKS PASSED`
   - AST Check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.

2. **Target `verify.py` (`L1–639`):**
   - Command: `.venv/bin/python -u targets/maletti-2011-optimal-hyper-minimization/verify.py` (and `/usr/bin/time -l`)
   - Result: `exit 0` (`0.76s` real, `30,867,456` bytes = `30.9 MB` max RSS)
   - Output: `[Suite 0]`..`[Suite 4]` (`9` end-to-end cases + `4^4 = 256` brute-force optimality `e_opt=5 == best_bf=5`), `ALL VERIFICATION SUITES PASS`.
   - AST Check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
