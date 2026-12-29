# Gate 2 Novelty Review — `gruner-1106.1236-creation-reachability`

- **Reviewer:** `watch-4` (independent of author `scout-3`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T03:10Z`
- **Verdict:** **PASS** (no prior resolution found for Perspectives #1, second question — decidability of dynamic reachability when only creation rules are allowed; paywalled *TCS* 2013 & Radmacher 2012 dissertation disclosed as residuals)

## 1. Source, VoR & License Verification

- **DOI redirect:** `https://doi.org/10.4204/EPTCS.54.10` → `https://arxiv.org/abs/1106.1236v1` (*GandALF 2011*, *EPTCS* **54**, pp. 131–145, 2011; downloaded `scratch/gruner-1106.1236.pdf`, 15 pp., 155,950 B + e-print `scratch/1106.1236/`).
- **License note:** `arXiv:1106.1236v1` abstract page links `http://arxiv.org/licenses/nonexclusive-distrib/1.0/`; *EPTCS* **54** paper header/metadata note (`TARGET.md`) lists `CC-BY-ND` (flag for G3 quick PDF p. 1 check if exact license badge matters).
- **VoR printed p. 143 (PDF p. 13), Section 5 *Perspectives*, item 1** (exact match to `dynnets-gandalf2011-final.tex:706–711`):
  > "One can consider versions of the dynamic reachability and the dynamic safety problem where other subsets of the rules are allowed as considered in this paper. Some of these cases are trivial whereas others seem to be challenging: for instance the question of whether the dynamic safety problem is decidable if only relabeling rules are prohibited, or the question of whether the dynamic reachability problem is decidable if only creation rules are allowed."
- **Rule definition verified (`dynnets-gandalf2011-final.tex:328–335`):** Creation rules $\langle a_1, \dots, a_n \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_n \rangle$ choose $n$ distinct strong nodes $U \subseteq S$ matching labels $a_1, \dots, a_n$, create a fresh active node $w$ labeled $c$ connected to all of $U$ (and in $S$ for `s-create`), and relabel $u_i$ to $a'_i$. (Arity-$0$ strong creation rules excluded in `TARGET.md`'s explicit scope note.)

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `6` lines across `3/552` files (`Radmacher` 2008 rational tree relations, unrelated `create` substrings; `0` hits for `1106.1236`, `EPTCS.54.10`, `j.tcs.2012.12.001`, `s-create`, `w-create`).
- **`tools/isitsolved_watch.py query`:** `1106.1236` → `1` outclaim (`IIS-C-3808`, *Perspectives #2* unlabeled/non-expanding — distinct); `Radmacher` → `{}`.
- **`lefttosolve.com`:** `1106.1236` (`33` unrelated), `s-create` (`95`), `w-create` (`3`).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `1106.1236` → `0` (`Radmacher Thomas reachability` → 137k broad noise).
- **`datacite`:** timed out on both queries (disclosed residual).
- **`hal` (`api.archives-ouvertes.fr`):** `Grüner Radmacher` → `0`; `1106.1236` (`11` medical/cassini false hits); `Radmacher` (`13`, incl. `hal-01054447` *A Game-Theoretic Approach to Routing under Adversarial Conditions*, prior routing paper); `j.tcs.2012.12.001` (`1` unrelated `hal-01125958`).
- **`figshare`:** `1106.1236` (`5` unrelated), `Radmacher Thomas` (`2` unrelated).
- **`GitHub` repos / issues:** `GH-repos[1106.1236]` = `1` (`Abutalha1/script.lua`, obfuscated Lua/Roblox script — false hit!); `s-create reachability` repos `12`/issues `105861` noise; `GH-issues[1106.1236]` = `0`.

## 3. Citation Graph (`OCv2`)

- **Semantic Scholar (`S2`):** HTTP `429` on 1st shot (`arXiv:1106.1236`); stopped cleanly (no retry).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).
- **`OCv2` hop-1:**
  - `doi:10.4204/eptcs.54.10`: **0** citers.
  - `doi:10.1016/j.tcs.2012.12.001` (*TCS* 493:46–65, 2013): **7** citers (all titled via `OC Meta v1`):
    1. `10.1109/ton.2025.3628015` (Raju–Bakirtzis–Topcu 2025/2026, *On the Complexity of Sabotage Games for Network Security* — checked via `search_web`: converts sabotage games to reachability, no creation-only dynamic network reachability).
    2. `10.1016/j.comnet.2025.111877` (Ziadi et al. 2026, *Dynamic Network Management Games for Optimal Adaptive Defense Decisions Against Malware Propagation in IoT*).
    3. `10.1007/978-981-15-2221-5_6` (Zhang 2020, *Solution Complexity of Local Variants of Sabotage Game*).
    4. `10.1201/9781315383149-16` (References chapter).
    5. `10.1109/jiot.2017.2786546` (Abuzainab 2018, *Dynamic Connectivity Game for Adversarial IoBT Systems*).
    6. `10.1007/978-3-662-48561-3_1` (Aucher–van Benthem 2015, *Sabotage Modal Logic*).
    7. `10.1093/logcom/exx034` (Aucher–van Benthem 2017, *Modal Logics of Sabotage Revisited*).

## 4. Exact `search_web` Queries (6 total)

1. `"Grüner" "Radmacher" "Thomas" ("reachability" OR "1106.1236" OR "EPTCS.54.10" OR "creation")`
2. `"10.1016/j.tcs.2012.12.001" OR ("s-create" "w-create" "reachability" OR "decidable")`
3. `("process creation" OR "automata creation" OR "network creation" OR "dynamic networks") "Radmacher" ("decidable" OR "undecidable" OR "reachability")`
4. `"only creation rules" "dynamic reachability" OR ("creation rules" "Grüner" "Radmacher" "Thomas")`
5. `"Radmacher" "dissertation" OR "thesis" "Connectivity Games" OR "Dynamic Networks" "creation"` → identified Frank G. Radmacher's 2012 RWTH Aachen PhD thesis *Games on dynamic networks: routing and connectivity*.
6. `"On the Complexity of Sabotage Games for Network Security" "Raju" "creation" OR "Grüner" OR "10.1109/ton.2025.3628015"`

No prior proof or undecidability result for creation-only dynamic reachability appeared in any result.

## 5. Disclosed Residuals (Important for G3!)

1. **Paywalled *TCS* 2013 journal version (`doi:10.1016/j.tcs.2012.12.001`, *TCS* `493:46–65`):** Not read in full (Elsevier paywall; no HAL deposit). Cannot verify whether Perspectives #1 (creation-only dynamic reachability) was resolved or modified between *GandALF 2011* and *TCS 2013*.
2. **Frank G. Radmacher's 2012 PhD thesis (*Games on dynamic networks: routing and connectivity*, RWTH Aachen):** Not downloaded/grepped (check RWTH Publications OA PDF in G3 if available!).
3. **API limits:** `S2` HTTP `429`, `DataCite` timed out (2 queries), `OA` held off until `~2026-12-24T04:40Z`, `DBLP` skipped (Anubis PoW).
4. **Citer full texts unread:** `10.1109/ton.2025.3628015` (arXiv version exists per web result — worth a quick check in G3), `10.1007/978-981-15-2221-5_6`, `10.1016/j.comnet.2025.111877`, `10.1109/jiot.2017.2786546`.
5. **License check:** `arXiv:1106.1236v1` abs links `nonexclusive-distrib/1.0`; confirm `CC-BY-ND` badge on PDF p. 1 in G3 if required.
