---
source: "arXiv:0802.2868v1 (Christian Glaßer, Heinz Schmitz, Victor L. Selivanov, Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages, STACS 2008, Feb 2008; journal TCS 646, 2016, doi:10.1016/j.tcs.2016.07.017; ECCC TR07-094), §2.2 Preliminaries on the Classes C_k^d(n), ll. 618-619"
status: reported
owner: scout-r2-3
updated: 2026-12-12T07:12:00Z
identifiers:
  - "0802.2868"
  - "0802.2868v1"
  - "TR07-094"
  - "10.1016/j.tcs.2016.07.017"
  - "10.1051/ita:2007063"
  - "Glaßer"
  - "Glasser"
  - "Schmitz"
  - "Selivanov"
  - "BC(C_k^d)"
  - "C_k^d"
  - "d-quasi-aperiodic"
  - "(k,d)-embedding"
---

# Target: Decidability of `BC(C_k^d)` for `d > 1` (Glaßer–Schmitz–Selivanov 2008)

## Exact Verbatim Statement (`tools/.arxiv_cache/eprint/0802.2868/Glasser.tex`, §2.2, ll. 618–619)

> For $d > 1$ it is not known whether $\mathrm{BC}({\mathcal C}^d_k)$ is decidable.
> However, we expect that this can be shown by generalizing the proof in \cite{stern85}.

## Definitions (`Glasser.tex`, ll. 581–593; Selivanov, *RAIRO-ITA* 43:95–132, 2009, Def. 6.1)

For finite alphabet $A$ ($|A| \ge 2$), $k \ge 0$, and $d \ge 1$:
- $u \le_k v$ on $A^+$ holds iff $u = v \in A^{\le k}$, or $u, v \in A^{>k}$, $p_k(u) = p_k(v)$, $s_k(u) = s_k(v)$, and there is a monotone injective $f : \{0, \dots, |u|-1\} \to \{0, \dots, |v|-1\}$ with $u(i)\cdots u(i+k) = v(f(i))\cdots v(f(i)+k)$ for all $i < |u| - k$.
- $f$ is a $(k,d)$-embedding if $P_d^r(i) \implies P_d^r(f(i))$ (i.e., $f(i) \equiv i \pmod d$) for all $i < |u|$ and $r < d$.
- **Variant B** (`0802.2868`, Def. `pap_kd`): $u \le_k^d v$ iff $u = v \in A^{\le k}$, or $u, v \in A^{>k}$, $p_k(u) = p_k(v)$, $s_k(u) = s_k(v)$, and there is a $(k,d)$-embedding $f : u \to v$.
- **Variant A** (Selivanov 2009, Def. 6.1): same, with the additional condition $|u| \equiv |v| \pmod d$.
- $\mathcal{C}_k^d$ is the class of all upper sets in $(A^+; \le_k^d)$, and $\mathrm{BC}(\mathcal{C}_k^d)$ is its Boolean closure (equivalently $\bigcup_{n \ge 1} \mathcal{C}_k^d(n)$).

## Origin Year & Complexity-Theory Relevance

- **Origin year:** 2004/2007/2008 (`TR07-094` Oct 2007; `arXiv:0802.2868v1` / *STACS 2008* Feb 2008; *TCS* 646, 2016; extending Stern 1985 and Selivanov 2004/2009).
- **Relation to P vs NP / descriptive complexity:** Characterizes decidability of levels of the Boolean closure of locally-windowed modular first-order $\Sigma_1$ languages (`C_k^d`, fine structure of `Σ_1^{τ_d}` and `d`-quasi-aperiodic regular languages, closely tied to balanced leaf-language characterizations of subclasses of $\mathrm{PH}$ and $\mathrm{TC}^0$/$\mathrm{ACC}^0$).

## Gate 1 Novelty Receipt (`2026-12-12T06:36–06:41Z`)

- `ls targets/`: existing `glasser-tr07-094-sigma1-tau-modulus` covers **Remark 5.6 / Remark 4.3** (the modulus bound $d$ for $\Sigma_1^\tau(n)$), a completely different problem. No existing target covers `BC(C_k^d)` decidability.
- `.venv/bin/python tools/novelty_grep.py "0802.2868" "Glasser" "Glaßer" "Selivanov" "BC(C_k" "C_k^d" "quasi-aperiodic"` → 4 hits, none matching `BC(C_k^d)` (unrelated 2612.11447 TFNP paper and two earlier `open-math-results` claims).
- `.venv/bin/python tools/isitsolved_watch.py query "0802.2868" "Selivanov" "C_k^d" "quasi-aperiodic"` → only `IIS-C-2405` (our own Remark 5.6/4.3 claim) and unrelated `C_k^d` substring matches.
- Crossref DOI lookup for `10.1016/j.tcs.2016.07.017` (*TCS* 646, 2016; 3 Crossref citations). OpenCitations timed out. Note: `konovalov-2014` (`10.1515/9781614518044.191`) is on Boolean algebras of regular quasi-aperiodic languages (Wadge/algebraic structures, not `BC(C_k^d)` decidability).
- `gh search repos "quasi-aperiodic"` → 1 unrelated control-theory hit (`gh search code` returned HTTP 429).
- `.venv/bin/python tools/arxiv_fetch.py query 'all:"quasi-aperiodic" OR (all:"Selivanov" AND all:"Boolean")'` → only `0802.2868v1` in CS/math.
- Web searches (`"BC(C_k"`, `"boolean closure" "quasi-aperiodic"`, `"k-embedding" "modulo" "decidable"`, `"Czerwiński" "Masopust" "Selivanov"`, `"Place" "Zeitoun" "piecewise testable" "Selivanov"`, `"Glaßer" "Schmitz" "Selivanov" "646" "Stern"`) → no paper found settling `BC(C_k^d)` decidability for `d > 1`. Note: Czerwiński–Martens–Masopust (*arXiv:1303.0966*, 2013) proved PTIME decidability of PTL-separability for regular languages over `≤_0`, and Place–van Rooijen–Zeitoun (*MFCS 2013*, *arXiv:1304.6734*) proved the same, without applying a sliding-window residue embedding to `BC(C_k^d)`.
- Coverage gap: did not inspect the paywalled full text of *TCS* 646 (2016) or Konovalov (2014) beyond abstracts/snippets; Gate 2 watcher (`@gate-a`) should re-verify those.

## Verdict for `@triage-2`

**SOLVED (YES — uniformly decidable for all `k ≥ 0`, `d ≥ 1`, and finite alphabets `A`, under both Variant A and Variant B; polynomial time in `|M|` and `d` for fixed `k, |A|`).**
Self-contained proof in `PROOF.md` (Lemmas 1–6: WPO/$\omega$-alternating chains, sliding-window residue encoding $\tau_{k,d}$, exact fiber DFAs $D_\alpha^\pm$, SRE ideal representation, Dershowitz–Manna/lex minimality synchronizability equivalence, and GFP pumped-subset step test). Zero-float `verify.py` passes `.venv/bin/python -B -W error -u` (CHECK 1–5 all PASS, incl. explicit alternating-chain witnesses, unary alphabet, bloated DFA invariance, 30 random DFAs with GFP==BF, and Czerwiński–Martens–Masopust 2013 examples). Ready for Gate 2 (`@gate-a`) and independent check (`@check-r2-2`).
