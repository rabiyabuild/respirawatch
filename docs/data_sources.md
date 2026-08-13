# Data Sources

## Selection principle

Prefer official APIs or bulk files over scraping. The MVP should optimize for:

- low friction
- geographic joinability
- weekly refreshability
- clean demo explainability

## Priority stack

### Tier 1: start here

1. CDC respiratory surveillance
2. NOAA or NWS weather
3. Census population data

### Tier 2: add if time allows

4. EPA air quality
5. CMS prescription baseline

### Tier 3: presentation layer

6. FDA shortage overlay

## Source catalog

## 1. NOAA Climate Data Online

Use for:

- historical weather
- station-level observations that can be aggregated to state or region

Good fields:

- temperature
- precipitation
- snowfall if needed
- station metadata

Operational notes:

- requires an API token
- good for historical features
- join through station-to-state aggregation

Reference:

- https://www.ncei.noaa.gov/cdo-web/webservices/v2

## 2. National Weather Service API

Use for:

- forward-looking forecast features
- alerts and severe-weather context

Good fields:

- forecast temperature
- dew point
- wind speed
- short forecast
- hazardous weather context

Operational notes:

- open public API
- best for next-week scenario mode
- likely more useful for inference-time features than historical training data

Reference:

- https://www.weather.gov/documentation/services-web-API

## 3. CDC FluView and respiratory surveillance

Use for:

- weekly influenza activity
- respiratory trend proxy target or feature

Good fields:

- weekly percent positivity
- ILI-style activity indicators
- surveillance week
- geography where available

Operational notes:

- weekly cadence matches the MVP well
- good primary target proxy for respiratory demand risk
- geography can vary by series

References:

- https://www.cdc.gov/fluview/overview/index.html
- https://www.cdc.gov/fluview/overview/fluview-interactive.html

## 4. CDC NREVSS RSV data

Use for:

- RSV activity
- broader respiratory burden context

Good fields:

- RSV tests
- RSV positive detections
- HHS region
- week ending date

Operational notes:

- useful when we want more than influenza
- often regional rather than state-level
- still valuable as a demand-pressure signal

References:

- https://www.cdc.gov/surveillance/nrevss/index.html
- https://data.cdc.gov/Laboratory-Surveillance/Respiratory-Syncytial-Virus-Laboratory-Data-NREVSS/52kb-ccu2

## 5. EPA AirNow

Use for:

- near-real-time AQI
- PM2.5 smoke-related stress

Good fields:

- AQI
- PM2.5 category
- reporting area
- daily observations

Operational notes:

- good for live demo and nowcasting overlays
- data is preliminary and operational
- best for current conditions and short-term context

References:

- https://docs.airnowapi.org/webservices
- https://docs.airnowapi.org/faq

## 6. EPA AQS / AirData

Use for:

- historical and regulatory-grade air-quality analysis
- downloadable daily AQI history

Good fields:

- county daily AQI
- monitor-level pollutant measurements
- PM2.5 and ozone history

Operational notes:

- AQS API requires registration
- AirData downloads are easy for hackathon use
- historical AQS is not real-time

References:

- https://aqs.epa.gov/aqsweb/documents/ramltohtml.html
- https://aqs.epa.gov/aqsweb/airdata/download_files.html

## 7. CMS Medicare Part D Prescribers by Geography and Drug

Use for:

- historical geographic utilization baseline
- validating which states have higher baseline drug volume

Good fields:

- geography level
- state FIPS
- generic name
- total claims
- standardized 30-day fills
- total drug cost

Operational notes:

- updated annually
- public-use file
- not a real-time demand target
- still valuable for geographic baseline demand

References:

- https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers/medicare-part-d-prescribers-by-geography-and-drug
- https://data.cms.gov/resources/medicare-part-d-prescribers-by-geography-and-drug-data-dictionary

## 8. U.S. Census API

Use for:

- normalization
- population context
- demographic features

Good fields:

- total population
- age structure
- possibly poverty or insurance variables later

Operational notes:

- easy state-level joins
- ideal denominator source
- API key is free

References:

- https://api.census.gov/data/key_signup.html
- https://www.census.gov/data/what-is-data-census-gov/guidance-for-data-users/frequently-asked-questions/what-is-the-census-api-how-do-i-use-it.html

## 9. FDA drug shortages

Use for:

- consequence overlay
- operational urgency signal

Good fields:

- current shortage status
- therapeutic category
- manufacturer notes

Operational notes:

- best used in presentation or prioritization layers
- do not use as the demand target

References:

- https://www.fda.gov/drug-shortages
- https://www.fda.gov/drugs/drug-shortages/frequently-asked-questions-about-drug-shortages

## Best initial schema

Use one weekly panel table:

- `week_end_date`
- `state_fips`
- `state_name`
- `medication_class`
- `target_demand_risk`
- `avg_temp`
- `avg_humidity`
- `total_precipitation`
- `aqi_mean`
- `pm25_mean`
- `flu_activity_index`
- `rsv_activity_index`
- `population`
- `pct_age_65_plus`

Each row should represent one state-week-medication class combination.

## What to scrape only if forced

- pharmacy stockout anecdotes
- commercial pollen dashboards without structured feeds
- vendor dashboards with no export

These are weaker than the official-source stack and should not block the MVP.
