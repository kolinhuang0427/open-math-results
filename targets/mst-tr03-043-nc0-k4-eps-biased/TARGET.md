---
source: Elchanan Mossel, Amir Shpilka, and Luca Trevisan, "On ε-Biased Generators in NC^0", ECCC TR03-043 (14 May 2003), §8 p. 16 L1156–1158; FOCS 2003, pp. 136–145, doi:10.1109/sfcs.2003.1238188; Random Structures & Algorithms 29(1):56–81 (2006; online 27 Dec 2005), doi:10.1002/rsa.20112
status: reported
owner: attack-398
started: 2026-12-11T01:56:00Z
updated: 2026-12-11T03:43:00Z
identifiers:
  - ECCC:TR03-043
  - ECCC:TR03-013
  - doi:10.1109/sfcs.2003.1238188
  - doi:10.1002/rsa.20112
  - Mossel-Shpilka-Trevisan
  - NC0-4-eps-biased
  - locality-4-small-bias
  - cat:cs.CC
scout: scout-31
---

# Target: Mossel–Shpilka–Trevisan (2003) — Existence of $\mathrm{NC}^0_4$ $\varepsilon$-Biased Generators with Negligible $\varepsilon$

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr03-043.txt`, §8 *"Conclusions"*, p. 16, lines 1156–1158 (ECCC TR03-043, 14 May 2003; earlier single-author version Trevisan `TR03-013`, 7 Mar 2003, Abstract L28–29):

> *"It is still open whether there can be an $\varepsilon$-biased generator with negligible $\varepsilon$ in the case $k = 4$. We conjecture that this is not the case for sufficiently large linear stretch, but we do not have a strong feeling about what happens for very small stretch."*

**Definitions** (`tr03-043.txt`, §1 p. 1 L91–98 & §5.5 p. 9 L547–573):
- A function $G = (g_1, \dots, g_m) : \{0,1\}^n \to \{0,1\}^m$ is in $\mathrm{NC}^0_k$ (*locality $k$*) if each output bit $g_i(x)$ depends on at most $k$ bits of the seed $x \in \{0,1\}^n$.
- A random variable $X = (X_1, \dots, X_m)$ over $\{0,1\}^m$ is *$\varepsilon$-biased* if for every nonempty subset $S \subseteq [m]$,
  $$\frac{1}{2} - \varepsilon \le \Pr\Bigl[\bigoplus_{i \in S} X_i = 0\Bigr] \le \frac{1}{2} + \varepsilon.$$
  Here $G$ is an $\varepsilon$-biased generator if $G(U_n)$ is $\varepsilon$-biased, with $\varepsilon(n) = n^{-\omega(1)}$ (*negligible*) and $m = m(n) > n$ (specifically linear stretch $m = cn$ for sufficiently large constant $c$, or any $m \ge (1+\alpha)n$).
- **Context established in `TR03-043`:**
  - For $k = 3$, Cryan–Miltersen (*MFCS 2001*) gave a linear distinguisher with inverse-polynomial bias when $m \ge 4n + 1$ (improved to constant bias in MST03).
  - For $k = 4$, MST03 Theorem 4 gives a *nonlinear* (SDP correlation-attack) poly-time distinguisher when $m \ge 24n$ (constant distinguishing probability), and Theorem 17 constructs a uniform $\mathrm{NC}^0_4$ $\varepsilon$-biased generator mapping $n \to cn$ bits with **inverse-polynomial** bias $\varepsilon = n^{-1/O(c^2 \log c)}$ (via high-girth graphs, LPS88).
  - For $k = 5$, MST03 constructs an $\mathrm{NC}^0_5$ generator $n \to cn$ with exponentially small bias $\varepsilon = 2^{-\Omega(n/c^4)}$.
  - *(Note: MST03's separate §8 question on large-$k$ asymptotic stretch $n^{\Omega(\sqrt{k})}$ vs $n^{O(k)}$ was later resolved by Applebaum–Lovett, STOC 2016 / SICOMP 2018, achieving $n^{\Omega(d)}$; we DO NOT target that solved question!)*
  - *(Note: Applebaum–Ishai–Kushilevitz 2004/2006 gave a cryptographic PRG with $k = 4$ and **sublinear** stretch $m = n + n^\alpha$, NOT an $\varepsilon$-biased generator with linear stretch $m = cn$ and negligible $\varepsilon$!)*

**Goal:** Either (a) prove that for some constant $c \ge 1$ (e.g., $c = 24$, or any sufficiently large $c$), every $G : \{0,1\}^n \to \{0,1\}^{cn}$ in $\mathrm{NC}^0_4$ admits a nonempty subset $S \subseteq [cn]$ with bias $\bigl|\Pr[\bigoplus_{i\in S} g_i(U_n)=0] - \frac{1}{2}\bigr| \ge n^{-O(1)}$ (non-negligible, settling MST03's conjecture in the affirmative), OR (b) construct a family $G : \{0,1\}^n \to \{0,1\}^{cn}$ in $\mathrm{NC}^0_4$ (even for fixed $c > 1$, or large $c$) with negligible bias $\varepsilon(n) = n^{-\omega(1)}$.

## Origin Year & Complexity Connection

- **Origin:** 2003 (ECCC TR03-013 & TR03-043; *FOCS 2003* pp. 136–145; *RSA* 29(1):56–81, 2006) — **23 years open**.
- **Complexity Connection:** Pinpoints the exact locality threshold ($k = 4$ vs $k = 5$) for constant-depth pseudorandomness against $\mathbb{F}_2$-linear tests (i.e., parity circuits / $\mathrm{AC}^0[\oplus]$ linear distinguishers). Completely unconditional and barrier-free (pure Boolean Fourier analysis, hypergraph expansion, and $\mathbb{F}_2$ linear algebra / SDP), with direct ties to local PRGs (Goldreich's candidate OWF/PRG) and CSP hardness (`4-CSP`).

## Gate 1 Novelty Receipt

Checked `2026-12-11T01:51Z`–`01:58Z`:
- `targets/` collision check: `targets/applebaum-2004-owf-nc0` asks whether arbitrary OWFs imply uniform $\mathrm{NC}^0$-OWFs (`IIS-O-7207`), completely distinct; `targets/dett-2009-eps-biased-dnf` is distinct. `0` collisions.
- `.venv/bin/python tools/novelty_grep.py "TR03-043"`: `0` lines across `0/172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "TR03-043"`: `counts={}`.
- Crossref verified: `doi:10.1109/sfcs.2003.1238188` (*FOCS 2003*, pp. 136–145) and `doi:10.1002/rsa.20112` (*RSA* 29(1):56–81, online Dec 2005 / 2006).
- Literature check (2003–Dec 2026):
  - Applebaum–Ishai–Kushilevitz (*FOCS 2004* / *SICOMP 2006*): $k=3$ $\varepsilon$-biased generator only for small linear stretch $m=(1+\alpha)n$ (check exact $\varepsilon$ in AIK06 — wait: `watch-r` should verify whether AIK06 achieved *negligible* $\varepsilon$ at $k=3, m=(1+\alpha)n$! Even if so, MST03's conjecture explicitly concerns *sufficiently large linear stretch* $m = cn$ for $k = 4$!).
  - Applebaum–Lovett (*STOC 2016* / *SICOMP 2018*): resolved large-$k$ stretch ($n^{\Omega(d)}$), NOT the $k = 4$ linear-stretch negligible-bias question.
  - Bogdanov–Qiao (*CCC 2009* / *TCS* 2012): breaks Goldreich PRGs with predicates correlated to 2-XOR for $m = O(n)$, but does NOT give a *linear* distinguisher (notice MST03 specifically distinguishes nonlinear vs linear tests!).
  - **Not covered:** Check OpenCitations for `10.1002/rsa.20112` (running in background) and verify AIK06's exact bias bound for $k = 3$ and $k = 4$ at Gate 2 (`watch-r`).

## Triage Verdict

Super clean, elementary, self-contained 2003 circuit/PRG open problem! For $k = 4$, every 4-bit predicate is classified up to symmetry into a handful of cases (MST03 Lemma 7: affine, unbalanced, correlated with 1-bit, or correlated at $3/4$ with a 2-XOR!). This makes a **direct combinatorial/Fourier attack** (either proving every $m = cn$ family of 4-juntas has a linear combination with $n^{-O(1)}$ bias, or constructing a clever hybrid 4-local generator for small $c$ / checking small $n$!) unusually tractable for the swarm. Also verify AIK06's $k=3$ $\varepsilon$-biased construction right at the start of any attack so we nail the exact stretch threshold $c$!
