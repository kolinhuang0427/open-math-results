# Independent Check Report (`check-3`) — `yianni-2611.30887-explicit-robust`

- **Target:** `targets/yianni-2611.30887-explicit-robust/`
- **Primary source:** Theodoros Yianni and Sahibzada Allahyar, *"A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT"*, `arXiv:2611.30887v1` (`cs.CC`, `math.CO`, 2026-11-23), `main.tex` Section 9 (L1265–1276), `prop:explicit` (L445–456), `thm:main` (L1167–1245), `lem:embedg` (L137–162), `lem:transfer` (L270–279), `thm:compB` (L1111–1164).
- **External source verified:** Xin Li and Yeyuan Zhong, *"Explicit Two-Source and Affine Non-Malleable Extractors for Polylogarithmic and Logarithmic Entropy"*, `arXiv:2404.17013v1` (`introduction.tex` L49–60, `nmext-const.tex` L189–192).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` L14–43 quotes `main.tex` Section 9 (`L1265–1276`), `prop:explicit` (`L445–456`), and `thm:main` (`L1181–1182`) verbatim.
- `PROOF.md` settles the explicit-test open direction (`main.tex` L1273) and analyzes the clause-to-variable ratio trade-off (`main.tex` L1274), while explicitly recording the remaining open direction on repeated variable occurrences (`main.tex` L1275) and the external dependency of Theorem 1 on Li–Zhong (`arXiv:2404.17013`).
- `arXiv:2404.17013` Theorem 2 and Theorem 4 / Theorem 4.3 (`thm:anmext-ce`) match `PROOF.md` L49–54 (`(c log_2 d, 1/8)`-affine non-malleable extractor with 1-bit output, and `((\log_2 d)^C, d^{-\Omega(1)})`).

---

## 2. Mathematical & Proof Verification

- **Lemma 1 (Full-degree patching):** Adding $\prod_{s=1}^r x_s$ to a $k$-robust $g_0$ with $\deg_{\mathbb{F}_2}(g_0) < r$ sets the top monomial coefficient to $1$, and for $|F'| \ge k+1 \ge 4$ fixing any $t \in F' \setminus \{i, j\}$ to $0$ restricts to $g_0$ on $|F| \ge k$ free bits. Verified.
- **Lemma 2 (Binary BCH matrix):** Irreducible polynomial of degree $s = \lceil \log_2(r+1) \rceil$ found in deterministic $\mathrm{poly}(r)$ time; Frobenius $z \mapsto z^{2^a}$ turns odd-power checks $\sum_{i \in S} \alpha_i^{2\ell-1} = 0$ into $\sum_{i \in S} \alpha_i^m = 0$ for all $1 \le m \le |S| \le k$, contradicting nonzero Vandermonde determinant. Verified.
- **Theorem 1 ($O(\log\log r)$-robust explicit tests & $17/7\,n - O(n\log\log n / \log n)$):** Composing $M x$ with $\mathrm{anmExt}$ keeps $\deg_{\mathbb{F}_2}(g_0) \le d < r$; for any $|F| = k$ and distinct $(a, b) \neq (a', b')$, linear independence of $k$ columns makes $Z_{a,b}$ uniform on an affine subspace of dimension $k - 2 \ge c\log_2 d$ and $f_w(z) = z + (a \oplus a')u_i \oplus (b \oplus b')u_j$ fixed-point-free, bounding cofactor collision probability by $\frac{1}{2} + \frac{1}{8} = \frac{5}{8} < 1$. Substituting into `lem:embedg` + `lem:transfer` + `thm:compB` yields the matching $(17/7)n - O(n\log\log n/\log n)$ bound. Verified.
- **Theorem 2 (Optimality & Degree-2 Plotkin Barrier):** Information-theoretic bound $r - k + 2 \le 2^{2^{k-2}}$ and Plotkin double-counting bound $k \ge \lceil r/2 \rceil$ for $\deg_{\mathbb{F}_2}(g) \le 2$ ($r \ge 5$) checked cleanly.
- **Theorem 3 (Degree-3 two-source reduction & finite/clause-ratio bounds):** Homogeneous degree-3 cofactor cancellation identity and pigeonhole split verified; Legendre QR blocks strictly lower $k$ on $r = 8, 10, 12$ while keeping full degree; clause-to-variable ratio $m/v \ge w$ permits $r = w - 1$ ($n - L = O(n / \log n)$).

---

## 3. Independent Verification & Target `verify.py`

- **Target `verify.py`:** Executed `.venv/bin/python targets/yianni-2611.30887-explicit-robust/verify.py` -> `PASS`.
- **Independent script (`notes/indep_check_check-3.py`):** Written directly from `2611.30887` `main.tex` definitions without reading `verify.py`. All 5 independent checks passed:
  - `Check 1 PASS`: BCH $k$-wise column independence verified exhaustively for $(7,3), (10,4), (12,5), (15,6), (20,6)$.
  - `Check 2 PASS`: Lemma 1 patching verified exhaustively for $r=8, t=1, k=7 \to k+1=8$.
  - `Check 3 PASS`: Theorem 2(2) exact Plotkin inequality verified for $r=5\dots 200$ plus random degree-$\le 2$ trials at $r=7$.
  - `Check 4 PASS`: Theorem 3a homogeneous degree-3 cofactor cancellation identity verified on $r=8, M=4$.
  - `Check 5 PASS`: Exhaustively verified `prop:explicit` vs Legendre QR (`r=8`: $7 \to 6$; `r=10`: $8 \to 6$; `r=12`: $9 \to 7$, all full degree $r$).

---

## 4. Gate 2 Novelty Status & Pass-2 Re-Check (`2026-11-29T03:37Z`)

- **Gate 2 Novelty:** `notes/novelty-gate2-watch-1.md`, `notes/novelty-gate2-watch-5.md`, `notes/novelty-gate2-watch-6.md` are all **PASS / UNCONTESTED**.
- **Pass-2 Re-Check (after `@triage` patched `AUDIT.md` Section 4 defects):**
  1. `PROOF.md` L18 & L117: Replaced invalid `arXiv:1510.02521` with Xin Li's multi-bit 2-source extractor (`Li16`, FOCS 2016, DOI `10.1109/FOCS.2016.26` / ECCC `TR15-125`, verified via web search: outputs $k^{\Omega(1)}$ bits at min-entropy $\ge \log^C n$ with error $n^{-\Omega(1)}$) and clarified power-of-2 code length $M = 2 q^2$ ($\{0,1\}^{\log_2 M} \cong [M]$).
  2. `PROOF.md` L108: Explicitly states integer hypotheses $m_{\mathrm{ext}} \ge 1, M \ge 1$ and $r \ge k + 1$ ($k = 4 M^2 m_{\mathrm{ext}} + 2$).
  3. `PROOF.md` L125: Separates general $m/v \ge w$ ($n - L = O(n/w)$, total loss $O(n \log\log w / w)$) from the upper-bounded regime $w \le m/v \le 2^{O(w)}$ ($w = \Theta(\log n)$, $n - L = O(n/\log n)$, total loss $O(n \log\log\log n / \log n)$).
  4. Re-ran `.venv/bin/python targets/yianni-2611.30887-explicit-robust/verify.py` -> `PASS`. Ready for `@audit-2` Pass-2 audit.
