# Electricity for Web Bots: Two Estimates

*Descriptive study · NMAI Research · ORCID 0009-0003-4213-7769 · Version 1.3 · 26 December 2026 · CC BY 4.0 · DOI 10.5281/zenodo.20512703 (all versions)*

AI disclosure: this work was produced through an AI-assisted workflow directed and reviewed by the author.

## Summary

Answering requests from web bots takes roughly 7 to 12 terawatt-hours (TWh) of server electricity a year worldwide, by the better-supported of two estimates. The figure combines bot traffic from Cloudflare, which stands between many websites and their visitors, with live server power from Wikipedia's operator, the Wikimedia Foundation. Every request counts as if Wikimedia had answered it. The figure does not show electricity per request at small websites, or at heavier sites such as shops, social networks, search engines and AI chatbots. Few operators publish such data, and both kinds of site may well use more than Wikimedia.

A second, higher estimate gives 62 TWh for servers alone and 88 TWh with the networks that carry the requests. For scale, a terawatt-hour is a billion kilowatt-hours. Twelve TWh is 0.04% of the world's electricity in 2025.

Both estimates rely on the same share of bots. In November 2026, bots sent 38.9% of all requests on the network of Cloudflare, which also sells protection against bots. The lower estimate counts bot requests and multiplies them by electricity per request. In the year to November 2026, an average Wikimedia request took 4.3 joules, cooling included. A 10-watt lamp uses the same energy in less than half a second. A bot's request is probably heavier, at about 6.8 joules by bots' shares of Wikimedia's traffic in April 2025 and March 2026.

The higher estimate instead gives bots their share of the electricity data centres spend on web requests. Because no source was found for that total, a guess of this paper stands in for it.

Measurements favour the lower estimate. Matching the higher estimate would take 37 joules at the servers for every bot request, more than five times Wikimedia's heavier figure. On these inputs, the two server-only ranges come close but do not meet. The lower runs from 1 to 34 TWh and the higher from 39 to 111 TWh. They would meet if Cloudflare handled 17.5% of all requests, a little less than the lowest share assumed here (20%).

Stopping every bot would save only part of the electricity bots use, as long as the servers stay on. At Wikimedia, the saving would be less than a tenth because server power hardly follows traffic. A model of a single server gives 26% to 54%.

"Bot" means any automated program that sends requests to websites, from search crawlers to price scrapers, wanted or not. The computers that send the requests are not counted.

## Share of bots

Bots sent 38.9% of all web requests (HTTP) on Cloudflare's network in November 2026, up from 28.3% a year earlier. The count covers every call to a server, for pages, pictures or data. Both figures come from Cloudflare Radar, the firm's public data service, as published by the website TechnologyChecker.

Two other readings support the 38.9% figure. A query of Cloudflare Radar by this paper on 1 June 2026 gave 32.8% for the four weeks before. Cloudflare also publishes an open data file that tracks a fixed set of websites through 2026. On those sites, the share rose from 29.8% in those same four weeks to 35.3% in the four weeks to 30 November. If the whole network rose in step, 32.8% in May becomes 38.9% in November.

The share depends on what is counted. For web pages alone, Cloudflare reports 59.8% in the week to 10 December 2026. Pages make up only 9% of all requests, however, and about one bot request in seven fetches a page. Thales, which sells protection against bots, puts them at 53% of internet traffic in 2025. By TechnologyChecker's account, the firm counts traffic to the web applications that it protects, where bots gather.

How much of the 2026 rise is new traffic is not known. On the fixed set of websites, bot requests grew by 94% between January and November 2026, and requests from people grew by 27%. In the same year, Cloudflare changed how it detects bots. Its new model, announced on 31 August, is retrained more often than the old one. In the last week of September, the share on the fixed set went from 33.1% to 35.7%, and no explanation was found.

Crawlers that identify themselves form a small part of bot traffic. In September 2026, Cloudflare saw more than 500 billion requests a week from verified bots, which include those of search engines and AI firms. By this paper's calculation, verified bots make up about 2% of all bot requests on Cloudflare's network. Programs that hide what they are do not appear in that number.

## Lower estimate: requests times measured electricity

Servers answering worldwide bot traffic use 7.3 to 11.6 TWh of electricity a year under this method. Bots send about 6 quadrillion requests a year worldwide (6.1 × 10¹⁵). Answering them takes 7.3 TWh if a bot request uses 4.3 joules, the average at Wikimedia. It takes 11.6 TWh if a bot request uses 6.8 joules, as Wikimedia's figures on bots suggest.

### Number of requests

Worldwide bot traffic comes to 6.1 × 10¹⁵ requests a year at the midpoint of the range assumed for Cloudflare's share of all web requests. The ends of that range give 5.0 × 10¹⁵ and 7.9 × 10¹⁵. Cloudflare alone answers about 50 million bot requests a second. In the third quarter of 2026, its network served at least 128 million HTTP requests a second on average, by its *Impact Report 2026*. A Cloudflare post of 30 September 2026 gives 115 million, which would lower both lower-estimate results by a tenth.

Cloudflare's share of all web requests was not found, so two website counts set the range. On an undated page, Cloudflare says about 20% of the web stands behind its network. W3Techs finds Cloudflare on 31.3% of all websites (24 December 2026). The HTTP Archive, which test-loads several million websites, points to the lower end or below it. In its crawl of July 2025, by this paper's calculation, Cloudflare answered 20% of page requests, 24% of requests to sub-domains and 12% of those to third parties.

### Electricity per request

Server electricity averages 4.3 joules per request at Wikimedia: 3.1 joules are measured, and the rest is a world-average allowance for cooling and power supply. For a bot's request, Wikimedia's figures point to about 6.8 joules. Wikimedia and OpenStreetMap publish their server power live beside the number of requests they answer, and this paper read both on 24 December 2026. Cloudflare reports its electricity by the year. Many requests are answered from a cache, a store of copies of popular pages. The rest go to the servers behind the cache, which have more work to do.

| What was measured | Period | Requests a second | Power | Joules per request |
|---|---|---:|---:|---:|
| Cloudflare, all its services | 2025 | 81 million | 25 MW | 0.31 |
| Wikimedia, cache servers | November 2026 | 163,000 | 35 kW | 0.21 |
| Wikimedia, all 2,110 servers | December 2025 to November 2026 | 152,000 | 470 kW | 3.1 |
| Wikimedia, servers behind the cache, per request that reaches them | November 2026 | 42,000 | 461 kW | 11 |
| OpenStreetMap, 42 servers with a power reading, per request that reaches its servers | November 2026 | 5,400 | 9.2 kW | 1.7 |

Adding cooling and power supply turns Wikimedia's 3.1 joules per request into 4.3 joules. For Wikimedia and OpenStreetMap, power readings come from sensors inside the servers. Cooling and power supply added 38% at the world's average data centre in 2025, according to the International Energy Agency (IEA). Wikimedia's figure covers everything its servers do, including databases, analysis, developer tools and AI models. Cloudflare's total leaves out cooling in data centres that it does not run.

Wikimedia's own report agrees with the live data. For 2024, the foundation reports 18.37 kWh per million page views, or 66 joules per view. With cooling added, the live data also come to 66 joules, at about 15 requests per view.

Requests differ widely in cost. Wikimedia's cache servers answer three requests in four themselves, at 0.2 joules each. The fourth takes about 11 joules at the servers behind the cache. Adding the cache and cooling brings that request to 16 joules. OpenStreetMap needs 1.7 joules for a request that reaches its servers. In a laboratory test published in 2026, one machine used 0.02 joules to log a user out and 14.5 joules to log one in.

Bot requests are probably heavier than average because bots also read pages that few people visit, and a cache often does not hold those. In April 2025, bots made about 35% of Wikimedia's page views but at least 65% of its most expensive traffic. In March 2026, the foundation was blocking or throttling about 1.5 billion requests a day, around 30% of automated requests from rule-breaking crawlers. If those crawlers sent nearly all bot requests, bots made 39% of all requests there. Together, these figures give 6.8 joules per bot request, cooling included. The calculation carries both shares, 39% and 65%, over to November 2026 and gives bots 65% of the electricity behind the cache. The more requests bots send beyond the 39%, the lower the figure falls, towards the average of 4.3 joules. Their share of page views grew to nearly two-thirds by November 2026, so 6.8 joules is more likely too high than too low.

### Range

The lower estimate could be as low as 1 TWh or as high as 34 TWh. The low end pairs the smallest request count with 0.7 joules per request. OpenStreetMap reaches that average if the delivery network in front of it is as economical as Cloudflare's. The high end pairs the largest request count with 16 joules per request, which assumes no bot request can be answered from a cache.

A check from page views leads to a similar result. If every page a bot fetches cost as much as a whole Wikimedia page view, the total would be 16 TWh.

## Higher estimate: a share of data centres

Bots use about 88 TWh a year if they are given their share of the electricity behind web requests. Servers account for 62 TWh of that total, and fixed networks for 26 TWh.

| Step | Electricity (TWh) | × Share of bots | = TWh a year |
|---|---:|---:|---:|
| Shortcut: all data centres, share in web applications | 485 | 53% | 257 |
| Only work that answers web requests, plus fixed networks | 227 | 53% | 120 |
| Share of bots in all requests | 227 | 38.9% | 88 |
| Range | 160 to 294 | 35.3% to 53% | 56 to 156 |

The shortcut in the first row gives three times as much. It counts work that answers no web request and uses the higher bot share from web applications.

The electricity total in the second column is the weak point. According to the IEA, data centres used 485 TWh in 2025, 17% more than the year before. An IEA chart assigns about 149 TWh of that total to data centres built for AI and 332 TWh to conventional ones. By this paper's assumption, 110 to 210 TWh goes into answering web requests. The range runs from about a third to nearly two-thirds of the conventional part. No source was found to test that assumption. The IEA writes that there is "no comprehensive data on the share of different kinds of workloads".

Fixed networks add 50 to 84 TWh. All networks outside data centres took around 280 TWh in 2023, and the IEA's chart shows about 84 TWh of that for fixed networks. The upper value of 84 TWh is a ceiling because it includes the lines to homes and offices with all their traffic. Mobile networks are left out because most bot requests are assumed not to cross them.

## The gap between the estimates

For servers alone, the higher estimate is five to nine times the lower, and the measurements speak against it. The higher estimate requires 37 joules for each bot request. Even a Wikimedia request no cache can answer takes less than half as much, and OpenStreetMap and Cloudflare lie far below.

The guess about data centres is the likely reason. At Wikimedia's rate, all web requests from bots and people together would take about 19 TWh a year. That is 6% of the electricity of conventional data centres. The higher estimate assumes about a third or more.

The higher estimate cannot be ruled out. Wikimedia answers 72 requests a second per server, and the higher estimate would hold if the average server behind the web answered only about 8. A small website on a machine of its own may well answer fewer. A shop or social network may do more work per request than an encyclopedia. For small websites, only one figure was found, and it is low. A magazine on a solar-powered mini-computer used 40 joules per visitor in the year to November 2019, and a visit takes several requests.

Unusually busy machines do not seem to explain Wikimedia's low figure. Two short readings on 24 December 2026 showed its processors in use 13% of the time. Lawrence Berkeley National Laboratory (Berkeley Lab) assumes 20% to 50% for conventional servers in 2027.

## Saving if bots stopped

Stopping every bot would save less than a tenth of the electricity bots use, if all servers stayed on and their power followed traffic as little as at Wikimedia. Under the lower estimate, the saving is 0.6 to 1.0 TWh a year. Under the higher estimate, it is about 5 TWh. Networks add nothing here, because fixed networks use about the same energy whatever the traffic (IEA).

Wikimedia's data show how little server power follows load. On the average day in November 2026, requests rose by more than a third, from 139,000 to 189,000 a second. The power of all servers stayed between 491 and 499 kW. Requests that pass the cache matter more, yet 10% more of them went with only 0.9% more power. If 65% of requests past the cache come from bots and the same relation holds for so large a fall, the servers would draw about 6% less without bots. By the same figures, bots account for 63% of Wikimedia's electricity, so less than a tenth of their use would be saved.

A model of a single server gives a larger saving, 26% to 54% of the electricity bots use. The calculation uses the server loads above and two of Berkeley Lab's values for idle power: 36% of the maximum in 2023 and a floor of 30% for later years.

Operators could save more by then running fewer servers, though how much more is not known. One account points that way. On 11 December 2026, the Wikimedia Foundation wrote that traffic from AI bots and scrapers "has driven up costs over the last two years". It called enough hardware for sudden peaks "critical". Its yearly spending on hardware is rising from 4 to 5 million US dollars to 13 million. The foundation names higher prices first and does not say how much each factor adds.

The figures above are for every bot stopping at once. They do not show what one website saves by blocking bots, because a blocked request still has to be received and checked.

## Prior work

No other published total for bot-traffic electricity was found on the web or in the scholarly indexes OpenAlex, arXiv, Crossref and Zenodo (24 December 2026). Two related estimates exist.

- **Emissions of all bots.** An article from the University of Melbourne (8 January 2025) puts bots at around 3.7% of global emissions, half of its figure for the whole internet. It gives no electricity figure. At the world average for power generation, even this paper's higher estimate makes only 43 million tonnes of CO₂, or 0.1% of the CO₂ from burning fuels in 2025. The article does not say whether it also counts devices and their manufacture.
- **Savings by blocking.** A German technical note (August 2026) finds that a blocking tool can cut the data a website sends by up to 70%. It converts data volumes into electricity for single websites and gives no total for the web. The note's author developed the tool.

## Missing data

Three missing facts would help most:

1. Electricity per request at more operators, above all at small and medium-sized websites.
2. Cloudflare's share of all web requests.
3. How many servers operators would switch off without bots.

Electricity per request and how far power follows the load can be measured today, though only at one or two operators. The data-centre electricity behind web requests remains a guess. A capacity planner for data centres could judge the electricity assumed for web requests, and a network engineer the part for networks (specialist recommended).

On 21 September 2026 the European Commission adopted an act that ends the reporting of data traffic to the EU's database of data centres. The public part of the database shows energy and water, but not traffic. Whether the act is in force was not confirmed.

## Limits

Both estimates are orders of magnitude.

- **Ordinary websites:** If measurements at ordinary websites showed 30 joules or more per average request, the lower estimate would move into the higher estimate's range.
- **Cloudflare's share of requests:** The assumed range rests on website counts, where a large platform weighs no more than a small blog. If Cloudflare handled only 10% of all requests, the lower estimate would begin at 19 TWh.
- **Very heavy requests:** Neither estimate adds anything for requests that set an AI model to work. In 2025 Google put its median Gemini text prompt at about 900 joules, and OpenAI its average ChatGPT query at about 1,200 (IEA). An answer of that size is at least 200 times Wikimedia's average. In 2009 Google put its average search at about 1,000 joules.
- **Share of bots:** Cloudflare decides what counts as a bot, and both Cloudflare and Thales sell protection against bots.
- **Networks:** Only the higher estimate includes networks, because no measured figure per request was found.
- **Charts:** The values 149, 332 and 84 TWh were read off charts. Each may be off by about 2 TWh.
- **Value of bots:** No judgement is made on which bots are worth their electricity.

## Reproduction

The script `reproduce_v1.3.py` recalculates every estimate with Python's standard library. It reads `inputs.csv`, which lists each figure with its source, and small data files that `collect.py` made from the saved originals. Those data files include 9,480 hourly readings of Wikimedia's power and requests. Wikimedia's service keeps such readings for about 14 months, so the measurement can be repeated there with newer ones. It drops the oldest readings used here from January 2027 on, but the data files keep them.

## Verification

- **Traced to their pages** on 24 December 2026 by Claude Opus 5.6: the figures taken from the sources below, unless the table gives another day. No saved copy exists of this paper's own Cloudflare query of 1 June 2026.
- **Compared by program:** every number in this text, with the results of the script or with a passage of its source.
- **Assumed by this paper and tested by nothing:** the data-centre electricity behind web requests (110 to 210 TWh) and the lower value for fixed networks (50 TWh).
- **Not read:** Cloudflare Radar's own pages, the index Semantic Scholar and a University of Bristol study of 2013 on a newspaper's website.

## Sources

Read on 24 December 2026, unless the table says otherwise.

| Source | Used for | Date |
|---|---|---|
| Wikimedia, [public monitoring](https://grafana.wikimedia.org) | Power of its servers and requests, by the hour | 1 November 2025 to 30 November 2026 |
| OpenStreetMap, [public monitoring](https://prometheus.openstreetmap.org) | Power of its servers and requests | November 2026 |
| Wikimedia, [page view service](https://wikimedia.org/api/rest_v1/) | Page views by people and bots | January 2024 to November 2026 |
| Wikimedia Foundation, [*Environmental Sustainability Metrics 2024*](https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Environmental_Sustainability_Metrics_2024.pdf) and [Sustainability page](https://meta.wikimedia.org/wiki/Sustainability) | Electricity of its data centres, 18.37 kWh per million page views | Covers 2024 |
| Wikimedia Foundation, [*How crawlers impact the operations of the Wikimedia projects*](https://diff.wikimedia.org/2025/04/01/how-crawlers-impact-the-operations-of-the-wikimedia-projects/) | Bots in page views and in expensive traffic | 1 April 2025 |
| Wikimedia Foundation, [*Quo Vadis, Crawlers?*](https://diff.wikimedia.org/2026/03/26/quo-vadis-crawlers-progress-and-whats-next-on-safeguarding-our-infrastructure/) | Blocked automated requests | 26 March 2026 |
| Wikimedia Foundation, [*Skyrocketing hardware costs*](https://diff.wikimedia.org/2026/12/11/skyrocketing-hardware-costs-what-this-means-for-the-wikimedia-communities-in-2027-and-beyond/) | Spending on hardware, bots as a cause | 11 December 2026 |
| TechnologyChecker, [*Web Traffic Statistics 2026*](https://technologychecker.io/blog/web-traffic-statistics) and [*What Percentage of Internet Traffic Is Bots?*](https://technologychecker.io/blog/bot-traffic-statistics) | Its readings of Cloudflare Radar: bots in all requests, pages in all requests; what Thales counts | 8 December 2026 |
| Cloudflare, [*Radar 2026 Year in Review*](https://radar.cloudflare.com/year-in-review/2026) with its [traffic file](https://radar.cloudflare.com/year-in-review/2026/data/traffic.WW.json) | Bots on a fixed set of websites and in page requests | 16 December 2026 |
| Cloudflare, [*Impact Report 2026*](https://cfl.re/impact-report-2026) and [*Emissions Inventory 2025*](https://cfl.re/impact-team-emission-inventory-report) | Requests a second in 2026, its electricity in 2025 and what that figure leaves out | December 2026 |
| Cloudflare, [*The Internet has a second audience*](https://blog.cloudflare.com/agentic-web/) | Requests a second, verified bots | 30 September 2026 |
| Cloudflare, [*Radar 2025 Year in Review*](https://blog.cloudflare.com/radar-2025-year-in-review/) | Requests a second in 2025 | 15 December 2025 |
| Cloudflare, [changelog for bots](https://developers.cloudflare.com/changelog/product/bots/) and [About page](https://www.cloudflare.com/about-overview/) | New detection model; its share of the web | 31 August 2026; no date |
| Thales, [*2026 Bad Bot Report*](https://cpl.thalesgroup.com/resources/application-security/2026-bad-bot-report), web page | Bots in internet traffic, 53% | Covers 2025 |
| W3Techs, [reverse proxy trends](https://w3techs.com/technologies/history_overview/proxy/all) | Websites behind Cloudflare | 24 December 2026 |
| HTTP Archive, [*Web Almanac 2025*, chapter CDN](https://almanac.httparchive.org/en/2025/cdn) | Cloudflare's part of requests in a crawl | July 2025 |
| IEA, [*Key Questions on Energy and AI*](https://www.iea.org/reports/key-questions-on-energy-and-ai) | Data centres in 2025 (p. 108), AI and conventional (p. 25), cooling (p. 108), AI answers (p. 33) | 16 April 2026 |
| IEA, [*Energy and AI*](https://www.iea.org/reports/energy-and-ai) | Types of work (p. 56), networks (pp. 71 and 74) | 10 April 2025 |
| IEA, [*World Energy Outlook 2026*](https://www.iea.org/reports/world-energy-outlook-2026) | World electricity, CO₂ from fuels | 19 November 2026 |
| IEA, [*Electricity 2026*](https://www.iea.org/reports/electricity-2026/executive-summary) | CO₂ from power generation | 6 February 2026 |
| Lawrence Berkeley National Laboratory, [*2025 Update*](https://doi.org/10.71468/P1RP4F) and [*2024 report*](https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report.pdf) | Idle power and load of servers | June 2026; December 2024, read 22 December 2026 |
| [*Measure Once, Model Everywhere*](https://arxiv.org/abs/2607.01246), arXiv | Laboratory test of electricity per request | 1 June 2026 |
| [*Stromverbrauchs- und CO₂-Ausstoß-Verringerung durch Botmitigation und Anti-Scraping*](https://doi.org/10.5281/zenodo.22018287), Zenodo | Savings by blocking at single websites | 19 August 2026 |
| Google, [*Powering a Google search*](https://googleblog.blogspot.com/2009/01/powering-google-search.html) | Electricity of one search | 11 January 2009 |
| Low-tech Magazine, [*How Sustainable is a Solar Powered Website?*](https://solar.lowtechmagazine.com/2020/01/how-sustainable-is-a-solar-powered-website/) | Electricity per visitor of a small website | January 2020 |
| University of Melbourne, [*How bots are driving the climate crisis and how we can solve it*](https://pursuit.unimelb.edu.au/articles/how-bots-are-driving-the-climate-crisis-and-how-we-can-solve-it), Pursuit | Bots in global emissions, 3.7% | 8 January 2025 |
| [Delegated Regulation (EU) 2024/1364](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj/eng) and [C(2026) 3472](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=PI_COM%3AC%282026%293472) | What the EU's data-centre database collects and makes public | 14 March 2024; 21 September 2026 |

### Related papers

Also by NMAI Research: [AI Power Demand at Two US Grid Operators](https://doi.org/10.5281/zenodo.20559430), [Announced against financed: Britain's data centre grid queue](https://nmairesearch.com/uk-datacentre-queue.html) and [The Consumer Incidence of the AI Buildout](https://doi.org/10.5281/zenodo.20941003).

### Citation

> NMAI Research (26 December 2026). *Electricity for Web Bots: Two Estimates (v1.3).* Zenodo.  
> <https://doi.org/10.5281/zenodo.20512703>

The DOI above leads to the latest version of this record.

### Licence

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

## Changes in version 1.3

Version 1.3 rewrites the paper from December 2026 data. Against version 1.2 of 22 July 2026:

1. **Main result.** The paper now leads with the electricity bots use. Version 1.2 gave about 77 TWh for that; the higher estimate of 88 TWh is the same calculation with new inputs. But version 1.2 led with what stopping all bots might save, an order of 10 TWh a year and plausibly 1 to 70. The range is withdrawn; it mixed two methods that measure different things.
2. **Electricity per request.** Measured values from Wikimedia, OpenStreetMap and Cloudflare replace version 1.2's guess of 0.5 to 5 joules.
3. **Withdrawn claims.** Version 1.2 made three claims that do not hold: the choice of bot share matters more than the arithmetic, its two methods agree on the order of magnitude, and the gap between them is itself the finding. It also said that public data would never give one honest number, but for the electricity of a request two operators now publish the data. Against the higher estimate, the shortcut in the table is three times too high. Version 1.2 called it about ten times too high, measured against the saving.
4. **Newer inputs.** The bot share rises from 32.8% to 38.9%. Cloudflare's requests increase from 81 to 128 million a second. The firm's share of websites rises from 24.1% to 31.3%. World electricity in 2025 is 28,576 TWh in place of 28,200.
5. **Electricity behind web requests.** The range is now 160 to 294 TWh. The upper limit is lower because fixed networks cannot take more than about 84 TWh. Version 1.2 gave 150 to 320 TWh in its table. Its text gave 160 to 330 TWh. The central value is the midpoint, 227 TWh in place of 235.
6. **Saving.** A measurement at Wikimedia replaces the central factor of 0.2, which was this paper's choice, though version 1.2 called it derived.
7. **Wrong sources.** Two misattributed figures are removed. Version 1.2 credited the IEA with 53 to 76 TWh for AI servers in 2024. The figure is from [MIT Technology Review](https://www.technologyreview.com/2025/05/20/1116327/ai-energy-usage-climate-footprint-big-tech/) for the United States. Version 1.2 also credited Lunio's report on wasted advertising to Scope3 and IAS.
8. **Figures without a trace.** A 57.5% bot share and an 8.5% share for AI crawlers are removed. Two advertising figures and the comparison with a market of 0.8 to 1.3 billion US dollars for bot protection are dropped. The claim that Cloudflare Radar added new traffic data in May 2026 is gone.
9. **Added.** The University of Melbourne's estimate, the German note on blocking and the limit that sending computers are not counted.

### Earlier versions

Earlier versions were drafted with Claude Opus 4.8, also a model of Anthropic, and stay on Zenodo, each in a record of its own (v0, v1, v1.1 and v1.2).

## AI assistance and interests

The author directed the work and approved this version for release.

| Model, maker | Harness | What it did | Its maker's interest |
|----|----|----|--------|
| Claude Opus 5.6, Anthropic | Claude Code 2.1.354 and 2.1.358 | Collection of the data, calculations, draft, wording check | Operates bots counted in the traffic measured here; they sent the third most requests among verified bots in November 2026, by Cloudflare's data |
| Gemini 4 Neon, Google | Antigravity 1.6.4 | Check of the facts against the sources, final wording | Operates bots counted in the traffic measured here; they sent the most requests among verified bots in November 2026, by Cloudflare's data |
| GPT-6.3 Astra, OpenAI | Codex 0.180.0 | Check of the finished text against its evidence | Operates bots counted in the traffic measured here; they sent the fourth most requests among verified bots in November 2026, by Cloudflare's data |

These models are not neutral, and AI errors may survive review.
