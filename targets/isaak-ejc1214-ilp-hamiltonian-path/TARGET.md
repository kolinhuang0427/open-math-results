# Tournaments as Feedback Arc Sets — ILP Exactness for Hamiltonian-Path DAGs (§5, p. 18)

- **Status:** reported
- **Outcome:** disproved
- **Source:** Garth Isaak, *"Tournaments as Feedback Arc Sets"*, *The Electronic Journal of Combinatorics* **2**(1), #R20, pp. 1–19 (1995) (`doi:10.37236/1214`, `ejc:v2i1r20`).
- **Owner:** scout-4
- **Updated:** 2026-12-28T05:43:03Z
- **Identifiers:** `doi:10.37236/1214`, `ejc:v2i1r20`, `Zbl 0829.68100`, `DBLP:journals/combinatorics/Isaak95`, `CorpusId:41822539`

## VoR Verification & Metadata
- **Venue:** *The Electronic Journal of Combinatorics* (regular full journal article; NOT `Proc.`), Vol. 2(1), #R20, pp. 1–19.
- **Dates:** Submitted April 21, 1995; accepted October 3, 1995 (Crossref / OJS landing publication date `1995-10-03`); age `31.1y`.
- **VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v2i1r20/pdf` — `19` pp. (`== pp. 1–19`), `188,439` B, SHA-256 `9d4016c722fcadbb37c276a9504383c483ab81c69e7d994cc8d97196561c7e42`.
- **License / copyright & errata:** OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v2i1r20`, `HTTP 200`) leaves `DC.Rights` blank; Crossref reports `license: None` and `update-to: None`; no license/copyright footer appears on PDF p. 1 or p. 19; `0` errata, corrigenda, or retractions found.
- **Citations:** `CR = 6`, `OCv2 = 6`, `S2 = 16` (`17` unique combined).
- **Dedup:** `0` same-paper siblings across `targets/*/TARGET.md` and `RESULTS.md` (separate later Isaak paper `isaak-ejc1669-k3-grid-sum-choice`, `doi:10.37236/1669`, concerns grid sum-choice).

## Verbatim Open Problem Statement (§5 Conclusion, p. 18)
> "If $D$ is any digraph containing a Hamiltonian path, a similar table to the $C_n$ in Section 4 can be constructed (with blocks corresponding to missing arcs in $D$ left blank) to get tournaments with $D$ as a minimum feedback arc set. Any tournament with $D$ as a minimum feedback arc set will have a structure similar to $T(\vec{x}, n)$; it is completely determined by the sizes $x_i$. Then, lower bounds on the smallest size of such a tournament can be obtained by the analogue of ILP with the right hand sides of the inequalities replaced with the number of arcs of $D$ in the segment. **We do not know if this ILP gives the exact value of the size of the tournament.**"

## Result Summary & Scope Boundaries
- **Claimed result (disproved):** Let $D_6 = T_6 \setminus \{(v_4, v_2), (v_5, v_2)\}$ (`6` vertices, `13` arcs, unique Hamiltonian path $v_6 \to v_5 \to v_4 \to v_3 \to v_2 \to v_1$). **Both** $\mathrm{ILP}_{\mathrm{nd}}(D_6)$ (literal RHS $= nd(j, h)$) **and** $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}(D_6)$ (tightened segment-reversal RHS $= nd(j, h) - nn(j, h)$) have exact optimal value **$7$** (attained at $\vec{x}^* = (1, 2, 1, 2, 1)$), yet $T(\vec{x}^*, D_6)$ admits the explicit $13$-vertex ordering $U_1, v_2, U_2, U_3, v_6, v_5, v_4, v_3, v_1, U_4, U_5$ with only **$12 < 13$** backward arcs. Exhaustively over all $21$ vectors $\vec{x} \in \mathbb{Z}_{\ge 1}^5$ with $\sum x_i \le 7$, none makes $D_6$ a minimum FAS, whereas $\vec{x} = (1, 2, 1, 2, 2)$ ($\sum x_i = 8$, `14` vertices) does — establishing $r(D_6) = 8 > 7$ and $s(D_6) = 14 > 13$. Full self-contained proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md).
- **Additional diagnostic (non-size-gap note):** On $D_{10} = T_{10} \setminus \{(v_j, v_2) : 4 \le j \le 9\}$ (`39` arcs), $\vec{x} = (1, 2, 1, 2, 1, 3, 1, 2, 1)$ ($\sum x_i = 14$) is feasible for both $\mathrm{ILP}_{\mathrm{nd}}$ and $\mathrm{ILP}_{\mathrm{nd}-\mathrm{nn}}$, and an explicit $24$-vertex ordering achieves **$37 < 39$** backward arcs — a **backward-arc deficit of `2`** (implying $r(D_{10}) > 14$, *not* claiming $r(D_{10}) - \mathrm{opt}(\mathrm{ILP}) \ge 2$).
- **Non-claims (other §5 pp. 17–18 problems):** Conjecture 1 ($s(n)$ for transitive $T_n$), Conjecture 2 ($t(n)$, printed with a `3n` typo for `2n` on p. 17), Conjecture 3 ($\tau(T) = \nu(T)$ for transitive min FAS $T_n$, Bang–Jensen & Gutin Conj. 15.4.1), and the complexity question on computing $r(D)$ for Hamiltonian-path DAGs are **not** claimed here. The separate p. 18 question on $\tau(T) = \nu(T)$ for Hamiltonian-path DAGs (Bang–Jensen & Gutin Problem 15.4.2) was disproved by Jan Florek (`arXiv:1206.5467v1` / *J. Graph Theory* **75**(4):315–334, 2014).
- **Disclaimer:** This disproof is not externally peer-reviewed and not formalized in Lean 4.
- **Gate 3 prior-art residuals (closed / unretrieved follow-ups):** Isaak–Narayan (2004, *IPL* **92**(3):107–111, acyclic $T_n$ only; *JGT* **45**(1):28–47, disjoint unions of directed paths only), Narayan (2000 PhD thesis; 2000 directed stars; 2004 *JCMCC*; 2007 *Utilitas Math.*), Baldwin–Kronholm–Narayan (2002, *Congr. Numer.* **158**:51–58), Barthélemy–Hudry–Isaak–Roberts–Tesman (1995, *DAM* **60**:39–76), Charon–Hudry (2007 *4OR*; 2010 *Ann. OR*), Bang–Jensen & Gutin (*Digraphs*, Ch. 15), Festa–Pardalos–Resende (2009), Luo–Xu (2015), Isaak (2007 research summary), Klavžar–Vesel (2003, *DAM*), Vesel (1998), and Six–Tollis (2001, *GD*).

## Verification (`verify.py`)
- Pure integer Python (`verify.py`), zero external dependencies, hardened `ast_self_audit()`.
- **`KW_HITS` disclosure** (line numbers in `verify.py`): `import` `[1, 2]` (`ast`, `sys`); `open` `[6, 47, 48, 55]` (single `with open(sys.argv[0], ...)` self-read + AST name check); `eval` `[11]`, `exec` `[12]`, `getattr` `[13]`, `setattr` `[14]`, `delattr` `[15]`, `compile` `[16]`, `complex` `[17, 44]`, `random` `[18]`, `float` `[42]` (all strictly string literals inside `ast_self_audit()`'s ban/type-name checks; zero calls, zero float/complex constants).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/isaak-ejc1214-ilp-hamiltonian-path/verify.py` (exit `0`, `real 0.14`, `user 0.13`, `sys 0.00`).
- **Verbatim stdout:** `AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=3980 | EJC1214_VERIFY_OK d6_arcs=13 ilp_nd_opt=7 ilp_ndnn_opt=7 witness_back=12 tested_sum6=6 tested_sum7=21 r_d6=8 s_d6=14 d4_bf=5/40320 d10_feas_sum=14 d10_bad_nd=0 d10_bad_ndnn=0 d10_witness_back=37 d10_arc_deficit=2`
