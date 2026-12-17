# Evaluation Planning, Claim-Audit & Verbatim Templates

> **What this file is.** A verbatim sentence-template phrasebook and experimental-planning protocol distilled from representative first-author database and systems papers, paired with OSDI/SOSP/ASPLOS/ISCA/MICRO/SIGMOD best-paper practices.
>
> **Primary source corpus:**
> - **Data Systems on Emerging Hardware:**
>   - *Mars: A MapReduce Framework on Graphics Processors* — **PACT 2008**
>   - *Relational Joins on Graphics Processors* — **SIGMOD 2008**
>   - *Relational Query Coprocessing on Graphics Processors* — **ACM TODS 2009**
>   - *Comet: Batched Stream Processing for Data Intensive Distributed Computing* — **SoCC 2010**
> - **Algorithmic & Database Systems:**
>   - *Quality and Efficiency in High Dimensional Nearest Neighbor Search / Efficient and Accurate Nearest Neighbor and Closest Pair Search in High Dimensional Space (LSB-tree)* — **SIGMOD 2009 / ACM TODS 2010**
>   - *Approximate MaxRS in Multidimensional Databases* — **PVLDB 2013**
>   - *Minimal MapReduce Algorithms* — **SIGMOD 2013**
>   - *Interactive Graph Search* — **SIGMOD 2019**

---

## Part 1. The Claim-to-Experiment Planning & Audit Protocol

Carry each ID through the [claim and evidence record](claim-evidence.md). Join the run ID or artifact row from `/openbs-experiment audit` to the corresponding comparison. If a run changed hardware, training budget or data split, isolate that change before assigning causality. For benchmarks and empirical papers use the evidence choices in that record.

Before writing or revising an Evaluation section, extract every claim from the Abstract, Introduction (Contributions), Motivation (Observations), and Design/Theory sections, and build this **4-Column Claim-Audit Matrix**:

| # | Earlier Claim & Section Hook | Required Experiment & Isolation Strategy | Primary Metric + Diagnostic "Why" Metric | Data Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| **C1** | *Headline E2E claim* (Abstract & Intro Contribution 1) | End-to-end comparison against named SOTA baselines across workload quadrants | Throughput / Latency + Cost / Memory / Area | `PASS` / `GAP` / `OVERCLAIM` |
| **C2** | *Motivation bottleneck* (§2 Observation) | **Pitfall-of-Baseline experiment** (PVLDB'13 / SIGMOD'13) showing *why* existing method fails as skew/scale grows | Fig Xa: Total time $\rightarrow$ Fig Xb: Max load per node / Time breakdown | `PASS` / `GAP` |
| **C3** | *Design Mechanism $M_1$* (§3.x / §4.x) | **Single-variable isolation** (SIGMOD'08: fix other knobs to hardware unit size) or **Baseline Ladder** (`Original → +M1 → Full`, SoCC'10) | Speedup / I/O saving + Hardware utilization (% of peak bandwidth/compute) | `PASS` / `GAP` |
| **C4** | *Theoretical bound / Cost model* (Theorem $k$ / §4 Cost Model) | **Theory-to-Practice calibration** (PVLDB'13: sweep parameter around theoretical $O(\cdot)$ to recommend practical constant; TODS'09: Measured vs. Estimated + Break-even point) | Error $\varepsilon$ / Estimated vs. Measured curve + Break-even threshold | `PASS` / `GAP` |
| **C5** | *Robustness & Scope Boundary* | Parameter sensitivity sweep (U-curve trade-off) + honest regime where baseline wins (`d=1` or disk-bound) | Sensitivity curves + Overhead breakdown offsetting the gain | `PASS` / `GAP` |

### Automatic Result-Audit Rules (Self-Check Before Writing):
1. **No Unbacked Claims:** Every bulleted contribution in §1 and every named optimization in §3/§4 must map to at least one figure or table in Evaluation.
2. **No "What" Without "Why":** Every overall speedup plot (`Fig. Xa`) must be paired with a diagnostic metric (`Fig. Xb` or breakdown table: time breakdown, max slave load, cache/bus utilization, eliminated instructions) to test the mechanism. A correlation alone leaves the cause open.
3. **No Ignored Anomalies:** Inspect every curve and table cell. If a curve has a non-monotonic "surge or dip," if a baseline wins at small scale ($d=1$ or $|R| < 16\text{K}$), or if an optimization degrades one workload (e.g., binary search hurting Hash Join in SIGMOD'08), **report it in prose**. If the cause is unknown, give the competing explanations and the next measurement.

---

## Part 2. Verbatim Templates for Section Opening & Experimental Setting

### 2.1 Section-Opening Roadmap

* **Template A — Subsection-by-Subsection Roadmap Opener (*TODS 2010 §9 / PVLDB 2013 §6*):**
  > "In this section, we present an empirical evaluation of the proposed techniques for solving `[Problem]`, using the existing methods as benchmarks. First, Section `[X.1]` clarifies the datasets, workloads, competing methods, and assessment metrics. Section `[X.2]` demonstrates the superiority of `[Core Component]` over alternative implementations and validates our theoretical analysis in Section `[Y]`. Then, Sections `[X.3]` and `[X.4]` show that our techniques significantly outperform the previous methods in `[Setting A]` and `[Setting B]`, respectively."

* **Template B — Dual-Scale Evaluation Opener: Real Microbenchmark + Production Trace (*Comet, SoCC 2010 §5.1*):**
  > "We perform two sets of experiments to evaluate `[System]`. The first set of experiments is on a real deployment of `[System]` on a `[N]`-machine cluster using a micro benchmark. This micro benchmark is to reveal micro-level details of `[System]` with full control of choices on `[System]` optimizations. The second set of experiments performs `[simulations / end-to-end runs]` on the entire real-world trace reported in Section `[2]` to assess the global effectiveness of `[System]`."

---

### 2.2 Hardware Ceiling & Workload Design

* **Template C — Anchoring Hardware Theoretical Peak vs. Measured Ceiling (*Relational Joins, SIGMOD 2008 §5.1*):**
  > "We compute the theoretical bandwidth to be the bus width multiplied by the memory clock rate. Thus, `[Accelerator/GPU]` and `[CPU]` have a theoretical bandwidth of `[X]` GB/s and `[Y]` GB/s, respectively. Based on our measurements, the `[Accelerator]` achieves a sustained memory bandwidth of around `[X']` GB/s whereas the `[CPU]` achieves `[Y']` GB/s."

* **Template D — Workload Matrix Covering Orthogonal Dimensions (*Comet, SoCC 2010 §5.1.1 & Mars, PACT 2008 §4.1*):**
  > "We assemble a benchmark consisting of `[K]` representative workloads that resemble the key structures in real traces with different characteristics across `[3]` dimensions: 1) `[Dimension 1, e.g., compute vs. memory intensity]`: `[W1]` and `[W2]` are computation-intensive whereas `[W3]` is memory-bound; 2) `[Dimension 2, e.g., operator complexity]`: `[W1]` has a single stage whereas `[W3]` involves multi-stage joins/reductions; and 3) `[Dimension 3, e.g., data skewness]`: `[Column A]` follows a Zipf distribution whereas `[Column B]` is uniformly distributed. These characteristics are designed to evaluate the key optimization techniques in `[System]`."

* **Template E — Eliminating Non-Characteristic Parameters & Underlining Defaults (*MaxRS, PVLDB 2013 §6.1*):**
  > "The `[Problem]` is specified by parameters `[\varepsilon, a, b]`. However, `[a]` itself is hardly a characteristic factor determining the behavior of the algorithms, because it is overly sensitive to the scaling of the data space. What is directly influential is `[m^*]`, namely, `[physical meaning of m^*]`. Intuitively, the problem is more challenging when `[m^*]` is `[low/high]` because `[reason]`. We varied `[\varepsilon]` among `0.25%, 0.5%,` **<u>`1%`</u>**, `2%, 4%, and 8%`, while `[m^*]` was changed among `256, 512, 1024,` **<u>`4096`</u>**, `and 16384`, where the underlined values were the default settings."

---

### 2.3 Anti-Strawman Baseline Defense (5 Gold-Standard Moves)

1. **The "Double Standard in Favor of the Competitor" Move (*MaxRS, PVLDB 2013 §6.1*):**
   > "For `[Our Algorithm]`, we required that it should output a correct `[target guarantee]` answer in **all** runs (i.e., it never failed). We were able to do so because, as proven in Theorem `[k]`, `[Our Algorithm]` succeeds with high probability. `[Baseline]`, however, does not have such a property; therefore, we relaxed the requirement for `[Baseline]` by asking it to achieve `[target guarantee]` **only on average**. In this way, we essentially applied a double standard in favor of `[Baseline]`."

2. **The "Anti-Pinning Randomization" Move (*IGS, SIGMOD 2019 §7.1*):**
   > "A remark about `[Baseline]` is in order. Recall that at each step, `[Baseline]` examines `[elements]` in turn, which means its performance is highly sensitive to how `[elements]` are ordered. To avoid 'pinning' `[Baseline]` to any particular adversarial ordering, we adopted an implementation where `[elements]` were examined based on a random permutation, and averaged every measurement over `[10]` runs."

3. **The "Highly Optimized Parallel Baseline + External SOTA Sanity Check" Move (*Relational Joins, SIGMOD 2008 §5.1*):**
   > "For comparison, we have implemented highly optimized `[CPU/baseline]` counterparts using `[OpenMP / SIMD / cache blocking]` with full compiler optimizations (`-O3`). In general, our parallel `[CPU]` baseline is `[2–6X]` faster than its sequential counterpart. To verify that our baseline implementation achieves performance comparable to state-of-the-art systems, we also performed a sanity-check comparison against `[MonetDB / production engine]` on the core execution operators."

4. **The "Brute-Force / Sequential Scan Universal Anchor" Move (*LSB-tree, TODS 2010 §9.2*):**
   > "`[Sequential Scan / Brute-Force]` is included because it is known to be a strong competitor in `[high-dimensional / small-batch]` regimes. Furthermore, reporting relative performance with respect to `[SeqScan]` serves as a reliable anchor to compare against methods reported elsewhere in the literature."

5. **The "Optimization Configuration Ladder" Move (*Comet, SoCC 2010 §5.1*):**
   > "To evaluate the separate benefits of individual optimization techniques, we manually enable/disable specific optimizations. Overall, we define `[three]` configurations: **`Original`**, under which workloads execute without `[System]` optimizations; **`[Mid-Rung]`**, which enables only `[Optimization A]`; and **`Full`**, which incorporates `[Optimizations A, B, and C]`."
   *(And if omitting a stepping-stone variant from plots, state explicitly per SIGMOD'19 / PVLDB'13: "We left out `[Intermediate Algorithm]` from the plots because it served merely as a conceptual stepping stone towards `[Final Algorithm]` in Section `[4]`.")*

---

## Part 3. Verbatim Templates for Echoing Earlier Claims (Claim $\leftrightarrow$ Experiment Closure)

### 3.1 Empirically Proving the Motivation Claim ("Pitfall of Baseline" + Companion Diagnostic Plot)
* **Template F — Exposing the Baseline's Flaw Claimed in §2/§3 (*MaxRS, PVLDB 2013 §6.2 & Minimal MapReduce, SIGMOD 2013 §6.1*):**
  > "**Pitfall of `[Baseline]`.** The first experiment aims at revealing `[the bottleneck of Baseline]`. We pointed out in Section `[3.1]` the unreliability of `[Baseline]` by explaining why `[theoretical/system reason]`. Figure `[Xa]` shows that this is indeed true in reality: `[Ours]` consistently outperforms `[Baseline]`, with the gap widening rapidly as `[scale/skew]` grows. **To reveal the reason behind, we plot in Figure `[Xb]` the `[diagnostic metric, e.g., maximum data volume on a single node / memory stall ratio]` in the above experiments.** Evidently, while `[Ours]` distributes `[load/work]` evenly, `[Baseline]` routes a large portion to a single `[node/bank]`, thus incurring enormous overhead — confirming our intuition in Section `[2]`."

### 3.2 Bridging a Theoretical Proof / Cost Model to Practical Configuration
* **Template G — Validating a Theorem & Recommending a Practical Parameter (*MaxRS, PVLDB 2013 §6.2*):**
  > "**Parameter Selection for `[Ours]`.** Recall that `[Ours]` admits `[s]` as a parameter. The proof of Theorem `[2]` showed that a good theoretical value for `[s]` is `$O(\dots)$`. Next, we demonstrate good values for `[s]` in practice. Fixing `[other parameters]` to their defaults, we varied `[s]` from `[min]` to `[max]` while monitoring `[metric]` in Figure `[Xb]`. Notice that the error decreased dramatically as soon as `[s]` started to grow, reaching `[target]` at `[value]`. We recommend `[s = value]` for practical deployment, which worked robustly across all our experiments."

* **Template H — Validating a System Cost Model & Predicting the Break-Even Point (*TODS 2009 §6.3.1*):**
  > "**Cost Model Accuracy and Break-Even Point.** Figure `[8]` shows the estimated and measured execution times across `[workloads]`. While the traditional model overestimates elapsed time by ignoring `[factor]`, our cost model accurately predicts both the absolute execution time and the relative performance ordering of the algorithms (`[Alg A]` fastest, `[Alg D]` slowest). Furthermore, we use our cost model to determine the **break-even point** between `[Accelerator]` and `[CPU]` execution in Figure `[11]`: when `[input size |R| < 16K]`, data transfer accounts for over `[40%]` of total time; once `[|R| >= 16K]`, `[Accelerator]` execution outperforms `[CPU]`, matching our model's prediction."

### 3.3 Isolating Individual Design Optimizations (Step-by-Step Mechanism Verification)
* **Template I — Hardware-Unit-Locked Isolation (*Relational Joins, SIGMOD 2008 §5.3*):**
  > "**Impact of `[Optimization 1, e.g., Coalesced Access]`.** Figure `[7]` evaluates `[primitive]` with and without `[Optimization 1]`. **To isolate the performance impact of `[Optimization 1]` from `[confounding factor, e.g., thread-level parallelism]`, we fix `[Bp = 16, T = 32]`, matching the exact physical number of multiprocessors and SIMD width of the hardware.** `[Optimization 1]` improves effective bandwidth by a factor of `[2X]`. Note that the absolute bandwidth here (`[4.5 GB/s]`) is still below the hardware ceiling due to the intentional absence of `[Optimization 2]` and `[Optimization 3]`, which we enable next."

---

## Part 4. Verbatim Templates for Analyzing Results (The 4-Step Anatomy)

Never write bare "chart-reading" prose (*"In Fig. 5, X is 10 and Y is 20"*). Every experimental analysis subsection should combine these four moves:

### Step 1: Enumerated Observations & Headline Range (*SIGMOD 2008 §5.3 / TODS 2009 §6.3.2*)
> "Table `[3]` and Figure `[8]` compare `[Ours]` against `[Baselines]` as `[parameter]` varies. Overall, `[Ours]` achieves a performance speedup of **`[minX–maxX]`** (average **`[avgX]`**) over the optimized `[Baseline]`. **We have the following `[four]` observations.**
> - **First,** `[Ours]` achieves an effective bandwidth/utilization of `[64 GB/s]`, reaching **`[75%]` of the theoretical hardware peak (`[86 GB/s]`)**.
> - **Second,** `[Operation B]` exhibits lower throughput than `[Operation A]` due to its `[random memory access / irregular branching]` nature.
> - **Third,** in `[Composite Workload]`, the `[specific stage]` dominates, accounting for over **`[70%]` of the total execution time**.
> - **Fourth,** comparing our two variants `[Variant 1]` and `[Variant 2]`, `[Variant 1]` is `[30%]` faster, which is consistent with its lower asymptotic complexity explained in Section `[4.2]`."

### Step 2: Explaining U-Curve Parameter Trade-Offs & Threshold Contention (*SIGMOD 2008 §5.3 & SIGMOD 2013 §6.1*)
* **When a hardware knob has a sweet-spot threshold (*SIGMOD 2008 §5.3*):**
  > "As shown in Figure `[9]`, when `[parameter T]` is smaller than `[threshold 64]`, elapsed time decreases rapidly as `[T]` increases. **This is because memory access stalls are progressively hidden by deeper multithreading and higher bus utilization.** However, when `[T]` exceeds `[64]`, performance degrades slightly **due to `[register / shared-memory / issue-port]` resource contention on each multiprocessor.** Thus, `[T = 64]` represents the optimal trade-off point."
* **When an algorithmic parameter has a U-shaped cost curve (*SIGMOD 2013 §6.1*):**
  > "Figure `[4a]` shows the execution cost as `[parameter s]` varies. **When `[s]` decreases below `[sweet spot]`, `[Ours]` becomes slower due to `[Factor A, e.g., increased load imbalance across workers]`, as confirmed by Figure `[4b]`. On the opposite side, when `[s]` grows beyond `[sweet spot]`, total running time also lengthens because `[Factor B, e.g., the overhead of the sampling/preprocessing phase itself becomes non-negligible]`.**"

### Step 3: Explaining Crossover Points, Non-Monotonic "Surges/Dips," and Negative Results (*SIGMOD 2019 §7.1 & TODS 2009 §6.3.2*)
* **When the baseline wins at trivial/small scale (*SIGMOD 2019 §7.1*):**
  > "When `[d = 1]` (i.e., `[trivial regime]`), `[Baseline]` is slightly faster because the `[preprocessing / binary search / scaling]` mechanism of `[Ours]` offers little benefit and its fixed overhead does not pay off. However, `[Ours]` begins to outperform `[Baseline]` as soon as `[d >= 2]`, and the performance gap widens to `[an order of magnitude]` as `[d]` grows further — because a single `[operation in Ours]` skips multiple `[levels/iterations]` that must be plowed through sequentially by `[Baseline]`."
* **When a curve has an apparent anomaly — "Surge and Dip" (*SIGMOD 2019 §7.1*):**
  > "**It is worth pointing out that the cost of `[Algorithm]` does not grow monotonically with `[x]` — note the 'surge' at `[x = 3]` and the 'dip' at `[x = 4]` in Figure `[6a]`.** In general, this behavior stems from `[structural property of the dataset/workload]` (which we verify separately in Figure `[6c]`). Specifically, in `[Dataset]`, `[concrete data property at x=3 vs x=4]`. **This is the exact reason behind the aforementioned surge and dip.**"
* **When an optimization hurts a specific workload or yields a negative result (*SIGMOD 2008 §5.4 & TODS 2009 §6.3.2*):**
  > "Although `[Optimization X, e.g., binary search]` takes more branches than `[sequential search]`, it incurs far fewer memory accesses, improving `[Algorithm A]` and `[Algorithm B]` by `[2.5X]` and `[1.5X]`, respectively. **In contrast, `[Optimization X]` degrades the performance of `[Algorithm C, e.g., Hash Join]` because the extra overhead of `[sorting local buckets]` (> `[20%]` of total runtime) outweighs the search savings.**"

### Step 4: The Multi-Dimensional Closing Verdict (*TODS 2010 §9.6*)
> "**In summary, our experimental results suggest that** `[Exact/Legacy Approach A]` requires prohibitively long execution time in practice, **confirming our motivation in Section `[1]` to study `[Proposed Direction]`**. While `[Approximate/Heuristic Baseline B]` reduces latency, it fails to guarantee `[quality/SLO]` on `[hard workloads]`; and `[Baseline C]` incurs `[10X]` higher `[memory/storage/area]` overhead. **Overall, `[Our System]` achieves the best Pareto trade-off: it demands only `[Low Resource Cost]`, supports `[Key Runtime Feature]`, maintains `[High Accuracy/Correctness]`, and outperforms state-of-the-art competitors by `[Headline Speedup]`.**"
