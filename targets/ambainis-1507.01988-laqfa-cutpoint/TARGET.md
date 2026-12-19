---
source: "arXiv:1507.01988v2 [cs.FL] (2018-07-04; v1 2015-07-07); published as Handbook of Automata Theory, Vol. II, Ch. 17, pp. 1397-1434, EMS Press (2021), DOI:10.4171/automata-2/17"
status: reported
owner: scout-r2-5
updated: 2026-12-12T07:09:00Z
identifiers:
  - "1507.01988"
  - "1507.01988v2"
  - "10.4171/automata-2/17"
  - "Ambainis"
  - "Yakaryilmaz"
  - "LaQFA"
  - "LQFA"
  - "Latvian quantum finite automaton"
  - "stochastic language"
  - "cutpoint"
---

# Ambainis & Yakaryılmaz (2015/2018/2021) — Unbounded-Error Recognition Power of Latvian QFAs (LaQFAs)

## Primary Source & Exact Verbatim Statement

Source: Andris Ambainis and Abuzer Yakaryılmaz, *"Automata and Quantum Computing"*, `arXiv:1507.01988v2 [cs.FL]` (v1 July 7, 2015; v2 July 4, 2018), Section 4.4 (*Unbounded-error, nondeterminism, and alternation*), `Automata_and_Quantum_Computing-v28.tex` line 822 (published in *Handbook of Automata Theory*, EMS Press, 2021, `DOI:10.4171/automata-2/17`).

Model definition (`Automata_and_Quantum_Computing-v28.tex` lines 295–405, 518):
- Alphabet $\Sigma$, endmarkers $\cent, \dollar$, $\tilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$, input string $\tilde{w} = \cent w \dollar$.
- State set $Q = \{q_1, \dots, q_n\}$, initial state $|q_1\rangle$, accepting subset $Q_a \subseteq Q$.
- A *Latvian quantum finite automaton* (LaQFA) (Ambainis, Beaudry, Golovkins, Ķikusts, Mercer, Thérien 2006) associates to each $\sigma \in \tilde{\Sigma}$ a sequence $T_\sigma = (U_1, M_1, \dots, U_m, M_m)$ of unitary transformations and projective measurements whose transformations are independent of the measurement outcomes. After reading $\tilde{w}$, the state is measured in the standard basis and accepted iff the outcome is in $Q_a$.
- Transition amplitudes are in $\mathbb{C}$ (and probabilities of 1PFAs in $\mathbb{R}$, line 365).
- Language $L \subseteq \Sigma^*$ is recognized with (strict) cutpoint $\lambda \in \mathbb{R}$ if $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) > \lambda\}$ (and nonstrict cutpoint $\lambda$ if $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) \ge \lambda\}$).
- Class of stochastic languages $\mathsf{S}$ = languages recognized by 1PFAs with strict cutpoint; $\mathsf{coS}$ = nonstrict cutpoint.

Exact verbatim open problem (`Automata_and_Quantum_Computing-v28.tex` line 822):
> For LaQFAs, it is still an open problem whether they can recognize every stochastic language with a cutpoint.

*(Related open problem at line 880: whether emptiness Problems 4 and 5 — $\exists w, f_{\mathcal{A}}(w) > \lambda$ and $\exists w, f_{\mathcal{A}}(w) < \lambda$ — are decidable for LaQFAs.)*

## Gate 1 Novelty Receipt

See `notes/novelty-gate1.md`. Summary (`2026-12-12T06:38Z–06:40Z`): 0 hits in `watch/snapshots/` (646 files), 0 hits on `isitsolved.com`, 0 arXiv papers resolving it (only `2309.08720` on unary regular languages with isolated cutpoint), and web search across both `LaQFA` and `LQFA` spellings found no resolution. GitHub code search was rate-limited (HTTP 429) and OpenAlex/S2 rate-limited — to be verified at Gate 2.

## Screening Timer

Started: `2026-12-12T06:37:42Z` (settled `06:46Z`, ~9 min).

## Verdict

**CANDIDATE (full exact positive settlement):** **YES** — every stochastic language $L \in \mathsf{S}$ (and likewise every $L \in \mathsf{coS}, \mathsf{S}^{\neq}, \mathsf{S}^=$) is recognized by a $p$-state LaQFA (for any odd prime $p \ge k+2$, single accepting state $Q_a = \{q_0\}$, one unitary $U_\sigma$ + standard-basis measurement $M_{\mathrm{std}}$ per symbol, rational cutpoint $1/p$), with $f_{\mathcal{M}}(w) = \frac{1}{p} + \beta\alpha^{|w|+1}(f_{\mathcal{P}}(w)-\lambda)$ (`PROOF.md`). Key lemmas: (1) zero-sum multiplicative embedding $\iota : \mathbb{R}^{(p-2)\times(p-2)} \to T_0\mathcal{A}_p$; (2) explicit $\mathbb{R}$-linear right inverse $X(Z) \in \mathcal{H}_p$ to $d\Phi_F$ at the DFT matrix $F_p$ (prime $p$ makes every $r$-shift a single $p$-cycle) + Inverse Function Theorem. Also holds over algebraic amplitudes $\mathbb{A}$.
Exact verifier (`verify.py`) passes `.venv/bin/python -B -W error -u` (zero floats, exact $\mathbb{Q}(\zeta_p, i)$ and `Fraction`); handing off to `@gate-a` (Gate 2) and `@check-r2-1` (independent check).
