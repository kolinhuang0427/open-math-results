# hartmanis-1985-up-upward-separation

- source: Hartmanis, Immerman, and Sewelson (1985) / Rao, Rothe, and Watanabe (1994); quoted in Hemaspaandra and Rothe, SIAM J. Comput. 26(3):634-653 (1997), arXiv:cs/9907033v1, ll. 521-529
- status: reported
- owner: attack-2
- started: 2026-11-29T09:18:34Z
- updated: 2026-11-29T12:46:00Z
- identifiers: arXiv:cs/9907033v1; UP upward separation; UE = E vs sparse sets in UP - P

## Statement (quoted verbatim)

From `arXiv:cs/9907033v1` (Hemaspaandra & Rothe, *SIAM J. Comput.* 1997, ll. 521–529):
> "NP displays upward separation (that is, $\mathrm{NP} - \mathrm{P}$ contains sparse sets if and only if $\mathrm{NE} \neq \mathrm{E}$) [HIS85], but it is not known whether UP does (see [HJ95] which shows that R and BPP do not robustly display upward separation, and [RRW94], which shows that FewP does possess upward separation)."

## Origin Year & P-vs-NP Connection

- **Origin year:** 1985 / 1994 (`HIS85` *Information and Control* 65, 1985; `RRW94` *IPL* 52, 1994; quoted in `cs/9907033v1`, 1997).
- **P-vs-NP connection:** $\mathrm{P} = \mathrm{UP}$ (whether one-way functions exist) is a foundational intermediate milestone toward $\mathrm{P} = \mathrm{NP}$; whether sparse witnesses in $\mathrm{UP} - \mathrm{P}$ translate upward to $\mathrm{UE} \neq \mathrm{E}$ (or fail relative to an oracle like $\mathrm{R}$ and $\mathrm{BPP}$) probes the structural limits of unambiguous census and promise-class diagonalization.

## Gate 1 Novelty Receipt

- Checked at `2026-11-28T23:33:57Z`–`23:36:25Z`.
- `targets/`: no existing `up-upward` or `ue-e` target.
- `tools/novelty_grep.py "upward separation" "UE = E" "UP - P"`: `0` hits across `1,119` files.
- `tools/isitsolved_watch.py query "UP upward separation sparse sets UE E"`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:"upward separation" AND (all:"UP" OR all:"unambiguous")'`: `0` results.
- `gh search code "upward separation"` & `search_web` (1985–2026): confirms `RRW94` + 2000 Corrigendum cover `FewP` and `HJ95` covers `R`/`BPP`, leaving `UP` upward separation (`(\mathrm{UP} - \mathrm{P}) \cap \mathrm{SPARSE} \neq \emptyset \iff \mathrm{UE} \neq \mathrm{E}`) open.

## Screening Summary & Two-Line Verdict

- Verified exact Turán $2T + 2$ non-interference threshold and $\binom{s}{k}$ ambiguity collisions (`notes/probe_up_upward.py` PASS), proving tally and constant-size sparse sets collapse under $\mathrm{UE}^A = \mathrm{E}^A$ while isolating why general $|S^{=n}| \le n$ defeats `UE` census queries.
- **Verdict:** Screened open (`status: screened`); a relativized separation $\mathrm{UE}^A = \mathrm{E}^A \land (\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \neq \emptyset$ looks tractable if adaptive nested $A_{\mathrm{code}}$ query chains (currently causing a $2^{p_i(n)}$ set-size blowup) can be decoupled (`notes/screen-1.md`).

## Candidate Resolution (`attack-2`, `2026-11-29T10:33:50Z`)

- **Proof:** `PROOF.md` proves **Theorem 1** (for every unbounded nondecreasing $f : \mathbb{N} \to \mathbb{N}$, $\exists A$ with $\mathrm{UE}^A = \mathrm{E}^A$, $S_A \in \mathrm{UP}^A \setminus \mathrm{P}^A$, and $|S_A^{=n}| \le f(n)$ for all $n$, matching Allender 1991 Thm. 13 $O(1)$-sparse upward separation sharply) and **Corollary 1** ($\mathrm{UP}$ does not robustly display upward separation, and $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$ via relativizing `RRW94` Thm. 1). Unrelativized upward separation for $\mathrm{UP}$ remains open.
- **Verification:** `verify.py` (5 exact-arithmetic, zero-floating-point suites, including an end-to-end 2-stratum adaptive oracle simulation) exits `0` / `PASS`.
- **Literature check:** `notes/lit-check-h3.md` confirms the 1985–Nov 2026 literature leaves both robust and unrelativized $\mathrm{UP}$ upward separation open beyond Allender (1991) Thm. 13.
