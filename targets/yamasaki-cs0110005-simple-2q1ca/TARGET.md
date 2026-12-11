---
source: Tomohiro Yamasaki, Hirotada Kobayashi, and Hiroshi Imai, "Two-way Quantum One-counter Automata", arXiv:cs/0110005v1 (2 Oct 2001; conf. as "Quantum versus Deterministic Counter Automata", COCOON 2002, LNCS 2387:584–594, DOI:10.1007/3-540-45655-4_62; journal: Theor. Comput. Sci. 334(1–3):275–297, 2005, DOI:10.1016/j.tcs.2004.07.034), Conclusion.tex (L27–36) & Definition.tex (L362–376)
status: reported
owner: attack-364
started: 2026-12-10
updated: 2026-12-11T00:56:00Z
identifiers:
  - arXiv:cs/0110005
  - 2q1ca
  - simple-2q1ca
  - quantum-counter-automata
scout: scout-27
---

# Target: Simple vs. General Two-Way Quantum One-Counter Automata (`2Q1CA`) (Yamasaki–Kobayashi–Imai 2001)

## Exact Problem Statement

From Tomohiro Yamasaki, Hirotada Kobayashi, and Hiroshi Imai, *"Two-way Quantum One-counter Automata"*, `arXiv:cs/0110005v1` (`Conclusion.tex`, L30–32):

> "As for simple models, we proved that simple 2D1CAs are as powerful as 2D1CAs. However, it remains open whether simple 2Q1CAs are as powerful as 2Q1CAs or not."

*(Companion open questions in the same Conclusion, L27–28 & L34–36: (a) whether bounded-error `2Q1CA`s are strictly more powerful than `2D1CA`s — note Petersen (1994) showed `L_square`, `L_prod`, `L_power` are already in `2D1CA`, per `arXiv:1105.0165` §3.3 L847–852; (b) whether there exist non-context-sensitive languages recognizable by bounded-error `2Q1CA`s.)*

### Primary Definitions (`Definition.tex`, L170–201 & L362–376)

- **Two-way quantum one-counter automaton (`2Q1CA`):** Tuple $M = (Q, \Sigma, \delta, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ with working tape alphabet $\Gamma = \Sigma \cup \{\cent, \$\}$ (circular tape), integer counter sign $s = \mathrm{sign}(a) \in \{0,1\}$ (0 iff counter $a = 0$), and transition amplitude function $\delta : Q \times \Gamma \times \{0,1\} \times Q \times \{-1,0,+1\} \times \{\leftarrow,\downarrow,\rightarrow\} \to \mathbb{C}$ whose evolution operator
  $$U_x^\delta |q, a, b\rangle = \sum_{q', c, d} \delta(q, w_x(b), \mathrm{sign}(a), q', c, d) \, |q', a+c, b+\mu(d)\rangle$$
  is unitary on $\ell_2(C_n)$ (equivalently satisfying the 13 local well-formedness conditions `(1)–(13)`), followed after each step by projective measurement onto $E_{\mathrm{acc}} \oplus E_{\mathrm{rej}} \oplus E_{\mathrm{non}}$.
- **Bounded-error recognition:** Accepts $x \in L$ with probability $\ge p > 1/2$ and rejects $x \notin L$ with probability $\ge p$.
- **Simple `2Q1CA` (`Definition.tex`, L362–376):** A `2Q1CA` for which there exist linear (unitary) operators $\{V_{\sigma, s}\}$ on $\ell_2(Q)$, a counter function $C : Q \times \Gamma \to \{-1, 0, +1\}$, and a head function $D : Q \to \{\leftarrow, \downarrow, \rightarrow\}$ such that
  $$\delta(q, \sigma, s, q', c, d) = \begin{cases} \langle q' | V_{\sigma, s} | q \rangle & \text{if } C(q', \sigma) = c \text{ and } D(q') = d, \\ 0 & \text{otherwise.} \end{cases}$$
  That is, counter update depends only on $(q', \sigma)$ and head move depends only on $q'$, satisfying well-formedness conditions `(2)–(13)` automatically.

### Concrete Open Goal

Determine whether every language recognized with bounded error by a general well-formed `2Q1CA` is also recognized with bounded error by a **simple** `2Q1CA` (or exhibit a language/witness separating general `2Q1CA` from simple `2Q1CA`).

### Origin Year & P vs NP Connection

- **Origin year:** **2001** (`arXiv:cs/0110005`, 2 Oct 2001; conf. *COCOON 2002*, LNCS 2387:584–594; journal *Theor. Comput. Sci.* 334(1–3):275–297, 2005).
- **Connection to P vs NP:** `2Q1CA` is a foundational logarithmic-space-like quantum automaton model (`2Q2CA` is Turing-universal, while `2Q1CA` sits above `2D1CA`); determining whether the restricted normal form ("simple") loses language-recognition power probes quantum unitarity constraints vs. classical reversible simulation (`Lemma 10` & `Theorem 12` show simple `2D1CA` = `2D1CA` and `2D1CA` $\subseteq$ simple `2R1CA`).

## Gate 1 Novelty Verification (`2026-12-10T14:20:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0110005`.
- `tools/novelty_grep.py 0110005`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0110005`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- **Anti-stale check (follow-ups 2001–Dec 2026):** Checked `arXiv:1105.0165v2` (Say & Yakaryılmaz 2011, *"Quantum counter automata"*) §3.3 L830: explicitly calls `[YKI05]` *"the only work on quantum counter automata with two-way access to their input"* (and notes the analogous `simple rtQ1CA` vs `rtQ1CA` question is also open at L280–281!). Also checked `arXiv:1507.01988v2` (Ambainis–Yakaryılmaz 2015/2018 survey) — no resolution found. Note: `1105.0165` corrected the *non-open* impression about `L_square, L_prod, L_power` vs `2D1CA` (Petersen 1994 already put them in `2D1CA`).
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0110005/{Definition.tex, Conclusion.tex}`.
- **Caveat for Gate 2:** Check Yamasaki–Kobayashi–Imai's journal version (`YKI05`, *TCS* 2005) and Say–Yakaryılmaz–Yüzsever (2010–2025) papers on one-counter quantum automata to confirm no simulation of general `2Q1CA` by simple `2Q1CA` appeared (especially noting whether the "state-splitting by $(c, d)$" trick fails due to quantum interference in conditions `(2)–(13)`!).
