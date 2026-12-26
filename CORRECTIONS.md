# Corrections

Published versions stand as they are on Zenodo; https://doi.org/10.5281/zenodo.20512703 leads to all of them. Version 1.2 is no longer kept in this repository.

## Version 1.3, 26 December 2026

What was wrong or without a source in version 1.2:

1. **The main figure.** Version 1.2 led with a saving in the order of 10 TWh a year, plausibly 1 to 70, if all bots stopped. That range mixed two methods which measure different things. It is withdrawn. The paper now gives the electricity that bots use.
2. **Claims about its own result.** Version 1.2 said that the choice of bot share matters more than the arithmetic, that its two methods agree on the order of magnitude of the saving, and that the gap between them is itself the finding. None of this holds. It also called a quick sum of 257 TWh about ten times too high, measured against the saving. Against the electricity used, the higher estimate of version 1.3, it is three times too high. And it said that public data would never give one honest number, although two operators now publish the data for the electricity of a request.
3. **A guess in place of a measurement.** Version 1.2 assumed 0.5 to 5 joules for each request. Version 1.3 uses live data of Wikimedia and OpenStreetMap.
4. **Electricity behind web requests.** The range was 150 to 320 TWh in the table and 160 to 330 TWh in the text. It is now 160 to 294 TWh in both. Fixed networks counted for up to 120 TWh, although all of them together took only about 84 TWh in 2023.
5. **The factor for the saving.** The central factor of 0.2 was a choice, but version 1.2 called it derived. A measurement at Wikimedia takes its place.
6. **Wrong sources.** The 53 to 76 TWh for AI servers in 2024 was credited to the IEA. It is a figure of [MIT Technology Review](https://www.technologyreview.com/2025/05/20/1116327/ai-energy-usage-climate-footprint-big-tech/) for the United States. A report on wasted advertising was credited to Scope3 and IAS; it is Lunio's.
7. **Figures without a trace.** These are gone: a bot share of 57.5%, a share of 8.5% for AI crawlers, two figures for advertising, the comparison with a market of 0.8 to 1.3 billion US dollars for bot protection, and the claim that Cloudflare Radar added new traffic data in May 2026.
8. **World electricity in 2025.** 28,576 TWh in place of 28,200.
9. **Verification.** Version 1.2 said at its end that every figure had been verified. That was not so, and its own list of limits named one that had not been checked again. Version 1.3 names its own assumptions.
10. **Missing.** A University of Melbourne article that covers all bots, and the limit that the computers which send the requests are not counted.

In this repository, `inputs.csv` takes the place of `bot_energy_inputs.csv`, and `bot_energy_chart.svg` the place of `bot_energy_waterfall.svg`.

## Paper v1.2: the energy pool's range in one paragraph

Found 3 November 2026. The paragraph on the relevant energy pool gives it as 160 to 330 TWh, central 235. The range should read 150 to 320 TWh, as the paper's own table of bands has it, and as the files `bot_energy_inputs.csv` and `reproduce_v1.2.py` of that version use. The central figure and every computed result stay as they are, because the calculation always used 150 and 320.

AI disclosure: models of OpenAI (GPT-6.1 Sol) and Anthropic (Claude Opus 5.5) helped with this correction. Both makers have a commercial interest in how AI's energy use is reported.
