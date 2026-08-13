# Verified Hackathon Evidence

Verified on August 13, 2026 for the current MVP thesis:

> Forecast where respiratory medication demand risk is likely to rise next week by combining respiratory surveillance, weather, air quality, and population context.

## Thesis Lock

After verification, the safest story is still:

- regional demand risk forecasting
- one medication class first: respiratory
- state-level, weekly predictions
- planning signal, not exact unit manufacturing

This framing is supportable with public data. A broad claim like "we forecast pharma demand" is not.

## Problem Evidence

### Respiratory burden is large and uneven

- CDC reports **27.8 million** people in the U.S. had current asthma in 2023, or **8.4%** of the population.
- CDC reports **11.75 million** people with asthma had at least one asthma attack in the prior 12 months in 2023.
- CDC reports **986,453 asthma emergency department visits** and **94,560 asthma hospital stays** in 2020.
- CDC reports **3,624 asthma deaths** in 2023.
- Adult asthma prevalence varies materially by geography. In CDC's 2023 BRFSS tables, adult asthma ranges from **7.1% in Mississippi** to **13.9% in West Virginia**.
- CDC reports diagnosed COPD prevalence in adults was **3.8%** in 2023, COPD caused **141,733 deaths** in 2023, and COPD incurs **$24 billion** in annual medical costs among adults age 45 and older.

### Weather and air quality can plausibly shift near-term respiratory demand

- A 2019 systematic review and meta-analysis found wildfire smoke PM2.5 was associated with increased asthma hospitalizations (**RR 1.06**) and asthma emergency department visits (**RR 1.07**).
- A 2025 systematic review found consistent increases in asthma medication use after wildfire smoke exposure, especially reliever medications such as salbutamol/albuterol.
- A population time-series study in British Columbia found a **10 ug/m3** increase in fire-season PM2.5 was associated with a **6% increase** in salbutamol dispensations in fire-affected populations.
- A 2020 review of respiratory viral seasonality concluded temperature and humidity are important environmental drivers of respiratory virus transmission and host response.

### Shortages and sudden demand spikes are real planning problems

- FDA defines a drug shortage as a period when current or projected U.S. demand exceeds supply.
- FDA says manufacturing quality issues are the most common reason for shortages, but shortages can also be caused by production delays, raw-material constraints, discontinuations, and **demand increase**.
- FDA reported **55 new shortages** in calendar year 2023 and said it **helped prevent 236 shortages** that year.

## What We Can Defend

- We can defend forecasting **regional respiratory demand risk**.
- We can defend using public data as an **external signal layer** for planners, distributors, and health systems.
- We can defend that weather, smoke, and respiratory surveillance help explain **near-term uplift risk**, especially for rescue or respiratory medications.

## What We Should Not Claim

- exact national manufacturing quantities
- patient-level demand prediction
- replacement of ERP, supply chain, or commercial forecasting systems
- real-time pharmacy inventory visibility unless we actually have that data
- causal certainty from weather alone

## Verified Data Stack

| Source | What it gives us | Cadence / geography | Verification notes |
| --- | --- | --- | --- |
| CDC FluView / FluView Interactive | Weekly influenza and ILI-like surveillance | Weekly; national, regional, and select state views | Updated weekly on Fridays. Strong for respiratory trend context. |
| CDC ARI activity by state | State-level acute respiratory illness activity | Weekly; national and state | Public OData dataset, updated weekly on Fridays. Strong candidate for a state-week target or target proxy. |
| CDC RESP-NET rates and clinical data | RSV, flu, and COVID hospitalization rates | Ongoing; surveillance-site geography | Public OData dataset last updated July 24, 2026. Good severity layer, less complete for all-state coverage. |
| CDC NREVSS website/dashboard | Weekly virus testing and positivity patterns | Weekly; national and HHS region, with state context on CDC RSV pages | Current site is updated weekly. Use the live CDC site, not just the old Socrata RSV file. |
| NOAA Climate Data Online API | Historical weather observations | Historical; station-level | Official API, token required, 10,000 requests/day. Good for training features. |
| National Weather Service API | Forecast weather, alerts, hazard context | Current and forecast; grid/point based | Open, free, rate-limited. Good for scenario mode and inference-time features. |
| EPA AirNow API | Near-real-time AQI and PM2.5 observations/forecasts | Hourly observations, daily forecasts; reporting areas | Good for live context. Some web services are scheduled for retirement in fall 2026, so we should use currently supported endpoints only. |
| EPA AQS / AirData | Historical AQI and pollutant measurements | Historical; county, CBSA, monitor | Not real-time. AirData pre-generated files include daily county AQI and PM2.5 history. Better for model training than for live signal. |
| U.S. Census API | Population and age structure | Periodic / annual; state and below | Free key. Ideal for normalization and denominator features. |
| CMS Medicare Part D Prescribers by Geography and Drug | Baseline prescription volume and cost by state and drug | Annual; state and national | Latest public data is 2024. Good baseline utilization layer, not a real-time target. |
| CMS Medicare Part D Spending by Drug | Drug-level spending and utilization context | Annual and quarterly; Medicare Part D | Useful for commercial framing and category economics. |
| FDA drug shortages pages / openFDA | Current shortage context and public shortage metadata | Current; national product-level | Best used as an urgency overlay, not as the forecast target. |

## Important Correction to the Current Notes

The existing research notes point to the CDC Socrata RSV NREVSS dataset as if it were current. That specific dataset page shows a **last update in October 2022**. For a live 2026 demo, the safer current CDC sources are:

- CDC ARI activity by state
- CDC RESP-NET rates and clinical data
- CDC NREVSS live website/dashboard
- CDC Respiratory Illnesses Data Channel

This is one of the biggest data-quality corrections from verification.

## Best Target Choices After Verification

### Best fast target

- CDC ARI activity by state, weekly

Why:

- state-level
- updated weekly
- directly tied to respiratory care-seeking behavior
- clean story for "rising respiratory demand pressure"

### Best severity overlay

- RESP-NET hospitalization rates

### Best baseline demand layer

- CMS Part D by geography and drug

### Best live scenario signals

- NWS forecast weather
- AirNow PM2.5 / AQI

## Market and Buyer Evidence

### Macro spending context

- CMS says U.S. prescription drug spending reached **$467.0 billion** in 2024.
- CDC says chronic and mental health conditions account for **90%** of the nation's **$5.3 trillion** in annual health care expenditures.

### Beachhead buyer categories are large and concentrated

- McKesson reported **$336.7 billion** in fiscal 2026 North American Pharmaceutical segment revenue.
- Cencora reported **$285.0 billion** in fiscal 2025 U.S. Healthcare Solutions revenue.
- Cardinal Health reported **$204.6 billion** in fiscal 2025 Pharmaceutical and Specialty Solutions revenue.

These are not SaaS TAM figures, but they are strong evidence that:

- the distribution and planning layer is economically large
- the buyer universe is concentrated enough to be commercially credible
- even small improvements in regional allocation could matter

### Best market statement for the demo

Use:

> We are starting with a narrow but high-value planning wedge inside a very large prescription drug and distribution market.

Avoid:

> The respiratory drug market is $X billion

unless we later calculate it from a transparent public dataset instead of a third-party market report.

## Recommended Demo Story After Verification

1. Show a state map or ranked table of next-week respiratory demand risk.
2. Highlight a few states with elevated risk.
3. Show the main drivers: respiratory activity, temperature, humidity, AQI/PM2.5, and population baseline.
4. If a high-risk state also has shortage-sensitive products, show an FDA shortage overlay.
5. End with the operational action: pre-position stock, rebalance distributor attention, or increase planning review.

## Judge-Defense Answers

### Why respiratory first?

Because it has the strongest public-data support and the clearest causal story: respiratory disease burden is large, geographically uneven, seasonal, and affected by smoke, air quality, and weather.

### Why not exact unit forecasting?

Because public data is strong enough for risk forecasting, but not for real-time pharmacy inventory or patient-level demand. Claiming more would be weaker.

### Why is this commercially relevant?

Because prescription drug spend is huge, respiratory burden is large, and major distributors and manufacturers operate at very large scale where localized demand surprises and shortage risk matter.

### Why AWS?

Because this is a clean fit for an AWS data-and-ML stack:

- S3 for raw and cleaned datasets
- AWS Glue Data Catalog for metadata
- Athena for fast SQL joins on state-week features
- SageMaker for baseline and tree-based forecasting models

## Source List

- [CDC Most Recent Asthma Data](https://www.cdc.gov/asthma-data/about/most-recent-asthma-data.html)
- [CDC COPD in Adults Age 18 and Older: United States, 2023](https://www.cdc.gov/nchs/products/databriefs/db529.htm)
- [CDC The Status of Asthma in the United States](https://www.cdc.gov/pcd/issues/2024/24_0005.htm)
- [CDC FluView Overview](https://www.cdc.gov/fluview/overview/index.html)
- [CDC FluView Interactive](https://www.cdc.gov/fluview/overview/fluview-interactive.html)
- [CDC ARI Activity by State dataset](https://data.cdc.gov/Public-Health-Surveillance/Level-of-Acute-Respiratory-Illness-ARI-Activity-by/f3zz-zga5)
- [CDC RESP-NET Rates and Clinical Data](https://data.cdc.gov/Public-Health-Surveillance/RESP-NET-Rates-and-Clinical-Data/kvib-3txy)
- [CDC NREVSS overview](https://www.cdc.gov/surveillance/nrevss/index.html)
- [CDC Respiratory Illnesses Data Channel](https://www.cdc.gov/respiratory-viruses/data/index.html)
- [NOAA Climate Data Online API](https://www.ncei.noaa.gov/cdo-web/webservices/v2)
- [National Weather Service API](https://www.weather.gov/documentation/services-web-API)
- [AirNow API docs](https://docs.airnowapi.org/webservices)
- [EPA AQS API docs](https://aqs.epa.gov/aqsweb/documents/ramltohtml.html)
- [EPA AirData download files](https://aqs.epa.gov/aqsweb/airdata/download_files.html)
- [Census API FAQ](https://www.census.gov/data/what-is-data-census-gov/guidance-for-data-users/frequently-asked-questions/what-is-the-census-api-how-do-i-use-it.html)
- [Census API User Guide](https://www.census.gov/data/developers/guidance/api-user-guide.API_Key.html)
- [CMS Medicare Part D Prescribers by Geography and Drug](https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers/medicare-part-d-prescribers-by-geography-and-drug)
- [CMS Medicare Part D Spending by Drug](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-medicaid-spending-by-drug/medicare-part-d-spending-by-drug)
- [CMS National Health Expenditure Fact Sheet](https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/nhe-fact-sheet)
- [FDA Drug Shortages FAQ](https://www.fda.gov/drugs/drug-shortages/frequently-asked-questions-about-drug-shortages)
- [FDA Drug Shortages page](https://www.fda.gov/drug-shortages)
- [FDA Drug Shortages: Root Causes and Potential Solutions](https://www.fda.gov/drugs/drug-shortages/report-drug-shortages-root-causes-and-potential-solutions)
- [FDA Roundup on 2023 drug shortage report](https://www.fda.gov/news-events/press-announcements/fda-roundup-june-7-2024)
- [McKesson FY2026 10-K](https://www.sec.gov/Archives/edgar/data/927653/000092765326000069/mck-20260331.htm)
- [Cencora FY2025 results / segment data](https://www.sec.gov/Archives/edgar/data/1140859/000114085925000128/exhibit991-q42025.htm)
- [Cardinal Health FY2025 10-K](https://www.sec.gov/Archives/edgar/data/721371/000072137125000079/cah-20250630.htm)
- [Association between fire smoke fine particulate matter and asthma-related outcomes: systematic review and meta-analysis](https://pubmed.ncbi.nlm.nih.gov/31593836/)
- [Asthma medication usage after environmental exposure to wildfire smoke: a systematic review](https://pubmed.ncbi.nlm.nih.gov/40209994/)
- [Time series analysis of fine particulate matter and asthma reliever dispensations in populations affected by forest fires](https://pubmed.ncbi.nlm.nih.gov/23356966/)
- [Seasonality of Respiratory Viral Infections](https://pubmed.ncbi.nlm.nih.gov/32196426/)
