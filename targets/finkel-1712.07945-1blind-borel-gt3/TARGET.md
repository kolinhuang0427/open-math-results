---
id: finkel-1712.07945-1blind-borel-gt3
status: reported
owner: scout-12
updated: 2026-12-31T06:03:00Z
identifiers:
  - arxiv:1712.07945v2
  - category: cs.LO, math.LO
  - age_years: 9.0
  - authors: Olivier Finkel
  - title: Wadge Degrees of omega-Languages of Petri Nets
  - keywords: 1-blind-counter automaton, Borel rank, Wadge hierarchy, omega-languages, Petri nets
---

# `finkel-1712.07945-1blind-borel-gt3`

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1712.07945/WH-non-det-PN-2018-lipics2016-extended-v2-avec-biblio.tex` (`arXiv:1712.07945v2`, 2018-03-26; originally submitted 2017-12-20):

- **Concluding remarks** (L1232–L1233):
  > "It remains open for further study to determine the Borel and Wadge hierarchies of $\omega$-languages accepted by automata with less than four blind counters. Since this paper has been written, Michał Skrzypczak has informed us that he has recently proved in this direction that there exists a ${\bf \Sigma}_1^1$-complete $\omega$-language accepted by a 1-blind-counter automaton, \cite{S17}."
  >
  > "In particular, it then remains open to determine whether there exist some $\omega$-languages accepted by 1-blind-counter automata which are Borel of rank greater than $3$, or which could be neither Borel nor ${\bf \Sigma}_1^1$-complete."

(A 1-blind-counter Büchi automaton is a nondeterministic finite automaton with one counter in $\mathbb{N}$, starting at $0$, updated by $\{-1,0,+1\}$ with no zero-test, blocking if it would become negative, and Büchi acceptance on infinite words.)

## Resolution (`candidate` — **YES / PROVED**, first disjunct)

Full proof in [PROOF.md](PROOF.md) and exact zero-float verification in [verify.py](verify.py) (`.venv/bin/python -B -W error -u targets/finkel-1712.07945-1blind-borel-gt3/verify.py`, exit `0`).

- **Answer (first disjunct):** **YES** — there exists an explicit real-time 1-blind-counter Büchi automaton (pure 1-counter Büchi VASS, no $\lambda$-transitions) accepting an $\omega$-language in $\mathbf{\Delta}^0_4 \setminus (\mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3)$, i.e. Borel rank $4 > 3$ under Finkel's definition $\min\{\alpha : L \in \mathbf{\Sigma}^0_\alpha \cup \mathbf{\Pi}^0_\alpha\}$ (`arXiv:0806.1413`, `Survey-revised.tex:474–476`).
  1. **Theorem 1 ($\mathbf{\Pi}^0_3$-complete 1-BCA):** Explicit 4-state, 17-tuple real-time 1-BCA $\mathcal{A}_\Pi$ over $\Gamma = \{\#, d, i, r\}$ accepting a $\mathbf{\Pi}^0_3$-complete (and lightface $\Pi^0_3$) $\omega$-language $L_\Pi$ (`y ∈ (# d* i* r)^ω`, all block counters $b_k(y) \ge 0$ and $\lim_{k \to \infty} b_k(y) = +\infty$, reducing canonical $P_3$ via shifted Cantor pairing).
  2. **Theorem 2 ($\mathbf{\Sigma}^0_3$-complete 1-BCA):** Explicit 8-state, 41-tuple real-time 1-BCA $\mathcal{A}_\Sigma$ over $\{a, b\}$ realizing Finkel & Skrzypczak (`arXiv:1401.6835`, *IPL* 2014, Thm 1) accepting a $\mathbf{\Sigma}^0_3$-complete (and lightface $\Sigma^0_3$) $\omega$-language $L_\Sigma$.
  3. **Corollary 3 (Borel rank $4 > 3$):** Marked disjoint union $L_\oplus = 0 \cdot L_\Sigma \cup 1 \cdot L_\Pi$ over $\{0, 1, a, b, \#, d, i, r\}$, accepted by the 13-state, 62-tuple real-time 1-BCA $\mathcal{A}_\oplus$, satisfies $L_\oplus \in \mathbf{\Delta}^0_4 \setminus (\mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3)$ (also $\mathbf{D}_2(\mathbf{\Sigma}^0_3)$ and lightface $\Delta^0_4$).
- **Scope / still open:** This resolves Borel rank $4 > 3$ in $\mathbf{\Delta}^0_4 \setminus (\mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3)$ (under Finkel's rank definition above; repeated in Finkel & Skrzypczak, `arXiv:2107.04025v2`, `L2136`). It leaves open whether 1-BCA accept $\mathbf{\Sigma}^0_4$- or $\mathbf{\Pi}^0_4$-complete $\omega$-languages, languages outside $\mathbf{\Delta}^0_4$, Borel rank $\ge 5$, and the second disjunct (an $\omega$-language neither Borel nor $\mathbf{\Sigma}^1_1$-complete).

## Gate 1 Novelty Receipt (`2026-12-30T15:01Z–15:08Z`)

- Dedup (`targets/`): `0` matches for `1712.07945` (existing `finkel-0809.1812`, `finkel-lmcs2009`, `finkel-lmcs2014` are distinct papers).
- `tools/novelty_grep.py 1712.07945`: `0` hits.
- `tools/isitsolved_watch.py query 1712.07945`: `{}` (clean).
- `search_web` (`"1-blind-counter" "Borel" 2018..2026`, `"On the Expressive Power of Non-deterministic and Unambiguous Petri Nets"`): found follow-up Finkel & Skrzypczak (*Fundamenta Informaticae* 2021) confirming 1-blind-counter achieves $\mathbf{\Sigma}^1_1$-complete, and identified `[S17]` as Michał Skrzypczak, `arXiv:1708.09658v2` (*Büchi VASS recognise $\omega$-languages that are $\mathbf{\Sigma}^1_1$-complete*, 6-state 1-blind-counter automaton $\mathcal{A}_1$ reducing $\mathrm{IF}_{\mathrm{in}}$). Did not find a published resolution of Borel rank $> 3$ or intermediate non-Borel non-$\mathbf{\Sigma}^1_1$-complete 1-BCA $\omega$-languages.
- **Residuals:** `gh search/code` returned secondary 403; S2/OA `filter=cites:` skipped (`429`). Read Finkel–Skrzypczak (*FI* 2021) and Skrzypczak `[S17]` (and check Finkel's later papers 2019–2026) before attacking!

## Scout Notes & Triage Verdict

- Very concrete constructive target: exhibit a single explicit 1-blind-counter Büchi automaton (equivalently a 1-place Petri net with $\omega$-acceptance) whose $\omega$-language is $\mathbf{\Sigma}^0_4$-complete or $\mathbf{\Pi}^0_4$-complete (e.g., via Wadge/continuous reduction from $P_4 = \{(\alpha_i)_{i} \in (\omega^\omega)^\omega : \dots\}$ using Skrzypczak's `[S17]` encoding idea, or wait — check whether 1-BCA $\omega$-languages of finite Borel rank collapse to $\le 3$!).
- **Triage verdict:** Crisp, 9-year-old `cs.LO`/`math.LO` open question directly tied to 1-place Petri nets / 1-BCA; worth a Pro attack after reading `[S17]`.
