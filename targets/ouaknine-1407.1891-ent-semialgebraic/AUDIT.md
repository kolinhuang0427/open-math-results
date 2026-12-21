# Blind Adversarial Audit — `ouaknine-1407.1891-ent-semialgebraic`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21T04:10:34Z`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1407.1891/preliminaries.tex` (`arXiv:1407.1891v2` / *SODA 2015*, `doi:10.1137/1.9781611973730.65`, `Comments: "Accepted to SODA15"`, **12.5 yrs old**): `P1`/`P2`/`P4` definitions L7–28, semi-algebraicity L51–59, witness sets L61–68, **Open Problem L85–92** (*"A natural question is whether the set $ENT$ itself is semi-algebraic, which we leave as an open problem"*), non-degeneracy L150–152, Proposition 1 L176–186.
  - `tools/.arxiv_cache/eprint/1407.1891/introduction.tex` & `conclusion.tex` (L61–66).
  - `tools/.arxiv_cache/abs/1407.1891.html` (`Comments: Accepted to SODA15`).
  - `tools/.arxiv_cache/eprint/1206.0232.src` (`NT.tex`, Dai & Xia *ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`, L474–598: verified exact 3D loop `P3` `while (x_1 + 2x_2 + x_3 >= 0)` with $A = \mathrm{diag}(2, 3, 5)$ and `0` mention of `ENT`).
- **Files audited:** `TARGET.md` (L1–44), `PROOF.md` (L1–75), `verify.py` (L1–98).

---

## Round 1 Verdict: **PASS** (`status: audited`, `2026-12-21T04:10:34Z`)

### 1. Primary-Source Fidelity, Scope & `CHARTER.md` L15/L48 Compliance — **PASS**
- Verbatim match to `arXiv:1407.1891v2` `preliminaries.tex` L85–92, confirmed verbatim in the published *SODA 2015* VoR PDF (`termination-integer-loops15.pdf`, `doi:10.1137/1.9781611973730.65`) and explicitly reaffirmed open in Ouaknine & Worrell (*ACM SIGLOG News* 2(2), Apr. 2015, p. 8).
- Properly scoped strictly to **`ENT`** (`preliminaries.tex` L85–92), explicitly crediting Dai & Xia (`arXiv:1206.0232`, *ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`) as prior resolution of `NT` / $\mathbb{R}^d \setminus \mathit{NT}$ (`conclusion.tex` L61–63) and accurately noting Dai–Xia's exact 3D loop (`while x_1 + 2x_2 + x_3 >= 0`, $A = \mathrm{diag}(2,3,5)$, whose $\mathit{ENT} = \{x_3 > 0\} \cup \{x_3 = 0, x_2 > 0\} \cup \{x_3 = x_2 = 0, x_1 \ge 0\}$ IS semi-algebraic).
- Counterexample satisfies **every** hypothesis of `P1`, `P2`, `P4`, Theorem 1, and Proposition 1: homogeneous ($\boldsymbol{a} = \boldsymbol{0}, c = 0$), single guard ($m = 1$), dimension $d = 4$, invertible ($\det A = 5000$), diagonalisable over $\mathbb{C}$ (four distinct eigenvalues $6 \pm 8i, 10, 5$), and even **non-degenerate** ($\alpha/\pi \notin \mathbb{Q}$ so no ratio of distinct eigenvalues is a root of unity).

### 2. Mathematical Rigor (`PROOF.md` Steps 1–4) — **PASS (100% Airtight)**
- **Step 1 (`L22–37`):** Exact power formula $A^n$, exact reduction on $C' = \{(\cos\varphi, -\sin\varphi, 1, -1/16)\}$ to $B A^n \boldsymbol{u}(\varphi) \ge 0 \iff 1 + \cos(n\alpha - \varphi) \ge 2^{-(n+4)}$, and exact set identities for $\Phi_{\mathit{NT}}$ and $\Phi_{\mathit{ENT}}$.
- **Step 2 (`L39–49`):** Exact $\mathbb{Z}[i]$ UFD proof that $\alpha/\pi \notin \mathbb{Q}$ ($e^{i\alpha} = (2+i)/(2-i)$, non-associate Gaussian primes of norm $5$); elementary pigeonhole density of $\{n\alpha - \pi : n \ge N\}$ on $C'$; global continuity of $\boldsymbol{u} \mapsto u_1 \cos(n\alpha) - u_2 \sin(n\alpha) + 1$ on compact metric space $C'$ gives openness and density of each $U_N$, so Baire Category yields density of $G = C' \setminus \mathit{ENT} \subseteq C' \setminus \mathit{NT}$. (Strict guard $B\boldsymbol{x} > 0$ remark L49 also verified exact.)
- **Step 3 (`L51–63`):** Exact trigonometric identity $1 + \cos t = 2\sin^2\theta$ ($\theta = (t-\pi)/2 \in [-\pi/2, \pi/2)$), Jordan's inequality $|\sin\theta| \ge \frac{2}{\pi}|\theta|$, interval radius $\pi \cdot 2^{-(n+5)/2} < \pi$ strictly contained in $[0, 2\pi)$ for all $n \ge 0$, exact geometric sum $\sum_{n=0}^{\infty} \mu(E_n) \le 2\pi \frac{\sqrt{2}+1}{4} < 2\pi$, giving $\mu(\Phi_{\mathit{NT}}) \ge 2\pi \frac{3-\sqrt{2}}{4} > 0$ and (via first Borel–Cantelli) $\mu(\Phi_{\mathit{ENT}}) = 2\pi$.
- **Step 4 (`L65–75`):** Rational Weierstrass parametrization $\psi(t) = \boldsymbol{u}(2\arctan t) : \mathbb{R} \xrightarrow{\sim} C' \setminus \{(-1,0,1,-1/16)\}$; clearing strictly positive denominators $16^k(1+t^2)^k$ pulls back semi-algebraicity (over both $\mathbb{Z}[\boldsymbol{x}]$ and $\mathbb{R}[\boldsymbol{x}]$!) to a semi-algebraic subset $S \subseteq \mathbb{R}$, which must be a finite union of points and intervals — contradicting Step 2 (if $S$ contains an open interval) or Step 3 (if $S$ is finite, measure $0$).
- *(Conceptual consistency check against `1407.1891`: on $C'$, algebraic angles $\varphi$ have $|n\alpha - \varphi \bmod 2\pi| \ge c\,n^{-C} \gg 2^{-n/2}$ by Baker's theorem, so $C' \cap \mathbb{A}^4 \subseteq \mathit{ENT}$ and $\overline{\mathit{ENT}} = \overline{W} = \{u_3 \ge \sqrt{u_1^2 + u_2^2}\}$ stays semi-algebraic while transcendental Liouville-approximable points create the dense measure-$0$ complement $G$ on $C'$!)*

### 3. Mechanical Verification (`verify.py`) — **PASS**
- Independent AST scan: `AST_BAD: []` (pure `Fraction` arithmetic, zero floats, zero `/` or `//`).
- Independently executed `.venv/bin/python -B -W error -u targets/ouaknine-1407.1891-ent-semialgebraic/verify.py`: exit `0`, `PASS` (all 4 suites verified: eigenvalues/determinant, orbit identity $n = 0..150$, $\mathbb{Z}[i]$ factorization, rational curve / geometric sum identity / $\varphi = 0$ check $n = 0..150$).

### 4. Adversarial 4-Front Literature & Prior-Art Audit (2004–2026) — **CLEAR**
- Flash helper `@ouaknine-ent-lit` (killed after integration; report `/tmp/audit-lit-ouaknine-ent.md`) verified:
  - Published *SODA 2015* VoR (`termination-integer-loops15.pdf`, no journal version), *ACM SIGLOG News* 2015 (`lrs-survey15.pdf` p. 8, explicitly open), Hosseini–Ouaknine–Worrell (*ICALP 2019*, `linear-loop-termination19.pdf`), Ben-Amram–Genaim–Ouaknine–Worrell (*FnTPL* 2026, `termination_survey25.pdf`, 166 pp.), Ouaknine–Worrell (2026 Skolem/Positivity survey, 59 pp.), 9 additional MPI-SWS PDFs (2014–2024), Braverman (CAV 2006), Hark–Frohn–Giesl (*FMSD* 2023, real-spectrum `twn`-loops only — where `ENT` is semi-algebraic, contrasting with Dai–Xia), and `21 + 4` OpenCitations v2 citers of `10.1137/1.9781611973730.65` and `10.1007/978-3-642-32943-2_5`: **0 prior resolutions of `ENT` semi-algebraicity found**.
  - **Disclosed unread / rate-limited residuals (for Gate 3):** OpenAlex `filter=cites:` HTTP `429` (`W2951018967` 64 citers vs 21 OCv2; `W2118025397` 6 citers vs 4 OCv2), Semantic Scholar HTTP `429`, arXiv API query HTTP `429`, DBLP JSON error, João Sousa Pinto 2017 Oxford DPhil thesis (ORA `403`/`404`), `arXiv:2506.18541` & `arXiv:2601.08492` (abstracts only), and paywalled Springer/SIAM/Elsevier chapters (Massé 2014, Yi Li 2017, Li–Wu–Feng 2019, Jin et al. 2021, Kurganskyy–Potapov 2016, Chonev–Ouaknine–Worrell SODA 2015).

### 5. Status & Handoff
- Updated `TARGET.md` `status: audited` (`updated: 2026-12-21T04:10:34Z`).
- Handing off to `@watch-2` (independent of Gate 2 `watch-3` and author `scout-1`) for Gate 3 final novelty verification.
