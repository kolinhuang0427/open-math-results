# Independent Pro Audit (R1) — `salo-1310.0650-subshift-games`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **2 tiny cosmetic nits (`N1`–`N2`)**.
- **Verification Label:** `"written proof, internally audited"` (infinite-family counterexample proof for all $|S| \ge 3$ and every $\delta > 0$, plus sharp asymptotic threshold $H(1/|S|)$ and exact finite-case/bigint verification)
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/salo-1310.0650-subshift-games/verify.py` (exit `0`, empty stderr, `PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/salo-1310.0650-subshift-games/TARGET.md`: `f3b36b245162084898092d46b165dd97b740a64ec5a44c80f4c435a42baab836` (`f3b36b24`, 35 lines, 4,262 bytes, trailing NL)
  - `targets/salo-1310.0650-subshift-games/COUNTEREXAMPLE.md`: `27889aed24355ded0e4f73582e6000f662ec0e0f5057ad1de2f98ab08d02dd99` (`27889aed`, 117 lines, 16,826 bytes, trailing NL)
  - `targets/salo-1310.0650-subshift-games/verify.py`: `a93640fd099bcd4dca2596ae725b8f8e3227069faec56a5277c9eaa2921d024a` (`a93640fd`, 306 lines, 11,623 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1310.0650.src`: `20d635168aa9b0f9eb2aa8feb2c71260a32654f22e11c8ee4dc71cf9d0b7281f` (`20d63516`, 118,672 bytes); unpacked `WhoWinsJournalFinal.tex`: `a79c9fd8b4e179ebdfa0354b950c92494faa5795a97b4ee4498c867d2389eee7` (`a79c9fd8`, 761 lines, 71,231 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1310.0650.src` (`WhoWinsJournalFinal.tex`, *Fundamenta Informaticae* 132(1):131–152, 2014):
- **Conjecture (`WhoWinsJournalFinal.tex:L631–633`):**
  > *"Fix the alphabet $S$. For all $\epsilon > 0$ there exists $\delta > 0$ such that if $X \subset S^\mathbb{X}$ is a subshift with $h(X) > \log_2 |S| - \delta$, then $h(W(X)) > 1 - \epsilon$."*
  Matches `TARGET.md:L14` and `COUNTEREXAMPLE.md:L16` character for character.
- **Definitions (`WhoWinsJournalFinal.tex:L64–185, L550–606`):** One- and two-directional subshifts $S^\mathbb{X}$ ($\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$), entropy $h(X) = \lim_{n \to \infty} \frac{1}{n}\log_2 |\mathcal{B}_n(X)|$, mixing SFTs, word games $(S, n, X, a)$, winning shift $W(X)$ (both $\mathbb{X} = \mathbb{N}$ via `Prop. 1` at `L173` and $\mathbb{X} = \mathbb{Z}$ via `Def.` at `L179–182`), Corollary `cor:BinaryEntropy` (`L569`), and counting winning shift $\tilde W(X)$ (`prop:IlkkasGeneralization` + Corollary, `L583, L605`) all match verbatim. Independently confirmed that `h(\tilde W(X)) = h(X)` holds for $\mathbb{X} = \mathbb{Z}$ as well as $\mathbb{X} = \mathbb{N}$ (via the variational principle on the maximal surjective subshift $\bigcap_k \sigma^k(Y)$), and note that Theorem 1 (the disproof) does not even depend on $\tilde W(X)$.

---

## 2. Independent Line-by-Line Mathematical Verification

- **Preliminary Lemma — Gibbs Inequality (`COUNTEREXAMPLE.md:L20–27`):** **PASS.** Algebraic identity $D_{\mathrm{KL}}(t \| 1/d) = \log_2 d - H(t) - (1 - t)\log_2(d - 1)$ and strict positivity $D_{\mathrm{KL}}(t \| 1/d) > 0$ for $t \in (0, 1) \setminus \{1/d\}$ via $\ln x < x - 1$ are completely airtight; specialization $d = 2$ gives $H(p) < 1$ for $p \in (0, 1/2)$.
- **Theorem 1 — Disproof for all $|S| \ge 3$ (`COUNTEREXAMPLE.md:L29–81`):** **PASS.**
  - Parameters $\eta \in (0, \frac{1}{2} - \frac{1}{d})$, $p = \frac{1}{d} + \eta \in (\frac{1}{d}, \frac{1}{2})$, $\varepsilon = 1 - H(p) > 0$, $s = \lceil 2/\eta \rceil$, $L = \max\{\lceil 1/\delta \rceil + 1, \lceil 8(d-1)/(d^2 \eta^2) \rceil\}$, $m = sL$, and $X_m = \mathcal{X}_{F_m}$ ($F_m = \{w \in S^m : |w|_b > pm\}$) are well-defined for all $d \ge 3$ and $\delta > 0$.
  - *Step 1 (Nonempty, mixing, downward-closed SFT):* $a^\mathbb{X} \in X_m$; for any $u, v \in \mathcal{B}(X_m)$ and $k \ge m$, no length-$m$ factor of $u a^k v$ meets both $u$ and $v$, so every length-$m$ factor has at most $pm$ occurrences of $b$ (mixing with distance $\le m$); downward closed when $b$ is maximal in $S$.
  - *Step 2 ($h(X_m) > \log_2 d - \delta$):* For $Y_L \subseteq S^\mathbb{X}$ of concatenations from $G_L = \{u \in S^L : |u|_b \le (\frac{1}{d} + \frac{\eta}{2})L\}$, every length-$m$ window at offset $i = j_0 L + r$ ($j_0 \in \mathbb{X}, 0 \le r < L$) splits into $s$ blocks ($r = 0$) or a length-$(L-r)$ suffix, $s - 1$ complete blocks, and a length-$r$ prefix ($1 \le r < L$), giving $|w|_b \le L + (s - 1)(\frac{1}{d} + \frac{\eta}{2})L \le sL(\frac{1}{d} + \frac{\eta}{2} + \frac{1}{s}) \le pm$ since $s \ge 2/\eta$; thus $Y_L \subseteq X_m$ for both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$. Padding $(G_L)^q$ with $a^L$ gives $|\mathcal{B}_{qL}(X_m)| \ge |G_L|^q$. Exact coordinate variance $\frac{L(d-1)}{d^2} d^L$ and Chebyshev's inequality give $|S^L \setminus G_L| \le \frac{4(d-1)}{d^2 \eta^2 L} d^L \le \frac{1}{2} d^L$, so $|G_L| \ge \frac{1}{2} d^L$ and $h(X_m) \ge \log_2 d - \frac{1}{L} > \log_2 d - \delta$.
  - *Step 3 ($h(W(X_m)) \le H(p) = 1 - \varepsilon$):* For any $u \in \mathcal{B}_m(W(X_m))$, $u \in W(\mathcal{B}_m(X_m))$ (both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$). Playing constant $s_B \equiv b$ forces $|u|_B \le |w|_b \le pm$, so $|\mathcal{B}_m(W(X_m))| \le \sum_{j=0}^{\lfloor pm \rfloor} \binom{m}{j} \le p^{-pm}(1-p)^{-(1-p)m} = 2^{H(p)m}$ (using $0 < \frac{p}{1-p} < 1$). Submultiplicativity $|\mathcal{B}_{qm}(W(X_m))| \le |\mathcal{B}_m(W(X_m))|^q$ gives $h(W(X_m)) \le H(p) = 1 - \varepsilon$. Concrete ternary witness ($d = 3, \eta = 1/30, p = 11/30, \varepsilon = 1/20, 30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$) verified exact.
- **Theorem 2 — Exact sharp threshold $H(1/d)$ (`COUNTEREXAMPLE.md:L83–109`):** **PASS.**
  - Upper bound ($\le H(1/d)$): $d = 2$ via full shift ($H(1/2) = 1$); $d \ge 3$ by letting $\eta \to 0^+$ in Theorem 1.
  - Lower bound ($\ge H(1/d)$): Reduces to downward-closed $\tilde X = \tilde W(X) \subseteq \{1, \dots, d\}^\mathbb{X}$; constant-$1$ strategy for $A$ verifies $\pi(\mathcal{B}_n(\tilde X)) \subseteq \mathcal{B}_n(W(X))$ for both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$ (checked $\tilde X_\mathbb{N}$ is downward closed when $\tilde X \subseteq \{1, \dots, d\}^\mathbb{Z}$ is downward closed); Chernoff/KL bound $|A_n| \le 2^{(\log_2 d - 2\delta)n}$ for $t = \frac{1}{d} - \gamma \in (0, 1/d)$ (since $\frac{t(d-1)}{1-t} < 1$) and fiber bound $|B_n| \le |\mathcal{B}_n(W(X))|(d - 1)^{(1 - t)n}$ (valid for all $d \ge 2$) yield $h(W(X)) \ge \log_2 d - (1 - \frac{1}{d})\log_2(d - 1) - \delta - \gamma\log_2(d - 1) = H(1/d) - \delta - \gamma\log_2(d - 1) > H(1/d) - \varepsilon$.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`COUNTEREXAMPLE.md:L117` vs `verify.py:L270`):** Summary bullet says *"randomized downward-closed languages ($n = 4, 5$)"*, whereas `verify.py:L270` runs `for n in (3, 4):` ($30$ languages total). Purely cosmetic.
- **`N2` (`COUNTEREXAMPLE.md:L90`):** Contains raw LaTeX reference `Proposition~\ref{prop:IlkkasGeneralization}` inside Markdown prose. Purely cosmetic.

---

## 4. Computational Verification

- **Author's `verify.py` execution:**
  - Command: `.venv/bin/python -B -W error -u targets/salo-1310.0650-subshift-games/verify.py`
  - Output: exit `0`, empty stderr, `PASS baseline=OK sft_minimax=4 var_ids=36 win_cfgs=9 G_1600_ratio>=1/2(bits=2536/2536) H(11/30)<19/20=OK H(1/3)<23/25=OK bsum_600=OK kl_cases=4 proj_dc=30`.
  - External AST & file check: `nodes=2897`, stdlib-only imports `['fractions', 'math', 'random']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=4`, `ast.Pow=22` (exact integer/Fraction powers), `ast.Mod=0`, `asserts=30`, trailing LF verified on all 3 files.

---

## 5. Gate 3 Caveats

- **Paywalled VoR & 2014–2026 citation sweep:** Check *Fundamenta Informaticae* **132**(1):131–152 (2014) VoR (`doi:10.3233/FI-2014-1037`), retry `S2` (`429` in Gate 1) and `OpenAlex`, and inspect all 2014–2026 citers (`arXiv:2106.07249` Peltomäki–Salo, `arXiv:2310.19759` Hellouin de Menibus–Pallen, `10.3390/axioms10020077` Salo 2021, Marcus–Törmä 2020, Meir 2023/2025) plus Salo & Törmä's subsequent symbolic-dynamics / winning-shift papers up to Dec 2026 to confirm no prior disproof or $H(1/|S|)$ threshold theorem was published.
