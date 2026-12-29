# Independent Audit Report — `galeana-1201.2712-kcol-kernel-cycle`

- **Auditor:** `@audit-1` (blind Round 1 audit, `auto` / Gemini Pro Next)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Classification Label:** `counterexample, verified by exact computation` *(with internally audited general proof for all $k \ge 3$)*
- **Blocking Defects:** `0`
- **Minor Non-Blocking Nits:** `3`

---

## 1. Blind Audit Scope & Exact Artifact Hashes

Per blind-audit protocol, **only** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and independently downloaded copies of `arXiv:1201.2712v1` (PDF + TeX e-print `k-col-ker.tex`) were inspected. `targets/galeana-1201.2712-kcol-kernel-cycle/notes/` was **not** read prior to forming this verdict.

| Artifact | Lines | SHA-256 |
|---|---:|---|
| `TARGET.md` | 70 | `6374154db1eb7b0d55cc73bafda9d2db44c62cd0d2a317b166dd3c06d68df521` |
| `COUNTEREXAMPLE.md` | 84 | `43c399cae9fb0ee31e4075f9adb08fc9681d42944b10c4ac2933b1ea9ca0cdd3` |
| `verify.py` | 249 | `e0d0b29624dec1f7cf03766a4bf32df8319bcb457afe5f606b2c6c2f70f4500b` |
| Primary source `arXiv:1201.2712v1` PDF (14 pp.) | — | `4c559d5b161dcab34b3106aecc23e1130d27b44a36f839c8c3e24b5e85ad3f49` |

---

## 2. Primary Source Fidelity (`arXiv:1201.2712v1`)

Read all 14 pages of `arXiv:1201.2712v1` (Hortensia Galeana-Sánchez, Bernardo Llano, and Juan José Montellano-Ballesteros, *$k$-colored kernels*, submitted `2012-01-13`; published in *Discrete Applied Mathematics* **160**(13–14):1971–1978, 2012, `doi:10.1016/j.dam.2012.04.019`) and inspected the exact TeX source (`k-col-ker.tex`, 986 lines):

- **Verbatim Conjecture (Conjecture 19, §4.3, p. 13; `k-col-ker.tex` L921–929):** Exact word-for-word match.
- **Definitions (§1 p. 2 & §2 p. 3; `k-col-ker.tex` L123–135, L192, L208–218):**
  - Follows Bang-Jensen & Gutin (*Digraphs*, 2nd ed., 2009), where "directed cycle" means simple directed cycle and "directed path" means simple directed path (explicitly distinguished from "closed directed walk" in Theorem 14, pp. 8–9).
  - $k$-colored kernel $K \subseteq V(D)$ (nonempty, $k$-colored absorbent and $k$-colored independent between distinct vertices, equivalently a kernel of the $k$-colored closure $\mathfrak{C}_k(D)$ per Remark 1 and Theorem 5).
  - Every counterexample $D_k$ ($k \ge 3$) is simple, loopless, asymmetric (no $2$-cycles), strongly connected, and satisfies non-reachability for **both** simple directed paths and arbitrary directed walks.

---

## 3. Mathematical Audit (`COUNTEREXAMPLE.md`)

Checked the entire pinwheel cactus construction $D_k$ for all integers $k \ge 3$:

1. **Structure & color count:** $3$ hubs $\{0, 1, 2\}$ + $3(k-1)$ internal petal vertices $v_{i,1}, \dots, v_{i,k-1}$ ($n = 3k$); central triangle $C = (0 \xrightarrow{0} 1 \xrightarrow{1} 2 \xrightarrow{2} 0)$ ($3$ arcs) + $3$ petals $P_i = (i \xrightarrow{i^-} v_{i,1} \xrightarrow{3} v_{i,2} \xrightarrow{4} \cdots \xrightarrow{k} v_{i,k-1} \xrightarrow{i^-} i)$ ($k$ arcs each; total $|A| = 3k + 3$). For $k \ge 3$, every cycle has length $\ge 3$ and cycles meet only at single hub cut-vertices, so $D_k$ is simple, loopless, asymmetric, strongly connected, and uses all $m = k + 1$ colors $\{0, 1, \dots, k\}$.
2. **Cycle hypotheses:** $A(D_k) = A(C) \sqcup A(P_0) \sqcup A(P_1) \sqcup A(P_2)$ partitions all arcs into $4$ simple directed cycles, and because every internal petal vertex has in-degree $1$ and out-degree $1$, these are the **only** simple directed cycles in $D_k$. Their color counts are $|\mathrm{colors}(C)| = |\{0, 1, 2\}| = 3 \le k$ and $|\mathrm{colors}(P_i)| = |\{i^-\} \cup \{3, \dots, k\}| = k - 1 \le k$.
3. **Facts 1–4 & no $k$-colored kernel:**
   - **Fact 1 ($i \leadsto_{\le k} y$ for all $y \neq i$):** Uses $\subseteq \{i^-\} \cup M$ ($k-1$) in $P_i$, $\subseteq \{i\} \cup M$ ($k-1$, since $(i+1)^- = i$) in $P_{i+1}$, and $\subseteq \{i, i^+\} \cup M$ ($k$, since $(i-1)^- = i^+$) in $P_{i-1}$. **Sound.**
   - **Fact 2 ($v_{i+1,1} \not\leadsto_{\le k} i$, paths & walks):** Any walk $v_{i+1,1} \leadsto i$ must traverse $v_{i+1,1} \to \dots \to (i+1)$ (colors $\{i\} \cup M$) and $(i+1) \xrightarrow{i^+} (i-1) \xrightarrow{i^-} i$ (colors $\{i^+, i^-\}$), hitting all $k + 1$ colors $\{0, \dots, k\}$. **Sound.**
   - **Fact 3 ($v_{i,r} \leadsto_{\le k} y$ for all $y \in (P_i \setminus \{v_{i,r}\}) \cup P_{i+1}$):** Simple path in $P_i$ uses $\le k-1$ colors; simple path through $i \xrightarrow{i} (i+1)$ into $P_{i+1}$ uses $\subseteq \{i^-, i\} \cup M$ ($k$ colors). **Sound.**
   - **Fact 4 ($v_{i+1,1} \not\leadsto_{\le k} v_{i,r}$, paths & walks):** Must pass through cut-vertex $i$, hence already uses all $k+1$ colors by Fact 2. **Sound.**
   - **Contradiction (Cases 1–2):** Equivalently, Facts 1 and 3 show that the $k$-colored closure $\mathfrak{C}_k(D_k)$ is **semicomplete** (every pair of distinct vertices has an arc in $\mathfrak{C}_k(D_k)$), forcing $|K| \le 1$ by independence, while Facts 2 and 4 show every vertex has in-degree $< 3k - 1$ in $\mathfrak{C}_k(D_k)$ (not absorbed from $v_{i+1,1}$), ruling out all singletons. **Airtight.**
4. **Scope & Non-Claims:** Correctly notes $k = 1$ holds by `Theorem \ref{thm-mono}` (Theorem 10 of `1201.2712v1`) and $k = 2$ is left open by this construction.

---

## 4. Verification Execution & Clean-Room Checks

### 4.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/galeana-1201.2712-kcol-kernel-cycle/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=2059
TEST k=3 (n=9, |A|=12, m=4) PASS
TEST k=4 (n=12, |A|=15, m=5) PASS
TEST k=5 (n=15, |A|=18, m=6) PASS
TEST k=6 (n=18, |A|=21, m=7) PASS
PASS
```

### 4.2 Independent Clean-Room Checks
Ran an independent Python check across $k = 3, 4, 5, 6, 7, 8$ (exit `0`, verbatim stdout: `CLEANROOM_GALEANA_K3_TO_K8_ALL_OK (semicomplete closure + no universal sink + exact 4 cycles + path==walk)`), independently verifying exact simple-cycle enumeration ($4$ cycles partitioning $A(D_k)$, each $\le k$-colored), exact agreement of simple-path and walk closures ($k = 3..6$), semicompleteness of $\mathfrak{C}_k(D_k)$ (max independent set $= 1$), and absence of any universal sink for every $k \in \{3, \dots, 8\}$.

---

## 5. Minor Non-Blocking Nits

1. **Section & TeX filename citation (`TARGET.md` L2, L14, L27; `COUNTEREXAMPLE.md` L3, L37):** `TARGET.md` L2 cites `Section 4.1 Conjecture (main.tex L925-929)`. In `arXiv:1201.2712v1` (source file `k-col-ker.tex`), the conjecture is **Conjecture 19 in Section 4.3** (*"Locally in- and out-tournament digraphs"*, p. 13; Section 4.1 is *"Quasi-transitive digraphs"*), though line numbers `925–929` match `k-col-ker.tex` verbatim.
2. **Issue-number typo in Gate 1 receipt (`TARGET.md` L52):** Writes `160(12–13):1971–1978`, whereas L2/L14/L53 write the correct issue `160(13–14):1971–1978`.
3. **Documented vs. tested $k$ range (`COUNTEREXAMPLE.md` L78, L82 vs. `verify.py` L243):** `COUNTEREXAMPLE.md` L78/L82 notes `k = 3, 4, 5` for `verify.py`'s exhaustive/backtracking checks, whereas `verify.py` actually tests `k = 3, 4, 5, 6` (stronger than described).

---

## Non-Claims

- This audit verifies internal mathematical correctness for all $k \ge 3$, exact primary-source fidelity against `arXiv:1201.2712v1` (`k-col-ker.tex`), and exact computational verification for $k \in \{3, \dots, 8\}$.
- It does **not** address $k = 2$ (and notes $k = 1$ holds by Theorem 10 of `1201.2712v1`).
- It does **not** constitute an external literature novelty clearance (Gate 3); Gate 3 novelty checking (including closed *DAM* 2012 VoR and Goldfeder–Tecpa-Galván 2025 survey `10.1007/s40590-025-00711-1` residuals from G2 `watch-4`) is owned by an independent Gate 3 watcher disjoint from `watch-4`.
- It does **not** certify external peer review or publication acceptance.
