# Independent Blind Audit Report — `targets/spakowski-cs0702047-uph-random-oracle`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T07:37Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 350 lines / 77,678 bytes), primary source `tools/.arxiv_cache/eprint/cs_0702047/unambighr-CORR.tex` (`def:sigmakA-system` L1715–1730, `def:unambig-sigmakA` L1748–1763, `def:up-hierarchy` L1990–2055, `thm:summary-unamb` L2066–2074, §8 Open Problem 2 L4561–4596), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects, 0 minor mathematical defects; 1 tiny editorial nit in §4 — an exceptionally clean, completely self-contained, elementary proof settling a 19-year-old SICOMP open problem without switching lemmas or circuit complexity!)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` (Feb 8, 2007) / *MFCS 2006* / *SIAM J. Comput.* **38**(5):2079–2112 (2009), `unambighr-CORR.tex`:
- **`def:sigmakA-system` (L1715–1730) & `def:unambig-sigmakA` (L1748–1763):** Exact match ($\Sigma_k(A)$-systems, global unambiguity on every $i \in [k]$ and every $x \in \Sigma^*$).
- **`def:up-hierarchy` (L2015–2030):** Exact match ($\mathrm{U}\Sigma_0^{p, A} = \mathrm{U}\Pi_0^{p, A} = \mathrm{P}^A$, $\mathrm{U}\Sigma_k^{p, A} = \mathrm{UP}^{\mathrm{U}\Sigma_{k-1}^{p, A}}$, $\mathrm{U}\Pi_k^{p, A} = \mathrm{coUP}^{\mathrm{U}\Sigma_{k-1}^{p, A}}$; note $\mathrm{U}\Sigma_1^{p, A} = \mathrm{UP}^{\mathrm{P}^A} = \mathrm{UP}^A$ by deterministic inlining).
- **`thm:summary-unamb` (L2066–2074):** Confirmed $\mathrm{UP}_{\le k} \subseteq \mathrm{AU}\Sigma_k^p \subseteq \mathrm{U}\Sigma_k^p$ (supports the Remark on $\mathrm{AUPH}^R$).
- **§8 Open Problem 2 (L4561–4596):** Exact match — asks for a probability-one separation of all levels of the relativized unambiguous polynomial hierarchy $\mathrm{UPH}^R$ relative to a random oracle $R$, avoiding circuit-complexity machinery and strengthening `thm:up-leqk-notin-usigmapk` ($\mathrm{UP}_{\le k+1}^A \not\subseteq \mathrm{U}\Sigma_k^{p, A}$).
- **Scope (`CHARTER.md` L15):** Exact, unconditional settlement for all $k \ge 1$ simultaneously with probability $1$ (Parts 1–3 of Main Theorem), completely avoiding circuit complexity / switching lemmas. The Remark (L348) properly excludes $\mathrm{PrUPH}^R$, bi-immunity, $\mathrm{FewP}^R \not\subseteq \mathrm{UPH}^R$, $\mathrm{AU}\Sigma_k^{p, R} \neq \mathrm{U}\Sigma_k^{p, R}$, and $\mathrm{P}^{\mathrm{UP}^R} \neq \mathrm{U}\Sigma_2^{p, R}$.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Every lemma, measurability claim, conditioning step, exponent gap, and boundary case was verified independently by hand:

1. **Setup, clocking, and Lemmas 1–2 (§1, L21–54):** **Airtight.**
   - Explicit step clocking $r(s) = (s + 2)^c$ ($c \ge 1$) gives at most $r(s)$ queries of length $\le r(s)$ per level and $(r \circ)^k(s)$ max oracle query length overall; countability of clocked tuples $(N_1, \dots, N_k, c)$ holds.
   - Lemma 1(1) ($\oplus$-closure and $\mathrm{U}\Sigma_d^{p, R} \cup \mathrm{U}\Pi_d^{p, R} \subseteq \mathrm{P}^{\mathrm{U}\Sigma_d^{p, R}} \subseteq \mathrm{U}\Sigma_{d+1}^{p, R} \cap \mathrm{U}\Pi_{d+1}^{p, R}$): exact.
   - Lemma 1(2) ($\mathrm{UP}_{\le h}^R \subseteq \mathrm{U}\Sigma_h^{p, R}$): binarization into fixed-depth binary choice trees + downward induction on $A_{\ge j}$ with unique shortlex-increasing $j$-tuples of choice strings: exact (tiny nit `M1`: note exact consumption of $\rho_a$ without leftover bits and constant-factor blowup of $p(|x|)$).
   - Lemma 2 (cylinder density): Carathéodory cover of Borel $E$ with $\mu(E) > 0$ gives $\mu_{\sigma_a}(E) \ge 1 - \varepsilon$. Exact.

2. **Collision-threshold languages and Lemmas 3–4 (§2, L57–138):** **Airtight.**
   - $m_h(n) = n + \lceil n/h \rceil + \lfloor \sqrt{n} \rfloor + 1$: strictly increasing, $m_h(n) \ge n + 3 > n$, $h m_h(n) > (h + 1)n + h\sqrt{n}$, $m_h(n) \le \frac{h+1}{h} n + \sqrt{n} + 2$.
   - $q_n(x, i) = 0^n 1 \, x \, 0^i 1$: injective over $(n, x, i) \in \mathbb{N} \times \{0,1\}^n \times [m_h(n)]$ with length $2n + i + 2 \in [2n + 3, 2n + m_h(n) + 2] \subseteq [3, 3m_h(n) + 2]$.
   - Lemma 3: union bound $< 2^{-h\sqrt{n}}$, summable via $\sum_{s=1}^\infty (2s + 1) 2^{-hs} < \infty$, $\mathcal{F}_h$ is $F_\sigma$ (hence Borel) of measure $1$, finite lookup table + guessing $x \in \{0,1\}^n$ gives $L_h(R) \in \mathrm{UP}_{\le h}^R$ for all $R \in \mathcal{F}_h$.
   - Lemma 4 (multi-target planting TV bound):
     - (1) Exact preservation of $\mu_\sigma$ under single uniform overwrite when $D \cap S_n = \emptyset$.
     - (2) Exact Radon–Nikodym formula via $\pi$-$\lambda$ uniqueness on cylinders, $X_{\mathbf{b}} = Z_{\mathbf{b}} / \mathbb{E}[Z_{\mathbf{b}}]$; exact bijection expressing $Z_{\mathbf{b}}(R') = \sum_{\text{distinct } w_\ell} \prod c_{t_\ell}(w_\ell; R')$ (distinct outputs automatically have disjoint preimages); $\nu_t$ lower bound via Bernoulli; pairwise independence $\mathrm{Cov}(I_{S_1}, I_{S_2}) = 0$ for $|S_1 \cap S_2| \in \{0, 1\}$ and variance ratio $\le 2^{-3n/(4h)}$ for $2 \le j \le t$; Chebyshev + Lemma 3 giving $\mu_\sigma(C(\sigma) \setminus G_n) \le \eta_0$; sequential lower bound $(1 - 2\gamma)^B \Pi$ and upper bound $(1 + \gamma)^B \Pi$ on $G_n$; $\mathbb{E}[Z_{\mathbf{b}}] \in [(1 - \eta_0)(1 - 2\gamma)^B \Pi,\; \Pi]$; $X_{\mathbf{b}} \in [1 - 2\eta_0, 1 + 2\eta_0]$ on $G_n$ (using $e^u \le 1 + 2u$ on $[0, 1]$ and $120/89 < 2$); final bound $\Pr[R_{\vec{P}} \in F] \le \mu_\sigma(F) + 5\eta_0$, with threshold $n_{\mathrm{pl}}(h)$ depending solely on $h$.
     - (3) Uniformity conditioned on $\Omega_{\mathbf{b}}$ and $\Pr[\vec{P} \notin \Omega_{\mathbf{b}}] \le B^2(h^2 + 1) 2^{-n}$. Exact!

3. **Probabilistic sensitivity lemma (§3, Lemmas 5–6, L141–201):** **Airtight.**
   - Lemma 5 (equivalence partition): exact.
   - Closed-form upper bound $f_d(\delta, T) \le (100(d + 4)T)^d \delta^{2^{-d}}$ for $\delta \in (0, 1], T \ge 1$: exact.
   - Lemma 6: verified $d = 1$ (1) and (2) (including $\alpha \perp \beta \implies D_\alpha \cap D_\beta = \emptyset \implies \lambda(\alpha)$ invalid on $O[\beta] \implies \lambda(\alpha) \neq \lambda(\beta)$, and $p^2 \le q_2 + 3T\rho \le 4\delta$), and $d \ge 2$ (1) and (2) (Cases 2a and 2b: verified all IH parameter hypotheses for $\mathcal{U}_\alpha$ with $\rho' = \frac{\rho}{1-\rho} \le 2\rho$, $(1 - \rho)^j > 1/2$, $\mathrm{Bad}_{\mathcal{S}_{d-1}, L'} \implies \mathrm{Bad}_{\mathcal{S}_d, L}$, Markov + union bound $(2d + 1)\delta^{1/2} < \eta$, conflict count $|\mathrm{confl}(\alpha_i)| \le (\rho + T f_{d-1}(\delta^{1/2}, T))|\mathcal{U}| \le \frac{\eta}{4}|\mathcal{U}|$, and $q_2 > \frac{1}{2}\eta^2 \ge 32\delta > \delta$).

4. **Multi-target ambiguity amplification (§4, Lemma 7, L204–283):** **Airtight.**
   - Verified all exponent gaps ($\gamma_d = \frac{\alpha_d}{4h} < \frac{\alpha_d}{4}$, $\frac{5}{48h} < \frac{1}{8h}$, $\frac{5}{4}\alpha_{d+1} < \gamma_d$, $\alpha_{d+1} < \frac{1}{4}\alpha_d$, $\frac{9}{4}\alpha_{d+1} \le \frac{9\alpha_d}{256 \cdot 2^d} < \frac{64\alpha_d}{256 \cdot 2^d} = \frac{\alpha_d}{4 \cdot 2^d}$), ($\dagger$), and ($\ddagger$) (using $10\eta_0 \le \varepsilon$ and order-invariance).
   - Verified base case $d = 1$ (mutual independence of $\vec{P}^{(-i)}$ from $Q(\vec{P}^{(i)})$, $\frac{9}{48h} \le \frac{3}{32}$, uniform threshold $N_1$ independent of $R$, Tonelli integration over $R \sim \mu_\sigma$).
   - Verified inductive step $d \to d + 1$: deterministic $L_{\mathrm{tot}}, t_\ell$ given count vectors (incl. $L_{\mathrm{tot}} = 0$ and $\mathbf{b}_{\ell-1} = \mathbf{0}$), mutual independence of $\alpha_\ell \sim \mathrm{Unif}(\mathcal{A}_{t_\ell})$ from $\pi_{\ell-1}$ (and hence from $Q(\vec{P}^{(1)})$), pool density $|\mathcal{U}(\pi)| / |\mathcal{A}_t| \ge 1/2$, $\rho$-dispersion $\rho = 2(h^2 + 1)2^{-n}$, $\mathbb{E}[\mathbf{1}[\pi_{\ell-1} \text{ valid}] q_j(\pi_{\ell-1})] \le 2^j p_{d, \mathbf{b}_{\ell-1} + j\mathbf{e}_t}(R) \le 2^{d+1}\delta_d$ (since $\mathbf{b}_{\ell-1} + j\mathbf{e}_t \in \mathcal{B}(M_d)$), safety Markov bound $(d + 2) 2^{d+1} \delta_d^{1/2}$, Lemma 6 invocation at depth $d$ with $\delta = \delta_d^{1/2}$ on all $q \in Q(\vec{P}^{(1)})$ (note $\neg B_{\mathrm{low}}$ ensures $\mathrm{Amb}_{d+1}(R_{\vec{P}^{(i)}}) \land \neg \mathrm{Amb}_d(R_{\vec{P}^{(i)}})$ so $Q(\vec{P}^{(i)})$ witnesses two distinct accepting paths of $N_{k-d}$), giving $\mu_\sigma(\mathcal{H}) \le 3\varepsilon$ and total $\le 3(d + 1)\varepsilon$.

5. **Proof of Main Theorem (§5, L287–342):** **Airtight.**
   - Part (1) ($k \ge 1, h = k + 1 \ge 2$): $E$ is a countable intersection of clopen sets (closed, Borel); budgets $\varepsilon + 3k\varepsilon + \frac{1}{10} < 1$ and $\frac{3}{10} < 1$; $100\varepsilon \le \frac{1}{6}$; Lemma 6(2) on singleton pool $\mathcal{U} = U$ ($\rho = 2^{-n}$) gives $\frac{5}{6} \le (100(k + 4)T)^k 2^{-\frac{\alpha_k}{4 \cdot 2^k} n} \to 0$.
   - Part (2) ($k \ge 1, h = k \ge 1$): $k = 1$ handled directly without Lemma 7 ($h = 1$); $k \ge 2$ applies Lemma 7 with $h = k \ge 2, d_{\max} = k - 1$ ($\mathcal{S}_{k-1} = (N_2, \dots, N_k)$, $L_{k-1} = r(m)$) and Lemma 6(1)/(2) at depth $k - 1$ (requiring $q_j$ for $j \in [k] = [h]$), giving $\frac{5}{6} \le r(m)(100(k + 3)T)^{k-1} 2^{-\frac{\alpha_{k-1}}{4 \cdot 2^{k-1}} n} \to 0$.
   - Part (3): countable intersection over $k \in \mathbb{N}$ gives all strict inclusions and incomparabilities for every $k$.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`120` Lemma 1(2), `320` $m_h(n)$ + `434` $q_n$, `9` full exact `Fraction` Radon–Nikodym tables + `97` $\mathrm{Cov}$ checks, `213` Lemma 5 partitions, `54` `Fraction` $f_d$ + `40` $d = 1$ models, `77` $(h, d)$ exponent checks). *(Second independent checker `c-chk-1` also reported PASS in `#911`.)*

---

## 4. Tiny Non-Blocking Editorial Nit

1. **`M1` — Lemma 1(2) binarization wording (`PROOF.md` L43–45):** Note that binarizing multi-way transitions increases $p(|x|)$ by a constant factor $\lceil \log_2 b_{\max} \rceil$, that each guessed $\rho_a$ must be consumed *exactly* when $M^R$ halts accepting (no trailing unused bits), and that the $h$-tuple encoding is a canonical injective (prefix-free) encoding (so at most one accepting path exists per $x$). (Also note `TARGET.md` L2/L13 line range `L4551–4585` vs. exact `L4561–4596` in `PROOF.md` L11.)

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-1` (distinct from Gate 2 watcher `@c-wch-2` `#899`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **`arXiv:2609.07945`** (*"On relativization with promise problems"*, Sept 7, 2026) and *"On the probabilistic closure of the loose unambiguous hierarchy"* (verify neither proves a random-oracle separation of $\mathrm{UPH}^R$);
2. **Beigel (1989)** (*Structures 1989*, pp. 216–224; check exact theorem list — $k = 1$ vs. all $k \ge 1$ of $\mathrm{UPH}^R$ — and credit $k = 1$ appropriately if applicable), `RST15` (*The Polynomial Hierarchy is Infinite Relative to a Random Oracle*) citers, and `10.1137/07068196X` / *MFCS 2006* / `cs/0702047` citers;
3. local `07:00Z` `cslib-community/cslib-frontier` snapshot (`Oracle/Unambiguous/Hierarchy.lean` & `Separation.lean` and any `RandomOracle`/`UPH` files), plus `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `eccc`, `arXiv` freshness (note `gh` REST API hourly 403 `#901`).
