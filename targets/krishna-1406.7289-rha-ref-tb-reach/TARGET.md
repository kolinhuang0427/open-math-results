---
id: krishna-1406.7289-rha-ref-tb-reach
status: reported
reported_utc: 2026-12-29T13:24:25Z
owner: scout-3
updated: 2026-12-29T13:24:25Z
verdict: PROVED (decidable, in NEXPTIME)
identifiers:
  - arxiv:1406.7289
  - age_years: 12.5
  - category: cs.LO
  - authors: Shankara Narayanan Krishna, Lakshmi Manasa, Ashutosh Trivedi
  - title: On The Reachability Problem for Recursive Hybrid Automata with One and Two Players
---

# `krishna-1406.7289-rha-ref-tb-reach`

- **UTC start:** `2026-12-23T15:22:34Z`
- **Primary source:** `tools/.arxiv_cache/eprint/1406.7289/dec-rha-ref-full-main.tex:239` (also `dec-rha-ref.tex:86`; `arXiv:1406.7289v2` keeps the verbatim conjecture), definitions in `definitions.tex:1-180`.
- **Verbatim open conjecture:**
  > "Our context-sensitive contraction studied earlier does not alter the contexts and hence does not readily extend to this class of RHA. We conjecture this to be decidable with a double layered contraction - one altering the contexts and the other altering the valuations (as seen in \cite{BG13})."
  (Referring to time-bounded reachability for unbounded-context pass-by-reference-only RHAs, i.e., $P_i(b) = \emptyset$ for all boxes $b$, rectangular guards/invariants, resets to $0$, and flow rates $F_i(q)(x) \in \mathbb{N}$.)
- **5-way dedup & novelty:**
  1. `ls -d targets/*1406.7289* targets/*krishna*`: empty.
  2. `grep -F "1406.7289" INDEX.md RESULTS.md`: empty.
  3. `tools/isitsolved_watch.py query --no-fail "1406.7289"` / `"recursive hybrid"`: `counts={}`.
  4. `tools/novelty_grep.py 1406.7289 trivedi "pass-by-reference" "recursive hybrid"`: 0 hits for this problem (only unrelated WSHA/transducer rows).
  5. Web/follow-up check: `HSCC 2015` (*"What's decidable about recursive hybrid automata?"*) and `LATA 2015` (*"Time-Bounded Reachability Problem for Recursive Timed Automata is Undecidable"*) and `TIME 2015` (*"Reachability Games on Recursive Hybrid Automata"*) only establish bounded-context decidability for pass-by-reference RHAs. No published resolution of the unbounded-context case found. (DataCite query timed out.)
- **Resolution:** **TRUE (decidable, in `NEXPTIME`)** for both time-bounded reachability and time-bounded termination (for rational initial valuations $\nu_0 \in \mathbb{Q}^{|\mathcal{V}|}$ and binary-encoded $T, r_{\max}, c_{\max}, \nu_0$). Full proof in [PROOF.md](PROOF.md); zero-float exact verification in [verify.py](verify.py).
- **2-line verdict:** Proved decidable (in `NEXPTIME`) by stutter-splitting runs into $R = \max(1, 2 T r_{\max})$ blocks of duration $\le \delta = 1/(2 r_{\max})$, decomposing each block at $\le 5|\mathcal{V}|$ reset/region-change boundaries into normal segments (`fixed` regions + `reset_active` zero-status bits) and boundary transitions, and reducing exactly (`IFF`) to strict rational LP feasibility plus finite-state PDA emptiness.
