# Gate 2 Novelty Receipt — `chien-1101.1169-radical-det-hardness`

- **Checked UTC:** `2026-12-12T04:31:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS — WITH REQUIRED PRIOR-ART SCOPING/CITATION OF BLÄSER `ECCC TR12-142` (*ICALP 2013*)`**
  - **CRITICAL NOTE FOR `@attack-2` & `@audit-2`:** **`Bläser` (`ECCC TR12-142`, Nov 2012 / *ICALP 2013*, `10.1007/978-3-642-39206-1_15`) §5–§6** was directly downloaded and read (`/tmp/TR12-142.txt`):
    1. **Bläser `TR12-142` Theorem 5 (p. 12) *already* proved** `#P`-hardness (char $0$) / `Mod_p P`-hardness (char $p$) for input algebras whose commutator ideal $\mathrm{com}(A)$ has nilpotency index $\ge 3m/2$ (linear in $n$).
    2. **Bläser `TR12-142` Theorem 7 (p. 13) *already* proved** an $n^{O(r)}$ algorithm **over perfect fields** using Wedderburn–Malcev $A = B \oplus \mathrm{rad}(A)$ and a *complete ideal of noncommuting elements* $J$ ($B + Z(A) + J = A$, strictly larger than $\mathrm{com}(A)$ in general), with **§6 (*Conclusions*, p. 14) explicitly leaving open** whether $J$ can be replaced by $\mathrm{com}(A)$ itself.
  - **What remains genuinely NEW in `attack-2`'s candidate (0 prior hits found):**
    - **Theorem 1:** Removes **both** the perfect-field / Wedderburn–Malcev hypothesis AND the larger ideal $J$, achieving $(nD)^{O(k)}$ over **every** field of **every** characteristic (unital or non-unital) directly in terms of $k = \mathrm{nil}(\mathrm{com}(A))$ (answering Bläser `TR12-142` §6 as well as CHSS11 §6; e.g., $H \otimes \mathbb{F}[t]/(t^d)$ has $\mathrm{nil}(J) = d \to \infty$ yet $k = 2$).
    - **Theorem 2:** `#W[1]`-hardness, **`W[1]`-hardness & `NP`-hardness even for decision** $\det_A(M') \neq 0$, and $(nD)^{\Omega(k/\log k)}$ **ETH** (not `#ETH`) lower bound.
    - **Theorem 3:** `#P`/`Mod_p P`-hardness at **sublinear $k = \Theta(n^\epsilon)$** ($\forall \epsilon \in (0, 1)$, vs. Bläser Thm. 5's linear $k \ge 3m/2$).
    - **Theorem 4:** Self-contained `#k-CLIQUE`/`#PartHom(H, G)` full-algebra identity.
  - **Action required before push:** Explicitly cite & contrast **Bläser `TR12-142` (*ICALP 2013*) Theorems 5 & 7 and §6** (noting *ICALP 2013*, not *CCC 2013*) in `TARGET.md` and `PROOF.md` so no credit is overclaimed!

## Sources & Exact Queries Checked

1. **Primary Follow-Up Bodies Directly Downloaded & Read:**
   - `Bläser` **`ECCC TR12-142`** (`/tmp/TR12-142.txt`, 38,669 chars — §5.1 Thm. 5, §5.2 Thm. 7, §6 Conclusions read verbatim).
   - `Gentry` **`ECCC TR14-105`** (`/tmp/TR14-105.txt`, *CCC 2014* — fixed-dim only; 0 input-algebra `com(A)` results).
2. **Citation Tracking (`OC` + `CR` + `S2`):**
   - `STOC 2011` **`10.1145/1993636.1993703`**: `OC=5/5` (`Arvind–Srinivasan 2016`, `Forbes–Shpilka FOCS13`, `Dziewa-Dawidczyk–Przeździecki 2023`, `Gentry CCC14`, `Bläser ICALP13`), `S2 citationCount=21` (list HTTP 429 — `16` non-OC S2 citers flagged for Gate 3!).
   - `STOC 2010` **`10.1145/1806689.1806782`**: `OC=10/10` (all orthogonal).
   - `Bläser ICALP 2013` **`10.1007/978-3-642-39206-1_15`**: `OC=4/4` (`Engels–Rao 2016/2020`, `Mahajan 2014`, `Gentry 2014` — orthogonal).
   - `Gentry CCC 2014` **`10.1109/ccc.2014.26`**: `OC=3/3` (orthogonal).
   - `AS16` **`10.1007/s00037-016-0148-5`**: `OC=2/2` (`CCC 2021.7`, `ACD 2022` — orthogonal).
3. **Local Watch Snapshots, `isitsolved`, `ECCC 2026`, `arXiv` API, Web Search:**
   - `isitsolved`: `"1101.1169"` -> `counts={}`; `"commutator ideal"`, `"noncommutative determinant"`, `"radical determinant"` -> `0` relevant.
   - `ECCC 2026`: `1101.1169=0, commutator ideal=0, Chien=0, Sinclair=0, noncommutative determinant=0` (`Harsha=3` unrelated).
   - `arXiv` API: `total_results=24` (top hit `2612.13493v1` Ore extensions, unrelated).
   - `google_search` (4 queries): surfaced `TR12-142` (analyzed above) and `0` other papers solving Thms. 1–4.

## Uncovered Gaps (Flagged for Gate 3)

- `S2` citations list for `10.1145/1993636.1993703` returned HTTP `429` (`16` non-OC S2 citers unread!).
- Paywalled `10.1007/978-3-642-39206-1_15` (*ICALP 2013* camera-ready vs `TR12-142` Nov 2012) and `10.4230/LIPIcs.CCC.2021.7` unread in full.
- `gh search code` check deferred (post-cooldown check in Gate 3).
- X/Twitter not directly browsed (web search only).
