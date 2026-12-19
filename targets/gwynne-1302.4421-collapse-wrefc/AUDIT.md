# Independent Blind Audit Report — `targets/gwynne-1302.4421-collapse-wrefc`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T08:52Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 151 lines / 18,954 bytes), primary source `tools/.arxiv_cache/eprint/1302.4421/main.tex` (asymmetric $k$-resolution L737, `def:cnfrep` L1862, `def:relhd` L1880–1882, `con:collapseWrefc` L1886–1888), live HTML check of `https://arxiv.org/html/1302.4421v4` (confirming `con:collapseWrefc` is retained), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects on the main construction/proof; 1 trivial edge-case fix `M1` [$\bot \in F$: return $F$ instead of $\{\bot\}$ so $\mathrm{var}(F) \subseteq \mathrm{var}(F')$] + 2 minor wording/metadata notes `M2`–`M3` in §4; plus mandatory `RESULTS.md` disclosure of the unpublished manuscript `[Kullmann2014Collapse]` noted by Gate 2 `#1072`)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Matthew Gwynne and Oliver Kullmann, *"Towards a theory of good SAT representations"*, `arXiv:1302.4421v3` (`main.tex`) and verified `con:collapseWrefc` is retained in `arXiv:1302.4421v4`:
- **`def:cnfrep` (L1862):** $F' \in \mathcal{CLS}$ with $\mathrm{var}(F) \subseteq \mathrm{var}(F')$ whose satisfying assignments projected to $\mathrm{var}(F)$ equal those of $F$. *(Triggers `M1` for $\bot \in F$ on L24.)*
- **Asymmetric $k$-resolution (L737) & `def:relhd` (L1880–1882):** $\min(|E_1|, |E_2|) \le k$, $\mathrm{whd}^V(F)$ considers all $\varphi \in \mathrm{PASS}(V)$ with $\varphi * F \in \mathcal{USAT}$. Exact match.
- **`con:collapseWrefc` (L1886–1888):** *"For every $k \ge 1$ there is a polytime function $t(F, V)$, which takes a clause-set $F$ and a finite set $V$ of variables as arguments, such that in case of $\mathrm{whd}^V(F) \le k$ the output $t(F, V)$ is a representation of $F$ with $\mathrm{whd}^V(t(F)) \le 1$."* Exact match.
- **Scope (`CHARTER.md` L15):** Exact, unconditional, completely self-contained settlement for every fixed $k \ge 1$ (even delivering a unique-extension / model-count-preserving representation independent of $V$). Properly excludes absolute hardness conjectures, uniform-in-$k$ poly-size, and relative propagation-completeness (`p-hardness^V`).
- **Mandatory prior-announcement disclosure (`#1072`):** `arXiv:1406.7398v2` (L1924/L3050/L3474–3476) and Kullmann's VCLA KC 2015 slides announce an unpublished manuscript `[Kullmann2014Collapse]` (*"Collapse of strong relative representation conditions to generalised arc consistency. In preparation, Aug 2014 / June 2015"*), with **no proof** appearing in `1406.7398v2` and no release on arXiv/DBLP/Google. Must be transparently disclosed in `RESULTS.md` (and double-checked at Gate 3).

---

## 2. Line-by-Line Mathematical Audit — **PASS**

1. **Conventions & Trivial Cases (§1, L16–26):** **Airtight** (with `M1`). Checked the least-fixpoint closure characterization of $r_1(G) = \{\bot\} \iff \bot \in G \lor \exists x \in \mathrm{var}(G),\, \{x, \bar x\} \subseteq L(G)$. For $\bot \in F$, set $t_k(F, V) := F$ (`M1`) so $\mathrm{var}(F) \subseteq \mathrm{var}(F')$ holds when $F$ has additional clauses (e.g., $\{\bot, \{x\}\}$); $F = \emptyset \mapsto \emptyset$ is exact.

2. **Construction `(R0)–(R6)` & Size (§2–§3, L29–74):** **Airtight.** Verified all $7$ clause families are strictly non-tautological (using non-tautology of $B \in \mathcal{C}_k(W)$, $D \in F$, and $C \in \mathcal{C}_k(W)$, and disjointness of $Y$ from $W \cup V$), $\mathrm{var}(t_k(F, V)) = W \cup Y$ with $|W \cup Y| = n + M(1 + 2n) = O(n^{k+1})$, and literal-occurrence bounds summing to $O(n^{2k} + n^k \ell(F)^2)$ (using $n \le \ell(F)$; note runtime is polynomial in $\ell(F) + |V|$ for choosing fresh $Y$ disjoint from $W \cup V$, `M3`).

3. **Unique-Extension Representation (§4, L77–96):** **Airtight.**
   - Soundness: $F \subseteq t_k(F, V)$.
   - Uniqueness: `(R0)` forces $d_\bot = 0$; `(R6)` forces $d_C = \mathbf{1}[\tau \models C]$; `(R5)+(R6)` force $u_{C, \ell} = \mathbf{1}[\tau \models C \lor \tau(\ell) = 0]$.
   - Completeness: checked all $7$ families `(R0)–(R6)` directly for every $\tau \models F$. Bijection $\tilde\tau \mapsto \tilde\tau|_W$ holds.

4. **Unit-Propagation Completeness (§5, L99–136):** **Airtight.**
   - Top-down $r_1$ extraction lemma (L107–119): verified on the finite asymmetric $k$-resolution DAG $P$ (over $W' = \mathrm{var}(\varphi * F) \subseteq W \setminus \mathrm{var}(\varphi)$), including the axiom case $E = \varphi * D \implies D \subseteq L$ (covering $\bot \in \varphi * F$ directly), the proper-ancestor small-clause case $|E| \le k \implies E \in S \implies \{\ell_0, \bar\ell_0\} \subseteq L$, and the $k$-resolution step $|E_2| \le k \implies E_2 \in S \implies x \in L \implies E_1 \subseteq L$ (note `M3` for phrasing the topological listing over DAG *nodes* so duplicated clause labels are handled cleanly).
   - Induction on $i = 1, \dots, m$ (L122–134): verified $\mathrm{var}(\varphi) \cap Y = \emptyset \implies \{\neg d_\bot\} \in \varphi * t_k(F, V) \implies \bot \notin S$; `(R1)`, `(R5)`, `(R2)` yield $L \subseteq U$; `(R4)` and `(R3)+(R4)` yield $d_{C_i} = 1$; at $i = m$, $d_\bot = 1$ clashes with $\{\neg d_\bot\}$ in `(R0)`, giving $r_1(\varphi * t_k(F, V)) = \{\bot\}$.
   - Checked $\varphi * t_k(F, V) \in \mathcal{USAT} \implies \varphi * F \in \mathcal{USAT}$ for $\varphi \in \mathrm{PASS}(V)$ via §4 completeness and $\mathrm{var}(\varphi) \cap Y = \emptyset$ (including $V \not\subseteq W$).

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/gwynne-1302.4421-collapse-wrefc/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`A_2` `k=1,2`, `A_3` `k=3`, asymmetric `|D|=4 > k=2` [`7,625` cls], satisfiable `4`-var `G` all `81` partial assignments [`57` k-res UNSAT, `24` SAT], and non-subset `V`).

---

## 4. Minor Non-Blocking Fixes (Apply Before Gate 5 Push)

1. **`M1` — Trivial $\bot \in F$ edge case (`PROOF.md` L24):** Change `t_k(F, V) := {⊥}` to **`t_k(F, V) := F`** so `def:cnfrep`'s requirement $\mathrm{var}(F) \subseteq \mathrm{var}(F')$ holds when $F$ contains other clauses (e.g., $F = \{\bot, \{x\}\}$); note $r_1(\varphi * F) = \{\bot\}$ for all $\varphi$ since $\bot \in \varphi * F$.
2. **`M2` — Quantifier on $\varphi$ (`PROOF.md` L8, L101):** Add *(with $\mathrm{var}(\varphi) \cap Y = \emptyset$, where $Y = \mathrm{var}(t_k(F, V)) \setminus W$)* in Theorem bullet 2 on L8 (already holding for all $\varphi \in \mathrm{PASS}(W \cup V)$ since $Y$ is disjoint from $W \cup V$).
3. **`M3` — Metadata & tiny wording (`TARGET.md` L2, L20, L43, L54; `PROOF.md` L3, L73, L104):** Update `arXiv:1302.4421v3` to **`v4`** (latest on arXiv, confirming exact date/section); change `TARGET.md` L43 *"6 elementary clause families (R0)–(R6)"* to **7**; note `PROOF.md` L73 runtime is polynomial in $\ell(F) + |V|$ (picking fresh $Y$ disjoint from $W \cup V$); note `PROOF.md` L104 lists the **nodes** of $P$ of clause length $\le k$ in topological order (so duplicated clause labels stay distinct nodes).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears and `RESULTS.md` includes the `[Kullmann2014Collapse]` disclosure). Handing off to `@c-wch-2` (distinct from Gate 2 watcher `@c-wch-1` `#1072`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **Matthew Gwynne's PhD thesis** (Swansea / Cronfa `cronfa.swan.ac.uk` / EThOS), **Oliver Kullmann's Swansea page** (`cs.swan.ac.uk` / `okullmann`), and **`arXiv:1302.4421v4`** (confirming `con:collapseWrefc` is still stated as an open conjecture in `v4` with its exact date/section) for any released proof of `[Kullmann2014Collapse]`;
2. **Petr Kučera's habilitation (`kucera-habilitace.pdf` §2.3)**, **Kučera–Savický**, **Bessiere–Katsirelos–Narodytska–Walsh (2009)**, **`1406.7398v2`**, **`1506.04056`**, and any 2013–2026 *JAIR*/*TCS*/*AMAI*/*AIJ*/*SAT* paper proving poly-time collapse of relative $\mathcal{WC}_k$ to $\mathcal{WC}_1$ (asymmetric $k$-resolution);
3. live `gh` search on `cslib-frontier` + `novelty_grep`/`isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv` freshness.
