---
source: "Abuzer Yakaryılmaz, 'Superiority of one-way and realtime quantum machines and new directions' (arXiv:1102.3093 [quant-ph], Feb 2011; NCMA 2011, pp. 209-224; journal version RAIRO - Theor. Inf. and Applic. 46(4):615-641, 2012, doi:10.1051/ita/2012018), Section 3.3 Conjecture (NCMA_2011_-_Yakaryilmaz.tex, ll. 990-993)"
status: reported
owner: attack-1
updated: 2026-12-20T05:03:00Z
identifiers:
  - "arXiv:1102.3093"
  - "doi:10.1051/ita/2012018"
  - "L_gt 1QFA"
  - "Yakaryilmaz 2011"
  - "NCMA 2011"
  - "RAIRO-ITA 46(4):615-641"
  - "one-way quantum finite automaton"
---

# `yakaryilmaz-1102.3093-lgt-1qfa` — Can a Bounded-Error One-Way Quantum Finite Automaton (`1QFA`) Recognize $L_{gt} = \{w \in \{a,b\}^* \mid |w|_a > |w|_b > 0\}$?

## Source

- **Primary reference:** Abuzer Yakaryılmaz, *"Superiority of one-way and realtime quantum machines and new directions"*, `arXiv:1102.3093` (Feb 15, 2011; *NCMA 2011*, pp. 209–224; journal version *RAIRO - Theoretical Informatics and Applications* **46**(4):615–641, 2012, `doi:10.1051/ita/2012018`), Section 3.3 (`NCMA_2011_-_Yakaryilmaz.tex`, ll. 990–993).
- **Age:** **15.8 years** (Feb 2011 – Dec 2026).
- **Disambiguation:** Distinct from `targets/yakaryilmaz-1102.3093-lneq-1nkfa/` (which settled the preceding conjecture at ll. 985–988 on $L_{\mathrm{neq}(t)}$ vs. `1NkFA`).

## Exact Verbatim Statement (`NCMA_2011_-_Yakaryilmaz.tex`, ll. 990–993)

> **Conjecture.** *$L_{gt} = \{ w \in \{a,b\}^{*} \mid |w|_{a} > |w|_{b} > 0 \}$ cannot be recognized by a 1QFA with bounded error?*

## Exact Model Definitions (`NCMA_2011_-_Yakaryilmaz.tex`, §§2.2–2.5, ll. 183–288, 317–330)

- **One-way QFA (`1QFA`, single-head, stay/right, ll. 267–287):** A 7-tuple $\mathcal{M} = (Q, \Sigma, \Omega, \delta, q_0, \Omega_a, \Omega_r)$ with finite register alphabet $\Omega = \Omega_a \sqcup \Omega_r \sqcup \Omega_n$ ($\Omega_n = \Omega \setminus (\Omega_a \cup \Omega_r)$). Input $w \in \Sigma^*$ is delimited as $\tilde{w} = \cent w \dollar$, head starts at square $1$ in $q_0$, and transitions $\delta(q, \sigma) = \alpha(p, d, \omega)$ ($\alpha \in \mathbb{C}$, $d \in \{\downarrow, \rightarrow\}$ determined by $p \in Q = Q_S \sqcup Q_R$) satisfy well-formedness $\sum_{\omega \in \Omega} E_\omega^\dagger E_\omega = I$ on the configuration space $Q \times \{1, \dots, |\tilde{w}|\}$ (ll. 249–263). At each step, the projective measurement $\{P_a, P_r, P_n\}$ on the register halts and accepts on $\Omega_a$, halts and rejects on $\Omega_r$, and continues on $\Omega_n$ (after discarding/resetting the register, ll. 190–201).
- **Bounded-error recognition (ll. 319–323):** $L \subseteq \Sigma^*$ is recognized by $\mathcal{M}$ with error bound $\epsilon \in (0, 1/2)$ if $f_{\mathcal{M}}(w) \ge 1 - \epsilon$ for all $w \in L$ and $f_{\mathcal{M}}(w) \le \epsilon$ for all $w \notin L$, where $f_{\mathcal{M}}(w)$ is the total acceptance probability of $\mathcal{M}$ on $w$.
- **Strict `CHARTER.md` L15 scope:** Must hold for **all** well-formed single-head `1QFA`s (arbitrary finite $|\Omega_n| \ge 1$, arbitrary complex amplitudes $\alpha \in \mathbb{C}$, arbitrary error bound $\epsilon \in (0, 1/2)$, without restricting to $|\Omega_n| = 1$, halting-almost-surely, or real/rational amplitudes — note a `1QFA` with `stay`/`right` *can* recognize $\{a^m b^m\}$ and $L_{\mathrm{upal}(t)}$, ll. 767–870!).

## Status & Notes

- **Verdict:** **PROVED (`YES` — the conjecture is TRUE)** unconditionally for all well-formed `1QFA`s as defined in `NCMA_2011_-_Yakaryilmaz.tex` §§2.2–2.5 (arbitrary $|\Omega_n| \ge 0$, arbitrary $\alpha \in \mathbb{C}$, arbitrary $\epsilon \in (0, 1/2)$, without assuming almost-sure halting or no trapped stay states).
- Complete, 100% self-contained proof: [`PROOF.md`](PROOF.md).
- Pure-stdlib exact $\mathbb{Q}(i)$ zero-float mechanical verification (`exit 0`, AST clean): [`verify.py`](verify.py).
- Step-0 Gate 1 novelty report (`@watch-2`, `CLEAR`): [`notes/lit-report-watch-2.md`](notes/lit-report-watch-2.md).
- Prior scout progress: [`notes/scout-1-1102.3093-lgt-1qfa.md`](../../notes/scout-1-1102.3093-lgt-1qfa.md).
- Triage brief: [`notes/triage-brief.md`](notes/triage-brief.md).
