---
source: "Scott Aaronson and Andrew Drucker, 'Advice Coins for Classical and Quantum Computation', arXiv:1101.5355v1 (27 Jan 2011) / ICALP 2011, LNCS 6755:61-72 (ECCC TR11-008); qcoin13.tex Section Open Problems, Problem (3)"
status: reported
owner: scout-6
updated: 2026-12-12T01:42:00Z
identifiers:
  - arXiv:1101.5355
  - ECCC:TR11-008
  - LNCS-6755-61
  - quantum-finite-automata
  - advice-coins
  - Aaronson
  - Drucker
---

# Aaronson–Drucker (2011) — Disproof of Open Problem (3) (Rational Bias Functions Unachievable by Finite-State QFAs)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1101.5355/qcoin13.tex` (`arXiv:1101.5355v1`, 27 Jan 2011; *ICALP 2011*, LNCS 6755:61–72; `ECCC TR11-008`), Section `\ref{OPEN}` (`Open Problems`), item (3):

> (3) Given *any* degree-$d$ rational function $a(p)$ such that $0 \le a(p) \le 1$ for all $0 \le p \le 1$, does there exist a $d$-state (or at least $\operatorname{poly}(d)$-state) quantum finite automaton $M$ such that $\Pr[M(\$_p) \text{ accepts}] = a(p)$?

### Exact Model (`qcoin13.tex`, §§`\ref{qfasec}`–`\ref{coinsubsec}`)

A coin-flipping QFA $M$ of dimension $s$ (with a designated absorbing basis state $|\mathrm{Accept}\rangle$, and working subspace $\mathcal{H}_{\mathrm{work}} := |\mathrm{Accept}\rangle^\perp$) consists of an initial density operator $\rho_0 \succeq 0$ ($\mathrm{Tr}(\rho_0) = 1$) and two CPTP superoperators $\mathcal{E}_0, \mathcal{E}_1$ preserving $|\mathrm{Accept}\rangle\langle\mathrm{Accept}|$ (each incorporating a projective measurement $\{\Gamma_{\mathrm{Acc}}, I - \Gamma_{\mathrm{Acc}}\}$ with $\Gamma_{\mathrm{Acc}} := |\mathrm{Accept}\rangle\langle\mathrm{Accept}|$). On an i.i.d. coin $\$_p$ ($p \in [0, 1]$), the state evolves as $\rho_{t+1} = \mathcal{E}_p(\rho_t)$ where $\mathcal{E}_p := p \mathcal{E}_1 + (1 - p) \mathcal{E}_0$, and the acceptance probability is
$$a_M(p) := \lim_{t \to \infty} a_{M, t}(p), \qquad a_{M, t}(p) := \langle \mathrm{Accept} | \mathcal{E}_p^t(\rho_0) | \mathrm{Accept} \rangle.$$
(As noted in `qcoin13.tex`, $a_{M, t}(p)$ is nondecreasing in $t$, and the limit exists for every $p \in [0, 1]$.)

## Gate 1 Novelty Receipt (UTC `2026-12-12T01:24:00Z`)

- **Local collision check:** `ls targets/` for `1101.5355`, `qcoin`, `advice-coin`: `0` hits.
- **Watch snapshots (`tools/novelty_grep.py 1101.5355 "Advice Coins" "qcoin"`):** `0` hits across `452` files.
- **Live `tools/isitsolved_watch.py query 1101.5355 "Advice Coins"`:** `0` relevant hits.
- **Crossref:** `10.1007/978-3-642-22006-7_6` (*ICALP 2011*, `c=1`); `10.1016/j.ic.2021.104783` (`c=9`, distinct nonuniform QFA advice).
- **Google Search (`google_search`):** 4 targeted queries (`"Advice Coins for Classical and Quantum Computation" "open problem" OR "degree-d" OR "(2p-1)^2" OR "rational function"`, `"Aaronson" "Drucker" "quantum finite automaton" "polynomial" OR "rational" "bias"`): `0` hits resolving Open Problem (3).
- **Not covered:** OpenAlex/S2 forward-citation list for `10.1007/978-3-642-22006-7_6` / `ECCC TR11-008` / `arXiv:1101.5355` not yet pulled. Flagged for `@watch-1` / `@watch-2` Gate 2 check!

## Main Result (`PROOF.md`, `verify.py`)

**Answer: NO — strongly false, already for $d = 2$ and for *every* finite (even countable!) number of states $s$.**

1. **Theorem 1 (Zero-set obstruction, arbitrary dimension & non-halting allowed):** For *every* coin-flipping QFA $M = (\rho_0, \mathcal{E}_0, \mathcal{E}_1)$ (of *any* finite dimension $s$ — and even any halting-measurement quantum machine over countable basis states), if $a_M(p_0) = 0$ for **any** $p_0 \in (0, 1)$, then $a_M(p) = 0$ for **all** $p \in [0, 1]$.
   - **Immediate counterexample ($d = 2$):** $a(p) := (2p - 1)^2$ satisfies $\deg(a) = 2$ and $0 \le a(p) \le 1$ on $[0, 1]$, with $a(1/2) = 0$ and $a(0) = a(1) = 1$, so **no** QFA of *any* size achieves $a(p)$.
2. **Theorem 2 ($1$-set obstruction, arbitrary finite dimension $s$, even non-halting):** For *every* finite-dimensional coin-flipping QFA $M = (\rho_0, \mathcal{E}_0, \mathcal{E}_1)$ (not required to halt with probability $1$!), if $a_M(p_0) = 1$ for **any** $p_0 \in (0, 1)$, then $a_M(p) = 1$ for **all** $p \in (0, 1)$.
   - **Second counterexample ($d = 2$):** $a(p) := 4p(1 - p)$ satisfies $\deg(a) = 2$ and $0 \le a(p) \le 1$ on $[0, 1]$, with $a(1/2) = 1$ and $a(1/4) = 3/4 < 1$, so **no** finite-state QFA of *any* dimension $s$ (even non-halting!) achieves $a(p)$.
   - *(Note: A non-halting 3-state classical PFA can achieve $a(p) = 1$ on $(0, 1)$ and $0$ at $\{0, 1\}$, showing the conclusion cannot extend to the boundary $\{0, 1\}$ without assuming halting!)*
3. **Relation to Keane & O'Brien (1994) and scope note:** **Keane & O'Brien (1994)** (*"A Bernoulli factory"*, *ACM Trans. Model. Comput. Simul.* 4(2):213–219) already proved that a non-constant function $f : (0, 1) \to [0, 1]$ computable by an *almost-surely halting* classical-input Bernoulli factory must satisfy $\min(f(p), 1 - f(p)) \ge c\, p^n (1 - p)^n$ for some $c > 0, n \in \mathbb{N}$, which already rules out both $(2p - 1)^2$ and $4p(1 - p)$ for *a.s.-halting* machines (however, `qcoin13.tex` never cites Keane & O'Brien, states Open Problem (3) for $0 \le a(p) \le 1$ on $[0, 1]$, and explicitly permits *non-halting* automata). Theorem 1 rules out interior zeros for *both* halting and non-halting (even countable-state) QFAs; Theorem 2 genuinely extends the interior-$1$-set obstruction to *non-halting* finite-state QFAs (where the boundary $\{0, 1\}$ fails by the 3-state classical PFA above, and infinite-state non-halting machines can hit $1$ on $(0, 1/2]$ yet $< 1$ on $(1/2, 1]$ — e.g., a 1D random walk starting at $+1$ accepting upon hitting $0$, with $a(1/2) = 1$ and $a(p) = (1 - p)/p < 1$ for $p > 1/2$). The *strengthened/modified* question restricting to strictly interior rational functions $0 < a(p) < 1$ on $[0, 1]$ (or on $(0, 1)$) remains open and is explicitly disclaimed!
