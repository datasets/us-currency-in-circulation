$100 bills now make up 83% of the value of US paper money in circulation, up from 72% in 2005. The value of all notes in circulation tripled over those 20 years, from about $760 billion to $2.4 trillion at the end of 2025, and the number of $100 bills almost quadrupled, from 5.4 billion to 19.9 billion. Since 2017 there have been more $100 bills in circulation than $1 bills. This dataset has the value and number of notes in circulation for each denomination at the end of every year since 2005, from the Federal Reserve Board.

## What stands out

- **More hundreds than ones.** At the end of 2025 there were 19.9 billion $100 bills and 15.2 billion $1 bills in circulation; hundreds overtook ones in 2017.
- **The $20 is losing ground.** Its share of the value fell from 15% in 2005 to 9% in 2025, though there are almost twice as many $20 notes as in 2005.
- **A jump in 2020.** The value of currency in circulation rose 16% in 2020, from $1.76 trillion to $2.04 trillion, the biggest rise in the series.

## Data

- `data/currency-in-circulation.csv`: one row per year and denomination ($1 to $100, $500 and over, and the total): value in billions of dollars, number of notes in billions, and share of the total value.

## Caveats

- **Counts every note outside the Treasury and the Federal Reserve Banks,** wherever it is held, including abroad and in bank vaults, so it is not the cash Americans carry.
- **Includes notes no longer issued,** such as the $500 to $10,000 notes (about $300 million left) and United States Notes, a type last issued in 1971, as the Fed's tables do.
- **Rounded at source:** values to $0.1 billion and notes to 0.1 billion (the $500-and-over count to 0.0001 billion), so small denominations move in coarse steps, and denominations and shares don't always add exactly to the total.

## Source and licence

Board of Governors of the Federal Reserve System, Currency in Circulation: [Value](https://www.federalreserve.gov/paymentsystems/coin_currcircvalue.htm) and [Volume](https://www.federalreserve.gov/paymentsystems/coin_currcircvolume.htm) (text files `coin_currcircvalue.txt` and `coin_currcircvolume.txt`), retrieved 19 December 2026 and archived in `archive/`.

Public domain: the Fed's [website terms](https://www.federalreserve.gov/disclaimer.htm) say Board information may be copied and distributed without permission. Credit the Board of Governors of the Federal Reserve System.

Changes made here: the two fixed-width tables joined into one long table and the share of total value added.

## Upkeep

Living: updated quarterly. A GitHub Actions workflow re-downloads the Fed's tables at the start of each quarter, rebuilds `data/`, checks it with the DataPressr data gate and commits any change. The Fed adds one year at a time (the 2025 figures were posted in early March 2026).
