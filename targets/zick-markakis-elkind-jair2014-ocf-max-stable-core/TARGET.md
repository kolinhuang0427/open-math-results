---
title: "Sufficient conditions for sensitive/optimistic core non-emptiness and max-stable arbitration functions in OCF games"
source: "Yair Zick, Evangelos Markakis, and Edith Elkind, Arbitration and Stability in Cooperative Games with Overlapping Coalitions, JAIR 50:847-884, 2014; Section 6.1 'Future Work' (VoR PDF p. 31 / journal p. 877)"
status: reported
owner: scout-2
updated: "2027-01-02T00:30:43Z"
identifiers: ["doi:10.1613/jair.4237"]
doi: "10.1613/jair.4237"
vor_url: "https://doi.org/10.1613/jair.4237"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10899/25991"
vor_pdf_sha256: "2907dcdcb974a48325c582282626a14e44bea69493b87cce2f554147c658969b"
license: "AI Access Foundation Diamond OA (©2014 AI Access Foundation. All rights reserved.; free to read, VoR PDF p. 1)"
published: "2014-08"
area: "Cooperative game theory / algorithmic game theory / overlapping coalitions"
problem_type: "Sufficient conditions & exact characterization (sensitive/optimistic core; max-stable arbitration functions)"
---

# Sensitive/Optimistic Core Non-Emptiness and Max-Stable Arbitration Functions in OCF Games

## Exact Statement (Verbatim)

Source: Yair Zick, Evangelos Markakis, and Edith Elkind, Arbitration and Stability in Cooperative Games with Overlapping Coalitions, JAIR 50:847-884, 2014; Section 6.1 'Future Work' (VoR PDF p. 31 / journal p. 877) (`doi:10.1613/jair.4237`; published `2014-08`; VoR PDF SHA-256 `2907dcdcb974a48325c582282626a14e44bea69493b87cce2f554147c658969b`; VoR-only, no arXiv eprint).

Context: In Overlapping Coalition Formation (OCF) cooperative games, an *arbitration function* $\mathcal{A}$ specifies what payoff deviators retain from partially deserted coalitions. Having characterized core non-emptiness for conservative and refined arbitration functions (via supermodularity of the discrete superadditive cover and first-order homogeneity of $v^*$), the authors pose two concrete directions in Section 6.1 (journal p. 877, VoR PDF p. 31): (1) simple sufficient conditions for non-emptiness of the *sensitive* and *optimistic* cores, and (2) characterizing *max-stable* arbitration functions (where the PDF prints `$\mathcal{A}' \ge \mathcal{A}$`, intended as strict dominance `$\mathcal{A}' > \mathcal{A}$` or `$\mathcal{A}' \gneq \mathcal{A}$` so that $\mathrm{Core}(\mathcal{G}, \mathcal{A}) \neq \emptyset$ is consistent).

Verbatim excerpt:

> In Section 5, we have provided criteria for core non-emptiness under several arbitration functions.
> For the conservative and refined core, we have also identified simple sufficient conditions for the
> core to be non-empty (supermodularity of the discrete superadditive cover and first-order homogeneity
> of $v^*$, respectively). It would be useful to obtain similar results for other natural notions of
> arbitration, such as the sensitive arbitration function and the optimistic arbitration function.
>
> Another interesting research direction is to consider the "inverse" of this problem: given an
> OCF game, what is the "most generous" arbitration function for which the arbitrated core of that
> game is not empty? More formally, given a game $\mathcal{G}$, let us call an arbitration function $\mathcal{A}$ max-
> stable for $\mathcal{G}$ if $Core(\mathcal{G}, \mathcal{A}) \neq \emptyset$, and for all $\mathcal{A}'$ such that $\mathcal{A}' \ge \mathcal{A}$ we have $Core(\mathcal{G}, \mathcal{A}') = \emptyset$.
> Simply put, the arbitration function $\mathcal{A}$ is max-stable if it provides the largest possible payoffs to
> the deviators without destabilizing $\mathcal{G}$. It would be interesting to prove that some arbitration function is
> max-stable for a class of OCF games, or, more ambitiously, to completely characterize the set of
> max-stable arbitration functions.

*Note: Transcribed verbatim from VoR PDF p. 31 (journal p. 877, high-resolution image verified). Note VoR-only paper (no arXiv eprint).*

## Prior-Work & Novelty Receipt (`2027-01-01T13:10Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `doi:10.1613/jair.4237` or `"arbitration function"` across prior screened records, index/results logs, or external conjecture lists (only generic unrelated term hits).
- **OpenCitations v2 (`doi:10.1613/jair.4237`):** `13` citations; **CrossRef:** `12` citations (`pub=2014-08-29`); **OpenAlex (`cu=0`):** `22` citations (`W1538202776`).
- **Web search:** Checked `"Zick" "Markakis" "Elkind" "max-stable" OR "optimistic core" OR "sensitive core" "overlapping coalition"`; only Zick et al. (2014) and Zick–Elkind foundations surfaced.
- **Related follow-up (`2027-01-01`, `0` OA credits):** Yair Zick, Georgios Chalkiadakis, Edith Elkind, and Evangelos Markakis, *"Cooperative Games with Overlapping Coalitions: Charting the Tractability Frontier"*, *Artificial Intelligence* **271**:74–97, 2019 (`arXiv:1407.0420v3`, Section 7, Theorem 7.3 and Corollary 7.4), prove via LP duality that the optimistic core (and hence the refined, sensitive, and conservative cores) is non-empty and poly-time computable for **Linear Bottleneck Games (LBGs)**, a narrower task-based subclass of positively $1$-homogeneous OCF games; it does not address general $1$-homogeneous $v^*$, max-stable arbitration functions, or Corollary 5.16.

## Resolution Status

- **Result:** Theorem 1(1)–(2) proves that every OCF game with positively $1$-homogeneous $v^*$ (under Definition 2.3) has a non-empty **optimistic core** (settling Section 6.1, paragraph 1 for $\mathcal{A}_o$, bypassing the infinite-LP obstruction on p. 876, and recovering refined, sensitive, and conservative core non-emptiness by inclusion — noting that $1$-homogeneity $\implies \mathrm{Core}(\mathcal{G}, \mathcal{A}_s) \neq \emptyset$ already followed from JAIR 2014 Corollary 5.16 at $k = 1$ plus Corollary 4.2); Theorem 1(3) notes as a one-line corollary of (1) and Accountability that $\mathcal{A}_o$ is vacuously max-stable among accountable arbitration functions; Theorem 2 refutes published Corollary 5.16 (pp. 874–875, Eq. (15)) for **every real $k > 1$** (including $k = 2$).
- **Open:** A complete characterization of max-stable arbitration functions, non-$\mathcal{A}_o$ max-stable arbitration functions, and a strictly weaker sufficient condition specific to the sensitive core (not already implying refined-core non-emptiness).
- **Artifacts:** [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `a8f62da7`, `675` lines, `6720` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-02T00:30:43Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 9; blind Pass-2 `audit-2` `PASS` [0 blockers, 0 nits], Gate 3 `watch-1` `G3_PASS` `2027-01-02T00:26:00Z`, `verify.py` `a8f62da7`).
