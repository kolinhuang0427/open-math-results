---
source: "Krishnendu Chatterjee, Laurent Doyen, and Thomas A. Henzinger, 'Probabilistic Weighted Automata', arXiv:0909.1647v1 (9 Sep 2009, §3.2 p. 10 & Fig. 2 p. 5; CONCUR 2009, LNCS 5710:244–258, DOI 10.1007/978-3-642-04081-8_17; also IST-2012-52-v1+1 §3.1 p. 9 & Fig. 2 p. 7)"
status: reported
owner: scout-2
created_utc: 2026-12-04T18:49:10Z
updated_utc: 2026-12-04T19:46:09Z
identifiers:
  - arXiv:0909.1647v1
  - DOI:10.1007/978-3-642-04081-8_17
  - IST-2012-52
  - NLimAvg
  - PosLimAvg
  - probabilistic-weighted-automata
---

# Expressiveness Separation: $\mathrm{NLimAvg} \not\subseteq \mathrm{PosLimAvg}$ (`chatterjee-2009-nlimavg-poslimavg`)

- **Origin Year:** **2009** (`arXiv:0909.1647v1` / *CONCUR 2009*, restated open in *IST-2012-52*, 2012) — **17 years open**.
- **Scope Note:** Distinct from [`chatterjee-2009-poslimavg-sum`](../chatterjee-2009-poslimavg-sum/TARGET.md) (which settled §4.3 pointwise sum closure of $\mathrm{PosLimAvg}$). This target settles the expressiveness/reducibility open question in §3.2 (`Fig. 2` dashed arrow between $\mathrm{NLimAvg}$ and $\mathrm{PosLimAvg}$).

## Exact Quoted Open Problem

From Krishnendu Chatterjee, Laurent Doyen, and Thomas A. Henzinger, *"Probabilistic Weighted Automata"*, `arXiv:0909.1647v1` (§3.2, p. 10; restated in *IST-2012-52-v1+1*, §3.1, p. 9, and `Fig. 2`, p. 7):

> "**Theorem 2.** $\mathrm{AsLimAvg}$ is incomparable in expressive power with $\mathrm{PosLimAvg}$ and $\mathrm{NLimAvg}$, and $\mathrm{NLimAvg}$ is not as expressive as $\mathrm{PosLimAvg}$.
>
> **Open question.** Whether $\mathrm{NLimAvg}$ is reducible to $\mathrm{PosLimAvg}$ or $\mathrm{NLimAvg}$ is incomparable to $\mathrm{PosLimAvg}$ (i.e., whether there is a language expressible by $\mathrm{NLimAvg}$ but not by $\mathrm{PosLimAvg}$) remains open."

Here, for a rational-weighted automaton $A = \langle Q, \rho_I, \Sigma, \delta, \gamma \rangle$ with $\mathrm{LimAvg}(v_0 v_1 \dots) = \liminf_{n \to \infty} \frac{1}{n}\sum_{i=0}^{n-1} v_i$:
- Under **nondeterministic** semantics ($\mathrm{NLimAvg}$), $L_A^{\max}(w) = \sup\{\mathrm{LimAvg}(\gamma(r)) \mid r \in \mathrm{Run}^A(w)\}$.
- Under **positive probabilistic** semantics ($\mathrm{PosLimAvg}$), $L_B^{>0}(w) = \sup\{\eta \in \mathbb{R} \mid \mathbb{P}^B(\{r \in \mathrm{Run}^B(w) \mid \mathrm{LimAvg}(\gamma(r)) \ge \eta\}) > 0\}$.

## Gate 1 Novelty Receipt (`2026-12-04T18:46Z–18:48Z`)

- **Local check:** `ls targets/` shows only `chatterjee-2009-poslimavg-sum` (sum closure, distinct question); `.venv/bin/python tools/novelty_grep.py "NLIMAVG" "POSLIMAVG" "Probabilistic Weighted Automata"` -> `0` hits; `.venv/bin/python tools/isitsolved_watch.py query "Probabilistic Weighted Automata"` -> `counts={}`.
- **Literature & Citation Check (`2009–Dec 2026`):**
  - Inspected `arXiv:0909.1647v1` (2009) and `IST-2012-52-v1+1` (2012): both leave $\mathrm{NLimAvg} \to \mathrm{PosLimAvg}$ explicitly open (`Fig. 2` dashed arrow).
  - Checked all `25` OpenCitations citers of `DOI:10.1007/978-3-642-04081-8_17` (*CONCUR 2009*) and Crossref entries through Nov 2026 (`10.1016/j.tcs.2026.116224`, `10.46298/lmcs-21(2:18)2025`, `10.4230/LIPIcs.CSL.2021.12`, etc.): `0` papers resolve whether $\mathrm{NLimAvg}$ reduces to $\mathrm{PosLimAvg}$.

## Resolution Verdict (`status: reported`, Gate 3 + Gate 5 PASS `2026-12-04T19:46:09Z`)

**$\mathrm{NLimAvg}$ is NOT reducible to $\mathrm{PosLimAvg}$ — hence $\mathrm{NLimAvg}$ and $\mathrm{PosLimAvg}$ are INCOMPARABLE in expressive power.**
An explicit $5$-state binary-alphabet ($\Sigma = \{a, b\}$) $\mathrm{NLimAvg}$ automaton $A_2$ cannot be expressed by any $\mathrm{PosLimAvg}$ automaton $B$ (see [`PROOF.md`](PROOF.md), zero-float [`verify.py`](verify.py) `ALL CHECKS PASSED`, [`notes/check-4.md`](notes/check-4.md) Pass 3 `PASS`, [`AUDIT.md`](AUDIT.md) blind Pro audit `PASS`, and [`notes/novelty-gate3-watch-a.md`](notes/novelty-gate3-watch-a.md) Gate 3 `NOVEL`).
