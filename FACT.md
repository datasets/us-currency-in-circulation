# Fact check: us-currency-in-circulation

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged). The build checks that the denominations add up to the total (within 0.25) in both tables.

Independent checks against `archive/coin_currcircvalue.txt` and `coin_currcircvolume.txt`: $100 share of value 2005 545.0/758.8 = 71.8%, 2025 1,988.8/2,394.9 = 83.0%; total value 758.8 (2005) to 2,394.9 (2025); $100 notes 5.4 to 19.9 billion; $1 notes 2025 15.2 billion; $100 notes first exceed $1 notes in 2017 (12.5 vs 12.1; 2016 11.5 vs 11.7); $20 share 15.2% (2005) to 9.2% (2025), $20 notes 5.8 to 11.0 billion; 2020 total rose 16.0% (1,759.8 to 2,040.7), largest year-on-year rise; $500 and over $0.3 billion.

Claims not in the data: licence (US Government work); Fed page last update 5 March 2026.
