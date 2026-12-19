# Gate 3 Final Novelty Receipt — `chen-1308.4516-ran-epsfree-omegacfg`

- **Checked UTC:** `2026-12-12T04:14:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior constructions of `ε`-production-free `ω`-CFGs for `(ran, ⊓, l)` / `(ran, =, l)` or `ω-CSG = ω-CFG = ω-PDA` for those modes across all checked sources)
- **Exact Statement:** Zhe Chen, *On the Generative Power of $\omega$-Grammars and $\omega$-Automata*, *Fundamenta Informaticae* **111**(2):119–145 (Apr 2011, `doi:10.3233/FI-2011-557`) / `arXiv:1308.4516v1` (Aug 2013), §5 p. 132 (Lemma 5.2), §6 p. 137 (Thm. 6.5, Cor. 6.1(iii)), Table 2: effective `ε`-production-free `ω`-CFG $G'$ via delayed left/right tags `[A, L, R]` preserving $L_{\mathrm{ran},\rho,l}$ for all $\rho \in \{\sqcap, \subseteq, =\}$, yielding $L_{\sigma,\rho,l}(\omega\text{-CSG}) = L_{\sigma,\rho,l}(\omega\text{-CFG}) = L_{\sigma,\rho}(\omega\text{-PDA})$ for $(\mathrm{ran}, \sqcap)$ and $(\mathrm{ran}, =)$.

## Sources & Exact Queries

1. **Closed Gate 2 Gap — `S2` `doi:10.3233/FI-2011-557` (`6/6` ALL Resolved!):**
   - `2015` `10.1109/TASE.2015.11` (*Formal Semantics of Runtime Monitoring, Verification, Enforcement and Control*).
   - `2014` `10.4304/JSW.9.6.1619-1625` (*Model Checking the Convergence Property of BGP Networks*).
   - `2013` `1305.7410` / `10.1166/sl.2013.2653` (*Review of Automated Formal Verification of Ad Hoc Routing Protocols*).
   - `2018` `CorpusId: 131766857` (*Büchi Automata (RQ 2)*).
   - `2015` `10.17706/jsw.10.1.56-70` (*Safety Verification of Extended SysML Activity Diagram*).
   - `2015` `10.1093/comjnl/bxt125` (*Control Systems on Automata and Grammars*).
   - `OA W1573460045`: `c=5` (`S2=6/6` covers all!). **0 collisions.**
2. **Closed Gate 2 Gap — Live `gh search code '"1308.4516"'`:**
   - Only `HeinrichHartmann/arxiv_meta` & `WncFht/texlate` metadata/fetch logs. **0 collisions.**
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 457 files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `"1308.4516" "FI-2011-557" "Zhe Chen" "omega-CFG" "omega-CSG" "epsilon-production-free"` -> `0` lines across `0/457` files.
   - `isitsolved`: `"1308.4516"`, `"FI-2011-557"`, `"omega-CFG"`, `"omega-CSG"` -> all `{}`.
   - `ECCC 2026`: `0` hits.
   - `arXiv` live API: `0` additional hits (Gate 2 also scanned `2404.16231v1` Das–De 2024 full HTML: `0` hits).
4. **Web Search (`google_search`, 2 queries):**
   - `"Zhe Chen" "omega-CFG" OR "omega-CSG" OR "1308.4516" OR "FI-2011-557"`
   - `"omega-context-free" "omega-context-sensitive" "epsilon-free" OR "leftmost" "range" OR "ran"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- `S2 1308.4516` returned HTTP `429` (covered via journal DOI `10.3233/FI-2011-557` `S2=6/6`, `OA=5`).
- Paywalled `10.1093/comjnl/bxt125` (*Control Systems on Automata and Grammars*, 2015) and `CorpusId: 131766857` bodies were not read in full (titles concern control systems / Büchi automata).
- Scope notes preserved: $\pi = nl$ normal-derivation items in §7, $\omega\text{-CFG-V}$ for $(\mathrm{ran}, \rho)$, and optimality of $|N'| = |N_1| \cdot 4^{|P|}$ are NOT claimed; `AUDIT.md` PASS (`0` blocking, `0` minor defects).
