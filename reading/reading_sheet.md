# Reading sheet: "How Big Should Your Data Really Be? Data-Driven Newsvendor: Learning One Sample at a Time"

**Authors:** Omar Besbes and Omar Mouchtaki (Columbia Business School)
**Published:** *Management Science* 69(10): 5848-5865, 2023. DOI: 10.1287/mnsc.2023.4725
**Free copy:** arXiv 2107.02742. Section, theorem and table numbers below follow arXiv version 3; the journal version should match closely.

---

## 1. The paper in one paragraph

A newsvendor must choose an order quantity before demand is known, and has only a handful of past demand observations. The standard approach is the sample average approximation (SAA): order the empirical quantile of the observed demands at the critical quantile q = b / (b + h). Until this paper, the available guarantees said SAA needs thousands of observations. The authors give an **exact** analysis of SAA's worst-case performance for every sample size, show that **tens of samples** are enough for moderate accuracy, show that SAA's worst-case performance is **not monotone** in the sample size (more data can make the guarantee worse), construct the **minimax-optimal** data-driven policy, and prove that SAA is nevertheless **asymptotically optimal** (its regret shrinks like 1 / sqrt(n) with the best possible constant).

---

## 2. The setup

- **Decision:** order quantity x. After ordering, demand D is revealed. Cost = b (D - x)+ + h (x - D)+, where b is the underage cost and h the overage cost.
- **Critical quantile:** q = b / (b + h). With full knowledge of the demand distribution F, the best order x* is the q-quantile of F. The resulting cost is opt(F), the *oracle* cost.
- **Data:** n independent samples from F (i.i.d., uncensored: the true demand is observed). A policy maps the n samples to an order (possibly with randomisation).
- **SAA:** order the ceil(qn)-th smallest observation. This is exactly the empirical quantile, and it minimises the average cost over the sample.
- **Performance measure:** *relative regret* = (expected cost of the policy minus opt(F)) / opt(F), with the expectation over the random sample. The authors report the **worst case over all distributions F**, and call the smallest possible worst case the **minimax relative regret** R*_n.

---

## 3. The main results

**Result 1: exact finite-sample analysis of SAA (Section 3, Theorems 1 and 2).**
For policies that mix order statistics (SAA is one), the worst-case distribution is always a **Bernoulli** distribution (demand is 0 or 1). The worst-case relative regret for each n then reduces to a one-dimensional line search, so SAA's performance can be computed exactly for every n and every q, with no asymptotic approximation.

**Result 2: tens of samples are enough for moderate accuracy (Table 1, Table 2, Section 3.2.1).**
Samples needed for SAA to guarantee a given worst-case relative regret:

| Critical quantile q | 25% | 20% | 15% | 10% | 5% |
|---|---|---|---|---|---|
| 0.7 | 8 | 11 | 15 | 31 | 84 |
| 0.8 | 11 | 16 | 21 | 41 | 116 |
| 0.9 | 21 | 23 | 42 | 71 | 210 |

The best bounds known before this paper for q = 0.9 were 5,088, 7,780, 13,530, 29,762 and over 100,000 for the same targets. The exact analysis therefore lowers the required sample size by roughly two orders of magnitude. For q = 0.9 the paper also reports a worst-case relative regret of about 26.8% with 20 samples and about 8.1% with 100 samples.

**Result 3: more data can make SAA worse (Figure 1, Section 3.2.2).**
SAA's worst-case relative regret is **not monotone** in n: for some n, adding one sample *increases* the worst-case guarantee. The paper explains this through the way ceil(qn) jumps between order statistics as n grows. It is a statement about the worst case over distributions (the worst distribution changes with n), not a claim that typical datasets get worse as they grow.

**Result 4: the optimal data-driven policy (Section 4, Theorems 3 and 4).**
It is enough to consider policies that mix order statistics. The minimax-optimal policy randomises between **two consecutive order statistics** of the sample, with probabilities that depend on n and q (a deterministic convex combination of the two also achieves the same worst case and is better for every distribution). It improves on SAA mostly at small n: the paper's Table 3 shows the sample size needed for a 25%, 20%, 15%, 10% and 5% target at q = 0.9 falls from 21, 23, 42, 71 and 210 for SAA to 14, 19, 25, 50 and 161 for the optimal policy, a saving of roughly 17% to 40%.

**Result 5: SAA is asymptotically optimal (Section 5, Theorem 5).**
The minimax relative regret satisfies R*_n = C* / sqrt(n) + o(1 / sqrt(n)), where C* is about 0.17 / sqrt(q (1 - q)). SAA achieves the same leading term, so it cannot be improved in the long run. The constant gets larger as q approaches 0 or 1, so extreme quantiles are harder to learn.

**Result 6: specific distributions are easier than the worst case (Section 6, Table 4).**
For q = 0.9, SAA needs far fewer samples than the worst case on familiar distributions. For a 5% target: about 25 for the uniform, 40 for the exponential, 40 for a lognormal and 93 for a heavy-tailed Pareto, against 210 for the worst case. The minimax policy is often on par or better than SAA on these distributions too, so protecting against the worst case does not make it overly conservative.

---

## 4. Reading the results correctly

- "**Tens of samples**" refers to moderate targets (a worst-case relative regret of 10% to 25%). A tight target such as 5% needs a hundred or more samples in the worst case.
- The rate **1 / sqrt(n)** is a *worst-case* statement: the worst distribution is allowed to depend on n. For a fixed, smooth distribution, regret can fall faster than 1 / sqrt(n).
- "**More data can be worse**" is a property of SAA's worst-case guarantee as a function of n. It is not a statement about dependence over time or changing demand.
- The relative regret is **relative to the oracle cost**, not an absolute amount of money.

---

## 5. Assumptions and limits

- **i.i.d. demand:** the past observations all come from the same distribution F. The paper motivates the "tens of samples" regime by noting that a year of weekly data is only about fifty observations, and that assuming demand stays unchanged over longer periods may be too strong. The model itself does not include trend, seasonality or dependence between periods.
- **Uncensored data:** the true demand is observed, not just sales (the conclusion lists censoring as a future direction).
- **One product, one period, known costs.**
- **Worst-case analysis:** the guarantees hold against the least favourable distribution, so they are conservative for any particular distribution.
- **No covariates:** the decision does not use side information such as price, weekday or promotions (also listed as a future direction).

---

## 6. Vocabulary

| Term | Meaning |
|---|---|
| Newsvendor | A one-period order decision with underage cost b and overage cost h |
| Critical quantile q | b / (b + h): the demand quantile at which the best order sits |
| Oracle | A decision-maker who knows F; its cost is opt(F) |
| SAA | Order the empirical q-quantile of the sample; same as minimising the average sample cost |
| Order statistic D(k:n) | The k-th smallest of the n observations |
| Relative regret | (expected cost of the policy - opt(F)) / opt(F) |
| Minimax | Choose the policy whose worst case over all F is smallest |
| Bernoulli distribution | Demand is 0 or 1 |
| i.i.d. | Independent observations from one common distribution |
| Censored demand | Only sales are seen when stock runs out, so the true demand is hidden |

---

## 7. Where to find each result in the paper

| Item | Location |
|---|---|
| Problem and definitions | Section 2 |
| Exact analysis of SAA, Bernoulli worst case | Section 3, Theorems 1 and 2 |
| Samples needed, tables of comparison with earlier bounds | Table 1 (introduction), Table 2 (Section 3.2.1) |
| Non-monotone behaviour | Figure 1 and Section 3.2.2 |
| Optimal policy | Section 4, Theorems 3 and 4, Table 3 |
| Asymptotics | Section 5, Theorem 5 |
| Specific distributions | Section 6, Table 4 |
| Conclusion and future directions | Section 7 |
| Proofs | Appendices |

---

## 8. More recent papers on related questions

- Hssaine and Sinclair, "The Data-Driven Censored Newsvendor Problem", *Management Science* (2025), arXiv 2412.01763. Learning when only sales are observed.
- Chen and Ma, "Survey of Data-driven Newsvendor: Unified Analysis and Spectrum of Achievable Regrets", arXiv 2409.03505 (2024, revised December 2025). A survey of regret rates between 1 / sqrt(n) and 1 / n.

---

## 9. How the paper relates to this project's results

Numbers come from notebooks 05a (learning curve), 04a (assumption tests) and 03 (inventory simulation). Each line can be checked against the outputs of those notebooks and the tables of the paper.

| What the paper says | What this project found | How they fit together |
|---|---|---|
| The newsvendor policy to study is SAA: order the empirical q-quantile, with q = b / (b + h) | Stage 1 solved the newsvendor as an LP and showed it returns the empirical quantile at the critical ratio Cu / (Cu + Co). Notebook 05b showed why, through the LP's dual values | Same object, same formula. The paper's b and h are this project's Cu and Co |
| Performance is measured by relative regret: extra expected cost divided by the oracle cost | Notebook 05a measured exactly this quantity, computed in closed form for two known demand distributions | Same measure. The paper reports the **worst case over all distributions**; 05a used two **specific** ones (Normal and a skewed Lognormal) |
| Tens of samples are enough for moderate accuracy. In the worst case at q = 0.8, SAA needs 41 samples for 10% and 116 for 5% (Table 2) | For the two specific distributions in 05a, fewer than 5% extra cost needed only about 15 to 22 observations (about 71 to 103 for under 1%) | Consistent: a specific, smooth distribution is easier than the worst case, which is the pattern of Table 4 in the paper (for q = 0.9 a 5% target needs 25 to 93 samples for common distributions against 210 in the worst case) |
| Worst-case relative regret falls like 1 / sqrt(n) (Theorem 5) | In 05a the regret fell with a log-log slope of about -1 (between -0.98 and -1.05), and the error in the order quantity with a slope of about -0.5 | Not a contradiction. The paper's rate is for the worst distribution, which may change with n. For a fixed, smooth distribution the extra cost is much smaller, because near the best order the cost curve is a bowl and errors cost their square |
| SAA's worst-case guarantee is not monotone in n: more data can make the guarantee worse (Figure 1) | In 05a the regret fell at every sample size tried (10 to 1,000) for both distributions | The non-monotone effect is a worst-case property, so it does not show up for these two smooth distributions |
| Extreme quantiles are harder to learn: the constant C* grows as q moves towards 0 or 1 | In Stage 3 the empirical reorder point at a 99.9% target is pinned to the largest 2-day demand total of the past 365 days, and the shop achieved only about 82% of cycles without a stockout at that target | Same direction. With 365 observations the 99.9% quantile cannot be estimated from the data, so extremes need far more history than moderate quantiles |
| The analysis assumes i.i.d. demand. The authors note that long histories may be too heterogeneous, which is why small samples matter | In 04a, daily demand was strongly correlated (lag-1 autocorrelation about 0.5), the variance of 2-day and 7-day totals was about 1.5 and 3.6 times the independent case, and weekday plus month explained about 73% of daily variance. In 05a, Part 5, the shortest window (30 days) earned the highest profit and a 240-day window the lowest | This is where the assumption fails. A longer window adds data from different conditions (season, weekday mix), so a longer history is not automatically better on real data. The paper's "more data can be worse" and this result are **different mechanisms**: the paper's is a worst case over i.i.d. distributions, this project's is non-stationary demand |
| Demand is uncensored: the true demand is observed | The data contains sales, not demand, so lost sales during stockouts are never seen | An open limitation of this project. The censored case is the subject of the later paper listed in section 8 |

**What is established and what is a hypothesis**
- **Established by the notebooks:** the slopes of -0.5 and -1, the 15 to 22 observation figures, the profit table by window length, and the autocorrelation and variance-ratio numbers.
- **A hypothesis, not yet tested:** that the 30-day window wins because of the annual and weekday cycles. The planned tests are to repeat the window comparison after removing the weekday and month effects, and to repeat it inside the inventory simulation.
- **Not tested:** the paper's optimal policy, which mixes two neighbouring order statistics. The paper's gains over SAA are mainly at small sample sizes (its Table 3), so the difference at 365 observations is expected to be small, but the project has not checked it.

**One-sentence take-away:** the paper says that a newsvendor can learn the right order from tens of samples as long as the demand is stable; this project confirms the speed of learning on simulated demand, and shows on real retail sales that the stability assumption is the part that breaks first.
