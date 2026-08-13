# Hackathon Pitch Evidence Pack

Last updated: 2026-08-13

## Thesis Lock

The strongest simple pitch is not "AI predicts pharma demand."

The strongest defendable pitch is:

> We help hospital and distributor planning teams see where respiratory medication demand pressure and shortage risk are likely to rise next week, using public respiratory surveillance, weather, smoke and air-quality data, and shortage signals.

That is a strong hackathon claim because it is:

- tied to a real operational problem
- supported by current public data
- narrow enough to demo credibly
- broad enough to matter commercially

What we should not claim:

- exact unit demand forecasting
- patient-level clinical decision support
- "we solve all drug shortages"
- fully automated replenishment without internal enterprise data

## 1. Problem We Can Defend

### Respiratory demand is large and uneven

- CDC reports **27.8 million** people in the United States had current asthma in 2023.
- CDC reports **11.75 million** people with current asthma had at least one asthma attack in 2023.
- Adult current asthma prevalence ranged from **7.1% in Mississippi** to **13.9% in West Virginia** in BRFSS 2023.
- CDC estimated **986,453 asthma emergency department visits** in 2020.
- CDC/NCHS reported COPD prevalence of **3.8%** in adults in 2023, **141,733 deaths** in 2023, and **$24 billion** in annual medical costs among adults age 45 and older.

Why this matters for the pitch:

- respiratory burden is clearly large enough to matter
- burden varies by geography, which supports a regional risk product
- respiratory care already creates measurable demand on emergency and medication systems

### Drug shortages are current and operationally severe

- ASHP reported **227 active drug shortages** as of June 2026.
- ASHP reported **48% of new 2026 shortages** are sole-source products.
- ASHP reported **16% of active shortages** are controlled substances.
- Respiratory therapies appear in active shortage data today:
  - **Budesonide Suspension for Inhalation**, updated May 12, 2026
  - **Theophylline 24-Hour Extended Release Capsules and Tablets**, updated June 9, 2026

Why this matters for the pitch:

- we do not need to invent a hypothetical shortage problem
- respiratory is not only a disease-burden wedge; it also appears in live shortage tracking
- judges can see the product as immediate preparedness tooling, not speculative research

### Shortage management already consumes real labor

- ASHP reported that, depending on hospital size, pharmacy staff spend up to **66 hours per week** mitigating drug shortages.
- ASHP said large hospitals can spend staff time equal to roughly **1.5 full-time employees** on shortage management.
- PSNet's summary of the ASHP guidelines highlights three recurring needs: operational assessment, a dedicated shortage team, and communication with clinicians and patients.
- ASHP case reporting from UNC Health shows shortage teams often need to merge inventory, utilization, procurement, and site-level context spread across different systems.

Why this matters for the pitch:

- the problem is not just "forecasting"
- the buyer pain is labor, prioritization, and coordination
- a good demo should show where to act first, not just a chart

### The economics behind shortages are structural

- FDA defines a drug shortage as a period when current or projected U.S. demand exceeds supply.
- FDA says manufacturing quality issues are the most common cause, but shortages can also result from production delays, raw-material constraints, discontinuations, shipping delays, and demand increases.
- HHS/ASPE said the shortage problem is driven in part by low incentives for resilience, lack of transparency, and concentration among middlemen, creating brittle supply chains.
- CMS finalized separate IPPS payment for certain small independent hospitals that establish and maintain a **6-month buffer stock** of select essential medicines, effective for cost reporting periods beginning on or after **October 1, 2024**.

Why this matters for the pitch:

- the need is bigger than one manufacturer or one weather event
- there is policy momentum behind preparedness and buffer-stock planning
- our product can sit in a real planning and preparedness workflow

## 2. Why Our Solution Is Plausible

### The public signal layer is real and current

- CDC's Respiratory Illnesses Data Channel is updated on **Fridays**.
- CDC's respiratory activity view uses the **acute respiratory illness (ARI)** metric, based on emergency department visits for respiratory illness, and presents state and local activity levels.
- CDC's respiratory wastewater pages say state and territory data are also updated **Fridays** with the previous week's data.
- National Weather Service API data is free and open for forecasts, alerts, and observations.
- AirNow provides current and historical AQI and pollutant observations through an API.
- NOAA Climate Data Online provides weather and climate APIs for historical and current observations.

Why this matters for the pitch:

- we can defend the data pipeline as feasible today
- we can explain exactly where the demo data comes from
- we can show weekly or daily refresh without needing proprietary claims

### The causal story is credible

- A 2025 systematic review found consistent evidence that wildfire smoke exposure is associated with increased asthma medication use, especially reliever medications.
- A 2020 review on respiratory viral seasonality concluded that temperature and humidity are important drivers of respiratory virus transmission and host response.

Why this matters for the pitch:

- weather and smoke are not random "AI features"
- they are defensible leading indicators for near-term respiratory pressure
- this supports a forecast of risk or demand pressure, even if not exact units

## 3. Market We Can Defend

### Health-system beachhead is large enough

- The AHA reported **6,100 U.S. hospitals** in 2026.
- The AHA reported **5,121 community hospitals** and **3,567 system-affiliated community hospitals**.
- AHA's June 2025 health-systems infographic reported **397** U.S. health
  systems and said about **68%** of hospitals are system-affiliated.

What this means:

- there is a large hospital and health-system preparedness market
- a shortage-management wedge can scale system to system

### The drug channel is huge and concentrated

- CMS reported **$467.0 billion** in U.S. prescription drug spending in 2024.
- McKesson reported **$336.7 billion** in fiscal 2026 North American Pharmaceutical revenue.
- Cencora reported **$321.3 billion** in fiscal 2025 total revenue and about **$285.0 billion** in fiscal 2025 U.S. Healthcare Solutions revenue.
- Cardinal Health reported **$204.6 billion** in fiscal 2025 Pharmaceutical and Specialty Solutions revenue.

What this means:

- this is a very large commercial channel
- even a narrow respiratory wedge can still sit in a massive drug-distribution flow
- the right enterprise customer does not have to be large in count to be large in dollar importance

### Operating margins are thin, so better signals matter

- McKesson's North American Pharmaceutical segment generated about **1.10%** operating margin in fiscal 2026.
- Cencora's U.S. Healthcare Solutions segment generated about **1.15%** adjusted operating margin in fiscal 2025.
- Cardinal Health's Pharmaceutical and Specialty Solutions segment generated about **1.10%** segment profit margin in fiscal 2025.

What this means:

- buyers do not need a giant percentage improvement for the product to matter
- better allocation, substitution, and preparedness decisions can have leverage in thin-margin environments

## 4. Best Buyer Story For The Demo

### Best simple buyer story

Lead with:

> a respiratory demand-risk and shortage-watch layer for pharmacy and supply-chain planners

This works better than a broad public-health story because:

- the pain is more immediate
- the ROI is easier to explain
- the workflow is clearer for judges

### Best first users

- hospital pharmacy operations leader
- drug shortage pharmacist
- shortage response team
- distributor replenishment or allocation planner
- manufacturer demand planner for respiratory therapies

### Best first job to be done

Not:

> "Can you forecast exact respiratory medication demand?"

Instead:

> "Which respiratory markets or medications do I need to worry about first next week, and why?"

## 5. What Existing Systems Already Do, And Where We Fit

- SAP IBP and Kinaxis already support demand planning and demand sensing.
- That means our wedge should not be "replace planning software."
- Our wedge should be "add a respiratory-specific external-signal and shortage-watch layer that plugs into existing planning workflows."
- ASHP licenses a cloud API for shortage data that is positioned for integration into medication management systems, supply-chain solutions, and EHR workflows.

This is an important defense point:

- we are not pretending no tools exist
- we are solving a sharper problem with a more specialized signal layer

## 6. What We Can Safely Show In A Hackathon Demo

### Safe core demo

- a state-level or region-level next-week respiratory demand-risk score
- a respiratory watchlist with shortage-sensitive medications
- a driver view showing ARI, wastewater trend, temperature, humidity, AQI or PM2.5, and population baseline
- a simple "where to look first" prioritization table or map

### Safe product promise

We help planners move from:

> "We know shortages are bad"

to:

> "Here are the respiratory regions and therapies that deserve attention first next week."

### Unsafe demo claims

- "we predict exact product demand by NDC"
- "we prevent shortages automatically"
- "we replace SAP, Kinaxis, or hospital ERP systems"
- "we optimize procurement without internal inventory and order data"

## 7. Judge-Defense Answers

### Why respiratory first?

Because respiratory has the strongest public-data support, a clean weather and seasonality story, large disease burden, and current examples in shortage data.

### Why is this different from generic forecasting software?

Because it combines respiratory surveillance, smoke and weather risk, and shortage context into a domain-specific planning signal. It is a specialized signal layer, not a general planning suite.

### How do you get the data?

From current public sources: CDC respiratory surveillance and wastewater data, NOAA and NWS weather data, AirNow air-quality data, Census population context, and FDA or ASHP shortage signals.

### Why would anyone pay for this?

Because shortage management already consumes real labor, hospitals and distributors operate in thin-margin environments, and earlier prioritization can reduce wasted effort, improve preparedness, and support better allocation decisions.

### Why AWS?

Because the demo fits a simple, credible data architecture: scheduled ingestion, cloud storage, lightweight transformations, analytics tables, and a fast app layer. We do not need to defend a complex production stack to win the hackathon.

## 8. Best Market Statements

### Safest broad market statement

> U.S. prescription drug spending reached $467.0 billion in 2024, and the distribution channel is concentrated in a handful of very large players, so even a narrow respiratory planning wedge sits inside a massive market.

### Safest beachhead statement

> More than 6,100 U.S. hospitals already spend real labor managing shortages, so a shortage-preparedness wedge can be valuable even before we expand beyond respiratory medications.

### Safest ROI statement

> In a market where major distribution segments operate at roughly 1% operating margins and hospitals can spend up to 66 hours a week managing shortages, better prioritization does not need to be perfect to be valuable.

## 9. Recommendation Before Drafting The Final Pitch

When we turn this into the hackathon story, we should anchor on:

1. Problem: respiratory burden plus shortage-management pain
2. Solution: next-week respiratory demand-risk and shortage-watch layer
3. Market: hospitals first, distributors and manufacturers next
4. Proof: current public data, live shortage examples, and a feasible AWS data pipeline

That gives us the cleanest story that is simple, credible, and easy to defend.

## Sources

- [CDC Most Recent Asthma Data](https://www.cdc.gov/asthma-data/about/most-recent-asthma-data.html)
- [CDC 2020 Healthcare Use Data for Asthma ED Visits](https://www.cdc.gov/asthma/healthcare-use/2020/table_a.html)
- [CDC 2023 BRFSS Adult Current Asthma Prevalence by State or Territory](https://www.cdc.gov/asthma-data/brfss-prevalence/2023-brfss-adult-current-asthma-prevalence-by-state-or-territory.html)
- [CDC/NCHS Data Brief: Chronic Obstructive Pulmonary Disease in Adults Age 18 and Older: United States, 2023](https://www.cdc.gov/nchs/products/databriefs/db529.htm)
- [CDC Respiratory Illnesses Data Channel](https://www.cdc.gov/respiratory-viruses/data/index.html)
- [CDC Respiratory Virus Activity Levels](https://www.cdc.gov/respiratory-viruses/data/activity-levels.html)
- [CDC State and Territory Wastewater Data for Respiratory Viruses](https://www.cdc.gov/wastewater/respiratory-viruses/state.html)
- [FDA Frequently Asked Questions About Drug Shortages](https://www.fda.gov/drugs/drug-shortages/frequently-asked-questions-about-drug-shortages)
- [FDA Drug Shortages: Root Causes and Potential Solutions](https://www.fda.gov/drugs/drug-shortages/report-drug-shortages-root-causes-and-potential-solutions)
- [HHS/ASPE Policy Considerations to Prevent Drug Shortages and Mitigate Supply Chain Vulnerabilities in the United States](https://aspe.hhs.gov/reports/preventing-shortages-supply-chain-vulnerabilities)
- [ASHP Drug Shortages Statistics](https://www.ashp.org/drug-shortages/shortage-resources/drug-shortages-statistics)
- [ASHP Budesonide Suspension for Inhalation shortage detail](https://www.ashp.org/drug-shortages/current-shortages/drug-shortage-detail.aspx?id=956)
- [ASHP Theophylline 24-Hour Extended Release Capsules and Tablets shortage detail](https://www.ashp.org/drug-shortages/current-shortages/drug-shortage-detail.aspx?id=977)
- [ASHP report on shortage-management labor burden](https://news.ashp.org/News/ashp-news/2025/06/25/pharmacists-expand-clinical-footprint-across-us-hospitals)
- [ASHP case report on data for shortage management](https://news.ashp.org/News/MeetingNews/2024/12/11/dont-overthink-the-data-for-drug-shortage-management)
- [PSNet summary of ASHP shortage-management guidelines](https://psnet.ahrq.gov/issue/ashp-guidelines-managing-drug-product-shortages)
- [AHA Fast Facts on U.S. Hospitals, 2026](https://www.aha.org/statistics/fast-facts-us-hospitals)
- [AHA Health Systems 2025 infographic](https://www.aha.org/infographics/2025-06-18-fast-facts-us-health-systems-2025-infographic)
- [CMS National Health Expenditure Fact Sheet](https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/nhe-fact-sheet)
- [CMS Separate IPPS Payment for Establishing and Maintaining Access to Essential Medicines](https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/separate-ipps-payment-establishing-maintaining-access-essential-medicines)
- [McKesson fiscal 2026 full-year results](https://www.mckesson.com/about-us/newsroom/press-releases/2026/mckesson-reports-fiscal-2026-fourth-quarter-and-full-year-results/)
- [Cencora fiscal 2025 year-end results](https://investor.cencora.com/news/news-details/2025/Cencora-Reports-Fiscal-2025-Fourth-Quarter-and-Fiscal-Year-End-Results/default.aspx)
- [Cardinal Health fiscal 2025 full-year results](https://newsroom.cardinalhealth.com/2025-08-12-Cardinal-Health-Reports-Fourth-Quarter-and-Fiscal-Year-2025-Results-and-Raises-Fiscal-Year-2026-Guidance)
- [National Weather Service API documentation](https://www.weather.gov/documentation/services-web-api)
- [AirNow API documentation](https://docs.airnowapi.org/webservices)
- [NOAA Climate Data Online API documentation](https://www.ncei.noaa.gov/cdo-web/webservices/v2)
- [PubMed: Asthma medication usage after environmental exposure to wildfire smoke: A systematic review](https://pubmed.ncbi.nlm.nih.gov/40209994/)
- [PubMed: Seasonality of Respiratory Viral Infections](https://pubmed.ncbi.nlm.nih.gov/32196426/)
