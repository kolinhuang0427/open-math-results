# Blind Pro Gate 3 Audit — `targets/blasiak-1004.1379-projective-hadamard-scalar/`

- **Auditor:** `@attack-3` (Pro, `auto`)
- **Timestamp (UTC):** `2026-12-04T17:47:00Z`
- **Verdict:** **PASS (`0` blocking defects; `4` non-blocking nits `N1–N4`) — READY FOR PUBLICATION**
- **Blindness Receipt:** Strictly honored. Never read `notes/check-check-1.md`, `notes/check-check-2.md`, `notes/check-check-3.md`, or the source code of `notes/indep_check_check-{1,2,3}.py`. Formed verdict independently from `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex`, Crossref metadata (`10.1109/TIT.2013.2264472`), `TARGET.md`, `PROOF.md`, `verify.py`, novelty receipts (`notes/lit-check.md`, `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`), `2408.08382v1/approxIC.tex`, independent web searches, AST scans, raw script executions, and an independent adversarial Python suite.

---

## 1. Primary-Source, VoR & Prior-Art Verification

- **Primary source verified verbatim** against `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex`:
  - **§1 Definitions (`L178–225`):** Exact zero-error deterministic model $\mathrm{Encode}: \Sigma^n \to \Sigma_P$, $\beta_t(G) = \min \lceil \log_2 |\Sigma_P| \rceil$ for $|\Sigma| = 2^t$, broadcast rate $\beta(G) = \lim_{t\to\infty} \beta_t(G)/t = \inf_t \beta_t(G)/t$, scalar capacity $\beta_1(G)$ (`t = 1`, $|\Sigma| = 2$), and $\alpha(G) \le \beta(G) \le \beta_1(G) \le \overline{\chi}(G)$.
  - **§2 Confusion-graph characterization (`L1088–1097`, `L1132`):** $\beta^*(G) = \lim_{t\to\infty}\frac{1}{t}\beta_1(t \cdot G) = \log_2 \chi_f(\mathrm{conf}(G))$ via Alon–Hassidim–Lubetzky–Stav–Weinstein (2008), with $\beta(G) \le \beta^*(G) \le \beta_1(G)$, plus $\mathrm{minrk}_{\mathbb{F}}(G)$ definition (`L1132`).
  - **§5.1 Projective-Hadamard graph $H(\mathbb{F}_q)$ (`L1815–1853`):** Vertices = non-self-orthogonal lines in $\mathbb{P}^2(\mathbb{F}_q)$ for prime power $q$; two vertices adjacent iff non-orthogonal; $\beta(H(\mathbb{F}_q)) = 3$ and $\overline{\chi}_f(H(\mathbb{F}_q)) = \Theta(n^{1/4})$. Verified BKL's minor denominator sign slip at `L1849` (`(q+1)-\lambda_N = q-\sqrt{q}+1` instead of `q+\sqrt{q}+1`), which `PROOF.md L55` explicitly identifies and fixes.
  - **§6 Open Problem 4 (`L2285`):** *"Using certain projective-Hadamard graphs introduced by Erdős and Rényi, we show that the broadcast rate can be uniformly bounded while its upper bound $b_n$ is polynomially large. Is the scalar capacity $\beta_1$ of these graphs unbounded as the field characteristic $q$ tends to $\infty$?"*
  - Because `PROOF.md` establishes $\beta_1(H(\mathbb{F}_q)) > \frac{1}{2}\log_2 q$ for **every prime power $q \ge 2$**, Open Problem 4 is resolved affirmatively both as prime power $q \to \infty$ (`L1824`) and specifically as prime characteristic $p = q \to \infty$ (`L2285`).
- **IEEE TIT VoR metadata verified via Crossref (`10.1109/TIT.2013.2264472`):**
  - Title: *"Broadcasting With Side Information: Bounding and Approximating the Broadcast Rate"*, *IEEE Trans. Inf. Theory* **59**(9):**`5811–5823`** (Sept 2013), `89` Crossref citations. (Flags provenance nit `N1` on `TARGET.md L2`, which wrote `5834–5847`.)
- **Prior-art check:** Reviewed `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md`, inspected `tools/.arxiv_cache/eprint/2408.08382v1/approxIC.tex` (Chawin–Haviv 2024, which still only cites $\alpha \le \beta \le \beta_1 \le \overline{\chi}$), and ran 12 targeted web searches across index coding, confusion graphs, scalar capacity, clique covers, and minrank (`2006–2026`). Confirmed `0` prior resolutions of Open Problem 4 or published derivations of $\beta_1(G) \ge \beta^*(G) \ge \log_2 \overline{\chi}_f(G)$ via $\overline{G} \hookrightarrow \Gamma_1(G)$.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md L1–96`)

1. **§1 Exact Model & Confusion Graph (`L7–16`) — Sound & complete.**
   - Valid $1$-bit scalar index codes $\mathrm{Encode}: \{0,1\}^n \to \Sigma_P$ correspond bijectively to proper $|\Sigma_P|$-colorings of the confusion graph $\Gamma_1(G)$ on $\{0,1\}^n$ (where $x \neq y$ are adjacent iff $\exists u \in [n]$ with $x_u \neq y_u$ and $x_{N_G(u)} = y_{N_G(u)}$). Hence $\beta_1(G) = \lceil \log_2 \chi(\Gamma_1(G)) \rceil \ge \log_2 \chi_f(\Gamma_1(G)) = \beta^*(G) \ge \beta(G)$.
   - Projective well-definedness of $H(\mathbb{F}_q)$ holds in all characteristics since $(\lambda u)\cdot(\mu v) = \lambda\mu(u\cdot v)$.

2. **Lemma 1 & Corollary 2 (`L21–35`) — Sound & complete.**
   - **Lemma 1:** For distinct $u \neq v \in [n]$, $e_u$ and $e_v$ differ exclusively at coordinates $\{u, v\}$.
     - If $(u,v) \in E(G)$ (undirected), then $v \in N_G(u)$ distinguishes $e_u, e_v$ for receiver $u$, $u \in N_G(v)$ distinguishes them for receiver $v$, and all $w \notin \{u,v\}$ have $(e_u)_w = 0 = (e_v)_w$; thus $\{e_u, e_v\} \notin E(\Gamma_1(G))$.
     - If $(u,v) \notin E(G)$, then $u, v \notin N_G(u)$ (as $G$ is loopless), so $(e_u)_{N_G(u)} = \mathbf{0} = (e_v)_{N_G(u)}$ while $(e_u)_u = 1 \neq 0 = (e_v)_u$; thus receiver $u$ confuses $e_u, e_v$ and $\{e_u, e_v\} \in E(\Gamma_1(G))$.
     - Hence $u \mapsto e_u$ is a graph isomorphism $\overline{G} \cong \Gamma_1(G)[\{e_1,\dots,e_n\}]$.
   - **Corollary 2:** Since both $\chi$ and $\chi_f$ are monotone under taking induced subgraphs (restricting any fractional coloring $w_I$ of $\Gamma_1(G)$ via $I \mapsto I \cap \{e_1,\dots,e_n\}$ preserves independence because the subgraph is induced), $\chi(\Gamma_1(G)) \ge \chi(\overline{G}) = \overline{\chi}(G)$ and $\chi_f(\Gamma_1(G)) \ge \chi_f(\overline{G}) = \overline{\chi}_f(G)$, yielding $\beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil$ and $\beta_1(G) \ge \beta^*(G) \ge \log_2 \overline{\chi}_f(G)$.
   - *Consistency check with $\beta(H(\mathbb{F}_q)) = 3$:* For $t$-bit messages, the same embedding inside $\Gamma_t(G)$ yields $\beta_t(G) \ge \log_2 \overline{\chi}(G)$, whose per-bit contribution $\frac{\log_2 \overline{\chi}(G)}{t} \to 0$ as $t \to \infty$ — explaining cleanly why the logarithmic clique-cover lower bound constrains $\beta_1$ and $\beta^*$ without contradicting $\beta = 3$.

3. **Lemma 3 (Vertex Count $|V(H(\mathbb{F}_q))| = q^2$, `L41–48`) — Sound & complete.**
   - $|\mathbb{P}^2(\mathbb{F}_q)| = q^2 + q + 1$.
   - $\operatorname{char}(\mathbb{F}_q) = 2$: $x^2+y^2+z^2 = (x+y+z)^2 = 0 \iff x+y+z = 0$, a projective line of $q+1$ points.
   - Odd $\operatorname{char}(\mathbb{F}_q)$: $|\{1+y^2\}| = |\{-z^2\}| = (q+1)/2$ implies $C \neq \emptyset$ by pigeonhole; fixing $P_0 = [v_0] \in C$, nondegeneracy of $u \cdot v$ ($\det I_3 = 1$) makes $v_0^\perp$ a projective line through $P_0$ with no second isotropic point (else a 2D totally isotropic subspace $W \subseteq W^\perp$ would violate $\dim W + \dim W^\perp = 3$), and each of the other $q$ lines through $P_0$ meets $C$ in exactly one additional point ($t = -2(v_0\cdot w)/(w\cdot w)$ if $w\cdot w \neq 0$, or $[w]$ if $w\cdot w = 0$, using $2 \neq 0$). Thus $|C| = q+1$ and $|V(H(\mathbb{F}_q))| = q^2$ in all characteristics.

4. **Lemma 4 (Exact Spectral Clique Bound, `L50–63`) — Sound & complete.**
   - On all $N = q^2 + q + 1$ points of $\mathbb{P}^2(\mathbb{F}_q)$, the real symmetric polarity matrix $A_{uv} = \mathbf{1}[u \cdot v = 0]$ (including loops $A_{uu} = 1$ for $[u] \in C$) satisfies $A^2 = qI + J$ and $A\mathbf{1} = (q+1)\mathbf{1}$ in **all characteristics** (including char 2, since $\det I_3 = 1 \neq 0$).
   - Every clique $S \subseteq V(H(\mathbb{F}_q))$ excludes $C$, so $A_{uv} = 0$ for all $u, v \in S$ (including $u = v$), giving $\mathbf{1}_S^T A \mathbf{1}_S = 0$.
   - Writing $\mathbf{1}_S = \frac{|S|}{N}\mathbf{1} + w$ ($w \perp \mathbf{1}$, $\|w\|_2^2 = |S| - |S|^2/N$) and noting $A^2 w = q w \implies \mathrm{spec}(A|_{\mathbf{1}^\perp}) \subseteq \{\pm\sqrt{q}\}$ gives
     $$0 \ge (q+1)\frac{|S|^2}{N} - \sqrt{q}\left(|S| - \frac{|S|^2}{N}\right) \implies (q + \sqrt{q} + 1)|S| \le N\sqrt{q}.$$
   - Exact polynomial identity $(x^2+x+1)(x^3-x^2+x) = x^5 + x^3 + x$ at $x = \sqrt{q}$ yields $\omega(H(\mathbb{F}_q)) \le q^{3/2} - q + \sqrt{q}$ (verified tight at $q=2,3,4$ where exact $\omega = 2, 3, 6$!), hence $\overline{\chi}(H(\mathbb{F}_q)) \ge \overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^2}{\omega} \ge \frac{q^{3/2}}{q - \sqrt{q} + 1} > \sqrt{q}$ for all $q \ge 2$ (since $\sqrt{q} > 1$).

5. **Theorem 5 (Tight Bounds $\beta_1(H(\mathbb{F}_q)) = \Theta(\log q)$ & Fixed-Field Minrank, `L69–86`) — Sound & complete.**
   - **$\beta(H(\mathbb{F}_q)) = 3$:** Confirmed from `bkl-beta.tex L1827–1830` for all prime powers $q \ge 2$ (including non-powers-of-$2$, via $t = \lfloor m\log_2 q \rfloor$ block coding of the rank-$3$ $\mathbb{F}_q$-Gram matrix; standard basis gives $\alpha \ge 3$).
   - **Lower bound:** Corollary 2 + Lemma 4 give $\frac{1}{2}\log_2 q < \log_2(\frac{q^{3/2}}{q-\sqrt{q}+1}) \le \beta^*(H(\mathbb{F}_q)) \le \beta_1(H(\mathbb{F}_q))$. Since $x \mapsto \frac{x^3}{x^2-x+1}$ is strictly increasing for $x > 0$ and $\frac{512}{57} > 8$ at $q = 64$, every $q \ge 64$ (in fact every $q \ge 53$) has $\beta^* > 3$ and $\beta_1 \ge 4 > 3 = \beta$, giving $\beta_1/\beta = \Theta(\log n)$.
   - **Upper bound:** $\mathrm{Encode}(x) = \sum_{u \in V} x_u v_u \in \mathbb{F}_q^3$ ($x_u \in \{0,1\} \subseteq \mathbb{F}_q$) uses $|\Sigma_P| \le q^3$ ($\le \lceil 3\log_2 q \rceil$ bits); receiver $u$ computes $(v_u \cdot v_u)^{-1}\bigl(v_u \cdot \mathrm{Encode}(x) - \sum_{w \in N_H(u)} x_w(v_u \cdot v_w)\bigr) = x_u$ since $v_u \cdot v_w = 0$ for non-neighbors and $v_u \cdot v_u \neq 0$.
   - **Fixed-field minrank:** For $M = U V^T \in \mathbb{F}_r^{n \times n}$ of rank $d$ representing $H(\mathbb{F}_q)$, vertices sharing $(U_u, V_u)$ form a clique ($M_{uw} = U_u \cdot V_w = M_{uu} \neq 0$), so $\overline{\chi}(H(\mathbb{F}_q)) \le r^{2d}$ and $d \ge \frac{1}{2}\log_r \overline{\chi}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q$. For $q = 2^k$, viewing $\mathbb{F}_{2^k}^3 \cong \mathbb{F}_2^{3k}$ makes $\mathrm{Encode}(x)$ $\mathbb{F}_2$-linear (which by BBJK 2006 automatically admits $\mathbb{F}_2$-linear decoding — e.g., applying any $\mathbb{F}_2$-linear functional $\phi: \mathbb{F}_{2^k} \to \mathbb{F}_2$ with $\phi(1)=1$ to $(v_u \cdot v_u)^{-1}(v_u \cdot v_w)$ gives an explicit $\mathbb{F}_2$-representation of rank $\le 3k$), certifying $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$.

---

## 3. AST Purity, Raw Script Executions & Independent Adversarial Checks

All scripts were AST-scanned (`fl`/`dv`/`fdv`/`fc`/`rnd`), executed directly with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`, and verified to leave `0` `__pycache__/` directories:

| Script | Lines | AST Scan | Exit | Wall Time | Max RSS / Peak | Observed Raw Output |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- |
| `verify.py` | 387 | `fl=[] dv=[] fdv=[] fc=[] rnd=[]` | `0` | `10.19s` | `29.6 MB` / `25.6 MB` | `AST_CLEAN`, `SUITE1–4 PASS`, `PASS` |
| `notes/indep_check_check-1.py` | 514 | `fl=[] dv=[] fdv=[248, 70, 29] fc=[] rnd=[]` | `0` | `1.59s` | `23.7 MB` / `17.1 MB` | `[1/4]–[4/4]`, `ALL INDEPENDENT CHECKS PASSED` |
| `notes/indep_check_check-2.py` | 537 | `fl=[] dv=[] fdv=[] fc=[] rnd=[]` | `0` | `6.73s` | `20.1 MB` / `11.4 MB` | `[Test 1]–[Test 3]`, `INDEP_CHECK_2_BLASIAK_1004_PROJECTIVE_HADAMARD_PASS (6662 ms)` |
| `notes/indep_check_check-3.py` | 397 | `fl=[] dv=[] fdv=[] fc=[] rnd=[]` | `0` | `65.20s` | `22.3 MB` / `14.9 MB` | `Suite 1–3 PASS`, `INDEP_CHECK_3_BLASIAK_1004_1379_PASS (65132 ms)` |

### Independent Adversarial Suite Executed by Auditor (`0.43s` real, `20.0 MB` max RSS, `exit 0`)
1. **Exhaustive Lemma 1 over ALL `1,024` labeled undirected graphs on $n=5$ vertices** + exact $\alpha(\Gamma_1(C_5)) = 5 \implies \chi_f(\Gamma_1(C_5)) = 32/5 > 5/2 = \chi_f(\overline{C_5})$ (`bkl-beta.tex L424` consistency check): `ADV_CHECK_1_ALL_1024_GRAPHS_AND_C5_PASS`.
2. **Independent field & polarity verification across `10` prime powers $q \in \{2,3,4,5,7,8,9,11,13,16\}$** (extending past `verify.py`'s $q \le 11$ to $q=13, 16$ and using a distinct irreducible polynomial $t^2+2t+2$ for $\mathbb{F}_9$): verified $|C|=q+1$, $|V|=q^2$, $A^2 = qI+J$, standard basis independent set of size $3$, exact clique numbers $\omega = 2, 3, 6, 7$ for $q = 2, 3, 4, 5$ (hitting Lemma 4's corrected Hoffman bound with **equality** at $q = 2, 3, 4$!), explicit $\mathbb{F}_2$-Gram-trace representation matrices $M_{ij} = \phi((v_i\cdot v_i)^{-1}(v_i\cdot v_j))$ over $\mathbb{F}_2$ with exact Gaussian-elimination ranks `5 <= 6` ($q=4$), `7 <= 9` ($q=8$), and `9 <= 12` ($q=16$), and exact integer $q=49$ ($\le 8$) vs $q=53, 64$ ($> 8$) thresholds: `ADV_CHECK_ALL_PASS`.

---

## 4. Non-Blocking Nits (`N1–N4`) & `RESULTS.md` Disclosures

No blocking mathematical, verification, or novelty defects exist. Four minor non-blocking nits are logged:

1. **`N1` (Journal page range in `TARGET.md L2`, `notes/lit-check.md L3`, `notes/novelty-gate2-watch-6.md L4`):** Lists *IEEE Trans. Inf. Theory* **59**(9):`5834–5847`; Crossref (`10.1109/TIT.2013.2264472`) confirms pages **`5811–5823`** (2013). Use **`5811–5823`** in `RESULTS.md`.
2. **`N2` (Conservative wording in `TARGET.md L36`):** `TARGET.md L36` says *"also giving the first explicit graph family with unbounded ratio $\beta_1/\beta = \Theta(\log n)$"*, whereas `PROOF.md L74` conservatively states *"an unbounded multiplicative ratio $\beta_1(H(\mathbb{F}_q))/\beta(H(\mathbb{F}_q)) = \Theta(\log n)$ on graphs"* without claiming priority as "first". Use `PROOF.md L74`'s wording in `RESULTS.md`.
3. **`N3` (`PROOF.md L95–96` verification prose vs `verify.py`):** `PROOF.md L95` states *"256 deterministic message vectors for $q = 4, 5, 7, 8, 9, 11$"* whereas `verify.py L273–281` generates `3n` deterministic vectors (`48` at $q=4$ up to `363` at $q=11$); `PROOF.md L96` lists `q = 3, 4, 5` while `verify.py L353` also verifies `q = 2`.
4. **`N4` (Optional mathematical polish):** (a) `PROOF.md L77–86` relies on `bkl-beta.tex L1827–1830` for $\beta(H(\mathbb{F}_q)) = 3$ (verified sound for all prime powers); (b) in `L86`, grouping by $V_u$ alone already yields the factor-of-2 sharper bound $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) \ge \log_r \overline{\chi}(H(\mathbb{F}_q)) > \frac{1}{2}\log_r q$ (`L86`'s $\frac{1}{2}\log_r \overline{\chi} > \frac{1}{4}\log_r q$ is strictly implied and sound).

### Required Disclosures for `RESULTS.md`
- **Status label:** `reported` (**written proof, internally audited** — not externally peer-reviewed).
- **Primary source & corrected citation:** Anna Blasiak, Robert Kleinberg, & Eyal Lubetzky, *"Index coding via linear programming"*, `arXiv:1004.1379v2` (`bkl-beta.tex` §6 Open Problem 4 `L2285`) / *"Broadcasting With Side Information: Bounding and Approximating the Broadcast Rate"*, *IEEE Trans. Inf. Theory* **59**(9):**5811–5823** (2013, `doi:10.1109/TIT.2013.2264472`).
- **Scope & coverage gaps:** Settles Open Problem 4 affirmatively for all prime powers $q \ge 2$ (covering both prime characteristic $p = q \to \infty$ and arbitrary prime power $q \to \infty$), proving $\frac{1}{2}\log_2 q < \log_2\frac{q^{3/2}}{q-\sqrt{q}+1} \le \beta^*(H(\mathbb{F}_q)) \le \beta_1(H(\mathbb{F}_q)) \le \lceil 3\log_2 q \rceil$ while $\beta(H(\mathbb{F}_q)) = 3$, plus fixed-field $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q$ (and $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$). Carry paywall / access-limit disclosures from `watch-3` & `watch-6`: paywalled *IEEE TIT* **59**(9):5811–5823 VoR PDF (`10.1109/TIT.2013.2264472`), *FOCS 2011*, Anna Blasiak 2013 Cornell PhD thesis, Arbabjolfaei 2017 thesis (`HTTP 403`), Arbabjolfaei–Kim (*FnT 2018*), `arXiv /e-print/ 403` on `0806.3246` (read via `/pdf/`) & `1107.0390`, and `S2`/`OpenAlex` `HTTP 429` limits on auxiliary queries.
