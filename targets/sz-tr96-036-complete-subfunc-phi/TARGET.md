---
source: "Petr Savický and Stanislav Žák, \"A large lower bound for 1-branching programs\", ECCC TR96-036 (28 May 1996), §4 p. 6; merged journal version \"A read-once lower bound and a (1,+k)-hierarchy for branching programs\", Theor. Comput. Sci. 238(1–2):347–362 (2000)"
status: reported
owner: attack-412
identifiers:
  - "ECCC:TR96-036"
  - "DOI:10.1016/s0304-3975(98)00219-9"
  - "savicky-zak-complete-phi"
  - "1-bp-s-lt-sqrt-n"
scout: scout-32
updated: 2026-12-11T05:12:00Z
---

# Target: Explicit Function $\phi : \{0,1\}^n \to [n]$ with Full Range and Poly-Many Subfunctions at $s < \sqrt{n}$ (`sz-tr96-036-complete-subfunc-phi`)

## Exact Problem Statement

From Petr Savický and Stanislav Žák, *"A large lower bound for 1-branching programs"*, `ECCC TR96-036` (28 May 1996; cached at `tools/.arxiv_cache/eccc/tr96-036.pdf`), §4 ("Remarks and an open problem"), pp. 5–6:

> *"There is also a possibility to replace the weighted sum of input bits by a more general function $\phi : \{0,1\}^n \to \{1, 2, \dots, n\}$. The following two conditions on such a function $\phi$ for some $s < \sqrt{n}$ are sufficient to prove a good lower bound:*
>
> *1. If at most $n - s$ input bits are set to some constants, the restricted function $\phi$ has still all the values from $\{1, 2, \dots, n\}$ in its range.*
> *2. There is a polynomial $p(n)$ such that for every $I \subseteq \{1, 2, \dots, n\}$, $|I| = n - s$, there is at most $p(n) - 1$ different settings of the bits with indices from $I$ giving different subfunctions of $\phi$ on the remaining bits.*
>
> *If a function $\phi$ satisfies these two conditions, then every `1-b.p.` for the Boolean function $f(x) = x_{\phi(x)}$ has size at least $2^{n-s}/p(n)$. The proof uses the lower bound technique of [11] and it is omitted. **It is an open problem if an explicitly defined function $\phi$ satisfying the two conditions for some $s < \sqrt{n}$ may be constructed.** The weighted sum of input bits described in the present paper satisfies these two conditions with $s = s(n)$ and $p(n) = n + 1$."*

### Primary Definitions & Scope

- **Function $\phi : \{0,1\}^n \to \{1, 2, \dots, n\}$** (family indexed by infinitely many $n$, or all sufficiently large $n$).
- **Condition 1 ($s$-surjectivity / $s$-completeness):** For every partial assignment $\rho \in \{0,1,*\}^{n}$ fixing at most $n - s$ bits (leaving at least $s$ free bits), $\phi|_{\rho}(\{0,1\}^s) = \{1, 2, \dots, n\}$. (Note: trivially $2^s \ge n$, so $s \ge \log_2 n$; the gap between $\log_2 n$ and $\sqrt{n}$ is huge!)
- **Condition 2 (polynomial subfunction count):** There exists a polynomial $p(n)$ such that for every subset $I \subseteq [n]$ of size $|I| = n - s$, the set of restricted functions $\{\phi|_{\alpha} : \{0,1\}^{[n]\setminus I} \to [n] \mid \alpha \in \{0,1\}^I\}$ has cardinality at most $p(n) - 1$.
- **Explicitness:** Polynomial-time computable family $\phi_n$ (e.g., $\mathrm{P}$-computable).
- **Exact frontier:**
  - In `TR96-036`, the weighted sum $\phi(x) = \sum_{i=1}^n w_i x_i \bmod p$ ($p$ smallest prime $\ge n$) gives $s = \lceil 2n^{2/3}\ln^{1/3} n\rceil + 2$ and $p(n) = n + 1$ (improved by Szemerédi in `TR96-036` §4 p. 5 to $s = n^{1/2}\log^{O(1)} n$ using $w_i = i \bmod p$ for prime $p$).
  - Szemerédi also proved that for **prime** $n$, any $(s, n)$-complete *modular* system $\sum_{i=1}^n w_i x_i \bmod n$ requires $s \ge \sqrt{n}$ (Wait: check whether a **non-modular** $\phi$ OR a **composite** $n$ breaks $s < \sqrt{n}$, e.g. $s = o(\sqrt{n})$ or $s = c\sqrt{n}$ with $c < 1$ — OR prove a universal lower bound $s \ge \sqrt{n}$ or $s = \Omega(\sqrt{n})$ for ALL functions $\phi$ satisfying Conditions 1 & 2!).
  - **NOTE:** `Andreev–Baskakov–Clementi–Rolim (TR97-053, 1997/1998)` obtained `2^{n - O(√n)}` (check exact exponent!) `1-BP` lower bounds via **discrepancy sets / Simon–Szegedy**, NOT via Savický–Žák's Conditions 1 & 2 on $\phi$.

## Origin Year & `P vs NP` Connection

- **Origin year:** **1996** (`ECCC TR96-036`, 28 May 1996 — **30 years open**).
- **Connection to `P vs NP`:** Directly drives the tightest known explicit lower bounds for read-once branching programs (`1-BP`, nonuniform `L` frontier), where random functions require $2^{n - \log n - O(1)}$ and the best explicit constructions stall around $s \approx n^{1/2}$ (`2^{n - Θ(√n)}`). Resolving whether Conditions 1 & 2 allow $s < \sqrt{n}$ (or $s = o(\sqrt{n})$) tests a clean algebraic/combinatorial barrier between $\sqrt{n}$ and $\log n$ in explicit `1-BP` hardness (and pseudo-random / $(s,n)$-complete systems).

## Gate 1 Novelty Receipts (`2026-12-11T03:12Z`)

- **`targets/` collision check:** `OK` — no target matches `TR96-036` or `weighted sum` Conditions 1 & 2 (checked `savicky`/`zak`/`1-bp` slugs; `kozaki-2611.25785-conj13` is unrelated).
- **`tools/novelty_grep.py`:** `TR96-036`, `00219-9`, `s < sqrt`, `complete system`: `0/172` snapshot files (`weighted sum` only hits unrelated papers).
- **`tools/isitsolved_watch.py`:** `TR96-036`: `counts={}`; `read-once` hits unrelated `IIS-C-3983/4003/4006` (which are `TR98-018`/`TR99-044`/`TR01-073`).
- **Crossref + OpenCitations v2 (16/17 citers resolved; zero `dblp.org` scraping):**
  - `10.1016/s0304-3975(98)00219-9` (*Theor. Comput. Sci.* 238(1–2):347–362, 2000): `OCv2=17`, `16` resolved (`Bollig–Woelfel 01`, `Kára–Král' 02`, `Woelfel 02`, `Sauerhoff 03`, `Bollig 03`, `Canright–Gangopadhyay 11`, `Li 12`, `Li–Luo 16`, `Ibrahimov–Khadiev 18/21`, `Bollig–Buttkus 19`, `Iwama–Nagao 19`, `Khadiev–Khadieva 23`, `LIPIcs.CCC.2022.4` [linear BPs], plus `dagsemproc.06111.5/15`): **0 collisions.**
- **Caveats for Gate 2:**
  1. Check the **TCS 2000** journal version (`10.1016/s0304-3975(98)00219-9`) and `TR97-053` (`ABCR97/98`) exact `1-BP` exponent (whether $s < \sqrt{n}$ is achieved via `ABCR` by a *different* construction — note `TR96-036` specifically asks for **Conditions 1 & 2**!).
  2. Check `dagsemproc.06111.5` and `dagsemproc.06111.15` (Dagstuhl Seminar 06111, 2006) plus additive-combinatorics literature on **$(s,n)$-complete systems** for **composite** $n$ (e.g., `Szemerédi` / `Vu` / `Balogh–Szemerédi` / `Lev` — **WAIT**: check whether for composite $n$, e.g. $n = 2^k$ or highly composite $n$, a tiny $(s, n)$-complete subset-sum system exists with $s < \sqrt{n}$! Notice `TR96-036` literally mentions *"only if an $(s,n)$-complete system for a small $s$ may be constructed using the assumption that $n$ is a composite number"* — check `TR96-036` p. 2–3 exact definition of $(s,n)$-complete AND test small composite $n$ in attack!).
