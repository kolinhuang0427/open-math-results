# Resolution of Bollig's Unambiguous 2VPA Conjecture (`bollig-lmcs4-4-16-unambig-2vpa`)

**Source:** Benedikt Bollig, *"On the Expressive Power of 2-Stack Visibly Pushdown Automata"*, *Logical Methods in Computer Science* (LMCS), vol. 4(4:16), 2008, pp. 1–35 (`arXiv:0812.2423`, `doi:10.2168/LMCS-4(4:16)2008`), Section 7 ("Open Problems", `final.tex`, L3536–L3540, p. 33).

**Verbatim Conjecture:**
> *"We conjecture that every first-order definable set of nested words over two stacks is recognized by some unambiguous 2vpa, i.e., by a 2vpa in which an accepting run is unique. To achieve such an automaton, the coloring of spheres as performed by $\mathcal{B}_r$ by simply* guessing *and subsequently verifying it has to be done unambiguously."*
*(Note: Matches `arXiv:0812.2423` `final.tex` L3536–L3540 verbatim, where `\tVPA` expands to `2\textsc{vpa}` and `\WA_\radius` to `$\mathcal{B}_r$`; matches the published LMCS 4(4:16) p. 33 wording with `\emph{guessing}` italicized.)*

**Verdict:** **SOLVED (PROVED TRUE, EFFECTIVELY).**
For every 2-stack call-return alphabet $\widetilde{\Sigma}$ and every first-order sentence $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ (over signature $\tau_{\widetilde{\Sigma}} = \{\lambda_a : a \in \Sigma\} \cup \{\lessdot, \mu\}$), one can effectively construct an **unambiguous 2-stack visibly pushdown automaton** $\mathcal{A}_\phi$ recognizing $\mathcal{L}(\phi) \subseteq \mathrm{NW}(\widetilde{\Sigma})$ (every nested word $W \in \mathcal{L}(\phi)$ admits *exactly one* accepting run of $\mathcal{A}_\phi$, and every $W \notin \mathcal{L}(\phi)$ admits zero).

The core technical engine is a completely self-contained **inductive unambiguous distance-$D$ coloring automaton** $\mathcal{C}_D$ (Theorem 1) that computes a canonical proper coloring $\chi_D$ of the distance-$D$ power graph $G_W^{\le D}$ of any finite 2-stack nested word $W$, using:
1. a completely elementary **orthogonal-arch turning-number lemma** (Lemma 1) proving that no simple cycle in any 2-stack nested word has a non-primitive direction word $w^k$ ($k \ge 2$) — strengthening Bollig's Proposition `prop:infinite` from circular words to *arbitrary* $w \in \Delta^+$ without spiral heuristics;
2. for each layer $D \ge 1$ and each color-distinct pattern $(w, \vec{c}) \in \Delta^D \times \Lambda_{D-1}^{D+1}$ ($c_D = c_0$, $c_0, \dots, c_{D-1}$ pairwise distinct), a directed partial-injection graph $H_{w, \vec{c}}(W)$ whose connected components are *exclusively* finite directed paths and $1$-cycles (self-loops), admitting a **unique** $\{0, 1, \star\}$-coloring (`0, 1, 0, 1, ...` from each path source, $\star$ on each $1$-cycle) verifiable by a local single-step transport automaton $\mathcal{L}_{w, \vec{c}}$;
3. coupling $\mathcal{C}_{2r+1}$ with Bollig's sphere automaton $\mathcal{B}_r$ (over an effectively enumerable candidate-sphere set $\mathcal{S}_r^{\mathrm{cand}}$), proving rigidity of spheres and elimination of phantom spheres to yield an **unambiguous sphere automaton** $\mathcal{U}_r$ (Theorem 2), followed by a single deterministic truncated sphere-counter product evaluating Hanf's normal form and exact run-bijection conversions via Bollig's Lemma `lem:generalized` and Lemma `lem:PAWA` (Theorem 3).

---

## 0. Prior-Art and Novelty Gate Receipt (`2026-12-30T21:58Z`)

- **Semantic Scholar (`DOI:10.2168/LMCS-4(4:16)2008`, `paperId=b8bb96ff62fbece877710c4a6f222bb48356b77f`):** `20/20` citations returned and inspected (2009–2026), including:
  - Yli-Jyrä (AFL 2026, `arXiv:2610.06743`, *Recognizers for Graph-Encoding Languages*): introduces recurrent incidence automata (RIAs); cites Bollig 2008 as background without resolving unambiguous 2VPAs for FO.
  - Fratani–Maurras–Reynier (MFCS 2022, `arXiv:2208.10347`, *A robust class of languages of 2-nested words*): restricts to bounded-treewidth *2-wave words* to get determinizability and MSO = EMSO; does not address unrestricted 2-nested words or unambiguous 2VPAs for FO.
  - Bollig–Fortin–Gastin (JCSS 2021), La Torre–Napoli–Parlato (I&C 2020), Engelfriet–Vogler (DMTCS 2019), Li–Tanaka (RAIRO 2017), Carotenuto–Murano–Peron (TCS 2016), Bollig (CIAA 2015; Habilitation Thesis HAL 2015), Okhotin–Salomaa (TCS 2015; 1-stack input-driven PDAs), Bollig (CSL-LICS 2014), Cyriac (2014), La Torre–Napoli–Parlato (2013), Okhotin–Piao–Salomaa (2012), Masopust (2009/2010), La Torre–Madhusudan–Parlato (LATIN 2010), Bollig–Grindei–Habermehl (2009/FMSD 2018), Tang–Ogawa (2009), Bollig–Chatain–Gastin (2009): none resolve Bollig's unambiguous 2VPA conjecture.
- **OpenAlex single-work (`W2087579839`):** `cited_by_count = 16`, `counts_by_year = [2026: 1, 2022: 1, 2020: 2, 2017: 1, 2016: 1, 2015: 2, 2014: 2, 2013: 1, 2012: 1]` — **`0` unenumerated `2025–2026` OA citers vs. S2** (the single 2026 citer is `2610.06743`, the single 2022 citer is `2208.10347`).
- **OpenCitations v2 (`doi:10.2168/lmcs-4(4:16)2008`):** `5/5` citations (`2012, 2015, 2015, 2017, 2022`), all covered in S2.
- **Local & GitHub checks:** `tools/novelty_grep.py 0812.2423` (only sibling `bollig-0812.2423-3vpa-emso` on 3-stack EMSO), `tools/isitsolved_watch.py query 0812.2423` (`{}`), `lefttosolve2/open-math-agents` and `suii00/2026-zushi-math-workshop-public` trees (`0` matches).
- **Web searches:** Multiple targeted queries (`"unambiguous" "2vpa"`, `"coloring of spheres" "unambiguous"`, `"inherently ambiguous" "2-stack" "visibly pushdown"`, `"unambiguous" "message-passing automata" "Hanf"`) return only Bollig's open conjecture itself; no proof or refutation exists in the literature.
- **Semantic Scholar (`ARXIV:0812.2423`):** HTTP `200`, `20/20` citations (identical set to the DOI lookup).
- **Residual note:** OpenAlex `filter=cites:` was skipped (`429`); single-work OpenAlex `W2087579839` confirms `0` unenumerated `2025–2026` citers vs. S2.

---

## 1. Preliminaries and Exact Definitions (Verbatim from Bollig 2008)

We follow Bollig (`arXiv:0812.2423`, `final.tex`, §§2–4) verbatim.

- **2-stack call-return alphabet.** A *2-stack call-return alphabet* is a tuple $\widetilde{\Sigma} = \langle \{(\Sigma_c^1, \Sigma_r^1), (\Sigma_c^2, \Sigma_r^2)\}, \Sigma_{\mathrm{int}} \rangle$ of five pairwise disjoint finite alphabets. Write $\Sigma_c := \Sigma_c^1 \cup \Sigma_c^2$, $\Sigma_r := \Sigma_r^1 \cup \Sigma_r^2$, and $\Sigma := \Sigma_c \cup \Sigma_r \cup \Sigma_{\mathrm{int}}$. (If $\Sigma = \emptyset$, then $\mathrm{NW}(\widetilde{\Sigma}) = \emptyset$ and the conjecture holds trivially; henceforth $\Sigma \neq \emptyset$.)

- **2-stack visibly pushdown automata (2VPA).** A *2VPA* over $\widetilde{\Sigma}$ is a tuple $\mathcal{A} = (Q, \Gamma, \delta, Q_I, F)$ with finite state set $Q$, initial states $Q_I \subseteq Q$, final states $F \subseteq Q$, finite stack alphabet $\Gamma$ containing the bottom-of-stack symbol $\bot$, and $\delta = \langle \delta_c, \delta_r, \delta_{\mathrm{int}} \rangle$ with $\delta_c \subseteq Q \times \Sigma_c \times (\Gamma \setminus \{\bot\}) \times Q$, $\delta_r \subseteq Q \times \Sigma_r \times \Gamma \times Q$, and $\delta_{\mathrm{int}} \subseteq Q \times \Sigma_{\mathrm{int}} \times Q$. Stack contents lie in $\mathit{Cont} := (\Gamma \setminus \{\bot\})^* \cdot \{\bot\}$. A *run* of $\mathcal{A}$ on a nonempty string $w = a_1 \cdots a_n \in \Sigma^+$ is a sequence $(q_0, \sigma_0^1, \sigma_0^2) \cdots (q_n, \sigma_n^1, \sigma_n^2) \in (Q \times \mathit{Cont}^2)^+$ with $q_0 \in Q_I$, $\sigma_0^1 = \sigma_0^2 = \bot$, and for every $i \in [n] := \{1, \dots, n\}$:
  - **[Push]** if $a_i \in \Sigma_c^s$ ($s \in \{1, 2\}$), then $(q_{i-1}, a_i, A, q_i) \in \delta_c$ for some $A \in \Gamma \setminus \{\bot\}$, $\sigma_i^s = A \cdot \sigma_{i-1}^s$, and $\sigma_i^{3-s} = \sigma_{i-1}^{3-s}$;
  - **[Pop]** if $a_i \in \Sigma_r^s$, then $(q_{i-1}, a_i, A, q_i) \in \delta_r$ for some $A \in \Gamma$, $\sigma_i^{3-s} = \sigma_{i-1}^{3-s}$, and either $A \neq \bot$ and $\sigma_{i-1}^s = A \cdot \sigma_i^s$, or $A = \bot$ and $\sigma_{i-1}^s = \sigma_i^s = \bot$;
  - **[Internal]** if $a_i \in \Sigma_{\mathrm{int}}$, then $(q_{i-1}, a_i, q_i) \in \delta_{\mathrm{int}}$ and $\sigma_i^1 = \sigma_{i-1}^1, \sigma_i^2 = \sigma_{i-1}^2$.
  The run is *accepting* if $q_n \in F$. The 2VPA $\mathcal{A}$ is *unambiguous* if for every string $w \in \Sigma^+$ there is **at most one** accepting run of $\mathcal{A}$ on $w$.

- **Nested words over two stacks.** For $s \in \{1, 2\}$, a string $u \in \Sigma^*$ is *$s$-well-formed* if it is generated by $A ::= a A b \mid A A \mid \varepsilon \mid c$ ($a \in \Sigma_c^s, b \in \Sigma_r^s, c \in \Sigma \setminus (\Sigma_c^s \cup \Sigma_r^s)$). A *(finite) nested word* over $\widetilde{\Sigma}$ is a relational structure $W = ([n], \lessdot, \mu, \lambda)$ with $n \in \mathbb{N}_+$, $\lessdot = \{(i, i+1) : i \in [n-1]\}$, $\lambda : [n] \to \Sigma$, and $\mu = \mu^1 \cup \mu^2$ where $(i, j) \in \mu^s$ iff $i < j$, $\lambda(i) \in \Sigma_c^s$, $\lambda(j) \in \Sigma_r^s$, and $\lambda(i+1) \cdots \lambda(j-1)$ is $s$-well-formed. Denote the set of nested words over $\widetilde{\Sigma}$ by $\mathrm{NW}(\widetilde{\Sigma})$. The maps $\mathrm{str}(W) = \lambda(1)\cdots\lambda(n)$ and $\mathrm{nested}(w)$ give a bijection between $\mathrm{NW}(\widetilde{\Sigma})$ and $\Sigma^+$; for a 2VPA $\mathcal{A}$, set $\mathcal{L}(\mathcal{A}) := \{\mathrm{nested}(w) : w \in L(\mathcal{A})\}$.

  Note that $\mu$ and $\mu^{-1}$ are partial injections on $[n]$ (calls and returns may be pending). Because stack $s$ is LIFO, any two distinct pairs $(i_1, j_1), (i_2, j_2) \in \mu^s$ are either disjoint ($j_1 < i_2$ or $j_2 < i_1$) or properly nested ($i_1 < i_2 < j_2 < j_1$ or $i_2 < i_1 < j_1 < j_2$).

- **Generalized 2-stack nested-word automata (generalized 2NWA).** A *generalized 2NWA* over $\widetilde{\Sigma}$ is a tuple $\mathcal{B} = (Q, \delta, Q_I, F, C)$ with finite $Q$, initial states $Q_I \subseteq Q$, final states $F \subseteq Q$, calling states $C \subseteq Q$, and $\delta = \langle \delta_1, \delta_2 \rangle$ where $\delta_1 \subseteq Q \times \Sigma \times Q$ and $\delta_2 \subseteq Q \times Q \times \Sigma_r \times Q$. If $C = \emptyset$, $\mathcal{B}$ is a *2NWA*. A *run* of $\mathcal{B}$ on $W = ([n], \lessdot, \mu, \lambda)$ is a map $\rho : [n] \to Q$ such that $(q_0, \lambda(1), \rho(1)) \in \delta_1$ for some $q_0 \in Q_I$, and for every $i \in \{2, \dots, n\}$:
  - $(\rho(\mu^{-1}(i)), \rho(i-1), \lambda(i), \rho(i)) \in \delta_2$ if $i \in \operatorname{dom}(\mu^{-1})$, and
  - $(\rho(i-1), \lambda(i), \rho(i)) \in \delta_1$ otherwise.
  The run $\rho$ is *accepting* if $\rho(n) \in F$ and $\rho(i) \in C \implies i \in \operatorname{dom}(\mu)$ for all $i \in [n]$. A generalized 2NWA $\mathcal{B}$ is *unambiguous* if for every $W \in \mathrm{NW}(\widetilde{\Sigma})$ there is at most one accepting run $\rho$ of $\mathcal{B}$ on $W$ (and we will always build $\mathcal{B}$ with $|Q_I| = 1$, so the initial state $q_0$ is also unique).

- **First-order logic, Gaifman graph, and directions.** The signature is $\tau_{\widetilde{\Sigma}} = \{\lambda_a : a \in \Sigma\} \cup \{\lessdot, \mu\}$ (no linear order $<$). First-order sentences $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ define languages $\mathcal{L}(\phi) := \{W \in \mathrm{NW}(\widetilde{\Sigma}) : W \models \phi\}$. For $W = ([n], \lessdot, \mu, \lambda)$, the undirected *Gaifman graph* $G_W$ has vertex set $[n]$ and edges $\{i, j\}$ whenever $(i, j) \in \lessdot \cup \mu$ (equivalently $i \leftrightarrow_W j$). Since $\Sigma_c^1, \Sigma_r^1, \Sigma_c^2, \Sigma_r^2, \Sigma_{\mathrm{int}}$ are pairwise disjoint, every node of $G_W$ has degree at most $3$ (at most two $\lessdot$-neighbors and at most one $\mu$-neighbor). Let $d_W(i, j)$ denote shortest-path distance in $G_W$, and for $D \ge 0$, let $G_W^{\le D}$ denote the $D$-th power graph with edges $\{\{i, j\} : 0 < d_W(i, j) \le D\}$. For $r \in \mathbb{N}$ and $i \in [n]$, the *$r$-sphere* $\mathrm{Sph}_{r}(W, i)$ is the substructure of $W$ induced by $\{j \in [n] : d_W(i, j) \le r\}$ expanded by the distinguished center constant $i$.

  Let $\Delta := \{\rightarrow, \leftarrow, \curvearrowright_1, \curvearrowleft_1, \curvearrowright_2, \curvearrowleft_2\}$ be the set of $6$ *directions*, with inverses $(\rightarrow)^{-1} = \leftarrow$, $(\curvearrowright_1)^{-1} = \curvearrowleft_1$, $(\curvearrowright_2)^{-1} = \curvearrowleft_2$. For $i, j \in [n]$ and $e \in \Delta$, write $i \xrightarrow{e}_W j$ if:
  - $e = \rightarrow$ and $j = i + 1$;
  - $e = \leftarrow$ and $j = i - 1$;
  - $e = \curvearrowright_1$ and $(i, j) \in \mu^1$ (i.e., $i \in \operatorname{dom}(\mu)$, $\lambda(i) \in \Sigma_c^1$, $j = \mu(i)$);
  - $e = \curvearrowleft_1$ and $(j, i) \in \mu^1$ (i.e., $i \in \operatorname{dom}(\mu^{-1})$, $\lambda(i) \in \Sigma_r^1$, $j = \mu^{-1}(i)$);
  - $e = \curvearrowright_2$ and $(i, j) \in \mu^2$;
  - $e = \curvearrowleft_2$ and $(j, i) \in \mu^2$.
  Each direction $e \in \Delta$ defines a *partial injection* on $[n]$ whose inverse is $e^{-1}$. For $w = e_1 \cdots e_m \in \Delta^+$, write $i \xRightarrow{w}_W j$ if there exist $i_0, \dots, i_m \in [n]$ with $i_0 = i$, $i_m = j$, and $i_{k-1} \xrightarrow{e_k}_W i_k$ for all $k \in [m]$; write $i \xhookrightarrow{w}_W j$ if moreover $i_0, \dots, i_{m-1}$ are pairwise distinct and $i_m \notin \{i_1, \dots, i_{m-1}\}$.

---

## 2. Orthogonal-Arch Embedding and Full Simple-Cycle Aperiodicity

Bollig's Proposition `prop:infinite` (`final.tex`, L2262) states that if $w \in \Delta^+$ is circular then $w^k$ is not circular for any $k \ge 2$ (noting in a footnote that circularity of $w$ is unnecessary). We need this stronger statement for **arbitrary** $w \in \Delta^+$, and we give a short, completely self-contained elementary plane-geometry proof.

**Lemma 1 (Simple-cycle aperiodicity over two stacks).** *Let $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$, let $w \in \Delta^+$, and let $k \ge 1$. If $i \xhookrightarrow{w^k}_W i$ for some $i \in [n]$, then $k = 1$.*

*Proof.* Write $w = e_1 \cdots e_D$ ($D \ge 1$) and $L := kD$. Suppose for contradiction that $k \ge 2$, and let $z_0, z_1, \dots, z_{L-1} \in [n]$ be the pairwise distinct vertices witnessing $z_0 \xhookrightarrow{w^k}_W z_0$ (with indices taken modulo $L$, so $z_m \xrightarrow{e_{(m \bmod D)+1}}_W z_{m+1}$ for all $m \in \mathbb{Z}/L\mathbb{Z}$).

First, we cannot have $L = 2$: if $L = 2$ and $k \ge 2$, then $k = 2$ and $D = 1$, so $z_0 \xrightarrow{e_1}_W z_1 \xrightarrow{e_1}_W z_0$ with $z_0 \neq z_1$. This is impossible for $e_1 \in \{\rightarrow, \leftarrow\}$ (strict monotonicity $z_0 < z_1 < z_0$ or $z_0 > z_1 > z_0$) and for $e_1 \in \{\curvearrowright_1, \curvearrowleft_1, \curvearrowright_2, \curvearrowleft_2\}$ (since $\Sigma_c^s \cap \Sigma_r^s = \emptyset$, so domain and codomain of $e_1$ are disjoint). Thus $L \ge 3$.

Next, observe that for every $m \in \mathbb{Z}/L\mathbb{Z}$, the consecutive directions $f_m := e_{(m \bmod D) + 1}$ and $f_{m+1}$ are never mutual inverses: if $f_{m+1} = f_m^{-1}$, then $z_{m+2} = z_m$, contradicting that $z_0, \dots, z_{L-1}$ are pairwise distinct and $L \ge 3$. Likewise, all $L$ undirected edges $\{z_m, z_{m+1}\}$ ($m \in \mathbb{Z}/L\mathbb{Z}$) are pairwise distinct (if $\{z_m, z_{m+1}\} = \{z_p, z_{p+1}\}$ with $m \neq p$, distinctness of $z_0, \dots, z_{L-1}$ forces $p \equiv m+1$ and $m \equiv p+1 \pmod L$, contradicting $L \ge 3$).

Embed $W$ into $\mathbb{R}^2$ by placing each vertex $u \in [n]$ at $(u, 0)$ and representing edges as axis-aligned polygonal curves:
- each $\lessdot$-edge $(u, u+1)$ is the horizontal segment $[(u, 0), (u+1, 0)]$;
- each $\mu^1$-edge $(u, v)$ ($u < v$) is the $3$-segment upper arch $(u, 0) \to (u, v-u) \to (v, v-u) \to (v, 0)$ in $y \ge 0$;
- each $\mu^2$-edge $(u, v)$ ($u < v$) is the $3$-segment lower arch $(u, 0) \to (u, -(v-u)) \to (v, -(v-u)) \to (v, 0)$ in $y \le 0$.

No two distinct edges intersect except possibly at shared endpoints on $y = 0$: $\lessdot$-edges lie on $y = 0$; upper arches meet $y = 0$ only at their endpoints and lie in $y > 0$ elsewhere, whereas lower arches lie in $y < 0$ elsewhere (and $\Sigma_c^1 \cup \Sigma_r^1$ is disjoint from $\Sigma_c^2 \cup \Sigma_r^2$); two distinct $\mu^1$-edges $(u_1, v_1), (u_2, v_2)$ are either disjoint (disjoint $x$-intervals) or nested, say $u_1 < u_2 < v_2 < v_1$, in which case $0 < v_2 - u_2 < v_1 - u_1$ places the inner arch inside $(u_1, v_1) \times [0, v_1 - u_1)$, disjoint from the outer arch; symmetrically for $\mu^2$.

Traversing the embedded edges along $z_0 \xrightarrow{f_0} z_1 \xrightarrow{f_1} \cdots \xrightarrow{f_{L-1}} z_0$ therefore produces a **simple closed axis-aligned orthogonal curve** $P$ in $\mathbb{R}^2$. Encode the four compass headings as $\mathrm{E} = 0, \mathrm{N} = 1, \mathrm{W} = 2, \mathrm{S} = 3$ (modulo $4$). Each direction $e \in \Delta$ has fixed departing heading $h_{\mathrm{dep}}(e)$, arriving heading $h_{\mathrm{arr}}(e)$, and internal signed quarter-turn sum $\tau_{\mathrm{int}}(e)$ (counting left $90^\circ$ turns as $+1$ and right $90^\circ$ turns as $-1$):

| $e \in \Delta$ | $h_{\mathrm{dep}}(e)$ | $h_{\mathrm{arr}}(e)$ | $\tau_{\mathrm{int}}(e)$ |
|---|---|---|---|
| $\rightarrow$ | $0$ ($\mathrm{E}$) | $0$ ($\mathrm{E}$) | $0$ |
| $\leftarrow$ | $2$ ($\mathrm{W}$) | $2$ ($\mathrm{W}$) | $0$ |
| $\curvearrowright_1$ | $1$ ($\mathrm{N}$) | $3$ ($\mathrm{S}$) | $-2$ |
| $\curvearrowleft_1$ | $1$ ($\mathrm{N}$) | $3$ ($\mathrm{S}$) | $+2$ |
| $\curvearrowright_2$ | $3$ ($\mathrm{S}$) | $1$ ($\mathrm{N}$) | $+2$ |
| $\curvearrowleft_2$ | $3$ ($\mathrm{S}$) | $1$ ($\mathrm{N}$) | $-2$ |

Observe that $h_{\mathrm{dep}}(e) + \tau_{\mathrm{int}}(e) \equiv h_{\mathrm{arr}}(e) \pmod 4$ for every $e \in \Delta$. At every vertex $z_{m+1}$, we claim $h_{\mathrm{dep}}(f_{m+1}) \not\equiv h_{\mathrm{arr}}(f_m) + 2 \pmod 4$ (no $180^\circ$ U-turn):
- if $f_m = \rightarrow$ ($h_{\mathrm{arr}} = 0$), $h_{\mathrm{dep}}(f_{m+1}) = 2$ forces $f_{m+1} = \leftarrow = f_m^{-1}$, impossible; symmetrically for $f_m = \leftarrow$;
- if $f_m \in \{\curvearrowright_1, \curvearrowleft_1\}$ ($h_{\mathrm{arr}} = 3$), $h_{\mathrm{dep}}(f_{m+1}) = 1$ forces $f_{m+1} \in \{\curvearrowright_1, \curvearrowleft_1\}$; since $z_{m+1}$ lies in $\Sigma_r^1$ (if $f_m = \curvearrowright_1$) or $\Sigma_c^1$ (if $f_m = \curvearrowleft_1$) and $\Sigma_c^1 \cap \Sigma_r^1 = \emptyset$, the only stack-$1$ direction leaving $z_{m+1}$ is $f_m^{-1}$, impossible; symmetrically for $f_m \in \{\curvearrowright_2, \curvearrowleft_2\}$.

Hence at every vertex $z_{m+1}$, there is a unique corner turn $\tau_{\mathrm{cor}}(f_m, f_{m+1}) \in \{-1, 0, +1\}$ satisfying $\tau_{\mathrm{cor}}(f_m, f_{m+1}) \equiv h_{\mathrm{dep}}(f_{m+1}) - h_{\mathrm{arr}}(f_m) \pmod 4$. Merging collinear consecutive segments (all $0$-turns) yields a non-degenerate simple orthogonal polygon $P'$ in $\mathbb{R}^2$ (since $\lessdot$ alone is acyclic, $P$ contains at least one $\mu$-arch) whose $N \ge 4$ corners are all $\pm 90^\circ$. If $P'$ is oriented counterclockwise with $L_+$ left ($+1$) turns (interior angle $\pi/2$) and $L_-$ right ($-1$) turns (interior angle $3\pi/2$), the interior-angle sum of a simple $N$-gon gives
$$L_+ \cdot \frac{\pi}{2} + L_- \cdot \frac{3\pi}{2} = (L_+ + L_- - 2)\pi \implies L_+ - L_- = +4,$$
and reversing orientation for clockwise $P'$ gives $L_+ - L_- = -4$. On the other hand, letting
$$T(w) := \sum_{t=1}^{D} \Bigl(\tau_{\mathrm{int}}(e_t) + \tau_{\mathrm{cor}}(e_t, e_{(t \bmod D)+1})\Bigr),$$
we have $T(w) \equiv \sum_{t=1}^D \bigl(h_{\mathrm{dep}}(e_{(t \bmod D)+1}) - h_{\mathrm{dep}}(e_t)\bigr) = 0 \pmod 4$, so $T(w) = 4q$ for some $q \in \mathbb{Z}$. Since the total signed quarter-turn sum of $P'$ equals $k \cdot T(w)$, we obtain $4kq = \pm 4$, forcing $k = 1$, a contradiction. $\square$

---

## 3. Inductive Unambiguous Distance-$D$ Coloring Automaton

For any $D \ge 0$, our goal is an unambiguous generalized 2NWA $\mathcal{C}_D$ that accepts **every** $W \in \mathrm{NW}(\widetilde{\Sigma})$ with **exact run count $1$** and assigns each node $i \in [n]$ a color $\chi_D(i)$ from a finite color set $\Lambda_D$ forming a proper coloring of $G_W^{\le D}$ (i.e., $0 < d_W(i, j) \le D \implies \chi_D(i) \neq \chi_D(j)$).

### 3.1 Single-pattern partial-injection graphs and unique $\{0, 1, \star\}$-colorings

Fix $D \ge 1$, a finite color set $\Lambda$, and a coloring $\chi : [n] \to \Lambda$ of a nested word $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$. Define the finite set of *color-distinct closed-endpoint patterns* of length $D$:
$$\mathcal{P}_D(\Lambda) := \Bigl\{(w, \vec{c}) \in \Delta^D \times \Lambda^{D+1} \;:\; c_D = c_0,\text{ and } c_0, c_1, \dots, c_{D-1} \text{ are pairwise distinct}\Bigr\},$$
where $\vec{c} = (c_0, c_1, \dots, c_D)$. For each $(w, \vec{c}) \in \mathcal{P}_D(\Lambda)$ with $w = e_1 \cdots e_D$, define the directed graph $H_{w, \vec{c}}(W, \chi)$ on vertex set $[n]$ with a directed edge $u \to v$ iff there exist $z_0, z_1, \dots, z_D \in [n]$ such that
$$u = z_0 \xrightarrow{e_1}_W z_1 \xrightarrow{e_2}_W \cdots \xrightarrow{e_D}_W z_D = v \qquad \text{and} \qquad \chi(z_t) = c_t \quad \forall t \in \{0, 1, \dots, D\}.$$

Define the involution $\mathrm{flip} : \{0, 1, \star\} \to \{0, 1, \star\}$ by $\mathrm{flip}(0) := 1$, $\mathrm{flip}(1) := 0$, and $\mathrm{flip}(\star) := \star$.

**Lemma 2 (Structure and unique coloring of $H_{w, \vec{c}}$).** *Let $W \in \mathrm{NW}(\widetilde{\Sigma})$, $D \ge 1$, $\chi : [n] \to \Lambda$ be any coloring, and $(w, \vec{c}) \in \mathcal{P}_D(\Lambda)$. Then:*
1. *Every vertex of $H_{w, \vec{c}}(W, \chi)$ has in-degree $\le 1$ and out-degree $\le 1$, and $H_{w, \vec{c}}(W, \chi)$ has **no** directed cycle of length $k \ge 2$. Hence every connected component of $H_{w, \vec{c}}(W, \chi)$ is either a finite directed path (with a unique source of in-degree $0$) or a $1$-cycle (self-loop $u \to u$).*
2. *There exists a **unique** function $b_{w, \vec{c}} : [n] \to \{0, 1, \star\}$ satisfying, for every $v \in [n]$:*
   $$b_{w, \vec{c}}(v) = \begin{cases} 0 & \text{if } v \text{ has in-degree } 0 \text{ in } H_{w, \vec{c}}(W, \chi), \\ \mathrm{flip}\bigl(b_{w, \vec{c}}(u)\bigr) & \text{if } u \to v \text{ in } H_{w, \vec{c}}(W, \chi). \end{cases} \tag{$\dagger$}$$
3. *For every directed edge $u \to v$ in $H_{w, \vec{c}}(W, \chi)$ with $u \neq v$, we have $b_{w, \vec{c}}(u) \neq b_{w, \vec{c}}(v)$.*

*Proof.* (1) Since every $e_t \in \Delta$ is a partial injection on $[n]$, the composition $w$ is a partial injection on $[n]$, so every vertex in $H_{w, \vec{c}}(W, \chi)$ has in-degree $\le 1$ and out-degree $\le 1$. Because $[n]$ is finite, every connected component is either a finite directed path or a finite directed cycle.

Suppose for contradiction that $H_{w, \vec{c}}(W, \chi)$ contains a directed cycle $u_0 \to u_1 \to \cdots \to u_{k-1} \to u_0$ of length $k \ge 2$ (with $u_0, \dots, u_{k-1}$ pairwise distinct). For each $a \in \mathbb{Z}/k\mathbb{Z}$, let $u_a = z^{(a)}_0 \xrightarrow{e_1}_W z^{(a)}_1 \xrightarrow{e_2}_W \cdots \xrightarrow{e_D}_W z^{(a)}_D = u_{a+1}$ be the witnessing path in $W$. Consider the $kD$ vertices $z^{(a)}_t$ for $(a, t) \in (\mathbb{Z}/k\mathbb{Z}) \times \{0, \dots, D-1\}$. If $z^{(a)}_t = z^{(b)}_s$, then
$$c_t = \chi(z^{(a)}_t) = \chi(z^{(b)}_s) = c_s.$$
Because $c_0, \dots, c_{D-1}$ are pairwise distinct by definition of $\mathcal{P}_D(\Lambda)$, this forces $t = s$. Applying the partial injections $e_t^{-1}, e_{t-1}^{-1}, \dots, e_1^{-1}$ to $z^{(a)}_t = z^{(b)}_t$ yields $u_a = z^{(a)}_0 = z^{(b)}_0 = u_b$, whence $a = b$. Thus all $kD$ vertices $z^{(a)}_t$ are pairwise distinct, so $u_0 \xhookrightarrow{w^k}_W u_0$ with $k \ge 2$, contradicting Lemma 1.

(2)–(3) On each finite directed path component $u_0 \to u_1 \to \cdots \to u_L$ ($L \ge 0$), $u_0$ has in-degree $0$, so $(\dagger)$ uniquely forces $b_{w, \vec{c}}(u_j) = j \bmod 2 \in \{0, 1\}$ for all $0 \le j \le L$, which separates $u_j$ and $u_{j+1}$ for every edge $u_j \to u_{j+1}$ ($u_j \neq u_{j+1}$). On each $1$-cycle component $u \to u$, $u$ has in-degree $1$, so $(\dagger)$ reduces to $b_{w, \vec{c}}(u) = \mathrm{flip}(b_{w, \vec{c}}(u))$, whose unique solution in $\{0, 1, \star\}$ is $b_{w, \vec{c}}(u) = \star$. $\square$

### 3.2 Local single-step transport equations and construction of $\mathcal{C}_D$

To verify $(\dagger)$ inside a generalized 2NWA without already having a sphere automaton, we introduce auxiliary transport registers $V_0, V_1, \dots, V_D : [n] \to \{0, 1, \star, \bot\}$ (for a fixed $(w, \vec{c}) \in \mathcal{P}_D(\Lambda)$ with $w = e_1 \cdots e_D$). Given $W, \chi$, and any $b : [n] \to \{0, 1, \star\}$, define $V_0, \dots, V_D$ recursively by:
$$V_0(i) := \begin{cases} b(i) & \text{if } \chi(i) = c_0, \\ \bot & \text{otherwise,} \end{cases} \qquad V_t(i) := \begin{cases} V_{t-1}(j) & \text{if } \chi(i) = c_t \text{ and } \exists j \in [n] \text{ with } j \xrightarrow{e_t}_W i, \\ \bot & \text{otherwise} \end{cases} \quad (1 \le t \le D). \tag{$\ddagger$}$$
By immediate induction on $t \in \{0, \dots, D\}$, for every $i \in [n]$, $V_t(i) \neq \bot$ iff there exists a (necessarily unique) path $z_0 \xrightarrow{e_1}_W \cdots \xrightarrow{e_t}_W z_t = i$ with $\chi(z_s) = c_s$ for all $0 \le s \le t$, in which case $V_t(i) = b(z_0)$. In particular, at $t = D$:
- $V_D(i) = \bot$ iff $i$ has in-degree $0$ in $H_{w, \vec{c}}(W, \chi)$;
- $V_D(i) \in \{0, 1, \star\}$ iff $u \to i$ in $H_{w, \vec{c}}(W, \chi)$ for a unique $u$, in which case $V_D(i) = b(u)$.

Hence $(\dagger)$ is equivalent to the purely **node-local** equation
$$b(i) = \begin{cases} 0 & \text{if } V_D(i) = \bot, \\ \mathrm{flip}(V_D(i)) & \text{if } V_D(i) \neq \bot. \end{cases} \tag{$\dagger'$}$$

**Theorem 1 (Inductive unambiguous distance-$D$ coloring automaton).** *For every $D \ge 0$, one can effectively construct a finite color set $\Lambda_D$, a generalized 2NWA $\mathcal{C}_D = (Q^{(D)}, \delta^{(D)}, \{q_{\mathrm{init}}^{(D)}\}, F^{(D)}, C^{(D)})$ over $\widetilde{\Sigma}$ with single initial state $q_{\mathrm{init}}^{(D)}$, and a readout map $\chi_D : Q^{(D)} \setminus \{q_{\mathrm{init}}^{(D)}\} \to \Lambda_D$ such that:*
1. *For every $W \in \mathrm{NW}(\widetilde{\Sigma})$, $\mathcal{C}_D$ has **exactly one** accepting run $\rho_W^{(D)}$ on $W$ (and $q_{\mathrm{init}}^{(D)}$ never occurs in $\rho_W^{(D)}$).*
2. *The induced coloring $i \mapsto \chi_D(\rho_W^{(D)}(i))$ is a proper coloring of $G_W^{\le D}$.*
3. *Each non-initial state $q \in Q^{(D)} \setminus \{q_{\mathrm{init}}^{(D)}\}$ carries components $q.a \in \Sigma$ and $q.m \in \{0, 1\}$ such that $q \in C^{(D)} \iff q.m = 1$, and on the unique accepting run $\rho_W^{(D)}$ we have $\rho_W^{(D)}(i).a = \lambda(i)$ and $\rho_W^{(D)}(i).m = \mathbf{1}[i \in \operatorname{dom}(\mu)]$ for all $i \in [n]$.*

*Proof.* By induction on $D \ge 0$.

**Base case ($D = 0$).** Set $\Lambda_0 := \{0\}$, $Q^{(0)} := \{q_{\mathrm{init}}^{(0)}\} \cup \{(a, m) \in \Sigma \times \{0, 1\} : m = 1 \implies a \in \Sigma_c\}$, $C^{(0)} := \{(a, 1) : a \in \Sigma_c\}$, $F^{(0)} := \{(a, 0) : a \in \Sigma\}$, and $\chi_0(a, m) := 0$. Define
- $\delta_1^{(0)} := \{(q, a', (a', m')) : q \in Q^{(0)},\, (a', m') \in Q^{(0)} \setminus \{q_{\mathrm{init}}^{(0)}\}\}$,
- $\delta_2^{(0)} := \{((a_c, 1), q_p, a', (a', 0)) : q_p \in Q^{(0)} \setminus \{q_{\mathrm{init}}^{(0)}\},\, \exists s \in \{1, 2\} \text{ with } a_c \in \Sigma_c^s \land a' \in \Sigma_r^s\}$.

Let $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$. Setting $\rho_W^{(0)}(i) := (\lambda(i), \mathbf{1}[i \in \operatorname{dom}(\mu)])$ clearly yields an accepting run (note $n \notin \operatorname{dom}(\mu)$, so $\rho_W^{(0)}(n) \in F^{(0)}$). Conversely, in any accepting run $\rho$ of $\mathcal{C}_0$ on $W$: $\rho(i) \neq q_{\mathrm{init}}^{(0)}$ and $\rho(i).a = \lambda(i)$ for all $i \in [n]$; if $i \in \operatorname{dom}(\mu)$, then at $j = \mu(i)$ a $\delta_2^{(0)}$-transition fires with call state $\rho(i)$, forcing $\rho(i).m = 1$; if $i \notin \operatorname{dom}(\mu)$, then $\rho(i) \notin C^{(0)}$ by acceptance, forcing $\rho(i).m = 0$. Hence $\rho = \rho_W^{(0)}$ is unique. Condition (2) is vacuous for $D = 0$.

**Inductive step ($D - 1 \to D$, $D \ge 1$).** Assume $\mathcal{C}_{D-1}, \Lambda_{D-1}, \chi_{D-1}$ satisfy (1)–(3), and write $\mathcal{P}_D := \mathcal{P}_D(\Lambda_{D-1})$. Set $\Lambda_D := \Lambda_{D-1} \times \{0, 1, \star\}^{\mathcal{P}_D}$. Define $\mathcal{C}_D$ by attaching to each non-initial state $q \in Q^{(D-1)} \setminus \{q_{\mathrm{init}}^{(D-1)}\}$ a family of transport tuples
$$\mathbf{T} = \bigl(T_p\bigr)_{p \in \mathcal{P}_D}, \qquad T_p = (b_p, V_{p,0}, V_{p,1}, \dots, V_{p,D}) \in \{0, 1, \star\} \times \{0, 1, \star, \bot\}^{D+1}.$$
Explicitly:
- $Q^{(D)} := \{q_{\mathrm{init}}^{(D)}\} \cup \{(q, \mathbf{T}) : q \in Q^{(D-1)} \setminus \{q_{\mathrm{init}}^{(D-1)}\}, \text{ and for every } p = (w, \vec{c}) \in \mathcal{P}_D \text{ with } w = e_1 \cdots e_D, \text{ the node invariants hold}\}$, where writing $a := q.a$, $m := q.m$, $c := \chi_{D-1}(q)$, the **node invariants** for $T_p = (b, V_0, \dots, V_D)$ are:
  - **(N0)** $V_0 = b$ if $c = c_0$, else $V_0 = \bot$;
  - **(Nb)** $b = 0$ if $V_D = \bot$, else $b = \mathrm{flip}(V_D)$;
  - **(Nc)** for all $t \in [D]$, if $c \neq c_t$ then $V_t = \bot$;
  - **(N$\curvearrowleft_1$)** for all $t \in [D]$ with $e_t = \curvearrowleft_1$, if $m = 0$ or $a \notin \Sigma_c^1$ then $V_t = \bot$;
  - **(N$\curvearrowleft_2$)** for all $t \in [D]$ with $e_t = \curvearrowleft_2$, if $m = 0$ or $a \notin \Sigma_c^2$ then $V_t = \bot$.
- $(q, \mathbf{T}).a := q.a$, $(q, \mathbf{T}).m := q.m$, $\chi_D(q, \mathbf{T}) := (\chi_{D-1}(q), (b_p)_{p \in \mathcal{P}_D})$, and $C^{(D)} := \{(q, \mathbf{T}) : q \in C^{(D-1)}\}$.
- $F^{(D)}$ consists of all $(q, \mathbf{T}) \in Q^{(D)} \setminus \{q_{\mathrm{init}}^{(D)}\}$ such that $q \in F^{(D-1)}$ and, for every $p = (e_1 \cdots e_D, \vec{c}) \in \mathcal{P}_D$ and every $t \in [D]$ with $e_t = \leftarrow$, $V_{p, t} = \bot$.
- **$\delta_1^{(D)}$-transitions:** A triple $(s_{\mathrm{prev}}, a', (q', \mathbf{T}'))$ belongs to $\delta_1^{(D)}$ iff, putting $q_{\mathrm{prev}} := q_{\mathrm{init}}^{(D-1)}$ if $s_{\mathrm{prev}} = q_{\mathrm{init}}^{(D)}$ and $q_{\mathrm{prev}} := q$ if $s_{\mathrm{prev}} = (q, \mathbf{T})$, we have $(q_{\mathrm{prev}}, a', q') \in \delta_1^{(D-1)}$ and for every $p = (e_1 \cdots e_D, \vec{c}) \in \mathcal{P}_D$ and $t \in [D]$:
  - **(T1-$\curvearrowright_1\curvearrowright_2$)** if $e_t \in \{\curvearrowright_1, \curvearrowright_2\}$, then $V'_{p, t} = \bot$;
  - **(T1-init)** if $s_{\mathrm{prev}} = q_{\mathrm{init}}^{(D)}$ and $e_t = \rightarrow$, then $V'_{p, t} = \bot$;
  - **(T1-step)** if $s_{\mathrm{prev}} = (q, \mathbf{T})$, then:
    - if $e_t = \rightarrow$, then $V'_{p, t} = V_{p, t-1}$ when $\chi_{D-1}(q') = c_t$ (and $\bot$ otherwise);
    - if $e_t = \leftarrow$, then $V_{p, t} = V'_{p, t-1}$ when $\chi_{D-1}(q) = c_t$ (and $\bot$ otherwise).
- **$\delta_2^{(D)}$-transitions:** A quadruple $((q_c, \mathbf{T}_c), (q, \mathbf{T}), a', (q', \mathbf{T}'))$ belongs to $\delta_2^{(D)}$ iff $(q_c, q, a', q') \in \delta_2^{(D-1)}$ and for every $p = (e_1 \cdots e_D, \vec{c}) \in \mathcal{P}_D$ and $t \in [D]$:
  - **(T2-step)** the same $\rightarrow$ and $\leftarrow$ equalities as **(T1-step)** hold between $(q, \mathbf{T})$ and $(q', \mathbf{T}')$;
  - **(T2-$\curvearrowright_1$)** if $e_t = \curvearrowright_1$, then $V'_{p, t} = V_{c, p, t-1}$ when $a' \in \Sigma_r^1$ and $\chi_{D-1}(q') = c_t$ (and $\bot$ otherwise);
  - **(T2-$\curvearrowright_2$)** if $e_t = \curvearrowright_2$, then $V'_{p, t} = V_{c, p, t-1}$ when $a' \in \Sigma_r^2$ and $\chi_{D-1}(q') = c_t$ (and $\bot$ otherwise);
  - **(T2-$\curvearrowleft_1$)** if $e_t = \curvearrowleft_1$ and $a' \in \Sigma_r^1$, then $V_{c, p, t} = V'_{p, t-1}$ when $\chi_{D-1}(q_c) = c_t$ (and $\bot$ otherwise);
  - **(T2-$\curvearrowleft_2$)** if $e_t = \curvearrowleft_2$ and $a' \in \Sigma_r^2$, then $V_{c, p, t} = V'_{p, t-1}$ when $\chi_{D-1}(q_c) = c_t$ (and $\bot$ otherwise).

**Verification of (1) and (3).** Fix $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$, let $\rho_{D-1} := \rho_W^{(D-1)}$ be the unique accepting run of $\mathcal{C}_{D-1}$ on $W$, and write $\chi := \chi_{D-1} \circ \rho_{D-1}$.
- *Existence:* For each $p \in \mathcal{P}_D$, let $b_p$ be the unique solution to $(\dagger)$ from Lemma 2(2) and let $V_{p, 0}, \dots, V_{p, D}$ be given by $(\ddagger)$. Direct inspection verifies that $\rho_D(i) := (\rho_{D-1}(i), ((b_p(i), V_{p,0}(i), \dots, V_{p,D}(i)))_{p \in \mathcal{P}_D})$ satisfies all node invariants, transition rules, calling-state acceptance, and final-state acceptance (including when $n = 1$).
- *Uniqueness:* Let $\rho$ be any accepting run of $\mathcal{C}_D$ on $W$. Its first projection is an accepting run of $\mathcal{C}_{D-1}$ on $W$, so by the inductive hypothesis it equals $\rho_{D-1}$ (fixing $\lambda(i)$, $m(i) = \mathbf{1}[i \in \operatorname{dom}(\mu)]$, and $\chi(i)$ at every $i \in [n]$). Fix any $p = (e_1 \cdots e_D, \vec{c}) \in \mathcal{P}_D$ and read off the functions $b(i) := \rho(i).b_p$ and $V_t(i) := \rho(i).V_{p, t}$. By **(N0)**, $V_0$ satisfies $(\ddagger)$. For every $t \in [D]$ and $i \in [n]$, checking all six cases of $e_t \in \Delta$ shows $V_t(i)$ satisfies $(\ddagger)$:
  - $e_t = \rightarrow$: enforced at $i = 1$ by **(T1-init)** and at $i \ge 2$ by **(T1-step)** / **(T2-step)**;
  - $e_t = \leftarrow$: enforced at $i = n$ by $F^{(D)}$ and at $i < n$ by **(T1-step)** / **(T2-step)**;
  - $e_t = \curvearrowright_1$: enforced at $i \notin \operatorname{dom}(\mu^{-1})$ by **(T1-$\curvearrowright_1\curvearrowright_2$)** and at $i \in \operatorname{dom}(\mu^{-1})$ by **(T2-$\curvearrowright_1$)** (note $\mu^{-1}(i) \xrightarrow{\curvearrowright_1}_W i \iff \lambda(i) \in \Sigma_r^1$); symmetrically for $e_t = \curvearrowright_2$;
  - $e_t = \curvearrowleft_1$: enforced when $i \notin \operatorname{dom}(\mu)$ (where $m(i) = 0$) or $\lambda(i) \notin \Sigma_c^1$ by **(N$\curvearrowleft_1$)**, and when $i \in \operatorname{dom}(\mu)$ and $\lambda(i) \in \Sigma_c^1$ (so $\lambda(\mu(i)) \in \Sigma_r^1$) by **(T2-$\curvearrowleft_1$)** at position $\mu(i)$; symmetrically for $e_t = \curvearrowleft_2$.
  By **(Nb)**, $b$ satisfies $(\dagger')$, hence $(\dagger)$. By Lemma 2(2), $b = b_p$ uniquely, which by $(\ddagger)$ uniquely determines $V_0, \dots, V_D$ at every $i \in [n]$. Thus $\rho = \rho_D$ is unique.

**Verification of (2) (proper coloring of $G_W^{\le D}$).** Let $u \neq v \in [n]$ satisfy $d_W(u, v) \le D$. If $d_W(u, v) \le D - 1$, then $\chi(u) \neq \chi(v)$ by the inductive hypothesis, hence $\chi_D(\rho_D(u)) \neq \chi_D(\rho_D(v))$. Suppose $d_W(u, v) = D$. If $\chi(u) \neq \chi(v)$, we are done. Otherwise $\chi(u) = \chi(v) =: c_0$. Let $u = z_0 \xrightarrow{e_1}_W z_1 \xrightarrow{e_2}_W \cdots \xrightarrow{e_D}_W z_D = v$ be a shortest path in $G_W$ from $u$ to $v$, and set $w := e_1 \cdots e_D$ and $c_t := \chi(z_t)$ ($0 \le t \le D$). For all $0 \le t < s \le D - 1$, $z_t \neq z_s$ and $d_W(z_t, z_s) = s - t \le D - 1$, so $c_t \neq c_s$ by the inductive hypothesis. Since also $c_D = \chi(v) = c_0$, we have $p := (w, \vec{c}) \in \mathcal{P}_D$, and $u \to v$ is an edge in $H_{w, \vec{c}}(W, \chi)$ with $u \neq v$. By Lemma 2(3), $b_p(u) \neq b_p(v)$, so $\chi_D(\rho_D(u)) \neq \chi_D(\rho_D(v))$. $\square$

---

## 4. Unambiguous Sphere Automaton and Proof of Bollig's Conjecture

### 4.1 Candidate spheres, rigidity, and the unambiguous sphere automaton $\mathcal{U}_r$

Fix $r \in \mathbb{N}$. Let $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ be the finite, effectively enumerable set of isomorphism types of *candidate $r$-spheres*, i.e., structures $S = (N, \lessdot_S, \mu_S, \lambda_S, \gamma)$ such that:
- $N \neq \emptyset$ is finite, $\gamma \in N$, $\lambda_S : N \to \Sigma$;
- $\lessdot_S, \mu_S \subseteq N \times N$ are irreflexive partial injections (i.e., $\lessdot_S, \lessdot_S^{-1}, \mu_S, \mu_S^{-1}$ are partial functions);
- $(x, y) \in \mu_S \implies \exists s \in \{1, 2\},\, \lambda_S(x) \in \Sigma_c^s \land \lambda_S(y) \in \Sigma_r^s$;
- every $x \in N$ has undirected graph distance $d_S(\gamma, x) \le r$ (so $|N| \le 1 + 3 \sum_{t=0}^{r-1} 2^t = 3 \cdot 2^r - 2$ when $r \ge 1$, and $|N| = 1$ when $r = 0$).

Clearly $\mathsf{Sph}_r(\widetilde{\Sigma}) \subseteq \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$.

**Lemma 3 (Rigidity of candidate spheres).** *Every $S = (N, \lessdot_S, \mu_S, \lambda_S, \gamma) \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ has trivial automorphism group (every isomorphism $\psi : S \xrightarrow{\sim} S'$ between candidate spheres is unique).*

*Proof.* Let $\psi : S \xrightarrow{\sim} S$ be an automorphism (fixing the distinguished center $\gamma$). We show $\psi(x) = x$ for all $x \in N$ by induction on $d_S(\gamma, x)$: for $d = 0$, $\psi(\gamma) = \gamma$; if $d_S(\gamma, x) = d + 1$, pick $y \in N$ with $d_S(\gamma, y) = d$ and $x$ related to $y$ by one of the four partial functions $\lessdot_S, \lessdot_S^{-1}, \mu_S, \mu_S^{-1}$. By the inductive hypothesis $\psi(y) = y$, and since $\psi$ preserves that partial function, $\psi(x) = x$. $\square$

Given any finite color set $\Lambda$, let $\mathcal{B}_r^{\Lambda} = (Q_{\mathcal{B}}, \delta_{\mathcal{B}}, \{\emptyset\}, F_{\mathcal{B}}, C_{\mathcal{B}})$ denote Bollig's sphere automaton (`final.tex`, §4.2.1, L1895–L1982) defined over extended candidate spheres $E = (S, \alpha, \operatorname{col})$ with $\operatorname{core}(E) := S \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$, active node $\alpha \in N_S$, and color $\operatorname{col} \in \Lambda$ (keeping Bollig's state invariants (a)–(c), transition rules (1)–(7) for $\delta_1$ and (2)–(7), (3')–(7') for $\delta_2$, calling states $C_{\mathcal{B}}$, and final states $F_{\mathcal{B}}$ verbatim).

**Theorem 2 (Unambiguous sphere automaton).** *For every $r \in \mathbb{N}$, one can effectively construct a generalized 2NWA $\mathcal{U}_r = (Q_{\mathcal{U}}, \delta_{\mathcal{U}}, \{q_{\mathrm{init}}^{\mathcal{U}}\}, F_{\mathcal{U}}, C_{\mathcal{U}})$ over $\widetilde{\Sigma}$ and a mapping $\eta : Q_{\mathcal{U}} \setminus \{q_{\mathrm{init}}^{\mathcal{U}}\} \to \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ such that:*
1. *For every $W \in \mathrm{NW}(\widetilde{\Sigma})$, $\mathcal{U}_r$ has **exactly one** accepting run $\rho_W$ on $W$ (with $q_{\mathrm{init}}^{\mathcal{U}}$ never occurring in $\rho_W$).*
2. *For every $i \in [n]$, $\eta(\rho_W(i)) \cong \mathrm{Sph}_{r}(W, i)$.*

*Proof.* Set $D := 2r + 1$, let $\mathcal{C}_D, \Lambda_D, \chi_D$ be given by Theorem 1, and let $\mathcal{B}_r^{\Lambda_D}$ be Bollig's sphere automaton with color set $\Lambda := \Lambda_D$. Define $\mathcal{U}_r$ as the coupled product of $\mathcal{C}_D$ and $\mathcal{B}_r^{\Lambda}$:
- $q_{\mathrm{init}}^{\mathcal{U}} := (q_{\mathrm{init}}^{(D)}, \emptyset)$;
- non-initial states are pairs $(q, \mathcal{E}) \in (Q^{(D)} \setminus \{q_{\mathrm{init}}^{(D)}\}) \times (Q_{\mathcal{B}} \setminus \{\emptyset\})$ satisfying:
  - **(K1)** $\operatorname{lab}(\mathcal{E}) = q.a$;
  - **(K2)** the unique centered extended sphere $E_{\mathrm{cen}} = (S, \gamma, \gamma, \operatorname{col}) \in \mathcal{E}$ (guaranteed by Bollig's state invariant (a)) satisfies $\operatorname{col} = \chi_D(q)$;
  - **(K3)** if $\mathcal{E} \in C_{\mathcal{B}}$, then $q.m = 1$;
- $C_{\mathcal{U}} := \{(q, \mathcal{E}) : q \in C^{(D)}\}$ (i.e., $q.m = 1$), $F_{\mathcal{U}} := \{(q, \mathcal{E}) : q \in F^{(D)} \land \mathcal{E} \in F_{\mathcal{B}}\}$;
- $\delta_1^{\mathcal{U}}$ and $\delta_2^{\mathcal{U}}$ are the componentwise transitions of $\mathcal{C}_D$ and $\mathcal{B}_r^{\Lambda}$;
- $\eta(q, \mathcal{E}) := \operatorname{core}(\mathcal{E})$.

Fix any $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$, let $\rho_{\mathrm{col}} := \rho_W^{(D)}$ be the unique accepting run of $\mathcal{C}_D$ on $W$, and set $\chi(i) := \chi_D(\rho_{\mathrm{col}}(i))$.

*Existence.* Because $\chi : [n] \to \Lambda_D$ is a proper coloring of $G_W^{\le 2r+1}$ (Theorem 1(2)), whenever $i_1 \neq i_2 \in [n]$ satisfy $d_W(i_1, i_2) \le 2r + 1$ (in particular whenever $i_1, i_2$ have an $r$-overlap in $W$), we have $\chi(i_1) \neq \chi(i_2)$. Hence the construction in Bollig (`final.tex`, §4.2.2, L2018–L2206) applies verbatim to $\chi$: setting
$$\rho_{\mathrm{sph}}(j) := \Bigl\{\bigl[(\mathrm{Sph}_{r}(W, i), j, \chi(i))\bigr]_\cong \;:\; i \in [n],\; d_W(i, j) \le r\Bigr\} \qquad (j \in [n])$$
yields an accepting run $\rho_{\mathrm{sph}}$ of $\mathcal{B}_r^{\Lambda}$ on $W$. For every $j \in [n]$, $\operatorname{lab}(\rho_{\mathrm{sph}}(j)) = \lambda(j) = \rho_{\mathrm{col}}(j).a$ (giving **(K1)**), the unique centered element of $\rho_{\mathrm{sph}}(j)$ is $[(\mathrm{Sph}_{r}(W, j), j, \chi(j))]_\cong$ with color $\chi(j) = \chi_D(\rho_{\mathrm{col}}(j))$ (giving **(K2)**), and $\rho_{\mathrm{sph}}(j) \in C_{\mathcal{B}} \implies j \in \operatorname{dom}(\mu) \implies \rho_{\mathrm{col}}(j).m = 1$ (giving **(K3)**). Thus $\rho_W := (\rho_{\mathrm{col}}, \rho_{\mathrm{sph}})$ is an accepting run of $\mathcal{U}_r$ on $W$ with $\eta(\rho_W(j)) = \mathrm{Sph}_{r}(W, j)$.

*Uniqueness and exact sphere recovery.* Let $\rho = (\rho_1, \rho_2)$ be *any* accepting run of $\mathcal{U}_r$ on $W$.
1. The first projection $\rho_1$ is an accepting run of $\mathcal{C}_D$ on $W$ (since $C_{\mathcal{U}}$ and $F_{\mathcal{U}}$ project into $C^{(D)}$ and $F^{(D)}$). By Theorem 1(1), $\rho_1 = \rho_{\mathrm{col}}$.
2. By **(K3)**, $\rho_2(i) \in C_{\mathcal{B}} \implies \rho_1(i).m = 1 \implies i \in \operatorname{dom}(\mu)$; together with $F_{\mathcal{U}}$, this shows $\rho_2$ is an accepting run of $\mathcal{B}_r^{\Lambda}$ on $W$.
3. We verify that Bollig's Claims `cl:simulate`, `cl:forth`, and `cl:back` hold for $\rho_2$ over $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$:
   - *Active-node path simulation (strengthening Claim `cl:simulate`):* For *any* $j \in [n]$, *any* $E = (N, \lessdot_E, \mu_E, \lambda_E, \gamma, \alpha, \operatorname{col}) \in \rho_2(j)$, and *any* specified directed step sequence $\alpha = x_0 \xrightarrow{e_1}_E x_1 \xrightarrow{e_2}_E \cdots \xrightarrow{e_d}_E x_d$ in $E$ ($d \ge 0$, $e_t \in \Delta$), induction on $d$ using $F_{\mathcal{B}}$, $C_{\mathcal{B}}$, and rules (1), (6), (7), (6'), (7') produces a unique sequence $j = i_0, i_1, \dots, i_d \in [n]$ such that $E[x_t] \in \rho_2(i_t)$ for all $0 \le t \le d$ and $i_{t-1} \xrightarrow{e_t}_W i_t$ for all $1 \le t \le d$.
   - *Homomorphisms $h_i$ and $h'_i$:* For each $i \in [n]$, let $E_i = (N_i, \lessdot_i, \mu_i, \lambda_i, \gamma_i, \gamma_i, \operatorname{col}_i)$ be the unique centered element of $\rho_2(i)$ (by **(K2)**, $\operatorname{col}_i = \chi(i)$). Bollig's Claim `cl:forth` constructs a homomorphism $h_i : \mathrm{Sph}_{r}(W, i) \to \operatorname{core}(E_i)$ with $E_i[h_i(j)] \in \rho_2(j)$ whenever $d_W(i, j) \le r$. Bollig's Claim `cl:back` constructs $h'_i : \operatorname{core}(E_i) \to \mathrm{Sph}_{r}(W, i)$ with $E_i[x] \in \rho_2(h'_i(x))$ whenever $d_{E_i}(\gamma_i, x) \le r$; crucially, at the only point where Bollig invokes Proposition `prop:infinite` (`final.tex`, Case 1 of Claim `cl:back`, L2733–L2736), the cycle $i_\ell \xhookrightarrow{w^k}_W i_\ell$ takes place in the actual nested word $W$, so **Lemma 1** forces $k = 1$ for *every* $w \in \Delta^+$ regardless of whether $\operatorname{core}(E_i) \in \mathsf{Sph}_r(\widetilde{\Sigma})$ (and if two nodes $x, y$ in $E_i$ share both a $\lessdot_i$-edge and a $\mu_i$-edge, applying the cycle argument once for each edge type establishes preservation of both). Consequently $h_i : \mathrm{Sph}_{r}(W, i) \xrightarrow{\sim} \operatorname{core}(E_i)$ is an isomorphism (with inverse $h'_i$) satisfying $E_i[h_i(j)] \in \rho_2(j)$ for every $j \in [n]$ with $d_W(i, j) \le r$.
4. *Zero phantom spheres ($\rho_2(j) = \rho_{\mathrm{sph}}(j)$ for all $j \in [n]$):*
   - For `⊇`: for every $i \in [n]$ with $d_W(i, j) \le r$, $E_i[h_i(j)] \in \rho_2(j)$; since $h_i$ is an isomorphism sending $i \mapsto \gamma_i$, $j \mapsto h_i(j)$ and $\operatorname{col}_i = \chi(i)$, we have $E_i[h_i(j)] = [(\mathrm{Sph}_{r}(W, i), j, \chi(i))]_\cong$.
   - For `⊆`: let $E = (N, \lessdot_E, \mu_E, \lambda_E, \gamma, \alpha, \operatorname{col}) \in \rho_2(j)$. Since $d_E(\alpha, \gamma) \le r$, pick a shortest directed step sequence $\alpha = x_0 \xrightarrow{e_1}_E \cdots \xrightarrow{e_d}_E x_d = \gamma$ ($0 \le d \le r$, $e_t \in \Delta$). By active-node path simulation above, there is a path $j = i_0, \dots, i_d =: i$ in $W$ with $E[\gamma] = E[x_d] \in \rho_2(i)$ and $d_W(i, j) \le d \le r$. By Bollig's state invariant (a) at $\rho_2(i)$, $E[\gamma] = E_i$, so $\operatorname{core}(E) = \operatorname{core}(E_i)$ and $\operatorname{col}(E) = \operatorname{col}_i = \chi(i)$. Meanwhile, $E_i[h_i(j)] \in \rho_2(j)$ also has $\operatorname{core}(E_i[h_i(j)]) = \operatorname{core}(E_i)$ and $\operatorname{col}(E_i[h_i(j)]) = \operatorname{col}_i$. By Lemma 3 (rigidity of $\operatorname{core}(E_i)$), identifying $\operatorname{core}(E)$ with $\operatorname{core}(E_i)$ via the unique isomorphism, Bollig's state invariant (c) at $\rho_2(j)$ forces $\alpha = h_i(j)$, hence $E = E_i[h_i(j)] = [(\mathrm{Sph}_{r}(W, i), j, \chi(i))]_\cong \in \rho_{\mathrm{sph}}(j)$.

Therefore $\rho_2 = \rho_{\mathrm{sph}}$, so $\rho = \rho_W$ is the **unique** accepting run of $\mathcal{U}_r$ on $W$. $\square$

### 4.2 Main Theorem: Unambiguous 2VPAs for All $\mathrm{FO}(\tau_{\widetilde{\Sigma}})$-Definable Languages

**Theorem 3 (Resolution of Bollig's Conjecture).** *For every 2-stack call-return alphabet $\widetilde{\Sigma}$ and every first-order sentence $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$, one can effectively construct an unambiguous 2VPA $\mathcal{A}_\phi$ over $\widetilde{\Sigma}$ such that $\mathcal{L}(\mathcal{A}_\phi) = \mathcal{L}(\phi)$.*

*Proof.* By Hanf's Theorem (Hanf 1965; Bollig `thm:hanf`, `final.tex` L1182–L1192), from $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ we can effectively compute a positive Boolean combination $\psi$ of threshold sentences $\exists^{=t} x\,\theta(x)$ and $\exists^{>t} x\,\theta(x)$, where each $\theta(x) \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ is local of some locality radius $r_\theta \in \mathbb{N}$ and each $t \in \mathbb{N}$. Let $r := \max\{r_\theta : \theta \text{ occurs in } \psi\}$ (or $0$ if none) and $T := \max\{t : t \text{ occurs in } \psi\}$ (or $0$ if none).

For every local formula $\theta(x)$ of radius $r_\theta \le r$, every $W \in \mathrm{NW}(\widetilde{\Sigma})$, and every $i \in [n]$, structural induction on $\theta$ shows $W \models \theta[i] \iff \mathrm{Sph}_{r}(W, i) \models \theta[\gamma]$. Setting $\mathcal{S}_\theta := \{S \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma}) : S \models \theta[\gamma]\}$ (effectively computable since each $S$ is finite), we obtain for every $W \in \mathrm{NW}(\widetilde{\Sigma})$:
$$\min\Bigl(|\{i \in [n] : W \models \theta[i]\}|,\; T + 1\Bigr) = \min\Biggl(\sum_{S \in \mathcal{S}_\theta} \min(|W|_S, T + 1),\; T + 1\Biggr).$$
Hence the truth of $W \models \psi$ (equivalently $W \models \phi$) is a computable Boolean function $\mathrm{Eval}_\psi(\vec{v}(W))$ of the truncated sphere-count vector
$$\vec{v}(W) := \bigl(\min(|W|_S, T + 1)\bigr)_{S \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})} \in \{0, 1, \dots, T + 1\}^{\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})} =: \mathcal{V}.$$

Let $\mathcal{U}_r = (Q_{\mathcal{U}}, \delta_{\mathcal{U}}, \{q_{\mathrm{init}}^{\mathcal{U}}\}, F_{\mathcal{U}}, C_{\mathcal{U}})$ and $\eta$ be the unambiguous sphere automaton from Theorem 2. Define the generalized 2NWA $\mathcal{U}_\phi = (Q_\phi, \delta_\phi, \{q_{\mathrm{init}}^\phi\}, F_\phi, C_\phi)$ by attaching a deterministic counter $\vec{v} \in \mathcal{V}$:
- $Q_\phi := Q_{\mathcal{U}} \times \mathcal{V}$, single initial state $q_{\mathrm{init}}^\phi := (q_{\mathrm{init}}^{\mathcal{U}}, \vec{0})$;
- $C_\phi := C_{\mathcal{U}} \times \mathcal{V}$, and $F_\phi := \{(q, \vec{v}) \in F_{\mathcal{U}} \times \mathcal{V} : \mathrm{Eval}_\psi(\vec{v}) = \mathrm{true}\}$;
- $((q, \vec{v}), a, (q', \vec{v}')) \in \delta_1^\phi \iff (q, a, q') \in \delta_1^{\mathcal{U}}$ and $\vec{v}' = \mathrm{inc}_{T+1}(\vec{v}, \eta(q'))$ (incrementing coordinate $\eta(q')$ by $1$, capped at $T+1$);
- $((q_c, \vec{v}_c), (q, \vec{v}), a, (q', \vec{v}')) \in \delta_2^\phi \iff (q_c, q, a, q') \in \delta_2^{\mathcal{U}}$ and $\vec{v}' = \mathrm{inc}_{T+1}(\vec{v}, \eta(q'))$.

For every $W = ([n], \lessdot, \mu, \lambda) \in \mathrm{NW}(\widetilde{\Sigma})$, any accepting run $(\rho_1, \rho_v)$ of $\mathcal{U}_\phi$ projects to an accepting run $\rho_1$ of $\mathcal{U}_r$, so $\rho_1 = \rho_W$ is unique by Theorem 2(1). Since $\rho_v(0) = \vec{0}$ and $\rho_v(i) = \mathrm{inc}_{T+1}(\rho_v(i-1), \eta(\rho_W(i)))$ deterministically for each $i \in [n]$, $\rho_v$ is uniquely determined and ends at $\rho_v(n) = \vec{v}(W)$ by Theorem 2(2). Thus $\mathcal{U}_\phi$ has **exactly one** accepting run on $W$ if $W \models \phi$, and **zero** accepting runs if $W \not\models \phi$.

Finally, convert $\mathcal{U}_\phi$ into an unambiguous 2VPA in two run-bijection steps:
1. **Eliminating calling states (Bollig Lemma `lem:generalized`, `final.tex` L874–L962):** Construct the 2NWA $\mathcal{U}'_\phi = (Q', \delta', \{q_{\mathrm{init}}'\}, F', \emptyset)$ with $Q' = Q_\phi \times \{0, 1, 2\}^{\{1, 2\}}$, single initial state $q_{\mathrm{init}}' = (q_{\mathrm{init}}^\phi, (0, 0))$, and $F' = F_\phi \times \{(0, 0)\}$. As Bollig explicitly notes (`final.tex` L931–L932), the flag component $\widehat{\rho}(i)[s] \in \{0, 1, 2\}$ is updated **deterministically** from $\widehat{\rho}(i-1)[s]$, $\widehat{\rho}(\mu^{-1}(i))[s]$ (when $i \in \operatorname{dom}(\mu^{-1})$), $\lambda(i)$, and $\rho(i)$ (starting from $(0, 0)$). Hence $(\rho, \widehat{\rho}) \mapsto \rho$ is an exact bijection between accepting runs of $\mathcal{U}'_\phi$ on $W$ and accepting runs of $\mathcal{U}_\phi$ on $W$. Thus $\mathcal{U}'_\phi$ is an unambiguous 2NWA with $|Q_I'| = 1$ and $\mathcal{L}(\mathcal{U}'_\phi) = \mathcal{L}(\phi)$.
2. **Converting 2NWA to 2VPA (Bollig Lemma `lem:PAWA`, `final.tex` L1032–L1075; converse L1058–L1075):** Construct the 2VPA $\mathcal{A}_\phi = (Q', Q' \uplus \{\bot\}, \delta_{\mathcal{A}}, \{q_{\mathrm{init}}'\}, F')$ with:
   - $\delta_c = \{(q, a, q', q') : (q, a, q') \in \delta_1',\, a \in \Sigma_c\}$,
   - $\delta_{\mathrm{int}} = \{(q, a, q') \in \delta_1' : a \in \Sigma_{\mathrm{int}}\}$,
   - $\delta_r = \{(q, a, \bot, q') : (q, a, q') \in \delta_1',\, a \in \Sigma_r\} \cup \{(q, a, p, q') : (p, q, a, q') \in \delta_2'\}$.
   On any string $w = a_1 \cdots a_n \in \Sigma^+$ with $W = \mathrm{nested}(w)$, every run $(q_0, \sigma_0^1, \sigma_0^2)\cdots(q_n, \sigma_n^1, \sigma_n^2)$ of $\mathcal{A}_\phi$ has $q_0 = q_{\mathrm{init}}'$ uniquely (since $|Q_I'| = 1$), pushes $q_i$ uniquely onto stack $s$ on calls $a_i \in \Sigma_c^s$, leaves stacks unchanged on internals, and by induction on $i$ sees top-of-stack $\bot$ on $a_i \in \Sigma_r^s$ iff $i \notin \operatorname{dom}(\mu^{-1})$ and $q_{\mu^{-1}(i)}$ iff $i \in \operatorname{dom}(\mu^{-1})$. Thus the projection $(q_0, \sigma_0^1, \sigma_0^2)\cdots(q_n, \sigma_n^1, \sigma_n^2) \mapsto (i \mapsto q_i)$ is an exact bijection between accepting runs of $\mathcal{A}_\phi$ on $w$ and accepting runs of $\mathcal{U}'_\phi$ on $W$. Therefore $\mathcal{A}_\phi$ is an **unambiguous 2VPA** recognizing $\mathcal{L}(\phi)$. $\square$

*Remark (Scope note on infinite nested words).* Bollig's conjecture is stated for finite nested words ($\mathrm{FO}(\tau_{\widetilde{\Sigma}})$ and 2VPAs, referring to $\mathcal{B}_r$). In the infinite setting ($\mathrm{NW}^\omega(\widetilde{\Sigma})$, $\mathrm{FO}^\infty(\tau_{\widetilde{\Sigma}})$, and Büchi 2VPAs), a connected component of $H_{w, \vec{c}}(W, \chi)$ may be a bi-infinite or left-infinite directed path without a source of in-degree $0$, on which $(\dagger)$ admits three solutions (all $\star$, or two $0/1$ alternations). Extending unambiguous sphere coloring to $\mathrm{NW}^\omega(\widetilde{\Sigma})$ therefore remains an interesting separate problem.

---

## 5. Exact Mechanical & Exhaustive Verification (`verify.py`)

We wrote a standalone, stdlib-only, zero-float verifier `targets/bollig-lmcs4-4-16-unambig-2vpa/verify.py` (run with `.venv/bin/python -B -W error -u`) which exits `0` (`ALL_CHECKS_PASSED`) in `< 4s`:
- **Suite 0:** AST self-audit confirming zero floats, zero complex literals, zero `ast.Div`, stdlib-only imports.
- **Suite 1 (Lemma 1):** Verifies orthogonal-arch disjointness on Bollig's `fig:exaNW`, `fig:distinct`, `fig:encoding` ($\Phi(G(3,4))$), and 40 random 5-letter nested words; exhaustively checks all $36$ direction pairs ($18$ valid non-reversing pairs all have corner turns in $\{-1, 0, +1\}$); verifies signed quarter-turn sum $\in \{-4, +4\}$ and primitivity across `422` enumerated simple cycles.
- **Suite 2 (Lemma 2 & Theorem 1):** Verifies the exact inductive coloring $\chi_D$ (`0` cycles of length $\ge 2$, $100\%$ proper coloring of $G_W^{\le D}$) for $D = 1, 2, 3$ across `5,775` nested words (all words of lengths $1..6$ over $\{a, \overline{a}, b, \overline{b}\}$, Bollig's figures/grids, and 300 random 5-letter words up to length 26) and for $D = 1..5$ across `95` longer/tricky nested words (`102,894` $1$-cycles exercised).
- **Suite 3 (Literal $\mathcal{L}_{w, \vec{c}} \to$ 2NWA $\to$ 2VPA run counting):** Constructs the literal generalized 2NWA $\mathcal{L}_{w, \vec{c}}$, applies the literal flag construction (`lem:generalized`) and stack construction (`lem:PAWA`), and runs an exact exhaustive 2VPA accepting-run counter verifying **exactly 1 accepting 2VPA run** and exact agreement with $b_{w, \vec{c}}$ on:
  - $D = 2$ enriched non-letter-determined coloring (`86` words, `|Q_2vpa| = 513`);
  - $D = 4$ 4-cycle pattern $w = \curvearrowright_1 \rightarrow \curvearrowleft_2 \leftarrow$ (`1,617` words including all strings of lengths $1..5$, all balanced $(ab)^3 z$ and $(ab)^4 z$, Bollig's figures/grids; `|Q_gen| = 22`, `|Q_2vpa| = 198`; `69` star-containing words and `72` nontrivial-path words).
- **Suite 4 (End-to-end FO unambiguous 2VPAs & coupled $\mathcal{B}_1$):**
  - Verifies literal unambiguous 2VPAs for four $\mathrm{FO}(\tau_{\widetilde{\Sigma}})$ properties ($\neg\phi_{\mathrm{sq}}$, $\phi_{\mathrm{sq}}$, $|W|_{\mathrm{sq}} = 1$, $|W|_{\mathrm{sq}} \ge 2$) across `1,471` words (exact run count `1` iff satisfied, `0` otherwise).
  - Verifies Bollig's $\mathcal{B}_1$ coupled with $\chi_3$ on `6` nested words (including `fig:exaNW`, `fig:distinct`, $\Phi(G(3,4))$, multi-square words), checking all state invariants (a)–(c), all transition rules (1)–(7) and (3')–(7'), calling/final states, exact sphere recovery, and zero phantom spheres.
