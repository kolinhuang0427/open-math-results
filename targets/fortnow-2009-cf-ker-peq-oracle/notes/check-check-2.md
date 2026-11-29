# Independent Checker Report — `fortnow-2009-cf-ker-peq-oracle` (`check-2`)

- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py)
- **Independent Verifier:** [`notes/indep_check_check-2.py`](indep_check_check-2.py) (zero-float `int`/`str` only)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement Faithfulness

Checked directly against cached arXiv TeX source `tools/.arxiv_cache/eprint/0907.4775/kernels.tex` (`v2`, matching *I&C* 209(4):748–763, 2011):
- **Open Question 5.10 (`open:CFvsKer`, `kernels.tex` §5.2 `L763`):** Verbatim match on all three sub-questions ($\mathsf{CF}=\mathsf{Ker} \implies \mathsf{P}=\mathsf{NP}$?, oracle with $\mathsf{CF}=\mathsf{Ker} \land \mathsf{P} \neq \mathsf{NP}$?, oracle with $\mathsf{P} \neq \mathsf{NP} \land \mathsf{CF}=\mathsf{Ker}=\mathsf{PEq}$?).
- **Open Question 5.11 (`open:CF!=Ker=PEq`, `kernels.tex` §5.2 `L765`):** Verbatim match; Corollary 2(2) accurately reduces it to $\mathsf{P}^O \neq \mathsf{NP}^O \land \mathsf{Ker}^O = \mathsf{PEq}^O$ while explicitly leaving `open:CF!=Ker=PEq` open.
- **Section 6.1 Logspace Question (`kernels.tex` §6.1 `L784`):** Verbatim match ($\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{NL} = \mathsf{UL}$?), strengthened by Theorem 2 to $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ (which stays non-vacuous even if $\mathsf{NL} = \mathsf{UL}$ holds unconditionally).
- **Primary Definitions (`kernels.tex` Def. 1.1 `L169–176`, §2.1 `L285–287`, §2.2 `L303–308`, `thm:oracles` `L653–660`):** Unrestricted $\mathsf{CF}, \mathsf{Ker}, \mathsf{PEq}, \mathsf{CF}(\mathsf{FL}), \mathsf{Ker}(\mathsf{FL})$ impose no polynomial-length bound on equivalence classes (only $\mathcal{C}_p$ does), and $\mathsf{CF}_p^B = \mathsf{Ker}_p^B \land \mathsf{P}^B \neq \mathsf{NP}^B$ in `thm:oracles` L658–660 matches Corollary 2(1).

---

## 2. Proof Audit Summary

- **Lemma 1 (Encodings & Bounds):** Tags `00`, `01`, `10`, `11` are disjoint; aligned 2-bit scanning of $\overline{x} \in \{00, 11\}^*$ recovers the unique aligned `01` delimiter without crossing-pair ambiguity. For $e \ge 1, n \ge 4^e + 1 \ge 5, |w| \le n$, $|u| \le 3n + 4 < 4n$ and $5^e > e$ yield $|u|^e + e < 4^e n^e + n^e \le n^{e+1} < |v| = 2n + n^{e+1} + 4$; for nondecreasing $\beta(n) \ge e + 2$, $|v| < 2n^{e+1} < n^{e+2} \le n^{\beta(n)} < \ell^{\beta(\ell)}$ ($\ell \ge 2n+4 > n$).
- **Lemma 2 & Lemma 3:** Padding $x_0 \mapsto x_0 1 0^{|x_0|^c + c}$ yields linear-length witness normalization ($|w| \le |x|$) preserving $L' \in \mathsf{NP}^A \setminus \mathsf{P}^A$. Cantor pairing $\langle m, c \rangle = \frac{(m+c-1)(m+c)}{2} + c$ bijects $\mathbb{N} \times \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ with $\langle m, c \rangle \ge c$, and $c = \max(k_0 + c_0, 2c_0)$ yields $c_0 N^{k_0} + c_0 \le N^e + e$ for all $N \ge 0$ and $e \ge c$.
- **Theorem 1 (Lemmas 4 & 5):**
  - Single fixed simulator $\mathcal{S}^A$ guarantees $e(n) \in \mathsf{FP}^A$ runs in $O(n^2 \log(n+2))$ time (outer step cap `cnt <= k` truncates inner $g_e^A$ simulation). Overflow-aborting multiplication checks $m = |x|^{e+1}$ in $O((\log |z|)^3)$ time, placing $f^A \in \mathsf{FP}^A$ and $R = \operatorname{Ker}(f^A) \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$ with finite preimages matching Lemma 4(3).
  - Under $\mathsf{P}^A \neq \mathsf{NP}^A$, boundedness $e(n) \le e^*$ lets $\mathcal{S}^A(e^*, a^*)$ visit all $x$ in finite per-string time and yields a $\mathsf{P}^A$ decider $D^A$ via constant $e^*, N^*$ lookup table, contradicting $L' \notin \mathsf{P}^A$. Writing $v = \operatorname{enc}_1(x_e, |x_e|^{e+1})$ forces $|x_e| < |v| \le k_e$, so $a_e \le |x_e| \le k_e - 1 \implies e(|x_e|) = e$, locking $u_e \sim_R v_e$ while $|g_e^A(u_e)| \le |u_e|^e + e < |v_e|$ refutes every $g_e^A$.
- **Theorem 2 (Claim 4.1 & Lemma 6):**
  - $V_{\mathrm{STCON}}$ checks $m^2 = |x|$ ($m \ge 2$) and $b = \lceil \log_2 m \rceil$-bit path blocks in $O(\log |x|)$ space, using $m \lceil \log_2 m \rceil \le m^2$.
  - Two-pass simulation computes $g_e^{\mathrm{L}} \in \mathsf{FL}$ cleanly without partial output leaks; total $\mathsf{FL}$ machines cannot repeat configurations, giving runtime $\le c_2 |z|^{k_2} + c_2 \le |z|^e + e$.
  - $s(k) = \lfloor \frac{1}{4}\log_2(k+1) \rfloor \to \infty$ with $s(k) < k$ keeps $e_{\mathrm{L}}(n) \in \mathsf{FL}$, $f_{\mathrm{L}} \in \mathsf{FL}$, and under $\mathrm{STCON} \notin \mathsf{L}$ forces every stage to finish with $|x_e| < |v| \le s(k_e) < k_e \implies e_{\mathrm{L}}(|x_e|) = e$, defeating every $g_e^{\mathrm{L}}$; freezing at $e^*$ gives an $O(\log |x|)$-space decider for $\mathrm{STCON}$ by standard logspace composition on constant-degree virtual input $v(x)$.

---

## 3. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from `0907.4775v2/kernels.tex` and `PROOF.md` prior to inspecting `verify.py` bodies; AST scan confirms `0` float literals, `0` `/` divisions, and `0` `float`/`numpy`/`scipy`/`math` imports (`int`/`str` only). Executed via `.venv/bin/python -u targets/fortnow-2009-cf-ker-peq-oracle/notes/indep_check_check-2.py`: exits `0`, prints `PASS` across:
   - `test_lemma1_encodings_and_inequalities`: disjointness, crossing-`01` decoding safety, and Lemma 1(3)–(4) bounds (including slow $\beta(n) = \lfloor \log_2(n+2) \rfloor$).
   - `test_lemma3_pairing_and_clock`: bijection on `1..210` and $c_0 N^{k_0} + c_0 \le N^e + e$ for $N \in [0..17]$.
   - `test_theorem1_ladner_simulation`: concrete `e(n)` stage simulation reaching `k1=232, |x1|=6, |v1|=52, e(|x1|)=1`, exact `f` partition, and Lemma 1(4) pair bound.
   - `test_theorem2_stcon_and_logspace`: $m \lceil \log_2 m \rceil \le m^2$ (`m=2..500`), concrete $V_{\mathrm{STCON}}$ valid/invalid paths, $s(k) < k$ (`k=1..499`), and $m=3,5$ threshold checks.
2. **Author verifier ([`verify.py`](../verify.py)):** AST scan confirms `0` float literals, `0` `/` divisions, and `0` `float`/`numpy`/`scipy`/`math` imports. Executed via `.venv/bin/python -u targets/fortnow-2009-cf-ker-peq-oracle/verify.py`: exits `0`, prints `PASS` (Suites 1–5).
