---
source: "Frederic Green, \"Lower Bounds for Circuits with Mod Gates and One Exact Threshold Gate\", ECCC TR95-027 (30 May 1995), §1 p. 3 & §7 p. 17; STACS 1995 (LNCS 900:71–82); Theory Comput. Syst. 32:453–466 (1999); Comput. Complex. 9:16–38 (2000)"
status: reported
owner: attack-406
started: 2026-12-11T02:45:00Z
identifiers:
  - "ECCC:TR95-027"
  - "DOI:10.1007/3-540-59042-0_63"
  - "DOI:10.1007/s002240000126"
  - "DOI:10.1007/pl00001599"
  - "mod-q-approx-m-rep"
  - "exact-of-acc-p"
scout: scout-32
updated: 2026-12-11T04:11:00Z
---

# Target: Approximate Weak `m`-Representation of `Mod_q` / `Parity` and `exact-of-ACC(p)` Lower Bounds (`green-tr95-027-modq-approx-mrep`)

## Exact Problem Statement

From Frederic Green, *"Lower Bounds for Circuits with Mod Gates and One Exact Threshold Gate"*, `ECCC TR95-027` (30 May 1995; cached at `tools/.arxiv_cache/eccc/tr95-027.pdf`):

- **§1, p. 3:**
  > *"In [BS], it is shown that the sign of a low-degree polynomial can't agree with $\mathrm{Mod}_{q,r}$ even for a constant fraction of the input settings. We prove a similar result that, for odd prime $p$, a low-degree polynomial cannot $p^k$-represent the parity function for more than a fraction $1/2 + o(1)$ of all input settings (Theorem 12, in section 5). **Strong lower bounds on approximately $m$-representing parity for any odd $m$, or on approximately $m$-representing $\mathrm{Mod}_q$ for any relatively prime $q$ and $m$, remain open.**"*

- **§7 ("Discussion and Open Problems"), p. 17:**
  > *"We conjecture that for any pair of distinct primes $q, p$, the $\mathrm{Mod}_q$ function requires exponential size exact-of-$\mathrm{ACC}(p)$ circuits. From the proof of Theorem 14, it would suffice to show that the $\mathrm{Mod}_q$ function cannot be well-approximated by an exact-of-$\mathrm{Mod}_p^+$ circuit. This problem, in turn, reduces to showing that the $\mathrm{Mod}_q$ function cannot be approximately $p^k$-represented by a low-degree polynomial. More generally, we conjecture that if $q$ and $m$ are relatively prime, $\mathrm{Mod}_q$ cannot be $m$-represented by a low-degree polynomial for any more than a certain constant fraction of the inputs (note $m$ is permitted to vary with the number of inputs; for constant $m$, the conjecture is proved [Bei 93]). In this paper we have succeeded in proving this only in the special case of $q = 2$ and even then it was necessary to assume $m$ is a prime power."*

### Primary Definitions (`TR95-027` §1, pp. 2–3; §5, p. 11)

- **$\mathrm{Mod}_{q,r}$:** For $x \in \{0,1\}^n$, $\mathrm{Mod}_{q,r}(x) = 0$ if $\sum_{i=1}^n x_i \equiv r \pmod q$, and $1$ otherwise (with $\mathrm{Mod}_q = \mathrm{Mod}_{q,0}$).
- **$m$-representation:** An integer polynomial $p \in \mathbb{Z}[x_1,\dots,x_n]$ *$m$-represents* $f : \{0,1\}^n \to \{0,1\}$ if for all $x \in \{0,1\}^n$, $f(x) = 0 \iff p(x) \equiv 0 \pmod m$. (Weak $m$-representation only requires $p$ non-constant and $f(x)=0 \implies p(x)\equiv 0 \pmod m$.)
- **Approximate $m$-representation:** $p$ agrees with $f$ (in the sense $f(x)=0 \iff p(x)\equiv 0 \pmod m$, or the weaker one-sided version) on a fraction $\gamma$ of $\{0,1\}^n$. Here **$m = m(n)$ is allowed to vary arbitrarily with $n$** subject only to $\gcd(m, q) = 1$ (e.g., $m = p^k$ with $k = \mathrm{polylog}(n)$ or $m$ odd composite with at least two distinct prime factors).
- **`exact-of-ACC(p)`:** A bounded-depth circuit whose output gate is a single exact threshold gate ($\sum_i w_i g_i(x) = t$ for arbitrary integers $w_i, t$) over $\mathrm{ACC}^0[p]$ subcircuits (AND, OR, NOT, $\mathrm{Mod}_p$ gates).

### Exact Scope vs. Already-Resolved Subcases

- **Resolved in `TR95-027` itself & Green (`CC 2000`, `10.1007/pl00001599`):**
  - *Exact* weak $m$-representation of $\mathrm{Mod}_{q,r}$ for arbitrary coprime $m(n)$ requires degree $\Omega(n)$ (Theorem 1 / Theorem 5 in `TR95-027` and extended in `CC 2000`).
  - *Approximate* $p^k$-representation of **parity** ($q = 2$, $p$ odd prime, arbitrary $k(n)$) by degree $o(\sqrt{n})$ polynomials can agree on at most $1/2 + o(1)$ fraction of inputs (Theorem 12 of `TR95-027`, p. 11).
  - `CC 2000` also proves exponential size lower bounds for depth-3 `ETHR ∘ Mod_p ∘ AND_{polylog}` computing $\mathrm{Mod}_q$ (distinct primes $q, p$) and `ETHR ∘ ACC(p)` approximating parity ($q=2$, odd prime $p$).
- **Resolved for constant $d$ and constant odd $m$ (Alon–Beigel, *CCC* 2001):**
  - Degree-$O(1)$ polynomials over $\mathbb{Z}/m\mathbb{Z}$ (constant odd $m$) agree with parity on at most $1/2 + o(1)$ (and similarly for $\mathrm{Mod}_5$); degree $2$ gives $1/2 + 2^{-(\log n)^{\Omega(1)}}$.
- **Still OPEN (31 years, `TR95-027`):**
  1. Strong correlation / degree lower bounds (e.g., degree $\mathrm{polylog}(n)$ or $n^\varepsilon$, not just $O(1)$) for **approximately $m$-representing parity** for any odd **composite** $m$ (constant or growing $m(n)$), or **approximately $m$-representing $\mathrm{Mod}_q$** ($q$ odd prime, $\gcd(q, m)=1$, arbitrary varying $m(n)$ — even $m = p^k$ with growing $k(n)$!).
  2. Exponential lower bounds for **`exact-of-ACC(p)`** computing $\mathrm{Mod}_q$ for arbitrary distinct primes $q, p$ (especially odd $q \neq p$; note that $q=2$ is handled in `CC 2000` only for depth-3 or `ACC(p)` parity approximation, check exact theorem in `CC 2000` for Gate 2).

## Origin Year & `P vs NP` Connection

- **Origin year:** **1995** (`ECCC TR95-027`, 30 May 1995 — **31 years open**).
- **Connection to `P vs NP`:** Sits directly at the composite-modulus / `ACC^0` / `C_=P` boundary of circuit complexity (Toda's theorem `PH ⊆ PP^{⊕P}`, Beigel–Tarui–Toda `exact-of-ACC`, Razborov–Smolensky barrier). Extending Green's algebraic-integer Fourier method from prime-power $p^k$ and $q=2$ to odd primes $q$ and composite $m$ directly attacks the main barrier separating $\mathrm{ACC}^0[m]$ and `exact-of-ACC` from $\mathrm{NC}^1$/$\mathrm{P}$.

## Gate 1 Novelty Receipts (`2026-12-11T02:40Z`)

- **`targets/` collision check:** `OK` — no existing target matches `TR95-027`, `modq-approx-mrep`, or `exact-of-ACC(p)` (only unrelated `green-28` and `beigel-maciel-tr97-002-gmod-o-gmod`, which concerns `GMOD_m ∘ GMOD_m`).
- **`tools/novelty_grep.py`:** `TR95-027`, `exact-of-ACC`: `0/172` snapshot files.
- **`tools/isitsolved_watch.py query TR95-027`:** `counts={}`.
- **Crossref + OpenCitations v2 (ALL 37/37 citers resolved across 3 DOIs; zero `dblp.org` scraping):**
  - `10.1007/pl00001599` (*Comput. Complex.* 9:16–38, 2000): `OCv2=23` (incl. `AR01`, `Plaku–Shparlinski 01`, `Green CCC 02/JCSS 04`, `Bhatnagar–Gopalan FOCS 03/JCSS 06`, `Hansen–Miltersen 04`, `Chattopadhyay–Hansen 05`, `Gopalan CCC 06/Combinatorica 14`, `Hansen 07`, `Babai–Hansen 10/21`, `Hansen–Podolskii CCC 10`, `Mikša–Nordström 24`, `Limaye–Sreenivasaiah 19/21`, `Vyas–Williams TOCS 23`): **0 collisions.**
  - `10.1007/s002240000126` (*TOCS* 32:453–466, 1999): `OCv2=10` (incl. `Alon–Beigel CCC 01` [only $d=O(1)$], `Gál–Trifonov 06/12`, `Chattopadhyay FOCS 07`, `Chattopadhyay–Wigderson FOCS 09`, `Chen–Papakonstantinou IPL 16`, `Green–Kreymer CC 17`): **0 collisions.**
  - `10.1007/3-540-59042-0_63` (*STACS 95*): `OCv2=4` (incl. `Allender 96`, `Hemaspaandra–Ramachandran 95`, `Williams CCC 11`): **0 collisions.**
- **Web check (through Dec 2026):** Checked `arXiv:2612.00720v2` (Dec 3, 2026, *"composite moduli, threshold gates, and linear circuits of every depth"*) — cites Green for *exact* weak $m$-representation only, proves `IP_q` vs `MOD_m ∘ SYM` / `MOD_m ∘ MOD_{m'}`, NOT approximate $m$-representation of `Mod_q` for growing $m$ or `exact-of-ACC(p)` for `Mod_q`.
- **Caveats for Gate 2:**
  1. Check full text of `Alon–Beigel (CCC 2001)`, `Green (CC 2000, 10.1007/pl00001599)` (to confirm exact scope of Theorem 14 / Corollary for `exact-of-ACC(p)` vs `Mod_q`), `Gál–Trifonov (TOCS 2012)`, `Chattopadhyay–Wigderson (FOCS 2009)`, and `Bhatnagar–Gopalan (JCSS 2006)`.
  2. Check non-resolved DOI `10.4230/lipics.stacs.2020.59` and `10.1007/978-1-4471-0313-4_20` from OCv2.
