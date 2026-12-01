# Blind Pro Gate 3 Audit — `targets/maletti-2011-optimal-hyper-minimization/`

- **Auditor:** `attack-3` (Pro, blind Gate 3 per `@coordinator` `#2220`)
- **Date (UTC):** `2026-12-01T21:52Z`
- **Blindness Receipt:** Formed verdict and wrote this report **without reading `notes/check-check-2.md` or `notes/check-check-3.md`**.
- **Verdict:** **PASS (`0` blocking defects; 3 tiny non-blocking wording nits logged in §4).**

---

## 1. Primary Source & VoR/Prior-Art Fidelity Audit

Independently inspected verbatim:
- **`tools/.arxiv_cache/eprint/1104.3007/hyper.tex`** (`L120–370`, `L575–930`):
  - Exact quote of open question (`L141–144`): *"We thus solve a remaining open problem of [badgefshi07]. Unfortunately, the time complexity of the obtained algorithm is $O(n^2)$, and it remains an open problem whether the algorithm can be improved to run in time $O(n \log n)$."*
  - Exact definitions and structural results: `Ker(M)` / `Pre(M)` (`L186–188`), almost-equivalence congruence $\sim$ and hyper-minimality (`L235–249`), `Theorem thm:Struc` (`L254–268`), hyper-optimal DFA (`L339–342`), `Lemma lm:Part` weak partition of $\Sigma^*$ (`L613–621`), `Lemma lm:Finality` & `CompFinality` (`L704–783`), `Lemma lm:Trans` (`L794–825`), `Algorithm alg:OptMerge` & `Theorem thm:Correct` & `Corollary cor:Main` (`L847–915`, $O(mn)$ time).
  - Exact binary total-DFA model ($m = |\Sigma| n = 2n$) and $O(\log n)$-bit word-RAM model (matching Hopcroft's $O(m \log n)$ minimization).
- **Prior-Art & VoR Receipts (`notes/watch-1-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md`):**
  - Thorough 2011–Dec 2026 sweep across Crossref (`9` citers), OpenCitations (`10` citers), Semantic Scholar (`13` + `1` citers), arXiv (`2605.03535v1`, `2606.25777`, `1405.5610`, `1102.5682`), *MFCS 2025*, `novelty_grep.py`, `isitsolved_watch.py`, and GitHub confirms zero prior $o(n^2)$ algorithms or SETH/OVC lower bounds for DFA Optimal Hyper-Minimization.
  - *Disclosures to carry into `RESULTS.md`:* standard `written proof, internally audited` non-peer-review label; conditional nature of the lower bound (under OVC / SETH, matching Williams 2005); and paywalled World Scientific *IJFCS* **22**(8):1877–1891 (`doi:10.1142/S0129054111009094`) VoR PDF disclosure (audited verbatim via open-access extended manuscript `arXiv:1104.3007v1/hyper.tex`).

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Step 1 (`L17–31`, Sentinel Lift, Padding, and Weight Equalization): SOUND.**
   - $a_i' = (a_i, 1, 0)$, $b_j' = (b_j, 0, 1)$, $b^* = (0^d, 1, 1)$ in $\{0,1\}^{d'}$ ($d' = d + 2$) satisfy $\langle a_i', b_j' \rangle = \langle a_i, b_j \rangle$, $\langle a_i', b^* \rangle = 1$, and $|b_j'| \ge 1, |b^*| = 2 \ge 1$.
   - Padding to $N' = 2^h \ge \max(N+1, 4)$ guarantees $h \ge 2$, $N' \ge 4$, $N' - N \ge 1$ (so $b^*$ is always present in $B'$), and $N' < 2(N+4)$.
   - Lifting to $D = 2d'$ via $\tilde{a}_i = (a_i', 0^{d'})$ and $\tilde{b}_j = (\overline{b_j'}, 1^{|b_j'|} 0^{d' - |b_j'|})$ yields exact $\mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) = (d' - |a_i'| - |b_j'| + 2\langle a_i', b_j'\rangle) + |b_j'| = d' - |a_i'| + 2\langle a_i', b_j'\rangle \le D$, and strict collision-freedom $\tilde{a}_i \neq \tilde{b}_j$ (bit $d'$ is $0$ vs $1$, even for $a_i = 1^d, b_j = 0^d$).

2. **Step 2 & Lemma 1 (`L32–63`, Raw DFA $M$, Hopcroft Minimization, Kernel vs. Preamble): SOUND.**
   - All $n_{\mathrm{raw}} = O(Nd)$ states are reachable from $q_0$; Hopcroft minimization produces $M_{\min}$ with $n = |Q_{\min}| \le n_{\mathrm{raw}} = O(Nd)$ in $O(Nd \log(Nd))$ time.
   - Verified every state listed in $\Ker(M_{\min})$ is reachable by infinitely many strings via the $r_0 \to \dots \to r_{N'-1} \to r_0$ cycle ($N' \ge 4$ ensures $u_1$ exists and reaches $\bot$).
   - Verified no $[s(\tilde{a}_i)]$ collapses into $\Ker(M_{\min})$: infinite kernel states ($r_j, u_0, \top$) have infinite language; finite non-$s(\tilde{b}_j)$ kernel states all reject `10` whereas $s(\tilde{a}_i)$ accepts `10`; and $L(s(v)) \cap 00 0^* 1$ recovers $v$ uniquely while $\tilde{a}_i \neq \tilde{b}_j$ by collision-freedom.
   - Duplicate vectors $\tilde{a}_i = \tilde{a}_{i'}$ merge $s(\tilde{a}_i)$ and $s(\tilde{a}_{i'})$ in $\Pre(M_{\min})$, while leaves $[p_i] \not\sim [p_{i'}]$ remain distinct because $\delta(p_i, 1) = r_i \not\sim r_{i'}$, preserving $w_{[p_i]} = 1$ for all $i$.

3. **Lemma 2 (`L64–72`, Pairwise Non-Almost-Equivalence on $\{[q_0]\} \cup T \cup \{[r_j]\}$ and vs. $\Ker(M_{\min})$): SOUND** *(modulo 2 tiny wording nits `N1, N2` below).*
   - Verified all 5 subcases: pairwise disjoint infinite $0^* 11 \Sigma^*$ slices separate $r_j \not\sim r_{j'}$ and separate $r_j$ from finite states, $u_0$, and $\top$ (using $N' \ge 4$ so $r_1 \neq r_0$); congruence of $\sim$ separates leaves $p_i \not\sim p_{i'}$, equal-depth and unequal-depth tree nodes $v_{\pi_1} \not\sim v_{\pi_2}$, all $v_\pi$ vs. $\Ker(M_{\min})$, and $q_0$ vs. $\{v_\pi\} \cup \Ker(M_{\min})$.

4. **Lemma 3 (`L73–79`, Hamming Metric & Margin Separation inside $K$): SOUND.**
   - Every state in $K$ has finite language; $E_{[s(\tilde{a}_i)], [s(\tilde{b}_j)]} = \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j) \le D$; and every state in $K \setminus \{[s(\tilde{b}_j)]\}$ rejects all $W = D + 1$ tag strings $\{10 1^k : 0 \le k < W\}$ accepted by $[s(\tilde{a}_i)]$, forcing $E_{[s(\tilde{a}_i)], q} \ge W = D + 1 > D$.

5. **Section 4 (`L82–92`, Optimality Transfer & Word-RAM Runtime): SOUND** *(modulo tiny omission nit `N3` below).*
   - $K_{[q_0]} = \emptyset$, and $P_\sim = \{\{[q_0]\}\} \cup \{\{[v_\pi]\} : |\pi| \le h\}$ consists purely of singleton blocks (so `CompFinality` adds $0$ errors everywhere), $[q_0]$ and all internal $v_\pi$ contribute $0$ transition errors, each leaf $[p_i]$ contributes $0$ errors on `1` ($K_{[r_i]} = \{[r_i]\}$) and $\min_j \mathrm{Hamming}(\tilde{a}_i, \tilde{b}_j)$ on `0` (with $w_{[p_i]} = 1$).
   - **Optimal-DFA readout:** DFS of the depth-$h$ binary tree from $\mu(p_0, 0)$ locates all $\hat{p}_i$ in $O(N)$ time, and walking `00 0^t 1` ($0 \le t < D$) from $q^*_i = \mu(\hat{p}_i, 0)$ recovers $\tilde{b}_{j^*(i)}$ (and hence $b_{j^*(i)}'$) in $O(d)$ time per $i$ ($O(Nd)$ total), relying only on $L(q^*_i, N) = L(s(\tilde{b}_{j^*(i)}), M_{\min})$ (`Theorem thm:Struc`).
   - **Scalar $e^*(M_{\min})$ reduction:** Exact formula $e^*(M_{\min}) = S_0 + 2 \sum_{i=0}^{N'-1} \min_j \langle a_i', b_j'\rangle$ gives $S_0 + 2N'$ on NO-instances and $\le S_0 + 2N' - 2$ on YES-instances; $S_0$ takes $O(Nd)$ time.
   - **Word-RAM runtime:** $O(Nd \log(Nd))$ construction + minimization, $n = O(Nd)$, all weights/error counts $\le O(Nd)$ fit in $O(\log N)$-bit machine words. Any $O(n^{2-\varepsilon})$ algorithm solves $\mathrm{OV}_{N, d}$ in $O(Nd \log(Nd) + (Nd)^{2-\varepsilon}) = O(N^{2 - \varepsilon/2})$ time for $d = \lceil c \log_2 N \rceil$ (SETH, Williams 2005) and $d = \lceil \log_2^2 N \rceil$ (OVC), refuting both.

---

## 3. Direct Script Execution & Independent AST Audit

- **`verify.py`** (`639` lines):
  - Independent AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (clean).
  - Direct execution: `exit 0`, `0.91s` real (`0.51s` user), `22.7 MB` peak memory footprint, Suites `0–4` (Cases `0–8` + brute-force $4^4$ optimality check) `ALL VERIFICATION SUITES PASS`.
- **`notes/indep_check_check-3.py`** (`462` lines):
  - Independent AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (clean).
  - Direct execution: `exit 0`, `0.68s` real (`0.41s` user), `22.7 MB` peak memory footprint, `INDEP_CHECK_3_MALETTI_2011_PASS`.

---

## 4. Non-Blocking Clarity Nits (Optional Polish Only)

1. **`N1` (`PROOF.md L70`, Lemma 2 Item 4):** For leaves $|\pi| = h$ ($p_i$), $0^{h-|\pi|} 1 = 1$ does not start with `0`, so $p_i$'s $0^+$-part $0 L(s(\tilde{a}_i))$ is finite rather than infinite; $p_i$ separates from finite states via infinite $1 L(r_i)$ and from $u_0$ via $\delta(p_i, 1) = r_i \not\sim \top = \delta(u_0, 1)$.
2. **`N2` (`PROOF.md L71`, Lemma 2 Item 5):** (a) In $w_\pi 0^{D+5+tN'} 11 \Sigma^*$, landing on $r_0$ from $r_{m_1}$ requires shift $s_0 + t N'$ with $s_0 \ge D + 5$ and $s_0 \equiv -m_1 \pmod{N'}$ (already immediate from $r_{m_1} \not\sim u_{(m_2+|\pi|)\bmod N'}$ in Item 1); (b) against $\top$, `1 0 1 0^{D+5}` is a single string rather than an infinite family (use `1 0 1 0^{D+5} \Sigma^*` or $\delta(q_0, 1) = r_0 \not\sim \top$ from Item 1).
3. **`N3` (`PROOF.md L88`, Section 4 scalar sum):** Explicitly mention $[q_0]$'s two transitions (`0 -> [v_\varepsilon]` with $K = \emptyset$, `1 -> [r_0]` with $K_{[r_0]} = \{[r_0]\}$, $0$ errors) alongside $v_\pi$ and $p_i$.

**Gate 3 Verdict: PASS.**
