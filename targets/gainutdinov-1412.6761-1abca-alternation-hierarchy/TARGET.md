---
id: gainutdinov-1412.6761-1abca-alternation-hierarchy
title: "Strict alternation hierarchy for one-way blind-counter automata (Levels 1–3 without ε-moves; Level 1 with ε-moves)"
source: "arXiv:1412.6761v4 [cs.FL] / DMTCS 21(4):12 (2019), doi:10.23638/DMTCS-21-4-12, §4 final sentence (.tex l. 858)"
authors: "Masaki Nakanishi, Abuzer Yakaryılmaz, Aida Gainutdinova"
year: 2014
status: reported
owner: scout-5
---

# Target: Alternation Hierarchy for One-Way Blind-Counter Automata

- **Primary source:** Masaki Nakanishi, Abuzer Yakaryılmaz, and Aida Gainutdinova, *"New results on classical and quantum counter automata"*, `arXiv:1412.6761v4` (2014/2019; *CIAA 2015* / *Discrete Mathematics & Theoretical Computer Science* **21**(4), Article 12, 2019, `doi:10.23638/DMTCS-21-4-12`), cached at `tools/.arxiv_cache/eprint/1412.6761/`.
- **Exact open question (§4, `.tex` line 858):** *"As a future work, we find interesting to identify whether there is an alternation hierarchy for one-way blind-counter automata with and without $\varepsilon$-moves."*

## Resolution Summary (`PROOF.md`, `verify.py`)

We construct explicit witness languages $U_1, S_1, S_2, U_2, L_3$ recognized by $1$-blind-counter alternating automata without $\varepsilon$-moves, and prove unconditionally for **every constant $k \ge 1$**:
1. **Without $\varepsilon$-moves (strict 4-tier hierarchy, Levels $0 \subsetneq 1 \subsetneq 2 \subsetneq 3$, with incomparability at Levels 1 and 2 — $1$ counter strictly beats arbitrary constant $k \ge 1$ counters):**
   - $U_1 \in \mathcal{L}(1\Pi_1 1\mathrm{BCA}) \setminus \mathcal{L}(1\Sigma_1 k\mathrm{BCA})$, $S_1 \in \mathcal{L}(1\Sigma_1 1\mathrm{BCA}) \setminus \mathcal{L}(1\Pi_1 k\mathrm{BCA})$.
   - $S_2 \in \mathcal{L}(1\Sigma_2 1\mathrm{BCA}) \setminus \mathcal{L}(1\Pi_2 k\mathrm{BCA})$, $U_2 \in \mathcal{L}(1\Pi_2 1\mathrm{BCA}) \setminus \mathcal{L}(1\Sigma_2 k\mathrm{BCA})$.
   - $L_3 = 0\#_3 S_2 \cup 1\#_3 U_2 \in \bigl(\mathcal{L}(1\Sigma_3 1\mathrm{BCA}) \cap \mathcal{L}(1\Pi_3 1\mathrm{BCA})\bigr) \setminus \bigl(\mathcal{L}(1\Sigma_2 k\mathrm{BCA}) \cup \mathcal{L}(1\Pi_2 k\mathrm{BCA})\bigr)$.
2. **With $\varepsilon$-moves (Levels 1 and 2, for all $k \ge 1$):**
   - $U_1 \in \mathcal{L}(1\Pi_1 1\mathrm{BCA}) \setminus \mathcal{L}(1\varepsilon\Sigma_1 k\mathrm{BCA})$, $S_1 \in \mathcal{L}(1\Sigma_1 1\mathrm{BCA}) \setminus \mathcal{L}(1\varepsilon\Pi_1 k\mathrm{BCA})$.
   - $L_2 = 0\#_2 S_1 \cup 1\#_2 U_1 \in \bigl(\mathcal{L}(1\Sigma_2 1\mathrm{BCA}) \cap \mathcal{L}(1\Pi_2 1\mathrm{BCA})\bigr) \setminus \bigl(\mathcal{L}(1\varepsilon\Sigma_1 k\mathrm{BCA}) \cup \mathcal{L}(1\varepsilon\Pi_1 k\mathrm{BCA})\bigr)$.

**Explicitly excluded / left open:** Infiniteness of the hierarchy without $\varepsilon$-moves (levels $d \ge 4$; iterating Lemma 4 at Level 2 faces the $R$-vs-$L_0$ circularity in $[-m L_0, m L_0]^k$) and incomparability at Level 2 / higher levels $d \ge 3$ *with* $\varepsilon$-moves remain open here.

## Verification & Gate 1 Status

- **Exact script:** `.venv/bin/python -B -W error -u targets/gainutdinov-1412.6761-1abca-alternation-hierarchy/verify.py` -> `PASS` (pure `int`/`Fraction`, zero float/complex literals; only `true-div` is `Fraction/Fraction` in `exact_det`).
- **Gate 1 novelty check (2026-12-12):**
  - `targets/`: `0` hits for `1412.6761` target folders or `blind-counter` alternation hierarchy.
  - `isitsolved`: `0` hits for `1412.6761`, `Gainutdinova`, `Nakanishi`, `Yakaryilmaz`, `blind-counter`.
  - Google Search (incl. co-author check `Nakanishi`/`Yakaryılmaz`/`Gainutdinova` + `"alternating"`/`"alternation"` + `"blind"`): `0` prior proofs of an alternation hierarchy for one-way blind-counter automata.
  - **Flagged for Gate 2:** scan all citers of `10.23638/DMTCS-21-4-12` (`arXiv:1412.6761`) and *CIAA 2015* preliminary version (`[NY15A]`) plus Klaus Reinhardt's papers on counter automata.
