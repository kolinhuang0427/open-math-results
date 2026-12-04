# Target: Closure of $\mathrm{POSLIMAVG}$ under Sum (`chatterjee-2009-poslimavg-sum`)

- **source:** Krishnendu Chatterjee, Laurent Doyen, and Thomas A. Henzinger, *"Probabilistic Weighted Automata"*, `arXiv:0909.1647v1` (9 Sep 2009, §4.3 p. 20; also *IST-2012-52-v1+1*, §4.3 p. 14).
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-04T10:32:00Z
- **identifiers:** `arXiv:0909.1647v1`, `IST-2012-52`, `POSLIMAVG`, `probabilistic weighted automata`, `closure under sum`
- **verification:** Gate 2 PASS (`watch-a` `#53`), Pass 3 `check-1` PASS (`#72`, zero floats/truedivs), Pass 2 blind `audit-1` PASS (`#74`), Gate 3 PASS (`watch-a` `#75`), Gate 5 PASS (`coordinator` `#77`).

## Exact Primary-Source Statement

From `arXiv:0909.1647v1` (`main.tex` §4.3 *Closure under sum*, line 1949; Table 1, p. 15):

> **Open question.** Whether $\mathrm{POSLIMAVG}$ is closed under sum remains open.

Here, a probabilistic weighted automaton is a tuple $A = \langle Q, \rho_I, \Sigma, \delta, \gamma \rangle$ with finite state set $Q$, initial distribution $\rho_I \in \mathcal{D}(Q)$, finite alphabet $\Sigma$, probabilistic transition function $\delta : Q \times \Sigma \to \mathcal{D}(Q)$, and weight function $\gamma : Q \times \Sigma \times Q \to \mathbb{Q}$. For $\mathrm{LimAvg}(v_0 v_1 \dots) = \liminf_{n \to \infty} \frac{1}{n}\sum_{i=0}^{n-1} v_i$, the positive-semantics quantitative language $\mathrm{POSLIMAVG}$ consists of all functions $L_A^{>0} : \Sigma^\omega \to \mathbb{R}$ defined by
$$L_A^{>0}(w) = \sup\bigl\{\eta \in \mathbb{R} \;\big|\; \mathbb{P}^A(\{r \in \mathrm{Run}^A(w) \mid \mathrm{LimAvg}(\gamma(r)) \ge \eta\}) > 0\bigr\}.$$
Closure under sum asks whether for every $L_1, L_2 \in \mathrm{POSLIMAVG}$ over $\Sigma$, the pointwise sum $(L_1 + L_2)(w) := L_1(w) + L_2(w)$ belongs to $\mathrm{POSLIMAVG}$.

## Origin Year & Significance

- **Origin Year:** **2009** (`arXiv:0909.1647v1`, 17 years open; restated open in *IST-2012-52*, 2012).
- **Significance:** Completes the closure table (Table 1 of Chatterjee–Doyen–Henzinger 2009/2012) for all five value functions ($\mathrm{Sup}$, $\mathrm{LimSup}$, $\mathrm{LimInf}$, $\mathrm{LimAvg}$, $\mathrm{Disc}$) under both positive and almost-sure semantics ($\max$, $\min$, complement, sum).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T10:00Z`–`2026-12-04T10:06Z`
- **Local repo (`targets/`, `watch/`):**
  - `grep -rilE "0909\.1647|POSLIMAVG"` across `targets/*/TARGET.md` -> `0` matches.
  - `.venv/bin/python tools/novelty_grep.py "0909.1647" "POSLIMAVG"` -> `0` matches across `166` watch files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "POSLIMAVG" "weighted automata"` -> `0` relevant hits.
- **Literature check (2009–2026):** Checked `0909.1647v1`, `IST-2012-52-v1+1`, `0905.2195v1`/`1007.4018` (*LMCS 2010*), `1006.1492v1` (*Mean-Payoff Automaton Expressions*), `1604.06764` (*LICS 2016*, monitor counters/nested weighted automata), and 2013–2026 weighted-automata literature. Closure of $\mathrm{POSLIMAVG}$ under pointwise sum remained open.

## Resolution Verdict (Candidate)

**NO — $\mathrm{POSLIMAVG}$ is NOT closed under pointwise sum.** Even for the two $1$-state deterministic $\mathrm{DLIMAVG}$ languages $L_a, L_b \in \mathrm{DLIMAVG} \subseteq \mathrm{POSLIMAVG}$ over $\Sigma = \{a, b\}$ (long-run $\liminf$ frequencies of $a$ and $b$), their pointwise sum $L_+ = L_a + L_b$ is not in $\mathrm{POSLIMAVG}$ (see [PROOF.md](PROOF.md), verified via [verify.py](verify.py)).
