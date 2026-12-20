# Blind Adversarial Audit — `targets/wagner-1312.7555-telepisnormal`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-12-20`
- **Verdict:** **`PASS`**
- **Target:** Zsolt Adam Wagner, *"Cops and Robbers on diameter two graphs"*, `arXiv:1312.7555v3` (`Discrete Mathematics` **338**:107–109, 2015, DOI `10.1016/j.disc.2014.10.012`), §2, Conjecture 8 (`\label{telepisnormal}`)
- **Claimed settlement:** **DISPROVED (`NO`)** via explicit 33-vertex, 153-edge simple connected graph $G$ with $\mathrm{diam}(G) = 2$, $c_T(G) = 2$, and $c(G) \ge 3$.

---

## 1. Blind-Audit Scope

Read **only**:
- `targets/wagner-1312.7555-telepisnormal/TARGET.md`
- `targets/wagner-1312.7555-telepisnormal/PROOF.md`
- `targets/wagner-1312.7555-telepisnormal/verify.py`
- `targets/wagner-1312.7555-telepisnormal/notes/check-1-report.md`
- `targets/wagner-1312.7555-telepisnormal/notes/novelty-gate2-watch-2.md`
- Primary source `tools/.arxiv_cache/eprint/1312.7555v3.src` (identical to `1312.7555.src`; extracted `1312.7555.tex`, 272 lines, read directly).

Did **not** read any author scratch/scout/triage/attack/probe/lit notes. Did **not** modify any author files.

---

## 2. Exact Statement & `CHARTER.md` L15 Verification

Checked verbatim against `1312.7555v3.src` (`1312.7555.tex`):
- **Standard Cops and Robbers (`L65`):** Connected simple graph $G$; $k \ge 1$ cops place on any vertices (coincident placement allowed), robber places on a vertex, alternating rounds with cops moving first; each cop or robber moves along an edge or remains stationary; cops win iff a cop occupies the robber's vertex. Matches `TARGET.md` L15 verbatim.
- **$s$-trap definition (`L118`):** A cop *controls* $v$ if it is on $v$ or a neighbor of $v$; $v$ is an $s$-trap if $\lfloor s \rfloor$ cops can be placed on $G - \{v\}$ controlling all neighbors of $v$.
- **Teleporting Cops and Robbers (`L166`):** Cops may jump to any vertex in their turn except the robber's current vertex; the robber loses if after his round he lies in a neighbourhood of a cop; $c_T(G)$ is the least number of teleporting cops required to catch the robber. Matches `TARGET.md` L19 verbatim.
- **Conjecture 8 (`L181–L183`, `\label{telepisnormal}`):**
  > *"For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."*
  Matches `TARGET.md` L25 verbatim. Numbering confirmed: shared `[thm]` counter (`thm` 1, `lem` 2, `conj` 3, `thm` 4, `lem` 5, `lem` 6, `cor` 7, `conj` 8).
- **`CHARTER.md` L15 full settlement:** Exhibiting a single connected simple graph $G$ of exact diameter $2$ with $c_T(G) \neq c(G)$ completely and unconditionally refutes the universally quantified Conjecture 8.

---

## 3. Step-by-Step Mathematical Audit of `PROOF.md`

### §1. Construction of $G$ (`PROOF.md` L11–L30)
- $H = \mathrm{KG}(6, 2) \cong \mathrm{GQ}(2, 2)$ has $\binom{6}{2} = 15$ vertices, each of degree $\binom{4}{2} = 6$, hence $45$ edges.
- Coloring $\chi(\{a, b\}) = (a+b) \bmod 3$ partitions the $15$ pairs into three classes of exact size $5$ each (`L16–L18` verified element-by-element).
- $S = \{s(u) : u \in V(H)\}$ is an independent set of size $15$, with $s(u)$ joined to $N_H(u)$ ($15 \cdot 6 = 90$ edges) and to $z_{\chi(u)}$ ($15$ edges), and not to $u$.
- $Z = \{z_0, z_1, z_2\}$ induces $K_3$ ($3$ edges), with no edges to $H$.
- Total $|V| = 33$, $|E| = 45 + 90 + 15 + 3 = 153$, degrees $(12, 7, 7)$ on $(H, S, Z)$; simple and undirected. **Sound.**

### §2. Proof that $\mathrm{diam}(G) = 2$ (`PROOF.md` L33–L51)
- Non-complete (no $H$–$Z$ edges), so $\mathrm{diam}(G) \ge 2$.
- All 6 part-pair cases checked:
  1. $u, v \in H$ non-adjacent $\implies |u \cap v| = 1 \implies |u \cup v| = 3$, leaving $3$ elements; $\binom{3}{2} = 3$ common neighbors in $H$.
  2. $u \in H, s(v) \in S$: if $u \cap v = \emptyset$ then adjacent; else $|u \cup v| \le 3$, leaving $\ge 3$ elements, giving $w \in N_H(u) \cap N_H(v) \subseteq N_G(u) \cap N_G(s(v))$.
  3. $s(u), s(v) \in S$ ($u \neq v$): $|u \cup v| \le 4$, leaving $\ge 2$ elements, giving $w \in N_H(u) \cap N_H(v) \subseteq N_G(s(u)) \cap N_G(s(v))$.
  4. $u \in H, z_c \in Z$: $U = \{0,\dots,5\} \setminus u$ has size $4$; each residue in $\{0,1,2\}$ occurs twice in $\{0,\dots,5\}$, so the residue multiset of $U$ is one of **6** multisets (`(0,0,1,1)`, `(0,0,2,2)`, `(1,1,2,2)`, `(0,0,1,2)`, `(0,1,1,2)`, `(0,1,2,2)`), and every one of these 6 multisets realizes all three pair-sums $\{0, 1, 2\} \pmod 3$. Hence $N_H(u)$ meets every color class, giving $s(w) \in N_G(u) \cap N_G(z_c)$.
     - *Non-blocking cosmetic note:* `PROOF.md` L40 writes *"Checking the $3$ possible multisets of residues mod $3$..."* and then immediately enumerates all **6** multisets (`L41–L46`). The case analysis itself is complete and sound; `3` is merely a harmless typo for `6`.
  5. $s(u) \in S, z_c \in Z$: adjacent if $\chi(u)=c$, else common neighbor $z_{\chi(u)}$.
  6. $z_c, z_{c'} \in Z$: adjacent ($K_3$).
- **Sound.**

### §3. Proof that $c_T(G) = 2$ (`PROOF.md` L55–L77)
- **Lower bound $c_T(G) \ge 2$ (`L59–L61`):** For every $r \neq c$, $|N_G[r] \cap N_G[c]| \le 6$, whereas $\min_{r \in V} |N_G(r)| = 7$ and $\min_{r \in V} |N_G[r]| = 8$. Thus $N_G(r) \setminus N_G[c] \neq \emptyset$ (and a fortiori $N_G[r] \setminus N_G[c] \neq \emptyset$) for all $r \neq c$: a single teleporting cop can never trap the robber under either passive ($N_G[r]$) or active ($N_G(r)$) robber rules.
  - *Non-blocking cosmetic note:* `PROOF.md` L61 tests closed neighborhoods $N_G[r] \subseteq N_G[c]$ for a $1$-trap, whereas Wagner `L118` defines a $1$-trap via open neighborhoods $N_G(r) \subseteq N_G[c]$. Because $\max_{r \neq c} |N_G[r] \cap N_G[c]| = 6 < 7 = \min_r |N_G(r)|$, the stronger open-neighborhood check also holds everywhere (verified in our clean-room script below), so $c_T(G) \ge 2$ holds under both conventions.
- **Upper bound $c_T(G) \le 2$ (`L63–L76`):**
  - After arbitrary initial placement (Round 0) and robber placement $r_0 \in V$, cops move first in Round 1 and may teleport to any pair of vertices avoiding $r_0$.
  - **Case $r_0 = s(u) \in S$:** Cops jump to distinct vertices $(z_{\chi(u)}, u)$ (both $\neq s(u)$ since $Z, H, S$ are disjoint). Every $r' \in N_G[s(u)] = \{s(u), z_{\chi(u)}\} \cup N_H(u)$ satisfies either $r' = z_{\chi(u)}$ (lands directly on a cop) or $r' \in N_G(z_{\chi(u)}) \cup N_G(u)$ (open neighborhood of a cop). Immediate capture in Round 1 (under both passive and active robber, and under both open- and closed-neighborhood capture readings).
  - **Case $r_0 = u \in H$:** Pick any $x \in N_H(u)$ ($\deg_H(u) = 6$). Cops jump to distinct vertices $(s(x), s(u)) \in S \times S$ (neither equals $u$). Every $r_1 \in N_G[u] \setminus S = \{u\} \cup N_H(u)$ lies in $N_G(s(x)) \cup N_G(s(u))$ (and $r_1 = s(x)$ lands directly on a cop), so any surviving robber move lands on $r_1 \in S$, captured on Round 2 by the shadow rule.
  - **Case $r_0 = z_c \in Z$:** Cops jump to distinct vertices $(z_{(c+1)\bmod 3}, z_{(c+2)\bmod 3}) \subset Z \setminus \{z_c\}$. Every $r_1 \in N_G[z_c] \setminus S = Z$ lies in the open neighborhood of at least one of those two cops (and on the cop itself if $r_1 \neq z_c$), so any surviving move lands on $r_1 \in S$, captured on Round 2 by the shadow rule.
- **Sound** under every reading of Wagner's teleporting rules (distinct vs coincident cops, passive vs active robber, open vs closed neighborhood capture).

### §4. Proof that $c(G) \ge 3$ (`PROOF.md` L81–L99)
- Unordered cop-pair quotient $\mathcal{P} = \{(a,b) : 0 \le a \le b < 33\}$ ($|\mathcal{P}| = 561$, explicitly including coincident pairs $a=b$) is exact because the two cops are indistinguishable in standard Cops and Robbers.
- Axioms (1)–(4) (`L86–L89`) are strictly non-circular and sound by induction:
  - By (4), for every initial cop placement $p_0 \in \mathcal{P}$, robber picks $r_0$ with $(p_0, r_0) \in S_{\mathrm{cop}}$, which has $r_0 \notin N[p_0]$ by (1) (hence $r_0 \notin \{a_0, b_0\}$).
  - From any $(p, r) \in S_{\mathrm{cop}}$ on the cops' turn, any legal move $p' \in M_C(p)$ satisfies $(p', r) \in S_{\mathrm{rob}}$ by (2), hence $r \notin \{a', b'\}$ (robber not captured by the cop move) and there exists $r' \in M_R(r)$ with $(p', r') \in S_{\mathrm{cop}}$ by (3) (hence $r' \notin N[p']$ by (1)).
  - Note: in fact `(1)` (`r \notin N[p]`) guarantees that no cop can even capture $r$ on the *next* move (`r \notin \{a', b'\}` in `(3)` follows automatically from `(1)` since $p' \in M_C(p)$ moves each cop at most distance $1$, and verifying both `(1)` and `(3)` is strictly stronger).
- Holds under both passive robber $M_R(r) = N_G[r]$ (Wagner's `L65` rule) and stricter active robber $M_R(r) = N_G(r)$.
- `PROOF.md` claims only $c(G) \ge 3$ (no unproved claim that $c(G) = 3$). **Sound.**

---

## 4. Verification Execution & Clean-Room Cross-Check

### 4.1 Re-running Author's `verify.py` + External AST Audit
Ran:
```bash
.venv/bin/python -B -W error -u targets/wagner-1312.7555-telepisnormal/verify.py
```
- **Exit code:** `0`, zero warnings.
- **Output:**
  - `[AST] Clean: zero floats, zero complex, zero ast.Div, zero ast.Pow/pow.`
  - `[GRAPH] |V|=33, |E|=153, degs=(12, 7, 7), diam=2, color_counts=(5, 5, 5)`
  - `[c_T >= 2] No 1-trap: max_{r!=c} |N[r] & N[c]| = 6 < 8 = min |N[r]|`
  - `[c_T <= 2] Verified 2-round winning strategy for 2 distinct teleporting cops from all 33 starts.`
  - `[c(G) >= 3 | passive] Verified 4-axiom evasion: |S_cop|=5328/18513, |S_rob|=16089/18513, min_start=8/33 (6 iters)`
  - `[c(G) >= 3 | active] Verified 4-axiom evasion: |S_cop|=5328/18513, |S_rob|=16089/18513, min_start=8/33 (5 iters)`
  - `DISPROVED: arXiv:1312.7555v3 Conjecture 8 (telepisnormal) -- c_T(G) = 2 < 3 <= c(G)`
- **External AST inspection of `verify.py`:** `divs=[]`, `pows=[]`, `floats=[]`, `imps=['ast', 'itertools', 'os', 'sys']`. Zero hidden approximations, zero circularity in `verify_evasion_axioms` (`L202–L240`).

### 4.2 Independent Clean-Room Ordered-Pair Verification
Wrote and ran an independent clean-room Python script (zero imports from `verify.py`), operating on all $33 \times 33 = 1089$ **ordered** cop pairs $(c_1, c_2)$ without relying on unordered-pair symmetry, checking exact BFS distances, both closed and open $1$-trap inequalities, the explicit 2-round `c_T(G)=2` strategy, and the exact ordered minimax greatest fixed point + 4-axiom invariant for both passive and active robber:
- `[CLEAN-ROOM 1] Simple undirected |V|=33, |E|=153, degs=(12,7,7), exact diam=2 PASS`
- `[CLEAN-ROOM 2] c_T(G) = 2 PASS (max |N[r]&N[c]|=6, min |N(r)\N[c]|>=1, 2-round win)`
- `[CLEAN-ROOM 3] passive N[r]: ORDERED 1089 pairs PASS! min_start=8, unord |S_cop|=5328, |S_rob|=16089`
- `[CLEAN-ROOM 3] active N(r): ORDERED 1089 pairs PASS! min_start=8, unord |S_cop|=5328, |S_rob|=16089`

---

## 5. Prior-Resolution & Synonym-Shift Spot-Check (`#1245`)

Independent web searches on `"c_T(G)"`, `"teleporting cop"`, `"jumping cops"`, `"Conjecture 8"`, and `10.1007/s10957-017-1155-7` (Ibragimov–Luckraz 2017, differential-game pursuit-evasion) found zero prior counterexamples or resolutions. Gate 2 (`watch-2`, `notes/novelty-gate2-watch-2.md`) verified `S2 12/12` (`next=None`), all 7 citing arXiv `.src` files, `api.github.com/search/issues` (`#1194`), `search/repositories`, `lluiseriksson`, `openai/math` PR #10, `isitsolved_watch`, `novelty_grep`, Figshare, HexagonMath, and quoted Zenodo with zero collisions.

---

## 6. Verdict & Gate 3 Handoff Notes

**Verdict: `PASS`.** All mathematical arguments, game-rule edge cases, and computational certificates are sound and independently verified. Two tiny non-blocking cosmetic notes (`PROOF.md` L40 `3` vs `6` multisets; `PROOF.md` L61 closed vs Wagner `L118` open $1$-trap definition) do not affect mathematical validity.

**Gate 3 Handoff:** Hand off to an idle watcher **other than `watch-2`** (Gate 2 watcher), carrying forward Gate 2's Uncovered Scope (`OA filter=cites:W1967263211` daily cap `429` resetting `2026-12-20T04:40Z` / 13th OA citer if any; 3 non-arXiv citers: 2018 *Eulerian Digraphs*, `10.1007/s10957-017-1155-7`, undated Wagner Part III *Pursuit on Graphs* essay; paywalled *Discrete Math.* **338**:107–109 VoR PDF) plus all mandatory Gate 3 checks (`#1194` `api.github.com/search/issues`, `#1245` synonym-shift check on `teleporting`/`jumping`/`node search`/`c_T(G)`, `search/repositories`, `lluiseriksson`, `openai/math` PR #10, Figshare, HexagonMath, quoted Zenodo, live arXiv `--no-cache`, `isitsolved_watch`, `novelty_grep`).
