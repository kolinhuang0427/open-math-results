# Independent Check Report (`check-3`) — `targets/maletti-2011-optimal-hyper-minimization/`

- **Target:** [`TARGET.md`](../TARGET.md) (Maletti–Quernheim, *Optimal Hyper-Minimization*, `arXiv:1104.3007v1` / *IJFCS* **22**(8):1877–1891, 2011, `doi:10.1142/S0129054111009094`)
- **Proof Audited:** [`PROOF.md`](../PROOF.md) (`92` lines)
- **Target Verifier:** [`verify.py`](../verify.py) (`639` lines)
- **Independent Verifier:** [`notes/indep_check_check-3.py`](indep_check_check-3.py) (`356` lines, pure stdlib integer Python, `0` floats / `0` `/` / `0` `random`)
- **Verdict:** **PASS** (`0` blocking defects; 2 minor non-blocking clarity nits noted below; `watch-1` / `watch-6` Gate 2 receipts pending/parallel)

---

## 1. Primary-Source Statement Faithfulness: PASS

Directly inspected `tools/.arxiv_cache/eprint/1104.3007/hyper.tex` (`L130–268`, `L325–360`, `L585–640`, `L780–915`):
- Verbatim open problem quote (`hyper.tex L141–144`), hyper-minimal / hyper-optimal definitions (`L235–249`, `L339–342`), `Theorem~\ref{thm:Struc}` (`L254–268`), `Lemma~\ref{lm:Part}` (`L613–621`), `Lemma~\ref{lm:Trans}` (`L794–825`), `Algorithm~\ref{alg:OptMerge}` (`L847–886`), and `Corollary~\ref{cor:Main}` (`L911–915`, $O(mn)$ time) match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- Conditional SETH / OVC formulation in the $O(\log n)$-bit word-RAM model over $\Sigma = \{0,1\}$ (`m = 2n`), for both outputting a hyper-optimal DFA $N$ and outputting only the scalar minimum error count $e^*(M)$, is exact.

## 2. Mathematical Soundness Verification: PASS

1. **Sentinel lift & collision-freedom (`Step 1`, `PROOF.md L19–30`):**
   - Verified $\langle a_i', b_j' \rangle = \langle a_i, b_j \rangle$, $\langle a_i', b^* \rangle = 1$, $\mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) = d' - |a_i'| + 2\langle a_i', b_j' \rangle \le d' + |a_i'| \le 2d' = D$, and guaranteed bit-$d'$ separation ($\tilde{a}_i[d'] = 0 \neq 1 = \tilde{b}_j[d']$), preventing $1^d$ vs $0^d$ collision.
2. **Binary DFA $M$ & structural invariants (`Steps 2–3`, `Lemmas 1–3`, `PROOF.md L34–78`):**
   - Reachability of all raw states, Hopcroft $O(Nd \log(Nd))$ minimization to $M_{\min}$, kernel/preamble separation (`Lemma 1`, handling duplicate $\tilde{a}_i$ via shared $[s(v)] \in \Pre(M_{\min})$ with $w_{[s(v)]} = |\{i : \tilde{a}_i = v\}|$), and pairwise non-almost-equivalence on $\{[q_0]\} \cup T \cup \{[r_j]\}$ and vs $\Ker(M_{\min})$ (`Lemma 2`) all hold.
   - *(Tiny non-blocking clarity nit at `PROOF.md L71`: separating $[q_0]$ from $\top$ cites a single string `1 0 1 0^{D+5}`; almost-equivalence requires infinitely many witnesses, e.g. $\{1 0^{tN'+1} 1 0^{D+5} : t \ge 0\}$, or congruence from $[q_0] \xrightarrow{1} [r_0] \not\sim [\top]$. Also at `L29`, mentioning $\langle a_i', b_j' \rangle \le |a_i'|$ justifies $\le D$ immediately.)*
   - Margin separation (`Lemma 3`): $K_{[s(\tilde{a}_i)]}$ contains all $[s(\tilde{b}_j)]$ with $E = \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) \le D$, while every $q \in K \setminus \{[s(\tilde{b}_j)]\}$ has $E \ge W = D + 1 > D$.
3. **Optimality transfer & runtime (`Section 4`, `PROOF.md L82–92`):**
   - Since every $[v_\pi]$ ($|\pi| \le h$) and $[q_0]$ forms a singleton block in $P_\sim$ with $w_{[p_i]} = 1$ (and $[s(\tilde{a}_i)] \notin P_\sim$), `Lemma~\ref{lm:Part}` + `Theorem~\ref{thm:Struc}` + `Lemma~\ref{lm:Trans}` yield both optimal DFA readout (`O(d)` incremental walk along `00 0^t 1` per `i`, `O(Nd)` total) and exact scalar error gap $e^*(M_{\min}) = S_0 + 2N'$ (NO-OV) vs $\le S_0 + 2N' - 2$ (YES-OV). Word size $O(\log N)$ and $O(Nd \log(Nd))$ preprocessing give $\Omega(n^{2-o(1)})$ under OVC / SETH.

## 3. Computational & AST Verification

- `.venv/bin/python -u targets/maletti-2011-optimal-hyper-minimization/notes/indep_check_check-3.py`:
  - **Exit `0`**, printed `INDEP_CHECK_3_MALETTI_2011_PASS` (`0.65s` real / `0.40s` user, max RSS `30,621,696` bytes ~`29.2 MiB`, AST clean `0` floats/`/`/`random`).
  - Exhaustively checked Step 1 algebraic identity & collision-freedom for $d = 1..5$, and independently verified DFA minimization, $\Ker/\Pre$, $w_{[v_\pi]}=1$, exact product-DAG almost-equivalence $\sim$ & $E_{p,q}$, Lemmas 1–3, $P_\sim$, $e^*$, and `00 0^t 1` recovery across 6 OV instances (including $1^d$ vs $0^d$ collision, duplicates, and $N=3, 4$).
- `.venv/bin/python -u targets/maletti-2011-optimal-hyper-minimization/verify.py`:
  - **Exit `0`**, printed `ALL VERIFICATION SUITES PASS` (`0.77s` real / `0.50s` user, max RSS `29,835,264` bytes ~`28.5 MiB`, Suites `0–4` incl. `4^4 = 256` brute-force hyper-optimality, AST clean `0` floats/`/`/`random`).
