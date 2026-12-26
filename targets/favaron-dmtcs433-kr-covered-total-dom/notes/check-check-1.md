# Gate 1 Independent Verification — `favaron-dmtcs433-kr-covered-total-dom` (`check-1`)

**Verdict: PASS** (0 blocking defects; 0 non-blocking defects — 2 tiny expository notes only)

- **Target:** `targets/favaron-dmtcs433-kr-covered-total-dom/` (`owner: scout-3`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Odile Favaron, H. Karami, and S. M. Sheikholeslami, *"Total domination in $K_5$- and $K_6$-covered graphs"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)*, Vol. **10:1** (2008), pp. 35–42; received March 31, 2006, revised Dec 20, 2007, accepted Jan 18, 2008; `1365–8050 © 2008 DMTCS, Nancy, France`.
  - Downloaded `https://dmtcs.episciences.org/433/pdf` to `scratch/favaron08/paper.pdf`: `121,582` B, `8` pp., SHA-256 `fb79edbe00a5ee7ad042bff1eec9f784c2317ef634965490fcbb5c2213c9b20b` (exact match to `notes/novelty-scout-3.md`).
  - Visually inspected pp. 1–2 (`page_image` + `page_text`). The verbatim conjecture quote in `TARGET.md:21` matches PDF p. 36 word-for-word (*"In 2004, Cockayne, Favaron and Mynhardt [1] conjectured that every $K_r$-covered graph $G$ of order $n$ with no $K_r$-component satisfies $\gamma_t(G) \le \frac{2n}{r+1}$. They proved this conjecture for $r = 3, 4$. In this paper we prove it for $r = 5$ and $6$."*), and definitions match p. 35 (note also Theorem A on p. 36 confirms the good-clique characterization of minimal $K_r$-coverage).
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-3.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`arvind-0911.4337`, `istrate-1402.4338`, `pflueger-1103.4334`, and `tr06-036-exact-total-domatic` are unrelated). YAML frontmatter is valid (`status: candidate`, `owner: scout-3`, `outcome: disproved`, flat `source:`, `doi: "10.46298/dmtcs.433"`, canonical `vor_url`, `license:`, `identifiers:` list); `## Scope and Non-Claims` present; zero `file://` links, `notes/` links, `## Literature Check`, or internal telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Lemma 1 (deterministic reduction, $r \ge 3$, $k = r - 1 \ge 2$):** All four parts (a)–(d) verified line-by-line, including duplicate hyperedges ($e_i = e_j$ with distinct $z_i \ne z_j$ still leaves every surviving edge essential because $N_{G_2}(z_i) = e_i$ forces $e_i \cup \{z_i\}$ to be the unique $K_r$ containing $z_i$), isolated vertex removal, $s_0 = 0$, and $V(G_2) = \emptyset$. In (c), replacing $z_i \in D_1$ by $w_i \in e_i \setminus \{u_i\}$ (where $u_i \in e_i \cap D_1$ exists because $z_i \in V(G_1)$ has $N_{G_1}(z_i) = e_i$ and $|e_i| = r - 1 \ge 2$) strictly decreases $|D_1 \cap Z|$ without increasing $|D_1|$ and preserves total domination of all vertices including $z_i$, $w_i$, and $e_i$. In (d), non-adjacency of distinct $z_i, z_j$ and clique size $r$ force uniqueness of $z_i$ and disjointness of $e_i$ from all other $e_j$.
- **Analytical inequalities (1)–(3):** Verified exact.
- **Theorem 1 ($r \ge 1000$, $k = r - 1$, $\ell = 3$, $c = 10^6 r^2$, $m = 3c$, $\varepsilon = 1/(100r)$, $t = \lfloor \frac{8c}{r+1} + 2\varepsilon c \rfloor$):**
  - Parameter validity: $m = 3 \cdot 10^6 r^2 > 2k$, $1 \le t < \frac{401}{50r} c < 0.01 c$, $k < \frac{c}{100}$, so $m - t - k > 0$ and $\binom{m}{t}$, $\binom{m-t}{k}$, $\binom{m-k}{k}$ are all well-defined.
  - Step 1: $\mathbb{P}(z_i \text{ in } K_r\text{-comp}) \le (\binom{m-k}{k}/\binom{m}{k})^{c-1} \le e^{-k^2(c-1)/m} \le e^{-k^2/6}$ (since $c - 1 \ge c/2$). By Lemma 1(d) and linearity of expectation, $\mathbb{E}[s_0] \le c e^{-k^2/6}$. For $r \ge 1000$, $k^2 - 6r = r(r - 8) + 1 > 0$ and $e^r > r^2/2 \ge 500 r$, so Markov gives $\mathbb{P}(s_0 \ge \varepsilon c) < 100r/(500r) = 1/5$.
  - Step 2: $\beta = t/(3c) < 401/150000 < 27/10000$; $\beta' = t/(m - k) < 802/(299r) < 269/(100r) < 269/100000 < 1/2$; $k(\beta' + (\beta')^2) < 26972361/10^7 < 27/10$; $(1 - \beta')^k > e^{-27/10} > 1/15$ (exact $e^{27} < 15^{10}$). Using $10000/27 < 400 < e^6$ and monotonicity of $x \ln(e/x)$ on $(0, 1)$, $3\beta\ln(e/\beta) < 567/10000$, so $1/15 - 567/10000 = 1495/150000 > 9/1000$. Union bound over all $\binom{m}{t}$ $t$-subsets (every transversal of size $\le t$ extends to size $t$ since $t \le m$) gives $\mathbb{P}(\tau(H) \le t) < e^{-9c/1000} \le e^{-9000} < 2^{-9000} < 1/2$ (exact $e > 2$).
  - Step 3: Union bound $1/2 + 1/5 = 7/10 < 1$ yields a realization with integer $\tau(H) \ge t + 1$ and $s_0 < \varepsilon c$, so $\gamma_t(G_2) \ge \tau(H) - 2 s_0 > (t+1) - 2\varepsilon c > \frac{8c}{r+1} = \frac{2(m+c)}{r+1} \ge \frac{2|V(G_2)|}{r+1}$ (hence $V(G_2) \ne \emptyset$). Additivity of $\gamma_t$ over components produces a finite, simple, connected, minimally $K_r$-covered component $G_0 \not\cong K_r$ with $\gamma_t(G_0) > \frac{2|V(G_0)|}{r+1}$.
- **Corollary 2 ($r \ge 10^8$, $\ell = 1$, $m = c = 10^6 r^2$, $\varepsilon = 1/(100r)$, $t = \lfloor \frac{\ln r}{2r} c + 2\varepsilon c \rfloor$):**
  - Parameter validity and Step 1 verified ($e^{-(r-1)^2/2} < e^{-r} < 2/r^2 < 1/(500r)$ for $r \ge 10^8$).
  - Step 2 verified: $e^{18} < 10^8 < e^{19}$, $\beta < \frac{51\ln r}{100r}$, $\beta' < \frac{52\ln r}{100r} < \frac{1}{1000} < \frac{1}{2}$ (using $(\ln r)/r$ decreasing for $r \ge e$), $k(\beta'+(\beta')^2) < \frac{53}{100}\ln r$, $(1-\beta')^k > r^{-53/100}$. With $\beta_0 = \frac{51\ln r}{100r} \in (0, 1)$, $e/(0.51\ln r) < 3/9 < 1$ gives $\beta\ln(e/\beta) < \beta_0\ln(e/\beta_0) < \frac{51(\ln r)^2}{100r}$. Taylor term $u^6/6!$ at $u = \frac{47}{100}\ln r$ gives $\frac{47^6 \cdot 18^4}{720 \cdot 10^{12}} = \frac{1131558908377104}{720000000000000} > \frac{15}{10} > \frac{102}{100}$ (exact printed integers `47^6 = 10779215329` and `18^4 = 104976` confirmed), yielding $\mathbb{P}(\tau(H) \le t) < \exp(-500000 r^{147/100}) < 1/2$.
  - Step 3 verified: $\gamma_t(G_2) > \frac{c\ln r}{2r} = \frac{(2c)\ln r}{4r} \ge \frac{|V(G_2)|\ln r}{4r}$, and component averaging yields $G_0 \not\cong K_r$ with ratio $> \frac{(r+1)\ln r}{8r} > \frac{\ln r}{8} = \Omega(\ln r)$.
- **Tiny expository notes (non-blocking):**
  1. `COUNTEREXAMPLE.md:122` writes `(for \beta = 51\ln r / (100r), ...)` as shorthand for evaluating the strictly increasing upper bound at $\beta_0 := \frac{51\ln r}{100r} \ge \beta$; argument is completely valid.
  2. `COUNTEREXAMPLE.md:83,90` include parenthetical float illustrations (`e^{2.7} \approx 14.8797`, `e^6 \approx 403.4288`) that are unused by the proof, which relies exclusively on exact integer inequalities `e^{27} < 15^{10}` and `e^6 > 400`.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_favaron08.py`, written before reading `verify.py`, pure exact integer arithmetic, exit `0`):
  ```
  EXACT_INEQUALITIES_FAVARON08_OK
  LEMMA1_CLEANROOM_OK cases=5
  ```
- **External strict AST audit** on `targets/favaron-dmtcs433-kr-covered-total-dom/verify.py` (375 lines, read in full; banning `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`, all `Div`/`FloorDiv`/`Mod`/`Pow` ops, and non-stdlib imports):
  ```
  EXT_AST_HITS: [('Import', 25, ['ast']), ('Import', 26, ['pathlib'])]
  ```
  Spotless zero-float pure integer code (`int_pow`/`r_pow_int` use multiplication loops only).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/favaron-dmtcs433-kr-covered-total-dom/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  EXP_BOUNDS=PASS N=35 e27<15^10 e6>400 e18<10^8<e19
  THEOREM1_INEQUALITIES=PASS r>=1000 gap>9/1000
  COROLLARY2_INEQUALITIES=PASS r>=10^8
    LEMMA1_R3_MIXED: r=3 m=7 c=4 s0=1 n2=6 tau=3 gt=2 ok
    LEMMA1_R3_DUP: r=3 m=3 c=3 s0=0 n2=6 tau=1 gt=2 ok
    LEMMA1_R4_OVLP: r=4 m=6 c=3 s0=0 n2=8 tau=1 gt=2 ok
    LEMMA1_R4_WITH_K4: r=4 m=8 c=3 s0=1 n2=6 tau=2 gt=2 ok
    LEMMA1_R5_OVLP: r=5 m=6 c=2 s0=0 n2=8 tau=1 gt=2 ok
  LEMMA1_SUITE=PASS
  ALL_CHECKS=PASS
  ```

## Gate 2 Notes (for `watch-1`, already assigned)

- Primary check areas: `OCv2` / citers of Cockayne–Favaron–Mynhardt (*Ars Combin.* **71**, 2004, pp. 289–303), citers of Favaron–Karami–Sheikholeslami (`doi:10.46298/dmtcs.433`) and Kazemi (*Bull. Iranian Math. Soc.* **39**(4), 2013), Henning & Yeo (*Total Domination in Graphs*, 2013), and quoted Zenodo queries. Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
