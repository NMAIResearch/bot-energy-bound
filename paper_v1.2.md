# How Much Electricity Does Bot Web Traffic Actually Use?
### A transparent order-of-magnitude bound, v1.2 (proof-of-method, not precision)

**Author:** NM AI Research · ORCID 0009-0003-4213-7769
**Version:** v1.2 (anchor refresh of v1.1) · Date: 2026-07-22 · License: CC BY 4.0
**Record:** Zenodo, all versions: https://doi.org/10.5281/zenodo.20512703

Version 1.2 is an anchor refresh: four corrections, three of which move numbers, none of which moves the headline bound. Full detail in the Changelog at the end.

---

## Abstract

No single honest figure for the electricity consumed by automated ("bot") web traffic is recoverable
from public data, yet such figures are quoted as if firm. This paper shows why, and bounds the
quantity transparently. A naive calculation, multiplying two numbers that do circulate ("bots are
about half of web traffic" and "data centres use ≈485 TWh"), yields ≈257 TWh/yr. That figure is
constructed here as an illustration; as the *Prior work* section sets out, no one published it. It is
inflated roughly an order of magnitude by three implicit choices: (1) multiplying a request-share by
*total* data-centre energy, a pool full of non-request workloads such as storage, internal compute and
AI training; (2) using a web-application bot fraction (≈53%) where a whole-network one (≈33%)
belongs; and (3) allocating energy by *average* share rather than the *marginal* energy actually
freed on a baseload system. Two largely separate methods then bracket the answer at order ≈10 TWh/yr
(plausibly 1–70), while disagreeing on the central value by roughly five-fold. That disagreement is
itself the finding. One framing caveat is explicit: the marginal allocation means this bounds the
energy that would be *saved* by removing bots, a consequential quantity. An *attributional* "share of
energy bots use" would be larger, toward the ≈77 TWh average-allocation row. The contribution is
methodological: a reproducible deflation procedure built from free primary sources, a derived
allocation factor, and an explicit account of which assumptions move the result most.

---

## The one-line claim

> Two largely separate methods bracket the annual *marginal* energy of bot web traffic at order ≈10 TWh
> (plausibly 1–70 across three methodological choices), far below the ≈257 TWh a naive multiply
> yields. The methods agree on the order of magnitude but disagree on the central value by roughly
> five-fold (top-down ≈15, bottom-up ≈3). That disagreement is not a failure to resolve. It is the
> finding: no single honest figure survives scrutiny.

For scale: ≈10 TWh is 0.035% of global electricity. The denominator is 28,200 TWh, the IEA's global
electricity consumption for 2025 (*Electricity 2026*), stated on a consumption basis because the
numerator is consumption. Even the illustrative ≈257 TWh would be only 0.91% of it.

---

## Prior work: what has actually been quantified, and what has not

A fair question: whose number is being deflated? The honest answer shapes the whole paper. **No published estimate isolates the electricity of bot web traffic in TWh.** A fresh literature scan
(2026) confirms it, as did the v1 review. What exists instead is a set of fragmented, motivated and
mutually incompatible quantifications around the edges of the question:

- **Bot-traffic carbon, ad-fraud subset.** Scope3 × IAS, *Wasted Ad Spend Report 2024*, report
  ≈561 gCO₂e of invalid traffic per 100 paid ad clicks; Scope3 elsewhere models ≈1 g CO₂ per ad
  impression and more than 7.2 Mt CO₂/yr from programmatic ads. *Source-motive flag (lens 3): Scope3, IAS and Lunio sell the carbon-measurement and fraud-mitigation fix, so these are claims that circulate rather than neutral measurements.* They are carbon, not energy, and a sub-slice of
  it, so they cannot be summed into a bot-energy total.
- **Bot-traffic share.** The input everyone multiplies is itself a moving target, and it is moving
  upward. Imperva (Thales), *Bad Bot Report 2026*, published 29 April 2026 and covering calendar
  2025, puts automated traffic at 53% of web-application traffic, up from 51% the year before. The
  whole-network HTTP figure is lower: a first-party pull from the Cloudflare Radar API on
  1 June 2026 returned 32.8% (trailing 28 days). Alongside these, 2025 added AI-crawler shares of
  ≈4.2–8.5% of HTML requests, with roughly 80% of AI crawling done for training and returning no
  referral benefit.
- **The reliability of the energy denominator.** Mytton & Ashtine (2022) reviewed 258 data-centre
  energy estimates and found systematic methodological defects in data availability and
  transparency. WRI notes that institutional 2030 data-centre projections span roughly 200 to more
  than 1,000 TWh.

So the premise of this paper is not that a published bot-energy number is wrong. It is sharper: the
environmental cost of bots is being quantified *only* in fragments, in incompatible units, by
motivated sources, on top of an energy denominator that is itself documented as unreliable. The
≈257 TWh figure below is therefore *constructed here*, being the number a reasonable person would
get by naively combining the two most-circulated inputs, to show what that naive combination hides.
It is an illustration, not a citation.

---

## The bound, built as a waterfall (each row is one defensible choice)

`bot energy ≈ relevant energy pool × bot fraction × allocation factor`

| Step (each is one defensible methodological choice) | Pool (TWh) | × Bot frac | × Alloc | = TWh/yr |
|---|---:|---:|---:|---:|
| Naive baseline (illustrative), full DC energy × web-app bot % × average | 485 | 0.53 | 1.0 | ≈257 |
| Carve the pool: request-serving plus server-side network only, not training | ≈235 | 0.53 | 1.0 | ≈125 |
| Honest bot frame: Cloudflare whole-HTTP, not Imperva web-app | ≈235 | 0.328 | 1.0 | ≈77 (attributional) |
| Marginal allocation: energy actually freed, not average share | ≈235 | 0.328 | 0.2 | ≈15 (top-down centre) |
| Full honest band, all three parameters across their real ranges | 150–320 | 0.328–0.53 | 0.1–0.4 | ≈5–68 |

Note the ≈77 TWh row: that is roughly the *attributional* answer, the share of energy bots account
for. The ≈15 row applies the marginal factor on top, giving the energy that would actually be
*freed* by removing bots. Both are reported on purpose; see parameter 3.

**Neither row is the headline.** The headline is the order-of-magnitude bound across both methods,
order ≈10 TWh, plausibly 1–70. Reporting the top-down centre as though it were the answer would
discard the second method and the disagreement between them, which is the result this paper is for.

**Bottom-up check:** ≈3.5–4.2×10¹⁵ bot requests/yr × ≈0.5–5 J/request gives
≈0.5–5.8 TWh, centre ≈2–3. Derivation below.

---

## The three parameters that move everything

**1. The energy pool: the denominator trap.**
Bot fraction is measured on HTTP requests, but total data-centre energy includes large non-request
workloads (storage, internal compute, AI training) that serve no external request. The IEA put
data-centre electricity demand at 485 TWh in 2025, a 17% rise on the year, with a projection of
roughly 950 TWh by 2030 (*Key Questions on Energy and AI*, 16 April 2026). In v1.1 that 485 was a
projection; it is now the IEA's own outturn for 2025. Multiplying a request-share by that whole pool
is invalid. Carving to the request-serving data-centre slice plus server-side network transmission
gives a pool of ≈160–330 TWh, central ≈235. The IEA puts AI-specific servers at ≈53–76 TWh in 2024,
some 13–18% of data-centre energy, so traditional workloads still dominate. The carve mostly removes
storage and internal compute, and it matters more over time as AI grows.

The network component is not double-counted, and it is worth stating why, because the two pools are
easy to conflate. The IEA's data-centre figure already contains in-facility networking, meaning
top-of-rack switches and internal routers. Data-transmission networks are tracked by the IEA as a
*separate* pool of ≈260–360 TWh, of which roughly two-thirds is mobile last-mile radio access. Only
the server-side, fixed-network portion of that second pool is added here; the mobile last-mile is
carved out, because a bot request does not traverse it.

**2. The bot fraction: the sampling-frame trap, and a third frame has now appeared.**
"Bots are 53% of traffic" (Imperva, 2026 edition, 2025 data) is a web-application sample, where bots
concentrate. Across all HTTP requests, the figure is 32.8% (Cloudflare Radar, self-pulled
1 June 2026). Neither is wrong. They measure different denominators. Use the frame-dependent range,
≈33–53%, and name the frame.

A third frame is now in circulation. On 3 June 2026 Cloudflare reported that automated traffic had
passed human traffic at 57.5% against 42.5%: a Radar dashboard reading covering HTTP requests **to HTML content**, widely carried without that qualifier. Across all HTTP requests the same network was
at roughly a third. It is a live dashboard figure, so it drifts, and it is dated here accordingly.

It is not used as an input. The energy pool is not HTML-only, so an HTML-only bot fraction cannot be
applied to it. Three published bot shares now circulate on three frames, roughly 33%, 53% and 57.5%,
and the spread between them is wider than the deflation this paper performs. The choice of frame
does more work than the arithmetic does.

Cloudflare itself has since argued that the binary is losing its usefulness. Its post *Moving past bots vs. humans* (21 April 2026) holds that what matters is not humanity in the abstract but whether
traffic is attack traffic, and whether crawler load is proportional to what it returns. That is a
measurement provider undercutting the axis on which its own most-quoted statistic is defined. For
this paper it cuts two ways: it supports the argument that the frame is a choice rather than a fact,
and it is a reason to expect the bot fraction to become harder to define rather than easier.

**3. The allocation factor: the headline deflation, derived, and what question it answers.**
Data centres run on baseload. Removing bot traffic does not linearly remove energy, because servers
held for peak human load cannot be powered down. The energy actually *freed* (marginal) is a
fraction of the bot's *average* share.

> **Derivation.** Server power is approximately `P(u) ≈ P_idle + (P_peak − P_idle)·u`. With idle
> fraction `f = P_idle/P_peak ≈ 0.3–0.5` and real-world utilisation `u ≈ 0.1–0.5`, the dynamic
> (marginal over average) share is `(1−f)u / [f + (1−f)u]`, spanning ≈0.1 at the high-idle,
> low-utilisation corner to ≈0.5 at the low-idle, mid-utilisation corner. We adopt 0.1–0.4 as the
> central working range and treat the 0.4–0.5 corner as the upper tail.
>
> **Source of the idle range.** The functional form is from Barroso & Hölzle (2007); the range is
> current. LBNL's *2025 Update* (18 June 2026, DOI 10.71468/P1RP4F) sets a floor of 30% on
> idle-to-maximum power for conventional servers, held constant after 2026, and reports expert views
> of up to 50% in latency-sensitive operations. Measured idle on AI accelerators is lower, at 20%
> (Brookhaven, in Newkirk et al. 2025), and best-in-class SPECpower results reach 16–17%, but bot web
> traffic runs on conventional servers, so the conventional figure applies.
>
> The derivative runs counter to intuition and is worth stating: `∂A/∂f = −u/D² < 0`, so a *lower*
> idle fraction gives a *higher* allocation factor. If the fleet becomes more energy-proportional
> than LBNL models, this bound moves up, not down.
>
> **Upward risk (load-bearing assumption):** this treats bots as *riding spare capacity*. If bot load
> instead *drives* capacity provisioning, meaning servers are added because of it, the relevant
> factor rises toward 1.0. That is the dominant upward risk, and the honest reason the upper tail is
> fat.

> **What question this answers.** A marginal allocation answers a *consequential* question: how much
> energy would be freed if bot traffic stopped. The paper's title asks how much bot traffic uses,
> which has an *attributional* reading: what share of energy should be assigned to bots. Those are
> different quantities, and the attributional one is larger, being roughly the ≈77 TWh
> average-allocation row before the marginal discount. We report the marginal figure as the headline
> because it is the decision-relevant one for anyone weighing whether to block bots, and we state
> plainly that the attributional "use" figure is higher. Quoting a single number without saying which
> question it answers is itself one of the hidden choices this paper is about.

---

## Bottom-up cross-check: derived, not asserted

Cloudflare Radar measures ≈81×10⁶ HTTP requests/s across its network. At a 32.8% bot fraction that
is ≈8.4×10¹⁴ bot requests/yr *on Cloudflare*. Scaling to a global figure is the load-bearing
assumption of this cross-check. W3Techs (read 22 July 2026) reports Cloudflare in front of 24.1% of
all websites, and 84.0% of those that use a reverse proxy at all. Applying a 20–24.1% share gives
≈3.5–4.2×10¹⁵ global bot requests/yr. At ≈0.5–5 J/request, an order-of-magnitude engineering
estimate rather than a measurement, that is ≈0.5–5.8 TWh/yr, centre ≈2–3 depending on how the
midpoint of the joule range is taken.

The scaling range needs its own caveat, and it is the same trap the paper is about. The quantity
required is Cloudflare's share of global HTTP *requests*, and W3Techs measures *websites*. Cloudflare
fronts a long tail of low-traffic sites, so its request share may sit below its site share, which is
why the lower bound retains 20% rather than moving wholesale to the new measurement.

Two of this estimate's inputs, the Cloudflare-to-global scaling and the joules per request, are
themselves soft, so the bottom-up is a coarse bracket rather than a precise independent
corroborator. It centres *below* the top-down (≈3 against ≈15), pulling the estimate down. Honest
reading: the two methods bracket the order of magnitude and disagree on the central value by roughly
5.3×, which is exactly what the thesis predicts when a number needs this many choices. The refreshed
Cloudflare web share widened that gap from roughly 4× in v1.1. Updating an input made the paper's own
finding stronger, which is the behaviour a method should show when it is measuring something real.

**The two methods share one input.** Both ingest the same bot fraction, so they are not independent.
It enters both linearly and cancels from their ratio:

`ratio = (pool × allocation) ÷ [(requests/s × seconds/yr ÷ web share) × J/request ÷ 3.6×10¹⁵]`

The 5.3× disagreement is therefore invariant to the shared input and cannot be an artefact of it.
The consequence is narrower: the two methods are not a check on the bot fraction, since an error
there moves both estimates together. They check everything else, which is where the gap lives.

---

## Other cross-checks: what they are, and are not

**Economic, a sanity sniff-test rather than corroboration.** The bot-mitigation market is
≈$0.8–1.3B/yr; the energy bound of 5–68 TWh at ≈$70/MWh is ≈$0.34–4.7B/yr of electricity. Same order
of magnitude, but different channels, since mitigation spend tracks fraud and scraping harm avoided
rather than power consumed. Useful only to flag a 100× error, not as evidence for the central
estimate.

---

## Why no single honest number exists, and never will from public data

Only hyperscalers and CDNs hold the joined telemetry, traffic *type* against energy *per workload*,
needed to pin this down, and they do not publish it. Everything public is either a traffic
measurement with no energy, or an energy measurement with no traffic breakdown. Bridging them
requires the three choices above, and each legitimately moves the answer by a multiple. So the
deliverable is not a figure. It is a defensible range plus an explicit account of which assumptions
move it most. Anyone quoting a single number is hiding three choices.

This claim was worth re-testing at v1.2, because the public telemetry did improve. Cloudflare Radar
added a content-type distribution and an API traffic share in May 2026, both filterable by human,
bot or all traffic, and its AI Insights page now breaks HTML page requests down by client type. That
is genuinely more structure than existed when v1 was written. It does not close the gap: every one
of those additions is on the traffic axis, and none of them carries an energy axis. The claim
survives, now with a dated test behind it rather than an assertion.

---

## Honesty ledger: what this version does not do

- **Order of magnitude, not precision.** The allocation factor and the pool are the two softest
  inputs. The allocation is derived from energy-proportionality, but its upper tail depends on the
  unverifiable provisioning question. The pool is anchored to the IEA, but the request-serving
  fraction within it is modelled rather than measured, since the EU data-centre disclosure database
  reports facility KPIs only (PUE, water, renewables) with no workload-type split. Treat any central
  value as an order of magnitude.
- **The two methods disagree by roughly five-fold.** Stated, not hidden. It is the strongest single
  illustration of the thesis.
- **One input is still measured on the wrong frame, knowingly.** The bottom-up scales by Cloudflare's
  share of websites because that is what is published, when what the arithmetic needs is its share of
  requests. This is a frame mismatch of exactly the kind parameter 2 is about, sitting inside the
  paper's own cross-check. It is bounded rather than resolved, and it is the first thing to fix if a
  request-share measurement becomes available.
- **The ≈81×10⁶ requests/s Cloudflare anchor was not re-verified at primary for v1.2**, because the
  Radar API requires a token. It is carried forward from v1 and dated accordingly.
- **The joules-per-request range is unsegmented, and that is its main weakness.** A single 0.5–5 J
  band is applied to all bot traffic, when the underlying population is not one thing. A cheap
  crawler GET returning a 304 with no origin database call sits well below the 0.5 J floor, while an
  agentic request driving a headless browser and an uncached origin query sits above the 5 J ceiling.
  Segmenting by request class would be the single most valuable improvement to the bottom-up, and it
  is not attempted here.
- **Three upward mechanisms are named but not modelled.** Inline security inspection, since web
  application firewalls and bot classifiers process every request whether or not the payload is
  served; cache-busting, since scrapers that defeat edge caching force origin work costing far more
  than a cached asset; and retry loops against rate limits, which multiply request volume without
  returning content. Each argues that a bot request is heavier than the average request, which is the
  assumption the top-down makes by multiplying a request-share by an energy pool. The measured
  version of this exists: Wikimedia reports bots at roughly 65% of resource-intensive traffic against
  roughly 35% of pageviews, implying an intensity of about 1.9× on that corpus. That figure is
  carried in the parked v2 working script rather than in this bound, because it is a single,
  unusually media-heavy corpus, and it has not been verified at primary for this version. It is the
  clearest known reason the true figure could sit above this band.
- **Marginal against attributional.** The headline is the marginal (savings) quantity; the
  attributional (use-share) quantity is larger. Both are shown.
- **Value-neutral on purpose.** This bounds how much energy, not how much is wasted. Which traffic
  earned its electricity is a separate layer, kept out so the measurement stays credible.

---

## Changelog

**v1.2 (2026-07-22)** anchor refresh. Four corrections, three of which move numbers. The headline
bound is unchanged.

1. **A withdrawn framing was still shipping in the reproduction script.** `reproduce_v1.1.py`
   labelled the top-down marginal row as the headline and printed the bound as 0.048% of global
   electricity, while the paper text said order ≈10 TWh and 0.03%. Two files in the same record
   disagreed. The script now names the top-down centre as one method's centre and prints the
   headline separately. The earlier "≈15 TWh, 0.048%" framing is WITHDRAWN as a headline. The
   ≈15 TWh figure remains valid as what it always was, the centre of the top-down method alone.
2. **The global-electricity denominator was wrong-basis and undated.** It was 30,500 TWh, which
   appears to be a generation figure. Corrected to 28,200 TWh, the IEA's 2025 global electricity
   *consumption*, matching the basis of the numerator. This is the paper's own denominator lens
   applied to the paper.
3. **Both bot-fraction anchors are now dated, and one is first-party.** The whole-HTTP fraction is a
   self-pull from the Cloudflare Radar API on 2026-06-01 (32.8%), not a press snapshot. Imperva's
   figure is dated to the 2026 edition. The IEA pool figure moves from projection to outturn.
4. **The bottom-up scaling assumption was stale.** Cloudflare's share of websites has risen from the
   15–20% used in v1.1 to 24.1%, which *widens* the disagreement between the two methods from
   roughly 4× to 5.3×.

Following an adversarial review before publication, five further changes were made, none of which
moves a number:

- The idle-fraction range is anchored to LBNL's *2025 Update* rather than to Barroso & Hölzle alone,
  and the sign of `∂A/∂f` is stated. The range itself is unchanged: LBNL's 30% conventional-server
  floor and its reported expert ceiling of 50% are the values already in use.
- The description of the two methods as "independent" is WITHDRAWN as overstated. They share the bot
  fraction. The cancellation argument replaces it.
- The pool section states why the data-centre and transmission pools are not double-counted. That
  clarification was in v1 and was lost in the v1.2 rewrite.
- The 57.5% figure is treated as a Cloudflare telemetry reading announced informally, rather than as
  an unciteable relay. It remains outside the bound, because the pool is not HTML-only.
- The honesty ledger gains the joules-per-request segmentation gap and three unmodelled upward
  mechanisms.

The public-telemetry claim was also re-tested against Cloudflare Radar's May 2026 additions rather
than re-asserted.

**v1.1 (2026-06-15)** red-team revision. Premise grounded in real adjacent citations with motive
flags; ≈257 TWh explicitly labelled illustrative; marginal against attributional made explicit;
bottom-up derived from the Cloudflare anchor; mid-sentence bold removed.

**v1 (2026-06-02)** revised after an external critique that re-checked the maths, which reproduced,
and challenged the framing: allocation factor derived rather than asserted; central estimate
reframed to order ≈10 TWh, 1–70, with no single central asserted; bottom-up corrected from "agrees"
to "brackets, disagrees by several-fold, pulls down"; economic cross-check demoted to a sniff-test;
abstract corrected on the AI-training share; naive baseline labelled a constructed figure.

---

## Sources (graded)

**Primary and load-bearing**

| Source | Used for | Read |
|---|---|---|
| Cloudflare Radar (free API) | Whole-network bot fraction, 32.8% | Self-pulled 2026-06-01 |
| W3Techs | Cloudflare web share, the bottom-up scaling | 2026-07-22 |
| IEA, *Electricity 2026* | Global electricity consumption, 28,200 TWh | 2026-07-22 |
| IEA, *Key Questions on Energy and AI* | Data-centre energy, 485 TWh in 2025 | Published 2026-04-16 |
| IEA, *Energy and AI*; *Data Centres & Data Transmission Networks* | Network pool, AI-server share | Carried from v1 |
| Barroso & Hölzle, *The Case for Energy-Proportional Computing* (IEEE Computer, 2007), with SPECpower_ssj2008 | The allocation functional form | Carried from v1 |
| LBNL, *United States Data Center Energy Usage Report: 2025 Update* (DOI 10.71468/P1RP4F) | Idle-to-maximum power range for conventional servers | Published 2026-06-18 |
| Mytton & Ashtine (2022), review of 258 data-centre energy estimates | Denominator reliability | Carried from v1 |

**Vendor or contrast, motive-flagged**

| Source | Used for | Motive flag |
|---|---|---|
| Imperva (Thales), *Bad Bot Report 2026* (published 2026-04-29) | Web-app bot frame, the high end at 53% | Sells bot mitigation |
| Scope3 × IAS, *Wasted Ad Spend Report 2024*, and Scope3 ad-emissions models | Ad-fraud carbon, the adjacent quantifications | Sells the measurement and the fix |
| Bot-mitigation market TAM reports | The defensive floor and economic sniff-test | Vendor-sized market |
| WRI | Range of data-centre projections | None material |

*The disagreement between sources, Cloudflare against Imperva, top-down against bottom-up, vendor against academic, is not a problem to resolve. It is the finding.*

---

## Authorship and AI-assistance disclosure

Author: NM AI Research (ORCID 0009-0003-4213-7769). This analysis was produced with AI assistance,
disclosed for transparency. The author set the research question, methodology, and all judgment
calls, being the choice and ranges of the parameters, the build order, the value-neutral scope, and
the interpretation, and verified every quantitative claim against the cited primary sources.
Anthropic's Claude (Opus 4.8) assisted with data retrieval, calculation, literature search, and
drafting. Responsibility for the content, including any errors, rests with the author.

## How to cite

> NM AI Research (2026). *How Much Electricity Does Bot Web Traffic Actually Use? A transparent > order-of-magnitude bound (v1.2).* Zenodo. https://doi.org/10.5281/zenodo.20512703

The DOI above resolves to the latest version of this record.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0),
https://creativecommons.org/licenses/by/4.0/
