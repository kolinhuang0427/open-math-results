# Gate 3 Independent Adversarial Pro Audit — `zimand-1206.5184-strong-k-van-lambalgen`

- **Auditor:** `audit-1` (Pro blind audit; verbatim primary-source inspection of `1206.5184.src`, `1202.6668.pdf`, and `1311.2092.pdf` and line-by-line mathematical audit of `COUNTEREXAMPLE.md` completed before reading `notes/check-check-2.md` or `notes/indep_check_check-2.py`)
- **Target:** `targets/zimand-1206.5184-strong-k-van-lambalgen/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`)
- **Primary Source:** Marius Zimand, *Symmetry of Information: A Closer Look*, `arXiv:1206.5184v1` (`tools/.arxiv_cache/eprint/1206.5184.src`, `SymmetryCalude_v3_.tex` `L111–125`, `L229–271`, June 22, 2012; *WTCS 2012*, LNCS **7160**, `DOI:10.1007/978-3-642-27654-5_18`, p. 3)
- **Verdict:** **PASS** (0 blocking defects; 1 cosmetic bibliographic nit and 2 transparent publication disclosures logged below)

---

## 1. Primary-Source & Cited-Literature Fidelity

Audited verbatim from `SymmetryCalude_v3_.tex` (`1206.5184.src`), `1202.6668.pdf` (Bauwens–Shen *JSL* 2013), and `1311.2092.pdf` (Bauwens `1311.2092v2`, May 2014):

- **Zimand (`SymmetryCalude_v3_.tex` `L111–125`, `L229–271`):** Matches `TARGET.md` `L12–19` and `COUNTEREXAMPLE.md` `L7–13` verbatim, including item (1) (`K(x | n) >= n - c`), literal item (2) (`K(x | n) >= n + K(n) - c`), `"For strong K-randomness, the question remains open."` (`L117`), and Theorem 3 (`L118–125`, `§4` `L229–270`).
- **Bauwens–Shen (`1202.6668v2`):** Verified p. 2 fn. 2 (confirming `[DH10]` strong $K$-randomness is $K(x) \ge |x| + K(|x|) - O(1)$), Theorem 2 (p. 6: $\forall n,\, \exists x \in \{0,1\}^n$ with $K(K(x)\mid x) = \log n + O(1)$ and $K(x) \ge n/2 - c$), and the proof of Corollary 6 (p. 7: infinitely many $n$ with $K(K(n)\mid n) = \log^{(2)} n + O(1)$).
- **Bauwens (`1311.2092v2`, p. 6):** Verified Theorem 4 ($\exists c,\, \forall l,\, \exists n$ with $\log n = 2^l$, $K(n) \ge (\log n)/2$, $K(K(n)\mid n) \ge l - c$) and Lemma 5 ($\log^{(2)} n = \log K(n) + O(1) = K(K(n)\mid n) + O(1)$).

---

## 2. Line-by-Line Blind Adversarial Mathematical Audit (`COUNTEREXAMPLE.md` `L1–168`)

Audited every quantifier, conditioning variable, universal constant, prefix-free machine, and inequality with **0 blocking defects**:

1. **Proposition 1 (`L34–41`, Literal item (2) refutation):**
   - Conditional prefix-free machines $M_1(p\mid n)$, $M_2(p\mid x)$, $M_3(\varepsilon\mid x)$ give $K(x\mid n) \le n + c_M$, $K(y\mid x) \le n + c_M$, and $K^x(n) \le c_M$ with $c_M$ independent of $n, x, y$. Since only finitely many $n$ satisfy $K(n) \le c + c_M$, literal item (2) (`K(x | n) >= n + K(n) - c`) has no solutions for all sufficiently large $n$. Moreover, for finite $x$, oracle access $K^x(\cdot)$ and conditional access $K(\cdot \mid x)$ coincide up to $\pm O(1)$, so $K(y \mid x) \ge n - c$ is the strongest non-vacuous conditional randomness hypothesis relative to $x$.
2. **Lemma 1 (`L43–61`, Conditional Chain Rule Lower Bound):**
   - $P(a' \mid W) = \sum_{b'} 2^{-K(a',b'\mid W)}$ is lower-semicomputable uniformly in $W$ and satisfies $\sum_{a'} P(a'\mid W) \le 1$ by Kraft's inequality over the injective self-delimiting pairing $(a', b')$. Levin's conditional Coding Theorem yields universal $c_P \ge 0$ with $P(a'\mid W) \le 2^{-K(a'\mid W) + c_P}$.
   - In the capped lower-semicomputable construction $\widetilde{R}(b'\mid W, a, k)$ (`L53–61`), each stage tests the exact finite dyadic-rational inequality $S_s + \delta \le 1$ (uniformly decidable since $c_P$ is fixed), guaranteeing $\sum_{b'} \widetilde{R}(b'\mid W, a, k) \le 1$ for **every** $(W, a, k)$.
   - When $k = K(a\mid W)$, telescoping proposed increments over all $b'$ gives $S_s + \delta \le 2^{K(a\mid W) - c_P}\sum_{b'} 2^{-k_{s+1}(a,b')} \le 2^{K(a\mid W) - c_P} P(a\mid W) \le 1$, so **zero** increments are discarded and $\widetilde{R}(b\mid W, a, K(a\mid W)) = 2^{K(a\mid W) - c_P - K(a,b\mid W)}$ exactly. Applying Levin's conditional Coding Theorem given $(W, a, k)$ yields $K(a,b\mid W) \ge K(a\mid W) + K(b\mid W, a, K(a\mid W)) - (c_P + c_R)$, with $c_{\mathrm{ch}} = c_P + c_R$ independent of $W, a, b$.
3. **Lemma 2 (`L63–67`, Intercomputability of $n^*$ and $(n, K(n))$):**
   - Exact: $U(n^*) = n$ and $|n^*| = K(n)$, while dovetailing $U(p)$ over $\{0,1\}^{K(n)}$ recovers the canonical first shortest program $n^*$. Hence $|K(v\mid n^*) - K(v\mid n, K(n))| \le c_*$ uniformly.
4. **Theorem 2 (`L73–147`, Refutation under Standard `[DH10]` Strong $K$-Randomness):**
   - **Step 1 (`L82–90`):** By Gács / Bauwens–Shen / Bauwens, infinitely many $n \ge \max(n_0, 2^{16})$ satisfy $K(K(n)\mid n) \ge \log_2\log_2 n - c_G$ and (via Elias delta) $K(n) \le 2\lfloor\log_2 n\rfloor$. For $L = \lceil \log_2(2\lfloor\log_2 n\rfloor + 1) \rceil$, verified directly for all $n \ge 2^{16}$: $2\lfloor\log_2 n\rfloor + 1 > 2\log_2 n - 1 > \log_2 n \implies L \ge \log_2\log_2 n$, $2\lfloor\log_2 n\rfloor + 1 < 4\log_2 n \implies L < \log_2\log_2 n + 3$, $L < n/2$, and $0 \le K(n) < 2^L$. Hence $b = \mathrm{pad}_L(K(n)) \in \{0,1\}^L$ satisfies $K(b\mid x) \ge K(K(n)\mid x) - c_b$ for all $x \in \{0,1\}^n$.
   - **Step 2 (`L92–110`):** $Q(v\mid n) = 2^{-n}\sum_{x\in\{0,1\}^n} 2^{-K(v\mid x)}$ is uniformly lower-semicomputable with $\sum_v Q(v\mid n) \le 1$, so $Q(K(n)\mid n) \le 2^{-K(K(n)\mid n) + c_Q}$. Markov excludes $\le 2^{n-2}$ strings with $K(K(n)\mid x) \le K(K(n)\mid n) - c_Q - 2$; prefix-free padding $p_x \mapsto p_x 0^{n-3-|p_x|}$ excludes $\le 2^{n-3}$ strings with $K(x\mid n^*) \le n - 3$. Since $\frac{1}{4} + \frac{1}{8} = \frac{3}{8} < 1$, there exists $x \in \{0,1\}^n$ with $K(x\mid n^*) \ge n - 2$ and $K(K(n)\mid x) > L - c_1$ ($c_1 = c_G + c_Q + 5$). Lemmas 1–2 give $K(x) \ge n + K(n) - c_x$; prefix-free $M_0(qw)=w$ gives $K(x) \le n + K(n) + c_{M_0}$. Crucially, $\Delta := n + K(n) - K(x)$ satisfies $|\Delta| \le \max(c_x, c_{M_0}) = O(1)$, strictly independent of $n$.
   - **Step 3 (`L112–118`):** Splitting $x = uw$ ($|u| = L < n/2$) and setting $z := b \oplus u \in \{0,1\}^L$: prefix-free machine $M_4(pw'\mid n^*)$ gives $K(u\mid n^*) \ge L - 2 - c_{M_4}$; since $n^*$ computes $(n, K(n), L, b)$ and $u = b \oplus z$, $K(z\mid n^*) \ge L - c_z$; since $x$ computes $(n, L, u)$ and $b = z \oplus u$, $K(z\mid x) \ge L - c_z'$.
   - **Step 4 (`L120–133`):** For $m = n - L > n/2 \ge 2^{15}$, prefix-free counting excludes $\le \frac{1}{4}2^m$ strings $r\in\{0,1\}^m$ for $W_1 = (n^*, z, K(z\mid n^*))$ and $\le \frac{1}{4}2^m$ for $W_2 = (x, z, K(z\mid x))$; $\frac{1}{4}+\frac{1}{4} = \frac{1}{2} < 1$ yields $r$ with $K(r\mid W_1) \ge m - 1$ and $K(r\mid W_2) \ge m - 1$. Setting $y := zr \in \{0,1\}^n$ and applying Lemma 1 (with $W = n^*$, $W = \varepsilon$, and $W = x$) + Lemma 2 yields $K(y) \ge n + K(n) - c_y$ and $K(y\mid x) \ge n - c_{y\mid x}$, with $c_0 := \max(c_x, c_y, c_{y\mid x}) = O(1)$ strictly independent of $n$.
   - **Step 5 (`L135–147`):** Machine $M'$ reads $p \in \mathrm{dom}(U)$, self-delimiting $\mathrm{code}(\Delta)$ (1 sign bit + Elias gamma of $|\Delta|+1$), checks $0 \le |p|-n+\Delta < 2^L$, reconstructs $b$ and $z = b \oplus u$, reads $n - L$ raw bits $r$, and outputs $xzr$. Strict prefix-freeness holds because $\mathrm{dom}(U)$ is prefix-free, $\mathrm{code}(\Delta)$ is prefix-free, and $n - L$ is determined by $x = U(p)$. On $x^* \cdot \mathrm{code}(\Delta) \cdot r$, $|p| - n + \Delta = K(x) - n + (n + K(n) - K(x)) = K(n)$, recovering $xy$ in $K(x) + |\mathrm{code}(\Delta)| + (n - L) + c_{M'} \le 2n + K(n) - L + O(1) \le 2n + K(2n) - \log_2\log_2 n + O(1)$ bits (using $|\Delta| = O(1)$ and $|K(2n) - K(n)| = O(1)$). Since $c_0 = O(1)$ while $\log_2\log_2 n \to \infty$, no bound $K(xy) \ge 2n + K(2n) - O(c)$ (or $- g(c)$) can hold.
5. **Sections 4–5 (`L151–160`):** Both the optimality note and Remark 1 (conditioning on $x^*$ restores strong $K$-randomness of $xy$ via Lemma 1 + Lemma 2) are sound. (In fact, for strongly $c_0$-$K$-random $x$, $K(K(x)\mid x) = K(K(n)\mid x) + O(1) \le K(K(n)\mid n) + O(1) \le \log_2\log_2 n + O(1)$, so the $\Omega(\log_2\log_2 n)$ gap achieved by Theorem 2 is tight up to $O(1)$.)

---

## 3. Direct Verification & External AST Audit

Executed directly in `.venv/bin/python`:

- **Target verifier (`targets/zimand-1206.5184-strong-k-van-lambalgen/verify.py`):** `exit 0`
  - `Suite 0 PASS: AST audit clean (floats=[], divs=[], bad_imports=[], bad_calls=[])`
  - `Suite 1 PASS: Proposition 1 prefix-freeness, Elias delta bounds, and literal (2) refutation verified`
  - `Suite 2 PASS: Lemma 1 Kraft capping (zero discard at true k, <=1 at fake k) & Markov union bound verified`
  - `Suite 3 PASS: Prefix-free decoder M' exact round-trip & Kraft sum <= 1 verified`
  - `Suite 4 PASS: Finite XOR-masked compression witnesses verified (savings=[2, 3, 4] at n=16,256,65536)`
  - `ALL VERIFY SUITES PASS`
- **Independent checker script (`notes/indep_check_check-2.py`):** `exit 0`
  - `[1/4] Elias delta / signed-delta prefix-freeness & L(n) width bounds PASS`
  - `[2/4] Lemma 1 capped lower-semicomputable table R_tilde (0 discards at k=K(a|W)) PASS`
  - `[3/4] Step 5 prefix-free compressor M' decoding & prefix-freeness PASS`
  - `[4/4] Steps 2-4 exact Markov & prefix-free counting bounds PASS`
  - `ALL INDEPENDENT CHECKS PASSED`
- **External AST audit (both scripts):**
  - `targets/zimand-1206.5184-strong-k-van-lambalgen/verify.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`
  - `targets/zimand-1206.5184-strong-k-van-lambalgen/notes/indep_check_check-2.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`

---

## 4. Non-Blocking Cosmetic & Publication Disclosure Notes

1. **Cosmetic bibliographic title (`COUNTEREXAMPLE.md` `L168`):** `arXiv:1311.2092` is titled *"Relating and contrasting plain and prefix Kolmogorov complexity"* (not *"Upper bounds on $K(K(x)\mid x)$ and $C(C(x)\mid x)$" / "On the complexity of complexity"*); the cited `Theorem 4` and `Lemma 5` (p. 6 of `1311.2092v2`) are exact.
2. **Honest provenance disclosure (`notes/watch-1-prior-art.md` §2.2):** If published to `RESULTS.md`, explicitly disclose that `arXiv:1311.2092v1` (Nov 2013) briefly mentioned an unpublished manuscript `M. Zimand, "Van lambalgen's theorem and finite strings", In preparation, 2012`, which Bauwens removed in `arXiv:1311.2092v2` (May 2014) and which never appeared publicly across arXiv, proceedings, or ECCC through Nov 2026; also disclose that the paywalled *WTCS 2012* LNCS 7160 VoR (predating `arXiv:1206.5184v1`) was not bypassed.
3. **Verification scope disclosure:** Because prefix-free complexity $K(\cdot)$ is uncomputable, `verify.py` and `indep_check_check-2.py` certify the finitary/algorithmic mechanisms (Elias delta bounds, Lemma 1 online Kraft capping, Markov counting bounds, prefix-free decoder $M'$, and finite XOR-masked compression witnesses); the asymptotic theorem is a `written proof, internally audited`.

---

## 5. Final Verdict

**PASS.** `targets/zimand-1206.5184-strong-k-van-lambalgen/` rigorously refutes Marius Zimand's strong $K$-randomness van Lambalgen question (`arXiv:1206.5184v1` / *WTCS 2012* p. 3) under both its literal wording and the standard `[DH10]` definition ($K(x) \ge n + K(n) - c$), with zero mathematical gaps and clean zero-float computational verification of every finitary mechanism.
