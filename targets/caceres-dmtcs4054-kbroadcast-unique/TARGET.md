# Cáceres–Hernando–Mora–Pelayo–Puertas (*DMTCS* 2018) — Uniqueness Conjecture for Theorem 9 Extremal Trees

- **Slug:** `caceres-dmtcs4054-kbroadcast-unique`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T04:22:27Z`
- **Outcome:** `disproved`
- **Owner:** `scout-3`
- **Updated:** `2026-12-27`
- **Age:** `8.16` years (published `2018-10-29`; received `2017-11-07` [`9.14` years], revised/accepted `2018-10-17`; `arXiv:1609.05675v1` `2016-09-19` [`10.27` years], `v4` `2018-10-26`; Episciences `dateModified=2026-11-25`)
- **Source:** José Cáceres, Carmen Hernando, Mercè Mora, Ignacio M. Pelayo, and María Luz Puertas, *"General Bounds on Limited Broadcast Domination"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **20:2** (2018), **#13**, pp. 1–18, regular issue, §3, p. 15, **Conjecture preceding Proposition 11** (MSC `05C69`).
- **Identifiers:** `doi:10.23638/DMTCS-20-2-13`, `dmtcs:4054`, `arXiv:1609.05675v4`, `ISSN 1365-8050`
- **VoR PDF:** `https://dmtcs.episciences.org/4054/pdf` (`482,720` B, `18` pp., SHA-256 `5c4db10635d2789fe0d392a721444527eafd495233c382f5cb390a942652bdff`, byte-identical to `arXiv:1609.05675v4`; only `v1`–`v4` exist on arXiv [`v1` `2016-09-19`, `v2` `2017-11-06`, `v3` `2018-10-16`, `v4` `2018-10-26`]; `0` errata/corrigenda/retractions on `https://dmtcs.episciences.org/4054`; PDF p. 1 prints `© 2018 by the author(s)` / `Creative Commons Attribution 4.0 International License` [`CC BY 4.0`], while Episciences landing metadata lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`).
- **Domain:** Graph theory / domination theory / limited broadcast domination.

## Verbatim Open Problem

From §3, p. 15 of the primary VoR PDF (`DMTCS 20:2, #13`, `arXiv:1609.05675v4`, right before Proposition 11):

> *"We end this section by presenting an example of a tree attaining the upper bound for every $k \ge 3$. Having in mind the proof of Theorem 9 and the special conditions that such trees must fulfill, we conjecture that trees in the following proposition are the only ones reaching the bound.*
>
> ***Proposition 11** For every $k \ge 3$, there exists a tree $T$ such that $\operatorname{rad}(T) > k$ and $\gamma_{B_k}(T) = \left\lceil \frac{k+2}{k+1} \frac{n}{3} \right\rceil$."*

Here (Definition 1, p. 3; the display equation writes *"k-dominating broadcast"* for *"dominating k-broadcast"*) for a finite, undirected, simple, connected graph $G$ and integer $k \ge 1$, a *dominating $k$-broadcast* is a function $f : V(G) \to \{0, 1, \dots, k\}$ such that for every $u \in V(G)$ there exists $v \in V_f^+ = \{w : f(w) \ge 1\}$ with $d(u, v) \le f(v)$; its cost is $\omega(f) = \sum_{u \in V(G)} f(u)$, and $\gamma_{B_k}(G) = \min_f \omega(f)$. Theorem 9 (p. 8) states that for every tree $T$ of order $n$ and every integer $k \ge 3$ with $k < \operatorname{rad}(T)$, $\gamma_{B_k}(T) \le \lceil \frac{k+2}{k+1} \frac{n}{3} \rceil$. The tree $T_k$ exhibited in the proof of Proposition 11 (pp. 15–16, Figure 6) is obtained from a path $u_1 u_2 \dots u_{2k+1}$ by attaching one leaf $u_i'$ to $u_1$, to $u_{2k+1}$, and to each even $u_i$ ($2 \le i \le 2k$), giving order $n = 3k + 3$, $\operatorname{rad}(T_k) = k + 1$, maximum degree $\Delta(T_k) = 3$, and $\gamma_{B_k}(T_k) = k + 2$.

## Result Summary

**Disproved** (**not externally peer-reviewed and not formalized in Lean 4**): for every integer $t \ge 1$, set $k := 3t + 1 \ge 4$ and let $T := P_{2k+2} = P_{6t+4}$ be the path of order $n = 6t + 4$. Full self-contained disproof in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md):

1. **Admissibility:** $P_{6t+4}$ is a finite, simple, connected, twin-free tree with $\operatorname{rad}(P_{6t+4}) = k + 1 > k$ (and $\operatorname{diam}(P_{6t+4}) = 2k + 1 > k$).
2. **Exact dominating $k$-broadcast number:** $\gamma_{B_k}(P_{6t+4}) = 2t + 2$.
   - *Lower bound:* each $v \in V_f^+$ with $r = f(v) \ge 1$ dominates at most $2r + 1 \le 3r$ vertices on a path, so $6t + 4 \le 3\omega(f)$ and hence $\omega(f) \ge 2t + 2$.
   - *Upper bound:* setting $f(v_i) = 1$ for $i \in \{3j+2 : 0 \le j \le 2t\} \cup \{6t+4\}$ and $0$ otherwise uses values in $\{0, 1\} \subseteq \{0, \dots, k\}$, dominates every vertex within distance $1$, and has cost $2t + 2$.
   - *(Consistent with Remark 8, p. 8, which states $\gamma_{B_k}(P_n) = \lceil n/3 \rceil$ for $k \ge 2$.)*
3. **Exact equality (both with and without the ceiling):**
   $$\frac{k+2}{k+1} \cdot \frac{n}{3} = \frac{3t+3}{3t+2} \cdot \frac{6t+4}{3} = 2t + 2 = \left\lceil \frac{k+2}{k+1} \cdot \frac{n}{3} \right\rceil = \gamma_{B_k}(P_{6t+4}).$$
4. **Distinct from Proposition 11's trees:** $|V(P_{2k+2})| = 2k + 2 < 3k + 3 = |V(T_k)|$, $|V(P_{6t+4})| \equiv 1 \pmod 3$ while $|V(T_m)| = 3m + 3 \equiv 0 \pmod 3$ for all $m \ge 3$, and $\Delta(P_{6t+4}) = 2 < 3 = \Delta(T_m)$ for all $m \ge 3$.

The smallest counterexample is $(k, T) = (4, P_{10})$ ($n = 10$, $\operatorname{rad}(P_{10}) = 5 > 4$, $\gamma_{B_4}(P_{10}) = 4 = \frac{6}{5}\cdot\frac{10}{3}$), followed by $(7, P_{16})$, $(10, P_{22})$, $(13, P_{28})$, $\dots$. More generally, among all paths $P_n$ with $\operatorname{rad}(P_n) > k$ ($k \ge 3$), equality $\lceil n/3 \rceil = \lceil \frac{k+2}{k+1}\frac{n}{3} \rceil$ holds if and only if $n = 2k + 2$ and $k \equiv 1 \pmod 3$.

**Scope and non-claims:** The conjecture on p. 15 makes no assumption excluding paths; in the proof of Theorem 9 (p. 8), the authors only note that a minimal *strict counterexample* to $\le$ is not a path (by Remark 8), overlooking that paths can attain exact equality when $n = 2k + 2$ and $k \equiv 1 \pmod 3$. We classify all paths reaching Theorem 9's bound, and make no claim classifying non-path trees reaching the bound or resolving uniqueness for $k \not\equiv 1 \pmod 3$ (e.g. $k = 3, 5, 6, \dots$).

## Novelty and Prior-Art Summary

- **Local dedup (`3,676` targets + `RESULTS.md`):** `0` same-paper siblings (`1609.05675`, `dmtcs:4054`, `DMTCS-20-2-13`, `limited broadcast`, `k-broadcast`, `caceres`/`cáceres`, `hernando`, `pelayo`, `puertas` all `0` hits; `mora` matches only unrelated `mora-2112.08768-conj`).
- **`KW_HITS` (`novelty_grep.py`, `13` terms):** `21` lines across `16/968` files — all unrelated (distinct bioinformatics/CPM, power domination, and pseudotree locating-domination references).
- **Citation closure (`OCv2 = 0`; `S2 = 10` citers, identical under `ARXIV:1609.05675` and `DOI:10.23638/DMTCS-20-2-13`; coauthor follow-up `ARXIV:1710.05953` has `7` citers, `6` overlapping + target itself):**
  - Full-text scanned `8` non-self open-access PDFs (`159` pp., `4,700,886` B; plus the `18`-p. byte-identical VoR/`v4` makes `9` unique PDFs / `177` pp. / `5,183,606` B): all `5/5` OA `S2` citers (`arXiv:2602.19080`, `2502.04087`, `2110.08938`, `2110.08943`, `2003.10570`), DataCite `arXiv:2608.20437`, coauthor follow-up `arXiv:1710.05953` (*AADM* 12:205–223, 2018, $k=2$ only), and unrelated Cáceres–Pelayo `arXiv:2605.07361v2` (*Independent Locating-Dominating Sets in Pseudotrees*). Result: `0` hits on Proposition 11 uniqueness, $P_{10}$, $P_{6t+4}$, or $(k+2)/(k+1)$.
  - Disclosed unretrieved/closed `S2` citer residuals (`5/10`, screened via title/abstract web queries only): Park (`10.1016/j.dam.2022.12.013`, *DAM* 327:178–184, 2023), Yang–Wu (`10.1007/s00373-022-02592-x`, *Graphs Combin.* 38:181, 2022), Henning–MacGillivray–Yang (`10.1016/j.dam.2020.07.010`, *DAM* 2020), Henning–MacGillivray–Yang (`10.1007/978-3-030-58892-2_2`, 2021 book chapter *Broadcast Domination in Graphs*), and Slobodin–MacGillivray–Myrvold (2021, grid-graphs precursor with no DOI/OA link, preceding full-text-scanned `2110.08943`).
- **Registries and web searches:** `isitsolved` (`0` relevant), `lefttosolve` (`0`), `hexagonmath` (`11,424` URLs, `0` relevant), `HAL` (`0` relevant), `DataCite` (`5/5` relevant arXiv records full-text scanned above), `Zenodo` (`0` relevant), `Figshare` (`0` relevant), and `16` targeted web searches (covering cross-terminology `k-limited broadcast`, `bounded broadcast domination`, coauthor follow-ups, and `Jafari Rad–Khosravi`/`Herke–Mynhardt` terminology) found `0` prior refutations or errata.

## Verification Artifacts

- **Complete disproof:** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (not externally peer-reviewed and not formalized in Lean 4).
- **Pure-integer verification script:** [`verify.py`](verify.py) (run with `.venv/bin/python -B -W error -u targets/caceres-dmtcs4054-kbroadcast-unique/verify.py`; AST-clean, zero floats/division/modulo/exponentiation/bitwise ops/math imports). Verifies exact integer identity for $t = 1..50$, explicit BFS radius/diameter/twin-free/coverage for $t = 1..10$, exhaustive cost-bounded non-existence on $P_{10}$ ($k=4$, cost $\le 3$) and $P_{16}$ ($k=7$, cost $\le 5$), $T_k$ distinctness for $k = 3, 4, 5$ and exhaustive $\gamma_{B_3}(T_3) = 5$, and the exact path classification over $k = 3..20$, $n = 2k+2..2k+30$. *Finite computational sanity checks only — not a formal proof in Lean 4.*
