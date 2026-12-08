# Second pass: status of the review items after revision

Reviewed file: `paperJournalAI-Parity.tex` at commit `3917e6b` (1126 lines), against
`REVIEW-language-flow.md` (written for commit `20fcd68`). Item IDs (A1, D3.2.3, …) refer to that
document; line numbers (`L123`) refer to the current file. New items are numbered N1, N2, ….

Checks performed: full re-read; the paper compiles with no undefined references or citations (24
pages); the new rows of Tables 2 and 3 (Oink EP and PMTL) and the re-run Table 6 were checked against
every statement made about them in the text, and all of them hold.

Priority tags as before: **[M]** must fix, **[S]** should fix, **[P]** polish.

---

## 1. Overall

About two thirds of the items are resolved, including 15 of the 16 errors and contradictions in Part A
(A15 is half done). The introduction now makes its argument once and in order, the conclusion is
concrete and matches Section 4, Section 5 says honestly what it does and does not do, and the paper-wide
consistency issues (spelling, player names, vertex/node, acronyms, dashes, headings, units) are
essentially gone.

What remains is concentrated in two places that were left almost untouched:

- **Section 2.2** (L313–L349), the description of the progress-measure encoding, and
- **the prose that explains the algorithms in Section 3** (L387–L392, L425–L465, L505–L511, L565,
  L698–L705, L718–L724).

These passages are now the weakest in the paper, and the contrast with the revised parts is noticeable.
There are also three typos (two of them new), and the edits have introduced one real contradiction (N4)
and a few smaller frictions.

---

## 2. Addressed well

- **Errors (Part A).** Memory limit is 16 GB throughout and the core count is stated (A1); Φ_V (A2);
  the reason clause now matches Algorithm 2 and Figure 2b (A4); unsupported forward and backward
  references removed (A5, A6); conclusion no longer claims things the body lacks (A7); orders of
  magnitude agree between Section 4.2 and the conclusion (A8); zChaff removed (A9); Section 4.2 now uses
  the default NOC-SCC configuration and says why only one perspective is used (A10); "more expensive
  propagation" (A11); the logic of the UNSAT argument is now correct (A12); the roadmap matches the
  conclusion (A13); the energy condition is defined properly, with the argument for why the cycle weight
  suffices (A14); the initial vertex and the winning-region distinction are in the setup (A16).
- **Introduction (B1, D1.x).** One line of argument, results stated once (L250), the 215-million-clause
  example anchors the scalability claim, the orphan paragraph is merged, the roadmap has section
  numbers. The new paragraph at L199 reads well.
- **The story of Section 3 versus Section 4 (B2).** The naming paragraph at L422, the honest ending of
  the integer example at L653, and the sentence at L994 ("Eager filtering therefore does not repay its
  cost…") together fix the main coherence problem of the first version.
- **Section 5 (B3).** The opening is calibrated, 5.1 explains why plays are needed when the strategy is
  already available, the constraints are one parallel list, and the caveat on the energy encoding is
  stated before the constraint.
- **Section 4 structure (B5).** Timing methodology moved to the setup, a roadmap sentence at L839, the
  CP/SMT comparison moved next to 4.1, each subsection opens with a sentence, Figure 6 is in its own
  section, and there is a summary.
- **Section 2.1.** The new definition of plays (L307) and the single statement of the conventions at
  L293 work well.
- **Consistency (Part C).** C1–C9, C12–C14, C16–C18 are done. No American spellings, no stray dashes,
  one definition per acronym, consistent propagator names in text and tables.

---

## 3. Still open: must fix

- [ ] **D3.2.3 [M] L454–455.** "It runs in partial assginments." The typo and the stranded sentence are
  still there.
- [ ] **D3.1.4 [M] L387–392.** The definition of C_NOC is unchanged: "…then the function [display] is
  used to validate that the parity of the maximum priority value on that cycle must differ from the p̄
  value", with a paragraph break after the display. This is the central definition of the paper.
- [ ] **D3.1.2 [M] L366.** Definition 1 still does not say what 𝒱_v and ℰ_e mean.
- [ ] **D3.1.5 [S→M] L392.** "generalises to any arbitrary pair of players"; "This ensures that player p
  is guaranteed to win if, after ruling out all possible winning strategies for p̄, the CSP remains
  satisfiable with p as the winner."
- [ ] **D3.2.5 [M] L465.** The complexity argument for NOC-SCC is unchanged ("once per recursive level,
  ensuring that the total number of Tarjan calls remains linear").
- [ ] **D3.3.2 [M] L505.** "…to allow the exploration of at most one unassigned edge controlled by the
  parameter *defined* (i.e., the else case in line 8), in order to proactively eliminate potential
  cycles before they become committed."
- [ ] **A15 / D3.3.5 [M] L511.** Half done: the "in practice… bounded" sentence is fixed. The paragraph
  still lacks "of" in "The complexity \nocdfs", still says each call does a constant number of
  operations, and now states the exponential worst case three times. See also N4.
- [ ] **D3.5.1 [M] L565.** The second half is rewritten and correct. The first half is unchanged: "As
  our experiments will demonstrate, solver performance is heavily dependent on the game's underlying
  structure… This problem duality allows us to transform and simplify the solution. By exploiting this,
  we can avoid a worst-case scenario…". The paragraph still precedes the example it now refers to twice
  ("In the example below"). See N15.
- [ ] **D3.6.6 [M] L700.** "…based on its owner where for vertices controlled by p…" (run-on) and "it
  invalidates the whole outgoing successor vertex" (not understandable) are unchanged; "illegal opponent
  cycle".
- [ ] **D3.6.7 [M] L702–703.** Capital "For" after the colon, two sentences joined by "and", and the
  text still does not say what happens when 𝒱_v is not fixed.
- [ ] **D3.8.3 [M] L798.** The completeness proof still begins without its hypothesis ("Suppose p has a
  winning strategy from v0").
- [ ] **D2.10, D2.11 [M] L313–332.** Unchanged: "uses SMT solvers to do so"; capital after the colon
  ("A game is won…"); the imprecise observation; "proves the same but for Player □"; "lie on a winning
  path" / "is on the winning path"; "the above simple path conditions".
- [ ] **D2.14 [M] L334.** Unchanged apart from Odd(𝒜): "The fourth and final condition" after "three
  constraints"; "difficult to implement"; "corresponding to the set of all odd priorities… defined as";
  "track progress along every t ∈ Inf(π)… if the priority is odd".
- [ ] **D0.2 / B3.1 [M] Abstract, L142–144.** Partly revised. Still open:
  - "This adaptability also enables the resolution of parity games bound by additional quantitative
    constraints" now directly contradicts L1080 ("They therefore do not solve energy parity games").
  - "surpasses all existing constraint-based solvers"; "frequently matching or exceeding their
    performance" (the body supports: the only solver to solve all large instances, slower on the small
    ones).
  - "see widespread industrial application"; "We present the theoretical foundation…"; two paragraphs.
- [ ] **B6.1 [M] Conclusions.** Limitations are still absent: the winner is decided from one initial
  vertex only; NOC needs 700 MB where ZRA needs 17 MB (L1042, still without comment); NOC is four times
  slower than Oink on large model-checking instances; the universal energy formulation is open.

---

## 4. Still open: should fix and polish

**Section 2**

- [ ] **B7.1 [S]** Figure 1 is still only cited (L297), not used as an example.
- [ ] **D2.2 [S] L285.** "move a token along adjacent vertices"; "a path of states"; "to enforce a
  winning path in their favour"; first sentence repeats L170.
- [ ] **D2.4 [S] L297.** "the token travels along the graph generating a path of infinite length".
- [ ] **D2.12, D2.13 [S] L324, L332.** CNF wording; the three-clause sentence.
- [ ] **D2.3, D2.15, D2.16 [P]** L295 glosses; L337/L347 double "where"; L349 "as such".

**Section 3**

- [ ] **D3.0.1 [P] L353.** Heading still "…Using an Efficient No-Opponent-Cycle Propagator".
- [ ] **D3.0.2, D3.0.5 [S] L355, L357.** "determining satisfiability by evaluating whether…"; "aiming to
  determine, efficiently, if…".
- [ ] **D3.1.1 [P] L363.** "Thus, let…".
- [ ] **D3.1.3 [S] L387.** Still no reason given for "exactly one".
- [ ] **D3.1.6 [S] L399.** "report unsatisfiability of the problem"; "which satisfies all constraints,
  making the problem satisfiable".
- [ ] **D3.2.1, D3.2.2 [S] L425–429, L457–461.** The algorithm is still described twice; "a cycle in
  which the highest priority occurring infinitely often favours p̄"; "the maximum priorities favouring p
  are removed"; "an p̄ priority".
- [ ] **D3.2.4 [S] L463.** Why the explanation includes the path from v0.
- [ ] **D3.3.1 [S] L468.** "In addition… we also propose a complete propagator"; "checks for cycles and
  reports failure" still undersells the filtering.
- [ ] **D3.4.2, D3.4.3 [S] L515.** "memoises cycles and can quickly remove some new cycles"; Algorithm 3
  still has no line-by-line reading.
- [ ] **D3.4.5, D3.4.7 [P] L518, L561.** "the best priority"; the one-sentence recap paragraph.
- [ ] **D3.5.2 [S] L567–590.** The bullets still restate Table 1; "≈ 35.27 s"; dangling "By launching
  both queries in parallel, the winning player is determined…".
- [ ] **D3.5.3 [S] L592.** "In contrast" still has nothing to contrast with, and Oink and ZRA are still
  first named here, before L819.
- [ ] **D3.5.4 [P]** "parallel" (L563, L590, L822, L1032, L1036) and "concurrent" (L565, L998, L1092)
  are still mixed.
- [ ] **D3.6.2, D3.6.4, D3.6.5 [P]** L600 "The variable set 𝒳 defines"; L626–634 double "where"; Figure
  3 caption; "Boolean/SAT formulation", capitalised "Integer formulation" (L644).
- [ ] **B4.3 [S]** Still only NOC-DFS has an integer version described.
- [ ] **D3.7.1–D3.7.4 [S] L709–724.** "redundant decision-making on unreached graph components";
  "(\textsf{finished})"; "top-down from active paths:" followed by a capital; "strictly gated";
  "disconnected regions"; "activate target vertex domains"; nested "which" at L724.
- [ ] **B4.1, B4.2 [S] L766.** Order kept, which is fine now that L565 cites Corollary 1; the title
  "Soundness and Completeness" still does not say of what, and nothing is said about the propagators.
- [ ] **D3.8.1, D3.8.2, D3.8.4 [S]** Lemmas without proofs; unlabelled directions in the proof of
  Proposition 1; "leaving R", "leaving V_p".

**Section 4**

- [ ] **D4.1, D4.2 [S] L813–819.** "we implemented our method based on NOC propagators using…"; "we
  employed"; "includes… including"; "which offers better performance"; "current GitHub version" still
  has no commit.
- [ ] **B5.1 [S] L822.** The default configuration is still the tail of the hardware paragraph; the
  5-minute limit of Section 4.2 is still only in a caption (L915).
- [ ] **D4.4, D4.5 [S] L828–837.** "standard… commonly employed"; "complex, structured connectivity
  patterns reflecting system design"; "considered organic"; "hardest known families…, likely to expose
  some of the worst performance"; italic category names; "up to ≈".
- [ ] **D4.9 [S] L878.** Not split; see N6.
- [ ] **D4.10 [P]** PM-SAT rounding in Table 2 (1.154 vs 1.150, 0.987 vs 0.990).
- [ ] **D4.15 [S] L990.** "it raises the number of solved instances from 300 to 309" still does not say
  for which configuration (L1092 in the conclusion does).
- [ ] **D4.16 [S] L992.** Still no hypothesis for why the Boolean encoding does better; "solved with an
  LCG solver" does not isolate the effect, since Chuffed on the integer encoding is LCG too.
- [ ] **D4.19, D4.20 [S] L911, L935.** Blocks and levels unexplained; the closing claim still
  generalises from one family.
- [ ] **D4.21, D4.22 [S] L1034.** Eleven sentences; "a few milliseconds" does not hold for NOC-DFS.
- [ ] **D4.25, D4.26 [P] L1042, L1047.** "report memory usage exceeding"; caption "one of the hardest
  games", "constrained to", double space.

**Section 5 and conclusions**

- [ ] **B3.4 [S] L1076.** Still unclear whether the extensions were run, and how NOC is available from
  MiniZinc.
- [ ] **D5.3 [S] L1062.** Plays as edge sequences.
- [ ] **D5.8 [S] L1087.** "Further work is needed to precisely define each requirement…".
- [ ] **D6.1 [P] L1090.** "approach for parity games which does not require…".
- [ ] **D0.1 [P]** Title: "Approach for Solving" → "to Solving".

---

## 5. New issues introduced by the revision

**Typos**

- [ ] **N1 [M] L171.** "$\omega$-regular winning condition s" (space before the "s"; visible on page 1).
- [ ] **N2 [M] L307.** "A play therefore consists of a finite, prefix π_0 … π_{h−1}": stray comma, left
  over from deleting "(possibly empty)".
- [ ] **N3 [P] L817.** The first list item now ends without a full stop.

**Contradictions and calibration**

- [ ] **N4 [M] L511 versus L994.** L511 still argues that the exponential worst case of NOC-DFS "is
  justified by the early pruning capabilities" and that "the worst case rarely arises in practice".
  L994 now concludes that "eager filtering therefore does not repay its cost on these benchmarks". Both
  cannot stand. L511 should describe the trade-off neutrally and point to Section 4.3 for the outcome.
  The same paragraph now has "In typical solver applications… the propagator typically runs".
- [ ] **N5 [S] L819, L878, L907. "The two polynomial-time solvers".** L197 is careful: the manuscript
  "claims" an algorithm and has "not been peer reviewed". Sections 4.0 and 4.1 then call EP and PMTL
  polynomial-time solvers without qualification. L907 also draws a general lesson from them ("a better
  worst-case bound does not by itself lead to better performance in practice"), although L819 says both
  are marked experimental. Suggest: "…which is consistent with the observation in Section 1 that
  worst-case bounds are a poor guide to practical performance, although both implementations are still
  experimental."
- [ ] **N6 [S] L907.** "more robust on the hardest family, PGSolver". By Table 3, EquivalenceCh is the
  harder family for every Oink variant (PAR2 28–74 s against 3–29 s on PGSolver). PGSolver is where
  NOC's advantage is largest, which is the claim the data supports.
- [ ] **N7 [S] L822. Two cores.** The earlier text said the two NOC threads shared one core. It now says
  each run had two cores, and NOC uses both. A reader will ask whether the dedicated solvers are
  single-threaded, in which case NOC's wall-clock times use twice the CPU. One sentence would pre-empt
  this.
- [ ] **N8 [P] L994.** "in an LCG solver, detecting violations… is sufficient": the same pattern holds
  for Gecode, which is not an LCG solver (Tables 4 and 5), so the qualifier is narrower than the data.
- [ ] **N9 [P] L1040 versus L935.** "for this experiment only we lifted the memory limit", but L935 says
  the Gecode runs of Section 4.2 were also exempt.

**Redundancy and placement**

- [ ] **N10 [S] L844 and L876.** The new opening sentence of Section 4.1 and the old first sentence after
  Table 2 ("Table 2 evaluates the performance of NOC against two primary baselines…") now introduce the
  same comparison twice. Drop or shorten L876.
- [ ] **N11 [S] L878.** With the EP/PMTL material the paragraph has grown to eleven sentences. Split
  into three: PM-SAT; ZRA and the classical Oink variants; EP and PMTL. "…all of their failures being on
  ModelCh and, for PMTL, one EquivalenceCh instance" is an absolute construction wedged into the middle
  of a sentence; give it its own sentence.
- [ ] **N12 [S] L1051 and L1090–1092.** The new Summary paragraph and the first two paragraphs of the
  conclusion now say the same things in the same order. Keep the numbers in one of them. The summary is
  also a `\paragraph` inside Section 4.5 on memory, although it summarises all of Section 4; give it its
  own subsection. It lists only strengths and drops the "except for one timeout" that L878 includes.
- [ ] **N13 [S] L351, L355, L357.** The end of Section 2 and the first two paragraphs of Section 3 now
  each say that the progress measure is replaced by a global constraint.
- [ ] **N14 [S] L1096–1098.** The future-work paragraph is detailed and reads well, but it is the only
  future work mentioned, and the open problem the paper itself identifies (the universal formulation of
  the energy condition, L1080) is not picked up. The one-sentence closing paragraph after it would sit
  better merged into L1094, so that the paper ends on the outlook.

**Wording and references**

- [ ] **N15 [S] L565.** "$\opponent$-cycle" is used here but defined at L771; "In the example below"
  comes before the example; "UNSAT" is unformatted here and `\texttt{UNSAT}` elsewhere.
- [ ] **N16 [S] L1080–1082.** "This requirement can be encoded…" now follows the caveat about the
  universal formulation, so "this requirement" has lost its antecedent (the non-negative cycle weight).
  "we first consider the unknown initial credit problem" promises a second case that does not come.
  "of Section 5.1" appears in two consecutive sentences.
- [ ] **N17 [S] L1094 and L262.** "such as path extraction for reactive synthesis, and formulating
  energy constraints" is still not parallel, and "for reactive synthesis" no longer matches Section 5.1,
  which now says the strategy is already available and plays are needed to state path requirements.
  Likewise "constrained synthesis" at L262.
- [ ] **N18 [S] Table 6 caption, L915.** "…solved by CP… and SMT (Z3) solvers using default branching":
  it is unclear what "using default branching" attaches to, and the text says NOC used \nocbrancher.
- [ ] **N19 [S] L819.** "We also included… We also included" in consecutive sentences; the second is 70
  words long; "motivated by" could attach to "we included" or to "recently added to Oink".
- [ ] **N20 [P] Terms for the competing solvers.** The revision introduced "dedicated" (12 times), which
  is good, but "specialised solvers" (L592), "specialised, non-constraint-based solvers" (L876),
  "specialised non-CP solvers" (L1090) and "specialised parity game algorithms" (abstract) remain.
- [ ] **N21 [P] "Steady game".** Capitalised at L206 and L351, lowercase at L833, still without a
  reference; "can contain more than 215 million clauses" (L206) versus "contains" (L351).
- [ ] **N22 [P] L422.** "the active graph" is used here and defined at L773; "the graph of the edges
  assigned ⊤" avoids the forward dependency.
- [ ] **N23 [P] L1066.** "the last position of the play": the play is infinite; "the last position
  before the play repeats".
