# The Sparkle Score: a demand-weighted measure of product visibility in search and generative AI answers

Sparklelore · December 2026 · Version 1.1 · Online version: https://sparklelore.com/sparkle-score

This text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse it with credit to Sparklelore.

**Abstract.** The Sparkle Score S ∈ [0, 100] measures the attention a product receives from its market's search results and generative AI answers, relative to the maximum attainable. It is a demand-weighted and engine-weighted form of normalized discounted cumulative gain (nDCG) [1], computed daily over a fixed question set and averaged over seven days, or weekly and averaged over four weeks (§9.1).

## 1. Introduction

Buyers now look for products in two places: search results and generative AI answers. Each has established measures; none covers both.

Search visibility is measured by rank tracking: a site's position for a set of keywords, often summarised as a visibility index that weights each position by its expected click-through rate [2]. Such indices cover search results only.

Visibility in AI answers is measured by AI visibility tools as mention rate or share of voice: the fraction of sampled answers that name a brand. These measures usually weight every prompt and every engine equally, ignore where in the answer a product appears, and depend on which prompts are chosen. Because answers vary between runs, a single measurement is unreliable [6]. Research on generative engine optimisation measures a source's visibility within an answer with position-weighted impression metrics [3].

Information retrieval offers a principled way to combine position and relevance, discounted cumulative gain [1]. Marketing science offers a principled way to choose what to measure: the buying situations, or category entry points, in which buyers think of a category [4].

This paper combines them in the Sparkle Score: one 0–100 measure over search results and AI answers, weighted by search demand and engine use, discounted by position, and computed for every product in a market on the same question set. §2–§10 define it, §11 states its properties, §12 gives a worked example and §13 its limitations.

## 2. Definition

Let Q be the market's question set and E the engines: Google results, Google AI Overview, Google AI Mode, ChatGPT, Gemini and Claude. For product p on day t:

$$S_{p,t} = 100 \cdot \frac{\sum_{q \in Q} \sum_{e \in E_{q,t}} w_q\, w_e\, v_p(q, e)}{\sum_{q \in Q} \sum_{e \in E_{q,t}} w_q\, w_e} \qquad (1)$$

where E<sub>q,t</sub> is the set of engines that answered q on day t. The reported score is the mean of S<sub>p,t</sub> over the last seven days. The Google part and the AI part are the same ratio restricted to Google results and to the AI engines, respectively.

Each product is scored within one market, chosen by its founder from the markets its profile fits; every product in that market is scored on the same question set, chosen by rule. A market can also be a category with no founder: the Sparkle Index scores every company on the Sparklelore AI marketing map within its group of the map (§6.1).

<p align="center"><img src="figures/fig1.svg" alt="Figure 1" width="660"></p>

*Figure 1. Computation of the Sparkle Score for one product on one day.*

## 3. Question weights

$$w_q = \left(1 + \log_2(1 + n_q)\right) \cdot h_q \qquad (2)$$

where n<sub>q</sub> is the average monthly US search volume (Google Keyword Planner), h<sub>q</sub> = ½ for learning questions and 1 otherwise. No question may exceed 2/|Q| of the total weight; the excess is redistributed proportionally, iterated to convergence. The logarithm bounds the influence of high-volume queries.

<p align="center"><img src="figures/fig2.svg" alt="Figure 2" width="660"></p>

*Figure 2. Question weight as a function of monthly search volume. Dashed: learning questions ($h_q = ½$).*

## 4. Engine weights

w<sub>e</sub> is proportional to each engine's estimated daily use (Table 1) [7], reviewed every six months. For the AI Overview, w<sub>aio,q</sub> = 0.12 · r<sub>q</sub>, where r<sub>q</sub> is the share of the last 30 days on which Google displayed an Overview for q.

**Table 1.** Engine weights and evidence.

| Engine | Weight | Evidence |
|---|---|---|
| Google results | 0.70 | About 14 billion searches a day |
| Google AI Overview | 0.12 | Shown on about 13–25% of Google searches |
| ChatGPT | 0.10 | 2.5 billion prompts a day (OpenAI, July 2025), about a fifth of them search-like |
| Gemini | 0.04 | About 30% of AI chatbot web traffic (Similarweb, 2026) |
| Claude | 0.02 | A few percent of AI chatbot traffic |
| Google AI Mode | 0.02 | 100 million monthly users (Google, July 2025) |

<p align="center"><img src="figures/fig3.svg" alt="Figure 3" width="660"></p>

*Figure 3. Engine weights $w_e$ (Table 1).*

## 5. Value functions

**Google.** v(k) = c(k) / c(1), where c(k) is the published organic click-through rate at position k [2]; positions 11–20 are extrapolated geometrically with ratio c(10)/c(9); v = 0 for k > 20 (Table 2).

**Table 2.** Google value by position.

| Place | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 15 | 20 | below 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v | 1.00 | 0.50 | 0.31 | 0.20 | 0.14 | 0.10 | 0.07 | 0.06 | 0.05 | 0.04 | 0.02 | 0.01 | 0 |

**AI answers.**

$$v(k) = e^{-0.16\,(k - 1)} \qquad (3)$$

where k is the product's order of first mention among the products named, an exponential position-attention decay following [3]. A product named or cited counts as shown; an unknown k takes the mean of the day's known values; not shown gives v = 0.

<p align="center"><img src="figures/fig4.svg" alt="Figure 4" width="660"></p>

*Figure 4. Value by position: Google results (points, [2]) and AI answers (line, Eq. 3).*

## 6. Market and question set

1. From the product's profile, name the 2–3 markets it could serve and the lines it does not cross ("What ‹product› is not"). The founder picks the market and can edit those lines.
2. Gather candidate questions: phrasings drawn from the profile, real Google searches with their monthly volume, and the searches Google already shows the product for (Search Console).
3. Keep a candidate only if it fits the chosen market and its lines, is in English, and names no product.
4. Ask ChatGPT each candidate. A question enters the set when the answer names two or more products, including one of the founder's competitors or a product that does the same job.
5. Competitors are the founder's list, always shown, plus the products the answers keep recommending in their place.
6. A question the founder marks "Not my market" stays in this month's score and is reviewed in next month's renewal.

**Table 3.** Question set quotas by buyer stage.

| Buyer stage | Share | For example |
|---|---|---|
| Choosing a tool | 40% | "best ‹category› tool" |
| Comparing | 30% | "‹category› tool comparison" |
| Solving a problem | 20% | "how do I ‹job›" |
| Learning | 10% | "what is ‹category›" |

Questions are sampled by buying situation, following the category entry point framework [4]. The set is renewed monthly; a candidate replaces a question only after exceeding its search volume for three consecutive months, and at most 20% of the set changes per month.

### 6.1 Category markets

A market can be any set of products rather than one founder's product. The Sparkle Index uses this form: a group of the Sparklelore AI marketing map is a market.

1. **Phrases.** Collect the 2–4 word phrases that appear in the homepage title or description of at least 10 of the market's companies, at least three times as often as among the other companies on the map. Leave out phrases that name a product.
2. **Questions.** For each phrase, collect the questions people posted on Reddit or X in the past two years, those Google lists under "People also ask", and the searches Google's autocomplete suggests when the phrase follows a question opening such as "what is the best", all found through Google. Keep questions that ask for a product.
3. **Needs.** Questions that ask for the same kind of product for the same job form a need. A need counts when at least two separate posts or listings ask it. Its question is one of them, word for word. One language-model call does the grouping; it only groups and picks, and never rewrites a question.
4. **Weight.** Each question is weighted by the average monthly US Google search volume (Google Keyword Planner) of the highest-volume phrase taken from its need's own questions that ends in "tool", "platform", "software", "tracker", "checker", "builder" or "app". A question with no such phrase gets 10, the lowest volume Keyword Planner reports.
5. **No product names.** A question that names a product is left out. A company name made only of common words doesn't count as naming it.
6. **Entry test.** A question enters the set only when the answer names two or more companies on the map, in any group. A company whose name is an industry term, a word of the question, or made only of common words counts only when its website is named.
7. **The set** is the qualifying needs asked most often, at most six. A market may have fewer; one with none is reported as counts (named, not named), not as a score. The cap will be raised as more needs qualify, with a version note.
8. A product named in an answer is matched to the map by its website, then by its name. Products not on the map are scored like any other. A product whose website is not in the market's language is not scored and is reported as not measured.

Steps 1, 5 and 6 of §6 and the quotas of Table 3 do not apply. The renewal rule of §6 applies unchanged.

## 7. Missing data

A failed answer is replaced by the same question's answer from up to two days earlier; beyond that, the (q, e) pair is excluded from both numerator and denominator. An Overview not displayed is not missing data; it is handled through r<sub>q</sub> (§4).

## 8. Uncertainty

The ± range is computed by a two-stage bootstrap [5] with 200 replicates, each resampling questions with replacement and, for each question, a day within the seven-day window. The reported ± is half the width of the 5th–95th percentile interval. A change is marked ▲ or ▼ only when |ΔS| exceeds ±. Repeated measurement follows [6].

## 9. Comparability over time

The trend is chain-linked: each daily change ΔS<sub>t</sub> is computed on Q<sub>t</sub> ∩ Q<sub>t−1</sub>, and the series is anchored to the current score. Question-set renewal therefore never appears as a gain or a loss.

<p align="center"><img src="figures/fig5.svg" alt="Figure 5" width="660"></p>

*Figure 5. Chain-linking: a change in the question set (day $t$) moves the raw score but not the reported trend.*

### 9.1 Weekly form

In the weekly form each question is asked once a week on each engine, and week w takes the place of day t in (1). The reported score is the mean over the last four weeks. A failed answer is replaced by the previous week's answer (§7); the bootstrap (§8) resamples a week within the four-week window; chain-linking (§9) runs week to week; r<sub>q</sub> (§4) is the share of the last four weekly checks on which Google displayed an Overview. The Sparkle Index uses the weekly form.

**Depth.** Each question is also read deeper than buyers see it: Google results to the 100th, and on each AI assistant one extra ask for a list of up to 100 products for the question. These readings do not change the score. They give each company its found-at place, the best place it reached in any reading: the engine and the position (for example, Google #47). A company found in no reading is reported as not found.

## 10. Exclusions

A question that names a product is left out of that product's score, so no product gains attention from its own name; the other products are still scored on it. Questions added by the founder are tracked but excluded. Visits, clicks and advertising spend are not inputs. The score is never capped; blocked AI crawlers or a homepage unreadable without JavaScript are reported as a separate warning.

## 11. Properties

(i) Boundedness: 0 ≤ S ≤ 100, since 0 ≤ v ≤ 1. (ii) Monotonicity: a better position never lowers S, since v is non-increasing in k and the weights do not depend on p. (iii) Common basis: all products in a market are scored on the same Q with the same weights, less any question that names the product itself (§10). (iv) Invariance: the founder's competitor list affects which products are displayed, not S. (v) Set-change neutrality: by §9.

## 12. Worked example

Lantern Notes and Inkwell are made-up note-taking apps for students. One day, with two questions and two engines:

| Question | Searches a month | w<sub>q</sub> | Lantern Notes | Inkwell |
|---|---|---|---|---|
| "best note taking app for students" | 2,400 | 12.23 | Google #3 (0.31) · ChatGPT names it second (0.85) | Google #1 (1.0) · ChatGPT names it first (1.0) |
| "lecture notes app" | 390 | 9.61 | Not in Google's top 20 (0) · ChatGPT doesn't name it (0) | Google #10 (0.04) · ChatGPT names it third (0.73) |

With Google (0.70) and ChatGPT (0.10), the most a product can win is (12.23 + 9.61) × 0.80 = 17.47.

- Lantern Notes: 12.23 × (0.70 × 0.31 + 0.10 × 0.85) = 3.70, so 100 × 3.70 ÷ 17.47 = **21**.
- Inkwell: 12.23 × 0.80 + 9.61 × (0.70 × 0.04 + 0.10 × 0.73) = 10.76, so 100 × 10.76 ÷ 17.47 = **62**.

Lantern Notes' points left on the table: "lecture notes app" is worth up to 100 × 9.61 × 0.80 ÷ 17.47 = **44 points**.

A real question set has 10 to 20 questions, where no question carries more than twice the average share; this two-question example leaves that rule out.

Run it: `python sparkle_score.py examples/worked_example.json`

<p align="center"><img src="figures/fig6.svg" alt="Figure 6" width="660"></p>

*Figure 6. Worked example: points per question, and points left on the table.*

## 13. Limitations

- The IAB's framework for AI visibility (2026) has four layers: presence, prominence, portrayal and persuasion. The Sparkle Score measures the first two. How AI describes you, and whether that persuades buyers, are separate questions.
- Not traffic: visits depend on your page and your price. Track them separately.
- Not comparable across markets: a 40 in note-taking apps and a 40 in payroll software come from different questions.
- Not a forecast: it measures being shown today.
- Search volume comes from Google; it stands in for how often the same need is asked in AI, which no one publishes per question.
- A product named in an AI answer counts as shown whether the answer recommends it or not.

## References

1. Järvelin, K. & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM Transactions on Information Systems* 20(4).
2. Advanced Web Ranking. Google Organic CTR, Google US, all devices, unbranded queries, July 2026.
3. Aggarwal, P. et al. (2024). GEO: Generative Engine Optimization. *Proc. ACM SIGKDD*.
4. Romaniuk, J. & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.
5. Efron, B. & Tibshirani, R. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
6. Schulte, J., Bleeker, M. & Kaufmann, P. (2026). Don't Measure Once: Measuring Visibility in AI Search (GEO). arXiv:2604.07585.
7. Usage sources for §4: OpenAI via Axios (July 2025); Similarweb (2026); Alphabet Q2 2025 earnings call; Pew Research Center (July 2025).
