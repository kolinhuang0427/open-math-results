---
source: Anna Blasiak, Robert Kleinberg, and Eyal Lubetzky, "Index coding via linear programming", arXiv:1004.1379v2 (`bkl-beta.tex`: Section 1 L178–225 & L246–249; Section 5.1 L1815–1853 `thm-beta-chif-gap`; Section 6 Open problems L2285) / "Broadcasting With Side Information: Bounding and Approximating the Broadcast Rate", IEEE Trans. Inf. Theory 59(9):5811–5823, 2013 (`doi:10.1109/TIT.2013.2264472`)
status: reported
owner: scout-11
updated: 2026-12-04T17:54:00Z
identifiers: arXiv:1004.1379v2, doi:10.1109/TIT.2013.2264472
---

# Blasiak–Kleinberg–Lubetzky (2010/2013) Open Problem 4: Unbounded Scalar Capacity of Projective-Hadamard Graphs

## Verbatim Primary-Source Statement

From `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex`:

- **Scalar capacity $\beta_1$ and broadcast rate $\beta$ (`L178–204`, `L220–224`):**
  > "the server holds $n$ messages $x_1,\ldots,x_n \in \Sigma$ where $|\Sigma|> 1$, and there are $m$ receivers $R_1,\ldots,R_m$. Receiver $R_j$ is interested in one message, denoted by $x_{f(j)}$, and knows some subset $N(j)$ of the other messages. A solution of the problem must specify a finite alphabet $\Sigma_P$ to be used by the server, and an encoding scheme $\mathrm{Encode}: \Sigma^n \to \Sigma_P$ such that, for any possible values of $x_1,\ldots,x_n$, every receiver $R_j$ is able to decode the message $x_{f(j)}$ from the value of $\mathrm{Encode}(x_1,\ldots,x_n)$ together with that receiver's side-information. The minimum encoding length $\ell = \lceil \log_2 |\Sigma_P|\rceil$ for messages that are $t$ bits long (i.e.~$|\Sigma|=2^t$) is denoted by $\beta_t(G)$ ... $\beta(G) \triangleq \lim_{t\to\infty}\frac{\beta_t(G)}{t} = \inf_t \frac{\beta_t(G)}{t}$ ... In Network Coding terms, $\beta$ is the *vector* capacity whereas $\beta_1$ is a *scalar* capacity."
  > "Letting $\alpha(G),\overline{\chi}(G)$ denote the independence and clique-cover numbers of $G$, respectively, one has $\alpha(G) \leq \beta(G) \leq \beta_1(G)\leq \overline{\chi}(G)$."

- **Projective-Hadamard graph $H(\mathbb{F}_q)$ (`L1815–1824`):**
  > "we refer to it as the *projective-Hadamard* graph $H(\mathbb{F}_q)$:
  > 1. Vertices are the non-self-orthogonal vectors in the $2$-dimensional projective space over $\mathbb{F}_q$.
  > 2. Two vertices are adjacent iff their corresponding vectors are non-orthogonal.
  > Let $q$ be a prime-power. We claim that the projective-Hadamard graph $H(\mathbb{F}_q)$ on $n=n(q)$ vertices satisfies $\beta = 3$ while $\overline{\chi}_f = \Theta(n^{1/4})$."

- **Section 6 Open Problem 4 (`L2285`):**
  > "Using certain projective-Hadamard graphs introduced by Erdős and Rényi, we show that the broadcast rate can be uniformly bounded while its upper bound $b_n$ is polynomially large. Is the scalar capacity $\beta_1$ of these graphs unbounded as the field characteristic $q$ tends to $\infty$?"

## Resolution Summary (`status: candidate`)

Resolved **AFFIRMATIVELY** (`YES`), with tight logarithmic bounds $\beta_1(H(\mathbb{F}_q)) = \Theta(\log q)$ (`PROOF.md`, `verify.py` `PASS`):
1. For **every** undirected graph $G = ([n], E)$, the restriction of the $1$-bit confusion graph $\Gamma_1(G)$ to the weight-$1$ vectors $\{e_1, \dots, e_n\} \subset \{0,1\}^n$ is isomorphic to $\overline{G}$, giving
   $$\beta_1(G) = \lceil \log_2 \chi(\Gamma_1(G)) \rceil \ge \beta^*(G) = \log_2 \chi_f(\Gamma_1(G)) \ge \log_2 \overline{\chi}_f(G) \quad\text{and}\quad \beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil.$$
2. For every prime power $q \ge 2$, $|V(H(\mathbb{F}_q))| = q^2$ and $\omega(H(\mathbb{F}_q)) \le q^{3/2} - q + \sqrt{q}$ (fixing a minor denominator sign slip in `bkl-beta.tex L1849`), yielding $\overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^{3/2}}{q - \sqrt{q} + 1} > \sqrt{q}$.
3. Combined with the $\mathbb{F}_q$-Gram-matrix scalar encoding $\mathrm{Encode}(x) = \sum_{u \in V} x_u v_u \in \mathbb{F}_q^3$, every prime power $q \ge 2$ satisfies
   $$\frac{1}{2}\log_2 q < \log_2\!\left(\frac{q^{3/2}}{q - \sqrt{q} + 1}\right) \le \beta^*(H(\mathbb{F}_q)) \le \beta_1(H(\mathbb{F}_q)) \le \lceil 3\log_2 q \rceil,$$
   so $\beta_1(H(\mathbb{F}_q)) \to \infty$ as $q \to \infty$ (while $\beta(H(\mathbb{F}_q)) = 3$, giving an explicit graph family with unbounded multiplicative ratio $\beta_1/\beta = \Theta(\log n)$). Furthermore, over any fixed finite field $\mathbb{F}_r$, $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q \to \infty$ as $q \to \infty$.

## Gate 1 Novelty Receipt

- Checked `ls targets/` (`0` index-coding / Blasiak / projective-Hadamard targets).
- Checked `tools/novelty_grep.py "projective-Hadamard" "bkl-beta" "1004.1379" "scalar capacity" "Blasiak"`: `0` relevant hits (`1` line in `Hwzw` Steklov PDE draft).
- Checked `tools/isitsolved_watch.py query` on `1004.1379` and `Blasiak`: `0` hits.
- Checked OpenAlex (`113` citations of `10.1109/TIT.2013.2264472` + `62` citations of `arXiv:1004.1379`) and Google web search (`2010–2026` index coding literature incl. AHLSW 2008, Lubetzky–Stav 2009, Haviv–Langberg 2011, Shanmugam–Dimakis–Langberg 2014, Arbabjolfaei–Kim 2018, Haviv 2018/2019, Agarwal–Flodin–Mazumdar 2019): see `notes/lit-check.md`.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py` (`387` lines) -> `exit 0`, `AST_CLEAN`, `SUITE1–4 PASS`, `PASS`.
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-1.py` (`514` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-2.py` (`537` lines) -> `exit 0`, `[Test 1]–[Test 3]` (`INDEP_CHECK_2_BLASIAK_1004_PROJECTIVE_HADAMARD_PASS (7572 ms)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-3.py` (`396` lines) -> `exit 0`, `Suites 1–3` (`10+250+14`, `INDEP_CHECK_3_BLASIAK_1004_1379_PASS (52099 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-3-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), `check-2` (`notes/check-check-2.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `attack-3`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
