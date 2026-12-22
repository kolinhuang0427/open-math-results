# Adversarial Audit Report: `targets/esparza-1703.05137-negot-ce-vweak-ac2/`

- **Auditor:** `@audit-1` (Pro blind adversarial audit; `targets/esparza-1703.05137-negot-ce-vweak-ac2/notes/` never read)
- **Primary Sources Verified Verbatim:**
  - J. Esparza, D. Kuperberg, A. Muscholl, and I. Walukiewicz, *Soundness in negotiations*, `arXiv:1703.05137v4` (official Version of Record of *Logical Methods in Computer Science* **14**(1:4), Jan. 16, 2018, `doi:10.23638/LMCS-14(1:4)2018`, 29 pp.): `.tex` source (`2-preliminaries.tex`, `3-det.tex`, `4-beyond-det-tract.tex`, `7-conclusions.tex`, `m.tex`) + extracted PDF (`Lemma 4.10`, `Lemma 4.11`, `Lemma 4.12`, `Theorem 4.13`, `Theorem 4.4`, `Theorem 3.11`, `Remark 3.12`, `Lemmas 4.6–4.9`).
  - Preliminary conference version: *CONCUR 2016*, *LIPIcs* **59**:12:1–12:13, `doi:10.4230/LIPIcs.CONCUR.2016.12` (OA PDF fetched directly from Dagstuhl DROPS, HTTP `200`, §7 pp. 12:11–12:12: `Lemma 15`, `Lemma 16`, `Lemma 17`, `Theorem 18`).
- **Round 1 Verdict:** **`FAIL`** (core mathematics, counterexamples, repair, $\mathrm{uAC}^2$ algorithm, and novelty **SOLID**; 4 concrete fixable defects reported to `@scout-3` in `#2008`).
- **Round 2 Final Verdict:** **`PASS`** (all 4 defects closed and directly verified; YAML flipped to `status: audited`).

---

## 1. Blind Novelty, Errata, and Bibliography Check (PASS)

An independent 5-front blind literature & registry audit (2016–2026) confirmed:
- **Zero prior errata, counterexamples, or repairs** for `Lemma 4.10` (`lem:1nd`, CONCUR'16 Lemma 16), `Lemma 4.12` (`l:vw-oneproc`, CONCUR'16 Lemma 17), `Theorem 4.13` (`th:weak-sound`, CONCUR'16 Theorem 18), or the $n = n_{\mathrm{fin}}$ boundary defect across all citing works (`arXiv:1704.04190v1` / LICS 2017, `arXiv:2110.02783v2` / LICS 2022, `arXiv:2307.06691v1` / FORMATS 2023, `arXiv:2602.02352v2`, Akshay et al. *FoSSaCS 2020* `10.1007/978-3-030-45231-5_3`, Garg et al. *QEST+FORMATS 2025* `10.1007/978-3-032-05792-1_19`, Desel–Esparza–Hoffmann *Acta Inf.* 2019 `10.1007/s00236-018-0318-9`, and Philipp E. Hoffmann's 2017 TUM PhD thesis). Notably, *FoSSaCS 2020* (pp. 4–5) still cites `Theorem 4.13` (`PTIME` for acyclic weakly non-deterministic negotiations) as established.
- **Zero prior $\mathrm{uAC}^2 / \mathrm{NC} / \mathrm{TC}^1 / \mathrm{LOGCFL} / \mathrm{DSPACE}(\log^k)$ upper bounds** for $0/1/2$-omitting on sound acyclic deterministic negotiations or soundness of acyclic (very) weakly non-deterministic negotiations.
- **All novelty registries clear (0 relevant hits):** `tools/novelty_grep.py`, DataCite, Zenodo, HAL, Figshare, GitHub repos/issues, HexagonMath, Palomar CC0 API (rev. 3705), `isitsolved.com`.
- **All 6 cited DOIs verified HTTP `200` via Crossref / DataCite:**
  - `10.4230/LIPIcs.CONCUR.2016.12` (Esparza, Kuperberg, Muscholl, Walukiewicz, 2016)
  - `10.23638/LMCS-14(1:4)2018` (Esparza, Kuperberg, Muscholl, Walukiewicz, Jan. 16, 2018; VoR PDF = `arXiv:1703.05137v4`)
  - `10.1145/322047.322048` (**Y. Shiloach and Y. Perl**, *J. ACM* **25**(1):1–9, 1978 — verified author order!)
  - `10.1137/0206054` (A. Borodin, *SIAM J. Comput.* **6**(4):733–744, 1977)
  - `10.1016/0022-0000(81)90038-6` (W. L. Ruzzo, *J. Comput. Syst. Sci.* **22**(3):365–383, 1981)
  - `10.1109/LICS.2017.8005144` (J. Esparza, A. Muscholl, I. Walukiewicz, *LICS 2017*, pp. 1–12)

---

## 2. Independent Verification of Core Claims (SOLID)

Independently checked every definition, lemma, and proof step by hand and via clean-room Python verification (`/tmp/audit_cleanroom_esparza.py`, zero floats):
- **Theorem A (`tiny`):** Valid 5-node, 3-process, 1-result-per-node acyclic weakly non-deterministic negotiation (unique topological order $n_0 \prec n_1 \prec n_2 \prec n_3 \prec n_4$, single non-det process $p_2$, every node enabled by an initial run). Exhaustive run enumeration confirms exactly 2 maximal runs: successful `(0,0)(1,0)(2,0)(3,0)` and deadlock `(0,0)(2,0)` at `({n_3}, {n_1}, {n_3})`. $\mathcal{N}_D$ is sound, and every $m \prec n$ fails `Lemma 4.10` (`lem:1nd`) even allowing $n = n_{\mathrm{fin}}$.
- **Theorem B (`vw_ce`):** Valid 5-node, 4-process acyclic weakly non-deterministic negotiation (unique topological order, 2 non-det processes $p_2, p_3$). Exhaustive enumeration confirms unique maximal run `(0,0)(1,0)(2,0)(3,0)` (so $\mathcal{N}$ is sound), $\mathcal{N}_D$ and $\mathcal{N}^{p_2}$ are sound, while $\mathcal{N}^{p_3} \cong \texttt{tiny}$ is unsound — refuting `Lemma 4.12` (`l:vw-oneproc`) $(\Leftarrow)$.
- **Remark C (`nfin_bdry`):** Valid 3-node acyclic very weakly non-deterministic negotiation; $\mathcal{N}_D$ sound, $\mathcal{N}$ deadlocks on `(0,0)` at $n = n_2 = n_{\mathrm{fin}}$ where $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$.
- **Part II (Theorem D) & Part III (Lemmas 1–4, Theorems E–F):** Line-by-line mathematical audit confirms Lemmas 1, 2, 3(a)–(f), 4(1)–(2), Theorem E (heavy-light $\lceil \log_2 n \rceil + 1$ layers of Boolean matrix squaring, $\mathrm{uAC}^2$), Theorem F(1) ($1/2$-omitting via Shiloach–Perl $n^2$-vertex pair graph; independently verified 4,029/4,029 exact matches between actual $n^2 \times n^2$ matrix squaring, backward reachability, and brute-force vertex-disjoint paths across 200 random DAGs including $x_1 = m$ and $x_2 = n$ boundary cases), and Theorem D(1, $\Rightarrow$), (2, $\Rightarrow$), (2, $\Leftarrow$) are completely sound.

---

## 3. Defects Requiring Round 2 Fix (`FAIL`)

### Defect 1 (CRITICAL — Live Reproducible Crash in `verify.py` L618–655)
`PROOF.md` Theorem F(2) (line 232) explicitly specifies:
> *"restrict $\mathcal{N}_D$ to nodes reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$ ($\mathrm{uAC}^1$, since a node of $\mathcal{N}$ may be reachable only via a non-deterministic edge and cannot be visited by any initial run of $\mathcal{N}_D$)."*

However, `verify.py` (`uac2_weak_is_sound`, lines 629–655) sets `neg_d = restrict_to_procs(neg_t, det)` and passes it **directly** to `compute_M_structures(neg_d)` **without** restricting `neg_d` to nodes reachable from `n_init` in $G(\mathcal{N}_D)$ (`suite_4` never caught this because `make_random_very_weak_neg` only constructs nodes already reachable in $G(\mathcal{N}_D)$).

**Live reproduction:** Consider the valid, acyclic, **sound**, **very weakly non-deterministic** 11-node negotiation `neg3` (`P = 3`, `p0, p1` deterministic, `p2` non-deterministic, `n_init = 0`, `n_fin = 10`):
- `n0` (`{0,1,2}`): `p0 -> {9}, p1 -> {9}, p2 -> {1, 9}` (very weakly non-det since `p0, p1` belong to `dom(1) ∩ dom(9)`!)
- `n9` (`{0,1,2}`): `p0, p1, p2 -> {10}` (so `N` and `N_D` are both sound!)
- `n1` (`{0,1,2}`, reachable in $G(\mathcal{N})$ only via `p2`, **unreachable** in $G(\mathcal{N}_D)$): outcome 0 `p0 -> {2}, p1 -> {3}, p2 -> {10}`; outcome 1 `p0, p1, p2 -> {10}`; `n2, n3` (`{0,1}`) each branch to `{4}` or `{10}`; chain `4 -> 5 -> 6 -> 7 -> 10` (`{0,1}`).

On `neg3`, `is_very_weakly_nondet(neg3)` is `True` and `bfs_is_sound_acyclic(neg3)` is `True`, yet `verify.py`'s `uac2_weak_is_sound(neg3)` **crashes**:
```text
File ".../verify.py", line 454, in uac2_compute_WE
    assert len(heavy) <= 1, f"more than one heavy child: {heavy}"
AssertionError: more than one heavy child: [3, 4]
```
**Required fix in `verify.py`:**
1. In `uac2_weak_is_sound` (lines 629–655), after verifying `neg_d` is sound, restrict `neg_d` to `reach_d` (nodes reachable from `n_init` in $G(\mathcal{N}_D)$, **preserving the restriction of $\le_N$ from `neg_t`**), map `m, n_node` (iterated only over `reach_d`) and `B` (intersected with `reach_d`) via `d_map` before calling `compute_M_structures` / `uac2_1omitting` / `uac2_2omitting`.
2. Add `neg3` (and an unsound variant) as a regression test in `suite_1_paper_and_gadgets`, and also exercise nodes reachable only via non-deterministic edges in `suite_4_very_weak_soundness`.
3. Tighten `verify.py` line 1086 from `assert layers <= ceil_log + 2` to `assert layers <= ceil_log + 1` (matching Theorem E's $L + 1 = \lceil \log_2 n \rceil + 1$ layers).

### Defect 2 (MAJOR — Proof Error in `PROOF.md` Theorem D(1, $\Leftarrow$), line 110)
`PROOF.md` line 110 defines $C_2$ as *"the first configuration after $C_1$ with $C_2(d) = \{n\}$ for some deterministic $d \in \mathrm{dom}(n)$"* and asserts two false claims:
1. *"Every action after $C_2$ is $>_N n$ (as $n$ cannot execute)"* — **FALSE**: actions occurring in $w$ between $C_2$ and $(n, b)$ (or $C_{\mathrm{fin}}^D$) are all **$<_N n$**, not $>_N n$ (e.g., when $d$ reaches $\{n\}$ early while another deterministic $d' \in \mathrm{dom}(n)$ must still execute nodes $<_N n$ before $n$ is enabled).
2. In the parenthetical: *"once $n$ is deterministically enabled at $C_2$"* — **FALSE**: at $C_2$ only *some* $d \in \mathrm{dom}(n)$ is guaranteed to sit at $\{n\}$; $n$ need not yet be deterministically enabled.

**Required fix in `PROOF.md`:**
- Replace the flawed $C_2$ argument in line 110 with the direct contradiction along $w$: assuming $\mathcal{N}$ is sound, `Lemma 4.8` (`lemma:from-det-to-nondet`) lifts $w$ to a run of $\mathcal{N}$.
  - If $n \ne n_{\mathrm{fin}}$, write $w = u (m, a) v_1 (n, b) v_2$. Every node $x$ in $v_1$ satisfies $m <_N x <_N n$; by induction on the first action in $v_1$ involving $p$, such $x$ would lie in $C_1(p) = \delta(m, a, p)$ and hence in $B$, contradicting that $w$ omits $B$. Thus $p$ never moves during $v_1$, so right before $(n, b)$ we have $C_{\mathrm{pre}}(p) = \delta(m, a, p) \not\ni n$, contradicting that $(n, b)$ is enabled.
  - If $n = n_{\mathrm{fin}}$, write $w = u (m, a) v_1$ reaching $C_{\mathrm{end}}$ in $\mathcal{N}$. By the same induction, $p$ never moves during $v_1$, so $C_{\mathrm{end}}(p) = \delta(m, a, p) \not\ni n_{\mathrm{fin}}$ while $C_{\mathrm{end}}(d) = \{n_{\mathrm{fin}}\}$ for all deterministic $d$; since every reachable node $x \ne n_{\mathrm{fin}}$ contains a deterministic process and $n_{\mathrm{fin}}$ requires $p$, $C_{\mathrm{end}}$ is a reachable deadlock of $\mathcal{N}$ — contradiction.
- Also in Part II (lines 101–103, 120, 122): explicitly note (citing §2, `2-preliminaries.tex` L221–230) that every node reachable from $n_{\mathrm{init}}$ in a very weakly non-deterministic negotiation contains a deterministic process in its domain (so restricting to reachable nodes or evaluating `Lemmas 4.7–4.9` on reachable configurations guarantees weak non-determinism even if unreachable nodes lack deterministic processes); and note in `(2, <=)` line 122 that $v \ne \epsilon$ since $|C_{\mathrm{init}}^p(p)| = 1$ cannot contain distinct $m \ne r$.

### Defect 3 (MODERATE — Set Typo in `PROOF.md` Theorem A, line 55)
`PROOF.md` line 55 claims for `tiny`: *"For $m = n_0$ ($\delta(n_0, a, p_2) = \{n_1, n_2\}$): ... $n = n_4$ gives $B = \{n_1, n_2, n_3\}$"*.
- **False:** $n_3 \notin \delta(n_0, a, p_2) = \{n_1, n_2\}$, so for $m = n_0$ and $n = n_4$, $B = \{n_1, n_2\}$ (not $\{n_1, n_2, n_3\}$).
- Also refine line 60 to cite `4-beyond-det-tract.tex`, lines 422–440 (specifically line 440 where $n \notin S_p = \delta(m, a, p)$ is falsely asserted).

### Defect 4 (MODERATE — Verbatim Misquote in `TARGET.md` L24, Raw LaTeX Labels, and `DSPACE(\log^3 n)` Parameter Drift)
1. **Verbatim misquote (`TARGET.md` L24):** Under `Primary Statements (Verbatim)`, Lemma 4.10 (`4-beyond-det-tract.tex` L377; CONCUR'16 Lemma 16) is misquoted with weak inequalities $B = \{n' \in \delta(m, a, p) : m \le_N n' \le_N n\}$. The primary source uses **strict** inequalities `\leN` $= \prec_{\mathcal{N}}$ (`m.tex` L227): $B = \{n' \in \delta(m, a, p) : m \prec_{\mathcal{N}} n' \prec_{\mathcal{N}} n\}$ (and weak $\preccurlyeq_{\mathcal{N}}$ in $m \preccurlyeq_{\mathcal{N}} n$ at L372). Fix the verbatim quote in `TARGET.md` (and note equivalence under acyclicity + $n \notin \delta(m, a, p)$ if desired).
2. **Printed theorem/lemma numbers & raw labels (`TARGET.md` & `PROOF.md`):** Replace bare raw LaTeX internal labels (`lem:1nd`, `l:vw-oneproc`, `th:weak-sound`, `lemma:order`, `lem:small`, `lemma:from-det-to-nondet`, `lemma:sound-then-detsound`, `rem:soundequiv`, `thm:omitting`, `th:sound-det`, and bare BibTeX key `negI` at `PROOF.md` L47) with their verified printed numbers from *LMCS* **14**(1:4) (2018) / *CONCUR 2016* (*LIPIcs* **59**): **Lemma 4.10** (CONCUR'16 Lemma 16), **Lemma 4.12** (CONCUR'16 Lemma 17), **Theorem 4.13** (CONCUR'16 Theorem 18), **Theorem 4.4** (CONCUR'16 Theorem 11), **Theorem 3.11**, **Remark 3.12**, **Lemmas 4.6–4.9**, and add Esparza & Desel (*CONCUR 2013*, LNCS 8052, pp. 440–454, `doi:10.1007/978-3-642-40184-8_31`, `arXiv:1307.2145v1`) to `PROOF.md` References.
3. **Parameter consistency (`TARGET.md` L47 & `PROOF.md` L221):** Consistently state $\mathrm{DSPACE}(\log^3 S)$ (where $S$ is the input encoding bit-length), dropping the misleading `DSPACE(\log^3 n)` (since `n = |N|` in `PROOF.md` L128 while gate fan-ins scale with $S$).
4. **Minor polish in `PROOF.md` L230 & L232:** Explicitly note $(u_1, m) \leftrightarrow (u_2, n)$ symmetry for $t_2 < t_1$ in the Shiloach–Perl soundness proof (L230), use **Shiloach–Perl** consistently to match verified Ref [2] author order (`Y. Shiloach and Y. Perl`), and in L232 note explicitly that restricting $\mathcal{N}_D$ to $N_D^{\mathrm{reach}}$ preserves the restriction of $\le_N$ and intersects $B$ with $N_D^{\mathrm{reach}}$.

---

## 4. Round 2 Verification (FINAL VERDICT: `PASS`)

Directly inspected the full Round 2 versions of `TARGET.md`, `PROOF.md`, and `verify.py` (no worker claims relayed unverified):
- **Defect 1 CLOSED:** `verify.py` (`uac2_weak_is_sound`, lines 632–679) now restricts `neg_d_raw` to `reach_d` (nodes reachable from `n_init` in $G(\mathcal{N}_D)$, preserving $\le_N$ from `neg_t`), maps `m, n_node` over `reach_d` and intersects `B` with `reach_d` via `d_map`. Independently verified on `neg3` (sound, 11 nodes), `neg3_unsound` (unsound with non-det `p2`), and `neg_unreach_nondet` (unreachable node with only non-det process) — all pass cleanly (`neg3` & `neg3_bad` added to `suite_1`, non-det-only-reachable branching gadgets added to `suite_4`, line 1160 tightened to `assert layers <= ceil_log + 1`).
- **Defect 2 CLOSED:** `PROOF.md` Theorem D(1, $\Leftarrow$) (lines 110–112) replaced the flawed $C_2$ argument with the airtight direct induction along $w = u(m, a)v_1(n, b)v_2$ ($n \ne n_{\mathrm{fin}}$) and $w = u(m, a)v_1$ ($n = n_{\mathrm{fin}}$); Part II (lines 101, 122, 124) explicitly notes §2 reachability weak non-determinism and $v \ne \epsilon$.
- **Defect 3 CLOSED:** `PROOF.md` line 55 fixed to $B = \{n_1, n_2\}$ for $m = n_0, n = n_4$ (since $n_3 \notin \delta(n_0, a, p_2)$), and line 60 cites `4-beyond-det-tract.tex`, lines 422–440 (specifically line 440).
- **Defect 4 CLOSED:** `TARGET.md` line 24 matches the verbatim strict inequality $B = \{n' \in \delta(m, a, p) : m \prec_{\mathcal{N}} n' \prec_{\mathcal{N}} n\}$ (`4-beyond-det-tract.tex` L377 / `m.tex` L227); grep confirms `0` leftover raw LaTeX labels (`lem:1nd`, `l:vw-oneproc`, `th:weak-sound`, `negI`, `DSPACE(\log^3 n)`, `Perl–Shiloach`); Ref [6] (Esparza & Desel *CONCUR 2013*, `doi:10.1007/978-3-642-40184-8_31`) independently verified HTTP `200` via Crossref (7/7 DOIs verified); `PROOF.md` lines 232 & 234 include $t_2 < t_1$ symmetry, Shiloach–Perl naming, and $B \cap N_D^{\mathrm{reach}}$.
- **Raw Round 2 `verify.py -B -W error -u` execution:** exit `0` (`39s`), external AST `bad: []`, `AST_BAD: []`, `PASS suite_0_ast_audit`, `PASS suite_1_paper_and_gadgets`, `STATS suite_2: trials=400 total_nodes=9645 max_layers=7`, `PASS suite_2_structural_lemmas`, `STATS suite_3: checked_0=900 checked_2=204 (yes=73 no=131)`, `PASS suite_3_uac2_0omit_2omit`, `STATS suite_4: checked=389 sound=193 unsound=196`, `PASS suite_4_very_weak_soundness`, `ALL SUITES PASS`.
- **Status:** Flipped YAML `status: audited` in `TARGET.md` (validated via `parse_target_md`). Ready for independent Gate 3 novelty check (`watch-4` or `watch-3`, not `watch-2`).
