# Corrections

Errors found after a version was deposited. Deposited versions stand as published: `paper_v1.2.md` and `paper_v1.2.pdf` are not overwritten.

## Paper v1.2: the energy pool's range in one paragraph

Found 3 November 2026. The paragraph on the relevant energy pool says the carve "gives a pool of ≈160–330 TWh, central ≈235". The range should read ≈150–320 TWh, as the paper's own table of bands has it, and as `bot_energy_inputs.csv` (the `energy_pool` row) and `reproduce_v1.2.py` (`POOL_LOW_TWH`, `POOL_HIGH_TWH`) use. The central figure and every computed result stay as they are, because the calculation always used 150 and 320. The next version of the paper will carry the corrected sentence.

Found by GPT-6.1 Sol (OpenAI) in a review of this repository and checked against these files by Claude Opus 5.5 (Anthropic). Both makers have a commercial interest in how AI's energy use is reported.
