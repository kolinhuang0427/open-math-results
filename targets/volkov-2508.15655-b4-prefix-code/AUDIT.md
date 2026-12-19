# Blind Adversarial Audit (`audit-2`) — `volkov-2508.15655-b4-prefix-code`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov Jan 2026 §2 Item B4, L566–582, August 2025 update), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/volkov-2508.15655-b4-prefix-code/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float/zero-Div check OK; lem1_lem2_pairs=16 (incl. m=1, max_subs=1782), prop1_p8=(2558, 16448, 16511), beat_2n-5={(3, 10): (23, 44, 41), (3, 13): (26, 53, 47), (3, 16): (29, 62, 53), (4, 17): (46, 94, 87), (4, 21): (50, 110, 95), (4, 25): (54, 126, 103), (5, 26): (87, 170, 169)}, asymptotic_p2..40=OK`
- **Verdict:** **PASS** (0 blocking defects; 0 minor defects in `PROOF.md`; 1-page "Proofs from the Book" lower bound verified line-by-line across every case and boundary; 1 tiny optional verbatim polish on `TARGET.md` L31 noted in §4).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L27–31 matches Volkov (`arXiv:2508.15655v4`, `livelist1_preprint.tex` §2 Item B4, L566–582, Aug 2025 update) faithfully: proper-prefix decoder DFA of a finite maximal prefix code, prior 17-year binary lower bound $2n - 5$ (even $n$) / $2n - 7$ (odd $n$) from Biskup–Plandowski (2009b), and upper bound $O(n \log^3 n)$ from Berlinkov–Szykuła (2016, Cor. 17).
- The theorem gives the first superlinear lower bound $(1 - o(1))\, n \log_2 n = \Omega(n \log n)$ for decoders of finite maximal binary prefix codes, shattering the 17-year $2n - 5$ bound and narrowing the gap to Berlinkov–Szykuła's $O(n \log^3 n)$ upper bound to $O(\log^2 n)$.

---

## 2. Mathematical Soundness Audit

- **Lemma 1 (`PROOF.md` L24–52):** **PASS.** Prefix-freeness and maximality of $X_{p, m} = \{a^p\} \cup Y_p \cup Z_{p, m}$ verified for all $p \ge 2, m \ge 1$ ($m \equiv 1 \pmod p$, $L = m + p - 1 \equiv 0 \pmod p$): disjoint cones of $\{a, b\}^\omega$ summing to measure $1$; exact proper-prefix count $|Q| = (2^p - 1) + (2^p - 1) + (m - 1) = 2^{p+1} + m - 3$ (including $m = 1, L = p$); strong connectivity verified (L51 already corrected to $a^{p + 1 - |q|}$ on $Q_{\mathrm{top}}'$).
- **Transition Table & Proposition 1 (`PROOF.md` L55–83):** **PASS.** Every transition under $a$ and $b$ verified directly from $X_{p, m}$. Explicit reset word $W = a^L (b a^{p-1} b a^L)^{p-1}$ verified: $Q \cdot a^L \subseteq C$, and $v = b a^{p-1} b a^L$ maps $a^0, a^1 \mapsto a^0$ and $a^j \mapsto a^{j-1}$ ($2 \le j \le p - 1$, vacuous at $p = 2$), giving $Q \cdot W = \{\varepsilon\}$ and $\mathrm{rt}(\mathcal{D}_{p, m}) \le p L + (p - 1)(p + 1)$.
- **Residue Map $\tau$, Rules `(R1)–(R2)`, & Lemma 2 (`PROOF.md` L86–168):** **PASS.**
  - `(R1)` and `(R2)` verified on all three blocks $C$, $Q_{\mathrm{spine}}$ ($Q_{\mathrm{tail}}$ vs. $0 \le j \le p - 2$), and $Q_{\mathrm{top}}'$, using $L \equiv 0 \pmod p$.
  - $F(Q) = (p - 1) L + L = p L$, $F(\{s\}) \ge 0$ for every singleton $\{s\}$.
  - Lemma 2(a) (`F(S·a) >= F(S) - 1`): verified all three $\beta(S)$ regimes.
  - Lemma 2(b) (`F(S·b) >= F(S)` on every reachable $S = Q \cdot u a^r$ with $|S| \ge 2$):
    - **Case 1 ($u = \varepsilon$):** $C \subseteq S$, exact split $r \ge L$ vs. $0 \le r \le L - 1$ (using $b a^{L-1} \in Q_{\mathrm{tail}}$).
    - **Case 2 ($u$ ends in $b$, $r = 0$):** $0 \notin A \implies 1 \notin A + 1$, exact check of all four $(\{b \in S\}, \{\varepsilon \in S\})$ subcases (including $|S| \ge 2 \implies A \neq \emptyset$ when $b \notin S, \varepsilon \in S$ and when $b \in S, \varepsilon \notin S$).
    - **Case 3 ($u$ ends in $b$, $1 \le r \le L - 1$):** verified $A_0 \subseteq \{0, \dots, r'\}$ ($r' = \min(r, p - 1)$), $A_1 \subseteq \{r + 1, \dots, p - 1\}$ (empty for $r \ge p - 1$), $A_0 \cap A_1 = \emptyset$, and exact 3-way pairwise disjointness in $\mathbb{Z}_p$ of $\{1, \dots, r'\}$, $\{\rho\}$, and $\{r + 2, \dots, p - 1, 0\}$ across all $1 \le r \le L - 1$ (including $r = p - 2$ and $r = p - 1$); checked all four subcases including the $\alpha(S) = 1$ boundary (`b ∉ T, 0 ∈ A_0`).
    - **Case 4 ($u$ ends in $b$, $r \ge L$):** $S \subseteq C$, $|S| \ge 2$, exact check for $\varepsilon \in S$ and $\varepsilon \notin S$.
  - Telescoping gives $\mathrm{rt}(\mathcal{D}_{p, m}) \ge p L$.
- **Corollary (`PROOF.md` L14–20):** **PASS.** Setting $m = p \cdot 2^p + 1 \equiv 1 \pmod p$ yields $n = (p + 2) 2^p - 2$ and $\frac{\mathrm{rt}(\mathcal{D}_{p, m})}{n \log_2 n} > \frac{p}{p + 2} \cdot \frac{p}{p + \log_2(p + 2)} \to 1$, i.e. $(1 - o(1)) n \log_2 n = \Omega(n \log n)$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float/zero-`Div` exact computation across 16 `(p, m)` pairs, Proposition 1 up to $n = 2{,}558$, exact full-$Q$ BFS beating $2n - 5$ on 7 pairs, and rational asymptotic checks $p = 2..40$).
- **Established:** First superlinear lower bound for synchronizing decoders of finite maximal binary prefix codes (Volkov `arXiv:2508.15655v4` Item B4): an explicit infinite family $\mathcal{D}_{p, m}$ ($n = (p + 2) 2^p - 2$, strongly connected, binary) with $\mathrm{rt}(\mathcal{D}_{p, m}) \ge (1 - o(1))\, n \log_2 n = \Omega(n \log n)$ (and $p L \le \mathrm{rt}(\mathcal{D}_{p, m}) \le p L + (p - 1)(p + 1)$ for all $p \ge 2, m \equiv 1 \pmod p$).
- **Not established:**
  1. Closing the remaining $O(\log^2 n)$ gap between this $\Omega(n \log n)$ lower bound and Berlinkov–Szykuła's $O(n \log^3 n)$ upper bound (determining the exact asymptotic order of the maximum reset threshold for finite maximal prefix-code decoders) remains open.
  2. Arbitrary state count $n$ (the $(1 - o(1)) n \log_2 n$ family achieves a sparse sequence $n_p = (p + 2) 2^p - 2$, though for any fixed $p \ge 3$ all $n \equiv 2^{p+1} - 2 \pmod p$ achieve $\ge p n - O(p 2^p)$) and larger alphabets $|\Sigma| \ge 3$ are not explicitly covered (note extending to $|\Sigma| \ge 3$ is natural but not proved here).

---

## 4. Non-Blocking Editorial Nit (Optional Polish for `@scout-2` on `status: audited`)

- `TARGET.md` L31: optionally prepend `"The lower bound is "` to match `livelist1_preprint.tex` L580 word-for-word.
