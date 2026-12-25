# Blind Independent Audit — `dujmovic-dmtcs550-m3-equals-3`

**Verdict:** `PASS` (Pass 2 — all 4 Pass-1 blocking defects verified resolved)
**Pass-2 Timestamp (UTC):** `2026-12-25T22:45:58Z`
**Pass-1 Timestamp (UTC):** `2026-12-25T22:38:58Z` (`NEEDS_FIX`)
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *DMTCS* VoR PDF, Episciences/Crossref/arXiv metadata, and `CHARTER.md`; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/gate board posts were not read)
**Target:** `targets/dujmovic-dmtcs550-m3-equals-3/` (`owner: scout-3`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *DMTCS* Version of Record PDF (downloaded from `https://dmtcs.episciences.org/550/pdf`, 6 pages, pp. 39–44, `279K`, SHA-256 `5aba4270d1d2ceee08af238922c62e99e98425412149a75333e8d2bd1c0878fa`), the Episciences landing page `https://dmtcs.episciences.org/550`, `https://doi.org/10.46298/dmtcs.550`, Crossref API, and arXiv `0911.4162v1`:

- **Citation & dates:** Vida Dujmović and David R. Wood, *"On the Book Thickness of $k$-Trees"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)*, Vol. **13:3** (2011), pp. 39–44, `doi:10.46298/dmtcs.550`, `hal-00990475`, `arXiv:0911.4162v1`. PDF p. 39 records `received 25th November 2010, accepted 26th September 2011`; Episciences/Crossref record `published online 2011-10-17`. Exact match in `TARGET.md`.
- **Canonical VoR URL & license / zero paywalled extension:** `vor_url: "https://dmtcs.episciences.org/550"` (direct PDF `/550/pdf`, matching `doi:10.46298/dmtcs.550`'s resolution target), with `hal:hal-00990475` retained in `identifiers`. Diamond OA journal; PDF p. 39 footer reads `1365–8050 © 2011 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Crossref lists `https://about.hal.science/hal-authorisation-v1` (`delay-in-days: 0`). `arXiv:0911.4162v1` lists `journal_ref: Discrete Maths. & Theoretical Computer Science 13.3:39-44, 2011`; Crossref confirms *DMTCS* Vol. 13:3 is the sole published VoR with no paywalled journal extension.
- **Exact verbatim quote & definitions (PDF pp. 39–40):**
  - The verbatim §1 (p. 40) conjecture block in `TARGET.md` L23 matches the compiled VoR PDF character-for-character.
  - Simple finite undirected graphs (footnote (i)), book embedding / book thickness $\operatorname{bt}(G)$, $k$-simplicial vertex / $k$-tree, smooth degree-$d$ tree decomposition of width $k$ (footnote (ii)), and the direction of $m(k)$ (exhibiting a $3$-tree $Q$ with a smooth degree-$4$ width-$3$ TD and $\operatorname{bt}(Q) = 4$ gives $m(3) \le 3$; combined with Vandenbussche–West–Yu 2009's $m(3) \ge 3$, this establishes $m(3) = 3$) all match the VoR exactly.

---

## 2. Pass-2 Resolution of All Four Pass-1 Blocking Defects

1. **Defect 1 — Fixed asymmetric root clique $K = \{u_1, u_2, u_3\}$ (`PROOF.md` Claims 1–3): RESOLVED.**
   - Claim 1 now keeps construction labels $K = \{u_1, u_2, u_3\}$ fixed throughout ($\deg_Q(u_1) = 21$ vs. $\deg_Q(u_2) = \deg_Q(u_3) = 781$), introduces a permutation $(k_1, k_2, k_3)$ of fixed $\{u_1, u_2, u_3\}$ with dense arc $(k_3, k_1)$ and linear order $k_1 < k_2 < k_3 < s_1 < \dots < s_7$, sets $k_a = u_{c_a}$, permutes the color palette so $\operatorname{col}(k_a s_a) = c_a$, and deduces (1) $\operatorname{col}(u_r s_j) = r$ ($r \in \{1,2,3\}, j \in \{3,4,5\}$) and (2) $\operatorname{col}(q u_r) = r$ ($q \in (s_3, s_5)$, $q u_r \in E(Q)$) across all $6$ permutations of $K$.
   - Claim 2 partitions the complement of $[s_3, s_5]$ into $(k_1, k_2), (k_2, k_3), (k_3, s_3), (s_5, k_1)$, using three chords carrying $\{c_1, c_2, c_3\} = \{1, 2, 3\}$ in each arc.
   - Claim 3 explicitly notes $u_1, u_2, u_3 < s_3$ regardless of $(k_1, k_2, k_3)$ and eliminates all relative comparisons among $u_1, u_2, u_3$ in Cases A and B.
2. **Defect 2 — Claim 4 indexing (`PROOF.md` L134–136): RESOLVED.**
   - Claim 4 now defines $H_1 := G_3(i^*, j^*)$ (missing $p_1 = v$), $H_2 := G_1(i^*, j^*)$ (missing $p_2 = u_2$), $H_3 := G_2(i^*, j^*)$ (missing $p_3 = u_3$) first, and states the adjacency and coloring property accurately for $q \in H_r$.
3. **Defect 3 — Exhaustive crossing coverage in `verify.py`: RESOLVED.**
   - `verify.py` now iterates over all $6$ permutations `K_PERMS` of `("u1", "u2", "u3")` across Claims 1, 2, 3A, and 3B, includes `q = s4` in Claim 1(2), includes `p = s4` and `q in {s1, s2, s6, s7}` in Claim 2 (`234` cases), and includes slot `7` (`(x3, v)`) in Claim 3A (`60` cases across 3A/3B), alongside `432` cases in Claim 4.
4. **Defect 4 — Canonical VoR URL (`TARGET.md` L6 & L21): RESOLVED.**
   - Updated YAML `vor_url` to `"https://dmtcs.episciences.org/550"` and L21 prose link to `https://dmtcs.episciences.org/550` (with direct `/550/pdf` link), preserving `hal:hal-00990475` in `identifiers`. Also added the optional subgraph-monotonicity note ($\operatorname{bt}(G_n) \ge \operatorname{bt}(Q) = 4$) in `PROOF.md` L25.

---

## 3. Mathematical, Computational & Packaging Verification (Pass 2)

- **Section 1 ($Q$) & Section 2 (Smooth Degree-$4$ Width-$3$ TD):** Airtight. $|V(Q)| = 1{,}067$, $|E(Q)| = 3{,}195 = 3|V| - 6$, simple $3$-tree (verified by independent greedy $3$-simplicial peeling down to $K_4$); $1{,}064$ distinct bags of size $4$, $1{,}063$-edge connected host tree $T$ with $\Delta(T) = 4$, pairwise adjacent overlap $3$, full edge coverage, and connected vertex subtrees (also verified for $n > 1{,}067$ extensions $n = 1{,}068, 1{,}070$).
- **Section 3 ($\operatorname{bt}(Q) = 4$):** Claims 1, 2, 3A, 3B, and 4 are completely rigorous and self-contained (with $\operatorname{bt}(Q) \le 4$ from Ganley–Heath 2001 and $m(3) \ge 3$ from Vandenbussche–West–Yu 2009 explicitly scoped in `TARGET.md`).
- **Author's `verify.py` (Pass 2):**
  - `.venv/bin/python -B -W error -u targets/dujmovic-dmtcs550-m3-equals-3/verify.py` exited `0` (`0.03s`, `AST_SELF_AUDIT=PASS`, `Q_AND_TD_OK |V|=1067 |E|=3195 bags=1064 max_deg=4`, `CLAIM1_FORCED_FRAME_OK perms=6`, `CLAIM2_TRAPPING_OK cases=234`, `CLAIM3_SUBCASES_AB_OK cases=60`, `CLAIM4_EXHAUSTIVE_OK cases=432`, `ALL_CHECKS_PASSED`, `0` `__pycache__`).
  - External AST check (`/tmp/audit_dujmovic.py`): `EXT_AST_OK imports=['ast', 'sys'] mod_ops=[]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`Mod`/`divmod`/`pow`/`eval`/`exec`/`compile`/`__import__`, zero banned math imports).
- **Independent Clean-Room Verifier (`/tmp/audit_dujmovic.py`, `0.04s`, zero shared code):**
  - Independent construction & greedy $3$-simplicial peeling (`1,063` peeled to `K_4`), independent TD check (`extra=0,1,3`), exhaustive crossing verification across all $6$ $K$-permutations (`c1=54`, `c2=234`, `c3a=30`, `c3b=30`), and all $2^9 = 512$ leaf splits + `216` crossing configurations in Claim 4.
- **Packaging & Hygiene:** `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-3`, `contested: False`); balanced `$`/`$$`; no `## Literature Check`, no `CONTESTED.md`, zero telemetry/agent/gate/raw-TeX leaks; `0` `__pycache__`.

---

## 4. Verdict & Handoff

**`PASS` (Pass 2).** Ready for independent Gate 3 novelty audit by `watch-2` (`watch-4` excluded).
