# HealthDesert PH

## A Data-Driven Geospatial Healthcare Need–Capacity Mismatch and Resilience Platform for the Philippines

**Project Type:** Data Science / Geospatial Analytics / Machine Learning / Decision Support System  
**Domain:** Healthcare  
**Geographic Scope:** Philippines  
**Primary Geographic Unit:** City/Municipality  
**Secondary Geographic Units:** Province, Region, Barangay where data quality permits  
**Primary Output:** Interactive web-based healthcare accessibility intelligence platform  
**Research Orientation:** Quantitative, geospatial, exploratory, predictive, and optimization-based

---

# 1. Executive Summary

## 1.1 Project Overview

HealthDesert PH is a data-science platform designed to identify Philippine communities where healthcare need is substantially greater than available healthcare capacity and geographic accessibility.

The central idea is not simply to map hospitals.

A conventional healthcare map answers:

> Where are healthcare facilities located?

HealthDesert PH answers a more important question:

> Where do healthcare needs exceed the healthcare system's ability to provide reasonably accessible care?

The project will integrate multiple Philippine public datasets covering:

- population;
- demographics;
- socioeconomic vulnerability;
- household living conditions;
- healthcare facilities;
- healthcare facility capacity;
- healthcare workforce;
- geographic accessibility;
- health outcomes;
- geographic boundaries;
- potentially road-network/travel-time information.

The resulting system will calculate several analytical dimensions:

1. **Healthcare Need Index**
2. **Healthcare Capacity Index**
3. **Geographic Accessibility Index**
4. **Healthcare Supply Adequacy**
5. **Healthcare Mismatch Index**
6. **Healthcare Resilience Index**

The system will then use:

- exploratory data analysis;
- spatial analysis;
- statistical analysis;
- spatial autocorrelation;
- clustering;
- machine learning;
- explainable AI;
- facility-location optimization;
- disruption simulation.

The final product will be a web platform where users can:

- explore a map of healthcare mismatch across the Philippines;
- search for a city or municipality;
- inspect why an area is underserved;
- compare communities;
- identify clusters of healthcare deserts;
- simulate placement of additional healthcare facilities;
- simulate facility disruptions;
- examine data quality and uncertainty;
- inspect methodology and source datasets.

---

# 2. Core Research Problem

The Philippines possesses substantial amounts of public demographic, socioeconomic, health, and healthcare-facility information.

However, these datasets are distributed among different government systems and are often organized around different:

- geographic classifications;
- years;
- definitions;
- measurement units;
- geographic levels;
- data structures.

The challenge is therefore not simply:

> "Find healthcare data."

The challenge is:

> **Integrate heterogeneous Philippine datasets into a reproducible spatial framework capable of estimating whether healthcare supply is adequate relative to population need.**

HealthDesert PH addresses this problem by developing a standardized municipality-level analytical dataset and a healthcare mismatch model.

---

# 3. Central Research Question

> **How can publicly available Philippine demographic, socioeconomic, health, healthcare-facility, workforce, and geographic datasets be integrated to identify communities where healthcare need exceeds healthcare capacity and geographic accessibility?**

---

# 4. Secondary Research Questions

### RQ1 — Geographic inequality

Which cities and municipalities in the Philippines exhibit the largest healthcare need–capacity mismatches?

### RQ2 — Determinants

Which demographic, socioeconomic, geographic, and healthcare-system variables contribute most strongly to healthcare mismatch?

### RQ3 — Accessibility

How strongly does geographic accessibility contribute to healthcare mismatch compared with simple facility counts?

### RQ4 — Spatial clustering

Are healthcare deserts spatially clustered?

### RQ5 — Outcomes

Is healthcare mismatch associated with independent healthcare-related outcomes?

### RQ6 — Population vulnerability

Are economically and demographically vulnerable populations disproportionately located in healthcare-mismatch areas?

### RQ7 — Machine learning

Can machine-learning models identify communities likely to exhibit severe healthcare-access problems?

### RQ8 — Intervention

Where would hypothetical placement of additional healthcare resources produce the greatest improvement in accessibility?

### RQ9 — Resilience

Which communities are most vulnerable to loss of healthcare access if an important healthcare facility becomes unavailable?

---

# 5. Research Objectives

## 5.1 General Objective

To develop a reproducible geospatial data-science framework for identifying and analyzing healthcare deserts in the Philippines using publicly available government data.

## 5.2 Specific Objectives

1. Acquire Philippine public datasets relevant to healthcare access.
2. Standardize geographic identifiers using the Philippine Standard Geographic Code (PSGC).
3. Construct a cleaned and versioned healthcare facility database.
4. Develop a population and demographic vulnerability dataset.
5. Develop socioeconomic vulnerability indicators.
6. Develop healthcare capacity indicators.
7. Develop geographic accessibility indicators.
8. Construct a Healthcare Need Index.
9. Construct a Healthcare Capacity Index.
10. Construct a Geographic Accessibility Index.
11. Develop a Healthcare Mismatch Index.
12. Evaluate the statistical and spatial properties of the index.
13. Test associations between mismatch and independent health outcomes.
14. Identify spatial clusters of healthcare deserts.
15. Develop machine-learning models for healthcare-risk classification.
16. Implement explainable model outputs.
17. Develop a healthcare-facility placement simulator.
18. Develop healthcare-disruption/resilience simulations.
19. Build an interactive web application.
20. Publish a transparent methodology and data-provenance framework.

---

# 6. Important Scientific Position

HealthDesert PH should **not** claim that it determines whether a person can actually obtain medical care.

The model estimates:

> **relative healthcare accessibility and supply-demand mismatch based on available public data.**

Therefore:

- a high score does not prove that every resident is underserved;
- a low score does not prove that healthcare access is adequate;
- the index is not an official DOH classification;
- the model does not establish causal relationships;
- the model should be treated as a decision-support system.

The website should explicitly state this.

---

# 7. What Makes the Project Different

A typical student healthcare project might build:

> "A map of hospitals in the Philippines."

That is not enough.

HealthDesert PH instead combines:

```text
Population
+
Vulnerability
+
Healthcare need
+
Healthcare capacity
+
Healthcare service capability
+
Geographic accessibility
+
Health outcomes
+
Spatial statistics
+
Optimization
+
Resilience simulation
```

The fundamental analytical relationship is:

```text
Healthcare Need
        ↓
Healthcare Supply
        ↓
Geographic Accessibility
        ↓
Healthcare Mismatch
        ↓
Healthcare Desert
        ↓
Potential Intervention
        ↓
Resilience
```

---

# 8. Conceptual Framework

```text
                    PHILIPPINE POPULATION
                           |
                           v
                +-----------------------+
                |   HEALTHCARE NEED     |
                +-----------------------+
                | Demographics          |
                | Socioeconomic status  |
                | Vulnerability          |
                | Health burden         |
                +-----------+-----------+
                            |
                            |
                            v
+-------------------+   +-----------------------+
| HEALTH FACILITIES |-->| HEALTHCARE CAPACITY   |
+-------------------+   +-----------------------+
| Facility type     |   | Beds                  |
| Facility level    |   | Services              |
| Location          |   | Workforce             |
| Ownership         |   | Capability            |
+-------------------+   +-----------+-----------+
                                    |
                                    v
                         +-----------------------+
                         | GEOGRAPHIC ACCESS     |
                         +-----------------------+
                         | Distance              |
                         | Travel time            |
                         | Road network           |
                         | Facility capability    |
                         +-----------+-----------+
                                     |
                                     v
                         +-----------------------+
                         | SUPPLY ADEQUACY       |
                         +-----------+-----------+
                                     |
                                     v
                         +-----------------------+
                         | MISMATCH INDEX        |
                         |                       |
                         | NEED - SUPPLY         |
                         +-----------+-----------+
                                     |
                 +-------------------+-------------------+
                 |                   |                   |
                 v                   v                   v
             RANKINGS             SPATIAL              ML
                                 CLUSTERS
                 |                   |                   |
                 +-------------------+-------------------+
                                     |
                                     v
                           INTERVENTION MODEL
                                     |
                                     v
                          FACILITY OPTIMIZATION
                                     |
                                     v
                              RESILIENCE
```

---

# 9. Primary Geographic Unit

## 9.1 Municipality/City

The primary analytical unit should be the:

> **City/Municipality**

This is the most practical compromise between:

- geographic detail;
- data availability;
- statistical reliability;
- computational complexity;
- privacy;
- dataset compatibility.

The PSA provides standardized geographic classifications that should be used as the project's geographic backbone.

---

# 10. Geographic Hierarchy

The database should represent:

```text
Region
    |
    +-- Province
            |
            +-- City/Municipality
                    |
                    +-- Barangay
```

Every geographic entity should have:

```text
psgc_code
name
type
parent_psgc_code
geometry
```

---

# 11. PSGC as the Master Key

Do not primarily join datasets using names.

Bad:

```text
municipality_name = "Quezon City"
```

Better:

```text
psgc_code = "1370400000"
```

Names can change or be spelled differently.

PSGC provides a standardized geographic identifier and should therefore become the canonical geographic key.

---

# 12. Data Source Strategy

The project should prioritize official Philippine government sources.

## Tier 1 — Core

- Philippine Statistics Authority
- Department of Health
- official geographic datasets

## Tier 2 — Supporting

- DPWH
- OpenStreetMap
- other government agencies

## Tier 3 — Validation

- WHO
- World Bank
- academic research
- peer-reviewed literature

Third-party datasets should not replace official Philippine datasets where an official equivalent exists.

---

# 13. Dataset Inventory

## 13.1 Philippine Standard Geographic Code

### Source

Philippine Statistics Authority.

### Purpose

Geographic standardization.

### Required fields

```text
psgc_code
region_code
province_code
city_municipality_code
barangay_code
region_name
province_name
city_municipality_name
barangay_name
```

### Uses

- geographic joins;
- boundary matching;
- aggregation;
- data versioning;
- API responses.

---

# 14. DOH National Health Facility Registry

## Importance

This is the primary supply-side dataset.

The DOH identifies the National Health Facility Registry as the master list of health facilities and provides downloadable facility data. This should become the foundation of the healthcare-supply model.

### Expected variables

```text
facility_id
facility_name
facility_type
ownership
region
province
city_municipality
barangay
latitude
longitude
hospital_level
bed_capacity
operating_status
```

Actual variables must be confirmed against the specific downloaded release.

---

# 15. Facility Data Model

Create:

```text
health_facilities
```

Example:

```text
facility_id
facility_name
psgc_code
facility_type
ownership_type
hospital_level
latitude
longitude
bed_capacity
operational_status
source_dataset
source_release
coordinate_quality
last_verified
```

---

# 16. Facility Capability Model

Do not assume that facility type alone determines what healthcare a facility can provide.

Create a separate table:

```text
facility_services
```

Example:

```text
facility_id
primary_care
emergency_care
maternal_care
surgical_care
diagnostic_services
specialist_services
inpatient_care
outpatient_care
```

Values should ideally be:

```text
0 = unavailable
1 = available
2 = advanced
```

If service-level data are unavailable, mark them as:

```text
NULL = unknown
```

Do not convert unknown into zero.

---

# 17. Population Data

Required variables:

```text
population_total
male_population
female_population
age_0_4
age_5_14
age_15_64
age_65_plus
urban_rural
population_density
```

Derived indicators:

```text
elderly_ratio
child_ratio
dependency_ratio
female_reproductive_age_ratio
population_density
```

---

# 18. Population Density

Calculate:

```text
population_density =
population_total / land_area_km2
```

This should not be interpreted as healthcare need by itself.

It is primarily useful for understanding:

- concentration;
- geographic pressure;
- facility utilization;
- spatial accessibility.

---

# 19. FIES

The Family Income and Expenditure Survey is a major socioeconomic source.

The PSA describes FIES as the primary source for family income and expenditure information. The current PSADA catalog includes recent FIES datasets, including the 2023 release.

Potential variables:

```text
family_income
family_expenditure
per_capita_income
per_capita_expenditure
food_expenditure
education_expenditure
health_expenditure
household_size
employment
education
housing
```

---

# 20. Critical FIES Limitation

The 2023 FIES has domains at the:

- provincial;
- HUC

levels and is designed to provide reliable estimates at national, regional, provincial, and HUC levels.

Therefore:

**Do not simply calculate municipality-level poverty from FIES microdata and present it as an official municipality statistic.**

Instead:

### Preferred

Use official geographic-level estimates where available.

### Alternative

Use provincial/HUC socioeconomic indicators.

### Advanced

Develop model-based small-area estimates and explicitly label them as modeled estimates.

---

# 21. FIES-LFS

The PSA Data Archive provides merged FIES-LFS datasets, including the 2023 and 2021 merged datasets.

This can support analysis involving:

```text
income
employment
occupation
labor-force participation
household characteristics
```

Potential research question:

> Are economically vulnerable working populations concentrated in areas with poor healthcare accessibility?

---

# 22. APIS

Annual Poverty Indicators Survey can provide information relating to:

- socioeconomic conditions;
- housing;
- basic services;
- health-related indicators;
- household vulnerability.

Potential variables:

```text
water_access
sanitation
electricity
housing_conditions
health_insurance
education
employment
household_size
```

---

# 23. FLEMMS

FLEMMS 2024 provides information about:

- basic literacy;
- functional literacy;
- education;
- socioeconomic characteristics.

The PSA Data Archive provides public-use FLEMMS 2024 files.

Potential variables:

```text
basic_literacy
functional_literacy
educational_attainment
schooling
```

---

# 24. Critical FLEMMS Limitation

FLEMMS should not be relabeled as:

> "health literacy."

It measures literacy and education, not medical knowledge.

Use a variable name such as:

```text
educational_vulnerability
literacy_vulnerability
```

rather than:

```text
health_literacy
```

unless you have a separate validated health-literacy measure.

Additionally, FLEMMS 2024 uses province/HUC domains.

Therefore its estimates should be handled at appropriate geographic levels.

---

# 25. Health Outcomes

Potential sources:

- PSA OpenSTAT;
- PSA vital statistics;
- DOH health statistics;
- FHSIS;
- other official health datasets.

The PSA lists health-related administrative and statistical systems including the Field Health Service Information System and vital statistics.

Potential indicators:

```text
mortality_rate
infant_mortality
under5_mortality
maternal_mortality
cause_specific_mortality
health_service_utilization
```

---

# 26. Health Outcomes Should Not Automatically Become "Need"

This is an important methodological safeguard.

Suppose:

```text
Area A:
high mortality
```

If mortality is placed directly into:

```text
Healthcare Need
```

and the resulting score is then validated against mortality, the model becomes partially circular.

Instead:

### Preferred structure

```text
Need
Capacity
Accessibility
        ↓
Mismatch
        ↓
Validation against
health outcomes
```

This provides stronger construct validation.

---

# 27. Healthcare Workforce

Where available, incorporate:

```text
physicians
nurses
midwives
dentists
pharmacists
other_health_workers
```

Derived:

```text
physicians_per_10k
nurses_per_10k
midwives_per_10k
health_workers_per_10k
```

This prevents the model from treating:

> 100-bed hospital with insufficient staff

as equivalent to:

> 100-bed hospital with adequate staffing.

---

# 28. Road and Geographic Data

Potential source:

- OpenStreetMap;
- DPWH;
- official road data where available.

Required concepts:

```text
road_network
road_class
road_length
bridge
road_connectivity
```

Advanced variables:

```text
travel_time
road_accessibility
network_distance
isolation
```

---

# 29. Core Analytical Data Model

The central analytical table should contain approximately one row per city/municipality:

```text
municipality_features
```

Example schema:

```text
psgc_code

population_total
population_density
elderly_ratio
child_ratio
dependency_ratio

poverty_indicator
income_indicator
insurance_indicator
water_indicator
sanitation_indicator
housing_indicator
literacy_indicator

facility_count
hospital_count
primary_care_count
rhu_count
bhs_count

bed_capacity
beds_per_10k

physician_count
nurse_count
health_worker_count
health_workers_per_10k

nearest_facility_distance
nearest_hospital_distance
average_travel_time
appropriate_care_access

health_burden_indicator

need_score
capacity_score
access_score
supply_adequacy_score
mismatch_score
resilience_score

data_completeness
data_confidence
reference_year
```

---

# 30. Four Analytical Dimensions

Do not start by creating one enormous formula.

Build four separate dimensions.

## Dimension 1

### Healthcare Need

## Dimension 2

### Healthcare Capacity

## Dimension 3

### Geographic Accessibility

## Dimension 4

### Healthcare Resilience

Then derive the mismatch.

---

# 31. Healthcare Need Index

Conceptually:

```text
Healthcare Need =
Demographic Vulnerability
+
Socioeconomic Vulnerability
+
Health Burden
```

Potential demographic variables:

```text
elderly_ratio
child_ratio
population_density
female_reproductive_age_ratio
```

Potential socioeconomic variables:

```text
poverty
income
insurance
housing
water
sanitation
employment
```

Health burden should be treated carefully and preferably as a separate validation layer initially.

---

# 32. Healthcare Capacity Index

Conceptually:

```text
Healthcare Capacity =
Infrastructure
+
Beds
+
Workforce
+
Service Capability
```

Potential variables:

```text
facility_density
hospital_density
beds_per_10k
primary_care_density
health_workers_per_10k
service_availability
```

---

# 33. Geographic Accessibility Index

Accessibility should consider:

- distance;
- travel time;
- facility capability;
- facility capacity;
- population distribution.

A simple first version:

```text
Accessibility =
inverse travel distance
```

A better version:

```text
Accessibility_ij =
FacilityCapacity_j
*
exp(-β * TravelTime_ij)
```

where:

- `i` = population location;
- `j` = healthcare facility;
- `β` = decay parameter.

---

# 34. Why Travel Time Matters

Ten kilometers is not necessarily equivalent to ten kilometers.

Examples:

```text
10 km urban highway
```

versus:

```text
10 km mountainous road
```

versus:

```text
10 km requiring a ferry
```

Therefore:

### Version 1

Use geographic distance.

### Version 2

Use road-network travel time.

### Version 3

Include geographic barriers such as:

- islands;
- bridges;
- mountain roads;
- ferry dependence;
- road disruptions.

---

# 35. Service-Specific Accessibility

The nearest healthcare facility may not be the appropriate facility.

Example:

```text
Community
    |
    +-- nearest facility = BHS
    |
    +-- required service = emergency/surgical
    |
    +-- appropriate hospital = 35 minutes away
```

Therefore accessibility should ideally be calculated against:

> **appropriate healthcare capability**

rather than merely:

> nearest facility.

This is one of the project's strongest analytical opportunities.

---

# 36. Supply Adequacy

Create:

```text
Supply Adequacy =
f(
    facility capacity,
    geographic accessibility,
    service capability,
    workforce
)
```

Normalize to:

```text
0–100
```

where:

```text
0 = very poor supply
100 = relatively strong supply
```

---

# 37. Healthcare Mismatch Index

Conceptually:

```text
Mismatch =
Healthcare Need
-
Supply Adequacy
```

Normalize to:

```text
0–100
```

Interpretation:

```text
0–20     relatively well served
20–40    potential access pressure
40–60    underserved
60–80    severely underserved
80–100   critical mismatch
```

These categories are **project classifications**, not official healthcare standards.

---

# 38. Do Not Arbitrarily Weight Variables

Avoid:

```text
poverty = 30%
mortality = 30%
elderly = 20%
population = 20%
```

unless there is a defensible reason.

Instead test:

### Model A

Equal weights.

### Model B

Expert-informed weights.

### Model C

PCA-derived weighting.

### Model D

Sensitivity-based weighting.

Then determine whether rankings remain stable.

---

# 39. Normalization

Possible methods:

### Z-score

```text
z = (x - mean(x)) / standard_deviation(x)
```

### Robust scaling

Useful when outliers are extreme.

### Percentile transformation

Useful when indicators have highly skewed distributions.

### Min-max

```text
x' = (x - min(x)) / (max(x) - min(x))
```

Do not automatically use min-max for every variable.

---

# 40. Outlier Handling

Healthcare data may have extreme values.

Examples:

- highly urbanized cities;
- remote municipalities;
- extremely large hospitals;
- tiny populations.

Possible methods:

```text
winsorization
log transformation
percentile transformation
robust scaling
```

Document every transformation.

---

# 41. Data Quality Score

Every municipality should receive:

```text
data_quality_score
```

Possible components:

```text
completeness
+
geographic validity
+
temporal consistency
+
source reliability
```

Example:

```text
Data Quality:
91 / 100
```

---

# 42. Confidence Score

Separate:

```text
Mismatch Score
```

from:

```text
Confidence Score
```

Example:

```text
Mismatch:
82

Confidence:
68%
```

This prevents users from interpreting an uncertain estimate as absolute truth.

---

# 43. Missing Data Architecture

Never automatically convert missing values to zero.

Distinguish:

```text
0
```

from:

```text
NULL
```

from:

```text
NOT_APPLICABLE
```

from:

```text
NOT_REPORTED
```

Example:

```text
bed_capacity = NULL
```

does not mean:

```text
bed_capacity = 0
```

---

# 44. Geographic Validation

For each healthcare facility:

```text
latitude
longitude
```

validate:

1. Is the coordinate syntactically valid?
2. Is it inside the Philippines?
3. Is it inside the expected province?
4. Is it inside the expected municipality?
5. Is the facility type consistent?
6. Is it a duplicate?

Create:

```text
coordinate_status
```

with:

```text
VALID
SUSPECT
INVALID
MISSING
```

---

# 45. Data Provenance

Every dataset should have metadata.

Table:

```text
data_sources
```

Fields:

```text
source_id
agency
dataset_name
dataset_version
release_date
download_date
reference_period
url
geographic_level
variables_used
processing_notes
license
```

This is extremely important for reproducibility.

---

# 46. Data Versioning

Never use:

```text
latest.csv
```

Use:

```text
nhfr_2026_XX.csv
psgc_2026_q3.csv
fies_2023_v3.parquet
flemms_2024_v3.parquet
```

Every analytical output should be reproducible from a known dataset version.

---

# 47. Temporal Alignment

Datasets will not all have the same year.

For example:

```text
Facility data       2026
Population          2025/2026
FIES                2023
FLEMMS              2024
Health outcomes     2024
```

Do not hide this.

Create:

```text
reference_year
```

and document temporal differences.

---

# 48. Recommended Baseline Period

Choose a primary analytical period such as:

```text
2024–2025
```

depending on which datasets are actually available and geographically compatible when implementation begins.

Current datasets should be treated as a separate "current infrastructure" layer where necessary.

---

# 49. Statistical Analysis

The project should not stop at descriptive maps.

Perform:

### Correlation analysis

```text
mismatch ↔ poverty
mismatch ↔ population density
mismatch ↔ mortality
mismatch ↔ facility density
mismatch ↔ travel time
```

Use Spearman correlation when distributions are non-normal or relationships are monotonic rather than linear.

---

# 50. Regression Analysis

Potential model:

```text
Outcome =
β0
+
β1(Mismatch)
+
β2(Poverty)
+
β3(ElderlyRatio)
+
β4(PopulationDensity)
+
β5(UrbanRural)
+
ε
```

Potential outcomes:

```text
mortality
unattended deaths
healthcare utilization
service coverage
```

This is association analysis, not proof of causality.

---

# 51. Spatial Autocorrelation

Use:

## Global Moran's I

Question:

> Are healthcare mismatch scores spatially clustered?

If significant:

> healthcare deserts are not randomly distributed.

---

# 52. Local Spatial Analysis

Use:

## Local Moran's I / LISA

Identify:

```text
High-High
High-Low
Low-High
Low-Low
```

Example:

> High-mismatch municipalities surrounded by other high-mismatch municipalities.

This can identify regional healthcare-desert clusters.

---

# 53. Hotspot Analysis

Potential method:

### Getis-Ord Gi*

Identify statistically significant hotspots.

Use this alongside, not instead of, the mismatch score.

---

# 54. Machine Learning

Machine learning should answer a separate question.

Do not train:

```text
features → your own mismatch score
```

and then claim predictive power.

That is circular.

Instead predict an independent outcome.

Possible target:

```text
high-risk healthcare outcome
```

or:

```text
high healthcare service deficit
```

---

# 55. Candidate ML Models

## Baseline

Logistic Regression.

Advantages:

- interpretable;
- statistical baseline;
- easy to explain.

## Nonlinear

Random Forest.

Advantages:

- nonlinear relationships;
- robust to different feature types;
- feature importance.

## Advanced

XGBoost / LightGBM.

Advantages:

- strong tabular performance;
- nonlinear relationships;
- interactions.

---

# 56. Model Evaluation

Use:

```text
accuracy
precision
recall
F1
ROC-AUC
PR-AUC
```

If the target is imbalanced, prioritize:

```text
PR-AUC
recall
F1
```

over raw accuracy.

---

# 57. Explainable AI

Use SHAP.

For each municipality:

```text
Prediction:
HIGH RISK

Main contributing factors:

1. High travel time
2. Low bed capacity
3. High elderly ratio
4. Low healthcare-worker density
5. High socioeconomic vulnerability
```

This can become one of the most valuable website features.

---

# 58. Clustering

Use unsupervised learning to identify healthcare-desert types.

Candidate algorithms:

```text
K-Means
Hierarchical Clustering
HDBSCAN
```

Potential clusters:

### Cluster 1

Remote + poor + low capacity

### Cluster 2

High population + overloaded infrastructure

### Cluster 3

Good infrastructure + high health burden

### Cluster 4

Moderate infrastructure + geographic isolation

---

# 59. Principal Component Analysis

PCA can be used to:

- inspect latent dimensions;
- identify correlated variables;
- reduce dimensionality;
- test whether multiple indicators measure similar constructs.

It should not automatically replace substantive reasoning.

---

# 60. Facility Location Optimization

This is the major decision-support component.

Question:

> If only a limited number of new healthcare facilities could be introduced, where should they be placed to potentially improve accessibility the most?

---

# 61. Candidate Optimization Problem

Use a:

## Maximal Covering Location Problem

Objective:

> maximize population covered within a specified travel-time threshold.

Example:

```text
30-minute healthcare access threshold
```

Weighted version:

```text
weighted_population =
population × vulnerability_weight
```

Then maximize:

```text
Σ weighted_population_covered
```

---

# 62. Optimization Constraints

Example:

```text
number_of_new_facilities <= 5
```

or:

```text
budget <= available_budget
```

or:

```text
facility_type = RHU
```

or:

```text
travel_time <= 30 minutes
```

---

# 63. Intervention Simulator

Website input:

```text
Facility Type:
[ RHU ]

Number:
[ 5 ]

Target:
[ Maximum vulnerable population covered ]
```

Output:

```text
Recommended locations:

1. Municipality A
2. Municipality B
3. Municipality C
4. Municipality D
5. Municipality E
```

Then:

```text
Population newly covered:
XXX,XXX

Accessibility improvement:
XX%

Mismatch reduction:
XX%
```

Use wording such as:

> **simulated potential improvement**

not:

> guaranteed healthcare improvement.

---

# 64. Resilience Model

Healthcare systems can fail.

Potential causes:

- typhoons;
- flooding;
- earthquakes;
- landslides;
- road closures;
- facility outages;
- workforce shortages.

Create:

```text
baseline_access
```

Then simulate:

```text
facility_failure
```

and calculate:

```text
post_failure_access
```

---

# 65. Resilience Loss

Conceptually:

```text
resilience_loss =
baseline_access
-
post_failure_access
```

Normalize:

```text
resilience_vulnerability =
resilience_loss / baseline_access
```

A high value means the community is highly dependent on infrastructure that can be disrupted.

---

# 66. Facility Failure Scenarios

### Scenario A

Nearest facility fails.

### Scenario B

Largest nearby facility fails.

### Scenario C

20% of facilities become unavailable.

### Scenario D

Major road segment becomes unavailable.

### Scenario E

Flood/typhoon disruption scenario.

---

# 67. Healthcare Resilience Index

Potential dimensions:

```text
redundancy
+
alternative_facility_access
+
travel-time increase
+
facility concentration
+
network dependency
```

A community with:

```text
one facility
```

should be less resilient than a community with:

```text
five appropriate facilities
```

even if both have similar baseline access.

---

# 68. Website Architecture

## Frontend

Recommended:

```text
Next.js
React
TypeScript
Tailwind CSS
MapLibre GL
```

## Backend

```text
Python
FastAPI
```

## Database

```text
PostgreSQL
PostGIS
```

## Data processing

```text
Python
Pandas / Polars
GeoPandas
NumPy
SciPy
```

## Machine learning

```text
scikit-learn
XGBoost
SHAP
```

## Optimization

```text
OR-Tools
PuLP
Pyomo
```

---

# 69. System Architecture

```text
                           USERS
                             |
                             v
                    +----------------+
                    |    Next.js     |
                    |    Frontend    |
                    +-------+--------+
                            |
                            v
                    +----------------+
                    |    FastAPI     |
                    |      API       |
                    +-------+--------+
                            |
              +-------------+-------------+
              |                           |
              v                           v
      +---------------+          +----------------+
      | PostgreSQL    |          | Redis / Cache  |
      | + PostGIS     |          | Optional       |
      +-------+-------+          +----------------+
              |
              v
      +----------------+
      | Analytical DB  |
      | / Feature Data |
      +----------------+
              ^
              |
      +----------------+
      | ETL / Pipelines|
      +-------+--------+
              |
     +--------+--------+
     |        |        |
     v        v        v
    PSA      DOH     Geo Data
```

---

# 70. Data Pipeline

```text
SOURCE
  |
  v
DOWNLOAD
  |
  v
RAW STORAGE
  |
  v
SCHEMA VALIDATION
  |
  v
CLEANING
  |
  v
GEOGRAPHIC STANDARDIZATION
  |
  v
PSGC MATCHING
  |
  v
SPATIAL VALIDATION
  |
  v
FEATURE ENGINEERING
  |
  v
QUALITY CONTROL
  |
  v
FEATURE STORE
  |
  v
SCORING
  |
  v
ML / STATISTICS
  |
  v
DATABASE
  |
  v
API
  |
  v
WEBSITE
```

---

# 71. Repository Architecture

```text
healthdesert-ph/
│
├── README.md
├── LICENSE
├── .gitignore
├── docker-compose.yml
│
├── data/
│   ├── raw/
│   │   ├── psa/
│   │   ├── doh/
│   │   ├── dpwh/
│   │   └── geographic/
│   │
│   ├── staging/
│   │
│   ├── processed/
│   │
│   └── metadata/
│
├── notebooks/
│   ├── 01_data_inventory.ipynb
│   ├── 02_psgc_validation.ipynb
│   ├── 03_facility_cleaning.ipynb
│   ├── 04_population_analysis.ipynb
│   ├── 05_socioeconomic_analysis.ipynb
│   ├── 06_healthcare_capacity.ipynb
│   ├── 07_accessibility.ipynb
│   ├── 08_need_index.ipynb
│   ├── 09_mismatch_index.ipynb
│   ├── 10_spatial_statistics.ipynb
│   ├── 11_clustering.ipynb
│   ├── 12_machine_learning.ipynb
│   ├── 13_optimization.ipynb
│   └── 14_resilience.ipynb
│
├── src/
│   ├── ingestion/
│   ├── validation/
│   ├── cleaning/
│   ├── geography/
│   ├── features/
│   ├── scoring/
│   ├── spatial/
│   ├── models/
│   ├── optimization/
│   └── resilience/
│
├── api/
│   └── app/
│       ├── main.py
│       ├── routes/
│       ├── schemas/
│       └── services/
│
├── web/
│   └── nextjs/
│
├── sql/
│   ├── schema/
│   ├── views/
│   └── migrations/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── data_quality/
│
└── docs/
    ├── methodology.md
    ├── data_dictionary.md
    ├── architecture.md
    ├── research.md
    └── limitations.md
```

---

# 72. Database Schema

## `regions`

```text
id
psgc_code
name
geometry
```

## `provinces`

```text
id
psgc_code
region_psgc
name
geometry
```

## `municipalities`

```text
id
psgc_code
province_psgc
region_psgc
name
type
geometry
land_area_km2
```

## `barangays`

```text
id
psgc_code
municipality_psgc
name
geometry
```

---

# 73. Healthcare Tables

## `health_facilities`

```text
facility_id
facility_name
psgc_code
facility_type
ownership
hospital_level
latitude
longitude
bed_capacity
operating_status
coordinate_status
source_id
```

## `facility_services`

```text
facility_id
primary_care
emergency_care
maternal_care
surgical_care
diagnostic_care
specialist_care
inpatient_care
```

## `facility_workforce`

```text
facility_id
physicians
nurses
midwives
dentists
pharmacists
other_workers
reference_year
```

---

# 74. Population Tables

## `population_indicators`

```text
psgc_code
population_total
male_population
female_population
age_0_4
age_5_14
age_15_64
age_65_plus
urban_rural
reference_year
source_id
```

---

# 75. Socioeconomic Tables

## `socioeconomic_indicators`

```text
psgc_code
poverty_indicator
income_indicator
expenditure_indicator
insurance_indicator
water_indicator
sanitation_indicator
housing_indicator
employment_indicator
education_indicator
reference_period
source_id
```

---

# 76. Health Outcome Tables

## `health_indicators`

```text
psgc_code
mortality_rate
infant_mortality
maternal_mortality
cause_specific_mortality
service_utilization
reference_year
source_id
```

---

# 77. Feature Store

## `municipality_features`

```text
psgc_code

population_features...
demographic_features...
socioeconomic_features...
facility_features...
workforce_features...
accessibility_features...
health_features...

need_score
capacity_score
access_score
supply_adequacy_score
mismatch_score
resilience_score

data_quality_score
confidence_score

model_version
feature_version
reference_period
```

---

# 78. API Endpoints

## Geography

```http
GET /api/v1/regions
GET /api/v1/provinces
GET /api/v1/municipalities
GET /api/v1/municipalities/{psgc}
```

## Facilities

```http
GET /api/v1/facilities
GET /api/v1/facilities/{id}
GET /api/v1/municipalities/{psgc}/facilities
```

## Scores

```http
GET /api/v1/municipalities/{psgc}/scores
GET /api/v1/map/mismatch
GET /api/v1/map/need
GET /api/v1/map/capacity
GET /api/v1/map/access
GET /api/v1/map/resilience
```

## Comparison

```http
POST /api/v1/compare
```

## Simulation

```http
POST /api/v1/simulate/facility
POST /api/v1/simulate/disruption
```

## Recommendations

```http
GET /api/v1/recommendations/facility-placement
```

---

# 79. Example Municipality API Response

```json
{
  "psgc": "0000000000",
  "name": "Example Municipality",
  "population": 82400,

  "scores": {
    "need": 81.4,
    "capacity": 34.7,
    "access": 29.2,
    "supply_adequacy": 31.6,
    "mismatch": 77.8,
    "resilience": 21.5
  },

  "healthcare": {
    "facilities": 6,
    "hospitals": 1,
    "beds": 42,
    "health_workers": 81
  },

  "accessibility": {
    "nearest_facility_km": 4.2,
    "nearest_appropriate_hospital_minutes": 48
  },

  "data_quality": {
    "score": 0.91,
    "confidence": "moderate"
  }
}
```

---

# 80. Website Pages

## `/`

### Homepage

Main message:

> **Where does healthcare need exceed healthcare access?**

Components:

- national map;
- total municipalities analyzed;
- critical healthcare deserts;
- highest mismatch areas;
- methodology summary;
- data-source summary.

---

# 81. `/map`

Interactive national map.

Filters:

```text
Region
Province
City/Municipality
Need
Capacity
Access
Mismatch
Resilience
Data Quality
Urban/Rural
Facility Type
```

---

# 82. `/municipality/{psgc}`

Municipality profile.

Display:

```text
Healthcare Mismatch
Need
Capacity
Accessibility
Resilience
Data Confidence
```

Then:

```text
Why is this area underserved?
```

Then:

- population;
- facilities;
- beds;
- workforce;
- travel time;
- vulnerability;
- service capability.

---

# 83. `/province/{psgc}`

Province-level analysis.

Show:

- average mismatch;
- worst municipalities;
- spatial clusters;
- facility distribution;
- population distribution;
- inequality metrics.

---

# 84. `/compare`

Allow users to compare:

```text
Municipality A
vs
Municipality B
vs
Municipality C
```

Metrics:

```text
population
need
capacity
access
beds
workers
travel time
mismatch
resilience
```

---

# 85. `/simulator`

Facility placement simulation.

Input:

```text
Facility Type
Number of Facilities
Target Objective
Travel Time Threshold
```

Output:

```text
recommended locations
population covered
vulnerable population covered
mismatch improvement
accessibility improvement
```

---

# 86. `/resilience`

Scenario simulation.

Example:

```text
Remove:
[Major nearby hospital]

Calculate:

population affected
travel-time increase
new healthcare deserts
accessibility loss
resilience impact
```

---

# 87. `/clusters`

Show:

```text
Healthcare Desert Clusters
```

Possible categories:

```text
Remote-Poor
Urban-Overloaded
Health-Burdened
Infrastructure-Deficient
```

---

# 88. `/methodology`

This page is essential.

Include:

- formulas;
- datasets;
- weights;
- normalization;
- geographic unit;
- limitations;
- model version;
- validation;
- uncertainty;
- update frequency.

---

# 89. `/data`

Display dataset provenance.

Example:

| Dataset | Agency | Year | Geographic level | Role |
|---|---|---:|---|---|
| NHFR | DOH | Current release | Facility | Capacity |
| Population | PSA | Current | City/Municipality | Need |
| FIES | PSA | 2023 | Province/HUC | Socioeconomic |
| FLEMMS | PSA | 2024 | Province/HUC | Education |
| Health statistics | PSA/DOH | Current | Various | Validation |
| PSGC | PSA | Current | National | Geography |

---

# 90. `/about`

Explain:

- project motivation;
- researchers;
- methodology;
- limitations;
- contact;
- data governance.

---

# 91. Main Dashboard

The homepage should contain:

```text
PHILIPPINES
Healthcare Mismatch Dashboard

1,493
Cities/Municipalities

XXX
High Mismatch Areas

XXX
Critical Areas

XX%
Average Data Confidence
```

Then:

```text
[ INTERACTIVE MAP ]
```

Then:

```text
Top 10 Healthcare Deserts
```

Then:

```text
Why are they underserved?
```

---

# 92. Explainability UI

Example:

```text
Healthcare Mismatch
82 / 100

Primary contributors:

██████████████  Long travel time
███████████     Low bed capacity
█████████       High elderly ratio
████████        Low workforce
██████          Socioeconomic vulnerability
```

This is easier for citizens to understand than a raw formula.

---

# 93. Map Design

Use color carefully.

Suggested conceptual categories:

```text
0–20      Low mismatch
20–40     Moderate
40–60     Elevated
60–80     High
80–100    Critical
```

But provide:

- legend;
- tooltip;
- data confidence;
- methodology link.

Do not rely only on color because of accessibility concerns.

---

# 94. Data Visualization

Recommended charts:

### Distribution

Histogram of mismatch scores.

### Regional comparison

Boxplots.

### Inequality

Lorenz curve / concentration curve.

### Relationships

Scatter plots:

```text
poverty vs mismatch
travel time vs mismatch
facility density vs mismatch
```

### Spatial

Choropleth map.

### Network

Facility accessibility.

---

# 95. Inequality Analysis

Calculate:

- Gini coefficient;
- percentile ratios;
- regional differences;
- urban/rural differences.

Potential question:

> Is healthcare capacity more concentrated than population?

Compare:

```text
share of population
vs
share of healthcare capacity
```

This can produce a powerful inequality visualization.

---

# 96. Healthcare Concentration Metric

For example:

```text
Capacity Share / Population Share
```

If:

```text
capacity share = 5%
population share = 10%
```

then:

```text
ratio = 0.5
```

Potential interpretation:

> healthcare capacity is disproportionately low relative to population.

---

# 97. Population-to-Bed Ratio

Calculate:

```text
population / beds
```

and:

```text
beds / 10,000 population
```

But do not treat this as sufficient by itself.

A bed in a specialized hospital may not substitute for primary healthcare.

---

# 98. Facility-to-Population Ratio

Calculate:

```text
facilities / 10,000 population
```

Again, use as a descriptive indicator rather than the final accessibility measure.

---

# 99. Healthcare Service Gap

Create service-specific gaps:

```text
primary_care_gap
maternal_care_gap
emergency_care_gap
surgical_care_gap
specialist_care_gap
```

This could become more valuable than one generic healthcare score.

---

# 100. Service-Specific Healthcare Deserts

Eventually the website could answer:

> Where are maternal-care deserts?

> Where are emergency-care deserts?

> Where are surgical-care deserts?

> Where are primary-care deserts?

This makes the project considerably more useful.

---

# 101. Advanced Feature: Healthcare Desert Type

Instead of saying:

```text
Municipality X = 87
```

classify it:

```text
Healthcare Desert Type:
REMOTE PRIMARY-CARE DESERT
```

or:

```text
HIGH-DEMAND HOSPITAL CAPACITY DESERT
```

or:

```text
SPECIALTY-CARE DESERT
```

This makes the result actionable.

---

# 102. Research Validation Framework

Your index should undergo five types of validation.

## 1. Content validity

Do the variables logically represent healthcare access?

## 2. Construct validity

Does the index behave as theoretically expected?

## 3. Criterion validity

Does it relate to independent health indicators?

## 4. Spatial validity

Are spatial patterns meaningful?

## 5. Sensitivity

Does the ranking remain stable under reasonable methodological changes?

---

# 103. Sensitivity Analysis

Run:

```text
Model A:
Equal weights

Model B:
PCA weights

Model C:
Remove socioeconomic variables

Model D:
Remove geographic accessibility

Model E:
Remove health outcomes

Model F:
Alternative travel-time assumptions
```

Compare rankings.

Calculate:

```text
Spearman rank correlation
```

between models.

---

# 104. Stability Analysis

For every municipality calculate:

```text
rank_mean
rank_std
rank_min
rank_max
```

A municipality consistently ranked #1–#20 is more robust than one moving between:

```text
#10
#700
#1200
```

depending on assumptions.

This should influence your confidence score.

---

# 105. Model Uncertainty

Potential uncertainty sources:

```text
missing facility data
coordinate errors
survey sampling
geographic mismatch
temporal mismatch
weight selection
travel-time assumptions
facility capability uncertainty
```

Document each one.

---

# 106. Reproducibility

Someone should be able to clone the project and reproduce:

```text
raw data
→ cleaning
→ features
→ score
→ model
→ website
```

where licensing permits redistribution.

If a dataset cannot legally be redistributed, provide:

```text
download instructions
source link
dataset version
processing script
```

rather than committing the raw file.

---

# 107. Data Privacy

The system should avoid individual health information.

Do not collect:

```text
patient names
patient IDs
medical records
individual diagnoses
individual addresses
PhilHealth IDs
```

The public website should operate primarily at aggregated geographic levels.

---

# 108. Ethical Considerations

Potential risks:

### Stigmatization

Calling an area a:

> "health desert"

could create negative perceptions.

Therefore use:

> "Healthcare mismatch"

as the formal analytical term.

"Healthcare desert" can be the public-facing concept.

### False precision

Avoid:

> "This municipality is exactly 73.84% underserved."

Use:

> "Mismatch score: 74/100."

### Policy misuse

Clearly state that the model is decision support, not a replacement for local health planning.

---

# 109. Recommended Formal Terminology

Instead of:

> "Bad healthcare area"

use:

> **High healthcare need–capacity mismatch**

Instead of:

> "No healthcare"

use:

> **Limited healthcare accessibility**

Instead of:

> "This area needs a hospital"

use:

> **Simulation indicates that additional healthcare capacity could potentially improve accessibility.**

---

# 110. Development Roadmap

## Phase 0 — Research Design

Duration:

**1–2 weeks**

Deliverables:

```text
research questions
conceptual framework
literature review
data inventory
variable dictionary
ethics framework
```

---

# 111. Phase 1 — Data Acquisition

Duration:

**2–3 weeks**

Acquire:

```text
PSGC
NHFR
Population
Health statistics
FIES
APIS
FLEMMS
HRH
Road/geospatial data
```

The PSA provides both official statistical databases and public-use microdata through OpenSTAT and PSADA.

---

# 112. Phase 2 — Data Engineering

Duration:

**2–4 weeks**

Tasks:

```text
download
schema inspection
format conversion
cleaning
deduplication
PSGC matching
coordinate validation
geographic aggregation
```

Deliverables:

```text
clean facilities
clean geography
clean socioeconomic features
clean health indicators
```

---

# 113. Phase 3 — Exploratory Data Analysis

Duration:

**2 weeks**

Questions:

```text
Where are facilities concentrated?
Where are beds concentrated?
Where are vulnerable populations?
Where are large travel gaps?
Are healthcare resources spatially clustered?
```

---

# 114. Phase 4 — Index Development

Duration:

**2–3 weeks**

Build:

```text
Need Index
Capacity Index
Access Index
Supply Adequacy
Mismatch Index
```

Then sensitivity analysis.

---

# 115. Phase 5 — Statistical Validation

Duration:

**2–3 weeks**

Run:

```text
correlation
regression
Moran's I
LISA
hotspot analysis
```

---

# 116. Phase 6 — Machine Learning

Duration:

**2–3 weeks**

Implement:

```text
Logistic Regression
Random Forest
XGBoost
SHAP
Clustering
```

---

# 117. Phase 7 — Optimization

Duration:

**2–3 weeks**

Implement:

```text
facility placement
MCLP
greedy optimization
scenario comparison
```

---

# 118. Phase 8 — Resilience

Duration:

**2 weeks**

Implement:

```text
facility failure
road disruption
accessibility recalculation
population affected
resilience score
```

---

# 119. Phase 9 — Website

Duration:

**3–5 weeks**

MVP:

```text
national map
municipality profile
filters
facility map
mismatch score
```

Advanced:

```text
comparison
simulator
resilience
ML explanations
data provenance
```

---

# 120. Phase 10 — Evaluation

Duration:

**1–2 weeks**

Evaluate:

### Technical

- API performance;
- map performance;
- pipeline reliability.

### Analytical

- index stability;
- model performance;
- spatial validity.

### User

- usability;
- comprehension;
- task completion.

---

# 121. MVP Definition

Do not attempt the entire system initially.

Your minimum viable research system should have:

```text
PSGC
+
Population
+
NHFR
+
Socioeconomic indicator
+
Facility capacity
+
Geographic accessibility
+
Need Score
+
Capacity Score
+
Mismatch Score
+
Interactive map
```

This alone is enough for a strong initial capstone.

---

# 122. Advanced Version

Then add:

```text
health outcomes
+
workforce
+
spatial statistics
+
ML
+
SHAP
+
facility optimization
+
resilience
```

---

# 123. Recommended Priority

If time becomes limited, prioritize in this order:

```text
1. Data quality
2. Geographic integration
3. Healthcare capacity
4. Accessibility
5. Need index
6. Mismatch index
7. Validation
8. Website
9. ML
10. Optimization
11. Resilience
```

Do not reverse this.

A beautiful dashboard with poor data is still a poor research project.

---

# 124. Proposed Research Chapter Structure

## Chapter 1 — Introduction

### 1.1 Background

Healthcare access in the Philippines.

### 1.2 Problem Statement

Fragmentation of healthcare accessibility information.

### 1.3 Research Gap

Lack of integrated need-capacity-accessibility analysis.

### 1.4 Objectives

General and specific.

### 1.5 Research Questions

RQ1–RQ9.

### 1.6 Scope

Philippines, city/municipality.

### 1.7 Significance

Citizens, researchers, LGUs, policymakers.

---

# 125. Chapter 2 — Review of Related Literature

Review:

### Healthcare accessibility

- spatial accessibility;
- geographic barriers;
- healthcare deserts.

### Healthcare inequality

- socioeconomic inequality;
- urban-rural inequality.

### Spatial analysis

- GIS;
- spatial autocorrelation.

### Composite indices

- index construction;
- normalization;
- weighting.

### Machine learning

- healthcare prediction;
- explainability.

### Facility location

- MCLP;
- healthcare optimization.

### Resilience

- healthcare network resilience;
- disaster disruption.

---

# 126. Chapter 3 — Methodology

## 3.1 Research Design

Quantitative computational research.

## 3.2 Data Sources

Detailed dataset inventory.

## 3.3 Data Integration

PSGC-based integration.

## 3.4 Data Cleaning

Missingness, duplicates, coordinates.

## 3.5 Feature Engineering

Need, capacity, accessibility.

## 3.6 Index Construction

Formulas and normalization.

## 3.7 Statistical Analysis

Correlation, regression, spatial statistics.

## 3.8 Machine Learning

Models and evaluation.

## 3.9 Optimization

Facility location.

## 3.10 Resilience

Disruption simulation.

---

# 127. Chapter 4 — Results

Possible structure:

### 4.1 Data quality

### 4.2 Philippine healthcare distribution

### 4.3 Healthcare need

### 4.4 Healthcare capacity

### 4.5 Geographic accessibility

### 4.6 Healthcare mismatch

### 4.7 Spatial clusters

### 4.8 ML results

### 4.9 Optimization results

### 4.10 Resilience results

---

# 128. Chapter 5 — Discussion

Discuss:

- major geographic patterns;
- vulnerable populations;
- healthcare inequalities;
- limitations;
- model stability;
- potential interventions.

Avoid causal claims unless your study design supports them.

---

# 129. Chapter 6 — Conclusion

Summarize:

- data integration;
- healthcare mismatch;
- spatial patterns;
- major findings;
- implications;
- future work.

---

# 130. Potential Thesis Contributions

The final project can claim contributions in:

## Data engineering

A standardized multi-source Philippine healthcare dataset.

## Geospatial analytics

A municipality-level healthcare accessibility framework.

## Data science

A composite mismatch index.

## Machine learning

Healthcare-risk classification and clustering.

## Optimization

Potential facility-placement recommendations.

## Resilience

Healthcare-disruption simulation.

## Public communication

An interactive public-facing visualization platform.

---

# 131. Success Criteria

The project should be considered successful if:

### Data

- ≥95% of target municipalities have usable geographic identifiers;
- facility coordinates are validated;
- major datasets are versioned;
- missing data are documented.

### Analytical

- index is reproducible;
- rankings are reasonably stable;
- spatial patterns are statistically testable;
- external outcomes provide some validation.

### Technical

- API responds quickly;
- map loads efficiently;
- simulations complete within acceptable time.

### Research

- methodology is transparent;
- limitations are explicit;
- results can be reproduced.

---

# 132. Performance Targets

Suggested targets:

```text
API simple query:
< 300 ms

Municipality page:
< 1 second after API response

Map:
progressive loading

Simulation:
< 5 seconds for ordinary scenario

Optimization:
< 30 seconds for complex scenario
```

These are engineering targets, not scientific requirements.

---

# 133. Caching Strategy

Cache:

```text
national map data
municipality scores
province summaries
facility counts
```

Don't recompute the entire index on every website request.

The analytical pipeline should precompute the scores.

---

# 134. Analytical vs Application Database

Keep these conceptually separate.

### Analytical layer

Large:

```text
Parquet
Python
GeoPandas
ML
```

### Application layer

Optimized:

```text
PostgreSQL
PostGIS
API
```

This avoids making your production database responsible for heavy research computation.

---

# 135. Data Pipeline Scheduling

Eventually:

```text
monthly:
facility refresh

quarterly:
selected official statistics

annual:
major health/outcome updates

survey release:
FIES/APIS/FLEMMS refresh
```

Do not promise a fixed update schedule until you know the release schedules of each source.

---

# 136. Data Lineage

Every score should be traceable:

```text
Mismatch Score
      |
      +-- Need Score
      |     |
      |     +-- Population
      |     +-- Demographics
      |     +-- Socioeconomic indicators
      |
      +-- Supply Adequacy
            |
            +-- Facilities
            +-- Beds
            +-- Workforce
            +-- Services
            +-- Travel time
```

This is extremely valuable for debugging and academic defense.

---

# 137. Model Versioning

Every score should have:

```text
model_version
feature_version
data_version
```

Example:

```text
model_version = mismatch_v1.3
feature_version = features_2026_01
data_version = baseline_2026_02
```

---

# 138. Reproducibility Metadata

Store:

```text
generated_at
data_versions
model_version
software_version
git_commit
```

For example:

```json
{
  "model": "mismatch_v1.3",
  "data": "baseline_2026_02",
  "git_commit": "abc123",
  "generated_at": "2026-12-02"
}
```

---

# 139. Security

Backend:

- environment variables;
- database credentials outside source code;
- API rate limiting;
- input validation;
- CORS restrictions;
- logging.

Never commit:

```text
.env
database_password
API_keys
```

---

# 140. Testing

## Unit tests

Test:

```text
normalization
score calculations
distance functions
PSGC mapping
```

## Integration tests

Test:

```text
ETL → database
API → database
frontend → API
```

## Data tests

Test:

```text
duplicate IDs
invalid PSGC
invalid coordinates
negative population
negative beds
```

---

# 141. Example Data Tests

```text
population >= 0
bed_capacity >= 0
latitude between -90 and 90
longitude between -180 and 180
PSGC exists in master geography
facility_id is unique
```

---

# 142. Potential Research Pitfalls

## Pitfall 1

Counting facilities without considering capacity.

### Solution

Include:

- beds;
- service capability;
- workforce.

---

## Pitfall 2

Using straight-line distance as the final measure.

### Solution

Use travel-time/network accessibility when feasible.

---

## Pitfall 3

Treating missing data as zero.

### Solution

Explicit missingness categories.

---

## Pitfall 4

Combining datasets from incompatible years without documentation.

### Solution

Temporal metadata.

---

## Pitfall 5

Treating survey microdata as municipality census data.

### Solution

Respect survey geographic domains and sampling design.

---

## Pitfall 6

Creating arbitrary index weights.

### Solution

Sensitivity analysis.

---

## Pitfall 7

Training ML on the score it is supposed to predict.

### Solution

Use an independent outcome.

---

## Pitfall 8

Claiming causality.

### Solution

Use language such as:

> associated with

rather than:

> causes.

---

## Pitfall 9

Calling the result official.

### Solution

Clearly label it:

> HealthDesert PH analytical estimate.

---

# 143. Most Important Scientific Improvement

The project should eventually move from:

```text
"How many healthcare facilities are there?"
```

to:

```text
"What healthcare services does the population need?"
```

then:

```text
"Where can those services actually be reached?"
```

then:

```text
"Is the available capacity sufficient?"
```

then:

```text
"What happens if that capacity fails?"
```

This progression is the intellectual core of HealthDesert PH.

---

# 144. Recommended Final Model

The mature version should look like:

```text
                POPULATION
                    |
                    v
           +----------------+
           | HEALTHCARE NEED|
           +----------------+
                    |
                    v
           +----------------+
           | REQUIRED CARE  |
           +----------------+
                    |
                    v
     +-----------------------------+
     | AVAILABLE HEALTHCARE       |
     |                             |
     | Facilities                  |
     | Beds                        |
     | Workforce                   |
     | Services                    |
     +-------------+---------------+
                   |
                   v
          +------------------+
          | ACCESSIBILITY    |
          |                  |
          | Distance         |
          | Travel Time      |
          | Network          |
          +--------+---------+
                   |
                   v
          +------------------+
          | SUPPLY ADEQUACY  |
          +--------+---------+
                   |
                   v
          +------------------+
          | MISMATCH INDEX   |
          +--------+---------+
                   |
          +--------+---------+
          |                  |
          v                  v
     SPATIAL ANALYSIS       ML
          |                  |
          +--------+---------+
                   |
                   v
          INTERVENTION MODEL
                   |
                   v
          FACILITY LOCATION
                   |
                   v
             RESILIENCE
```

---

# 145. The Three Main Products

At the end, HealthDesert PH should really be three systems in one.

## Product 1 — Intelligence Map

> Where are healthcare mismatches?

## Product 2 — Explanation Engine

> Why is this community underserved?

## Product 3 — Decision Simulator

> What intervention could potentially improve access?

And an advanced fourth:

## Product 4 — Resilience Engine

> What happens if healthcare infrastructure fails?

---

# 146. Final Project Definition

## Official project statement

> **HealthDesert PH is a geospatial data-science platform that integrates Philippine demographic, socioeconomic, healthcare-facility, workforce, health, and geographic datasets to estimate healthcare need–capacity mismatch at the city/municipality level. The platform combines composite-index construction, spatial statistics, machine learning, facility-location optimization, and healthcare-disruption simulation to identify underserved communities and explore potential strategies for improving healthcare accessibility.**

---

# 147. Recommended MVP

If you need to finish this within a university semester, build this first:

```text
                MVP
                 |
        +--------+--------+
        |                 |
     DATA              WEBSITE
        |                 |
        v                 v
      PSGC             Map
      NHFR             Search
      Population       Municipality page
      Socioeconomic    Facility map
        |              Mismatch score
        v
      Need
        +
      Capacity
        +
      Distance
        |
        v
     Mismatch
```

Then add ML and optimization only after the base model has been validated.

---

# 148. Recommended Advanced Version

```text
MVP
 |
 +-- Health outcomes
 |
 +-- Workforce
 |
 +-- Travel-time network
 |
 +-- Spatial autocorrelation
 |
 +-- Clustering
 |
 +-- XGBoost
 |
 +-- SHAP
 |
 +-- Facility optimization
 |
 +-- Resilience simulation
 |
 +-- Service-specific deserts
```

---

# 149. Long-Term Research Direction

If the project succeeds, it could eventually evolve into:

### HealthDesert PH 1.0

Static healthcare accessibility map.

### HealthDesert PH 2.0

Dynamic healthcare mismatch analytics.

### HealthDesert PH 3.0

Facility placement optimization.

### HealthDesert PH 4.0

Disaster resilience simulation.

### HealthDesert PH 5.0

Near-real-time healthcare accessibility intelligence.

---

# 150. Final Recommendation

The strongest version of this project is **not**:

> "An AI website that tells Filipinos where hospitals are."

It is:

> **A transparent, reproducible Philippine healthcare intelligence system that measures where healthcare need, healthcare capacity, and geographic accessibility fail to align.**

The research pipeline should be:

```text
OFFICIAL PHILIPPINE DATA
        ↓
DATA ENGINEERING
        ↓
GEOGRAPHIC STANDARDIZATION
        ↓
FEATURE ENGINEERING
        ↓
HEALTHCARE NEED
        ↓
HEALTHCARE CAPACITY
        ↓
GEOGRAPHIC ACCESSIBILITY
        ↓
HEALTHCARE MISMATCH
        ↓
STATISTICAL VALIDATION
        ↓
SPATIAL ANALYSIS
        ↓
MACHINE LEARNING
        ↓
OPTIMIZATION
        ↓
RESILIENCE SIMULATION
        ↓
WEB PLATFORM
```

The most important principle throughout the project is:

> **Never let the visualization become more confident than the data.**

Every map should be backed by a source.  
Every score should have a formula.  
Every formula should have a justification.  
Every prediction should have validation.  
Every recommendation should have assumptions.  
Every uncertainty should be visible.

That is what will make **HealthDesert PH** a serious data-science research project rather than just another healthcare dashboard.

## Initial authoritative data references

The PSA provides official statistical datasets through OpenSTAT and public-use microdata through the PSA Data Archive.

The current FIES catalog contains recent releases including FIES 2023; the survey covers income, expenditure, employment, education, household characteristics and related socioeconomic variables.

The PSA's FIES technical notes specify that the 2023 FIES is designed for reliable estimates at national, regional, provincial and HUC levels, which is an important constraint when designing municipality-level features.

The PSA also provides FIES-LFS merged datasets, including the 2023 release, which can support analysis combining socioeconomic and labor-force characteristics.

FLEMMS 2024 provides public-use data on literacy and education, but its survey domain is province/HUC, so its estimates need to be handled accordingly rather than treated as exact municipality-level observations.