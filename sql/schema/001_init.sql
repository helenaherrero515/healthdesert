-- HealthDesert PH application database (plan §72-77).
-- Heavy computation happens in the analytical layer (Parquet/Python); this
-- database serves precomputed results to the API (plan §133-134).

CREATE EXTENSION IF NOT EXISTS postgis;

-- Provenance (plan §45) ------------------------------------------------------

CREATE TABLE data_sources (
    source_id          TEXT PRIMARY KEY,
    agency             TEXT NOT NULL,
    dataset_name       TEXT NOT NULL,
    dataset_version    TEXT NOT NULL,
    release_date       DATE,
    download_date      DATE NOT NULL,
    reference_period   TEXT,
    url                TEXT,
    geographic_level   TEXT,
    variables_used     TEXT[],
    processing_notes   TEXT,
    license            TEXT
);

-- Geography (plan §72). PSGC is the master key (plan §11). ----------------------

CREATE TABLE regions (
    psgc_code   CHAR(10) PRIMARY KEY,
    name        TEXT NOT NULL,
    geometry    geometry(MultiPolygon, 4326)
);

CREATE TABLE provinces (
    psgc_code    CHAR(10) PRIMARY KEY,
    region_psgc  CHAR(10) NOT NULL REFERENCES regions(psgc_code),
    name         TEXT NOT NULL,
    geometry     geometry(MultiPolygon, 4326)
);

CREATE TABLE municipalities (
    psgc_code      CHAR(10) PRIMARY KEY,
    province_psgc  CHAR(10) REFERENCES provinces(psgc_code),  -- NULL for e.g. NCR cities
    region_psgc    CHAR(10) NOT NULL REFERENCES regions(psgc_code),
    name           TEXT NOT NULL,
    type           TEXT NOT NULL CHECK (type IN ('City', 'Mun', 'SubMun')),
    land_area_km2  NUMERIC CHECK (land_area_km2 > 0),
    geometry       geometry(MultiPolygon, 4326),
    psgc_release   TEXT NOT NULL
);

CREATE TABLE barangays (
    psgc_code          CHAR(10) PRIMARY KEY,
    municipality_psgc  CHAR(10) NOT NULL REFERENCES municipalities(psgc_code),
    name               TEXT NOT NULL,
    geometry           geometry(MultiPolygon, 4326)
);

CREATE INDEX municipalities_geom_idx ON municipalities USING GIST (geometry);

-- Healthcare (plan §73) -------------------------------------------------------

CREATE TYPE coordinate_status AS ENUM ('VALID', 'SUSPECT', 'INVALID', 'MISSING');

CREATE TABLE health_facilities (
    facility_id        TEXT PRIMARY KEY,
    facility_name      TEXT NOT NULL,
    psgc_code          CHAR(10) REFERENCES municipalities(psgc_code),
    facility_type      TEXT NOT NULL,
    ownership          TEXT,
    hospital_level     TEXT,
    location           geometry(Point, 4326),
    bed_capacity       INTEGER CHECK (bed_capacity >= 0),  -- NULL = unknown, never 0
    operating_status   TEXT,
    coordinate_status  coordinate_status NOT NULL,
    source_id          TEXT NOT NULL REFERENCES data_sources(source_id)
);

CREATE INDEX health_facilities_loc_idx ON health_facilities USING GIST (location);

-- 0 = unavailable, 1 = available, 2 = advanced, NULL = unknown (plan §16)
CREATE TABLE facility_services (
    facility_id          TEXT PRIMARY KEY REFERENCES health_facilities(facility_id),
    primary_care         SMALLINT CHECK (primary_care BETWEEN 0 AND 2),
    emergency_care       SMALLINT CHECK (emergency_care BETWEEN 0 AND 2),
    maternal_care        SMALLINT CHECK (maternal_care BETWEEN 0 AND 2),
    surgical_care        SMALLINT CHECK (surgical_care BETWEEN 0 AND 2),
    diagnostic_care      SMALLINT CHECK (diagnostic_care BETWEEN 0 AND 2),
    specialist_care      SMALLINT CHECK (specialist_care BETWEEN 0 AND 2),
    inpatient_care       SMALLINT CHECK (inpatient_care BETWEEN 0 AND 2),
    outpatient_care      SMALLINT CHECK (outpatient_care BETWEEN 0 AND 2),
    source_id            TEXT REFERENCES data_sources(source_id)
);

CREATE TABLE facility_workforce (
    facility_id     TEXT NOT NULL REFERENCES health_facilities(facility_id),
    reference_year  SMALLINT NOT NULL,
    physicians      INTEGER CHECK (physicians >= 0),
    nurses          INTEGER CHECK (nurses >= 0),
    midwives        INTEGER CHECK (midwives >= 0),
    dentists        INTEGER CHECK (dentists >= 0),
    pharmacists     INTEGER CHECK (pharmacists >= 0),
    other_workers   INTEGER CHECK (other_workers >= 0),
    source_id       TEXT REFERENCES data_sources(source_id),
    PRIMARY KEY (facility_id, reference_year)
);

-- Population, socioeconomic, outcomes (plan §74-76) ---------------------------

CREATE TABLE population_indicators (
    psgc_code         CHAR(10) NOT NULL REFERENCES municipalities(psgc_code),
    reference_year    SMALLINT NOT NULL,
    population_total  INTEGER CHECK (population_total >= 0),
    male_population   INTEGER CHECK (male_population >= 0),
    female_population INTEGER CHECK (female_population >= 0),
    age_0_4           INTEGER CHECK (age_0_4 >= 0),
    age_5_14          INTEGER CHECK (age_5_14 >= 0),
    age_15_64         INTEGER CHECK (age_15_64 >= 0),
    age_65_plus       INTEGER CHECK (age_65_plus >= 0),
    urban_rural       TEXT,
    source_id         TEXT NOT NULL REFERENCES data_sources(source_id),
    PRIMARY KEY (psgc_code, reference_year)
);

-- Survey indicators keep the level they were estimated at (plan §20, §24):
-- a province-level FIES value is stored against the province PSGC, not copied
-- to every municipality.
CREATE TABLE socioeconomic_indicators (
    psgc_code         CHAR(10) NOT NULL,
    geographic_level  TEXT NOT NULL CHECK (geographic_level IN ('region', 'province', 'huc', 'municipality')),
    indicator         TEXT NOT NULL,
    value             NUMERIC,
    standard_error    NUMERIC,
    is_modeled        BOOLEAN NOT NULL DEFAULT FALSE,
    reference_period  TEXT NOT NULL,
    source_id         TEXT NOT NULL REFERENCES data_sources(source_id),
    PRIMARY KEY (psgc_code, indicator, reference_period)
);

CREATE TABLE health_indicators (
    psgc_code         CHAR(10) NOT NULL REFERENCES municipalities(psgc_code),
    indicator         TEXT NOT NULL,
    value             NUMERIC,
    numerator         NUMERIC,
    denominator       NUMERIC,
    reference_year    SMALLINT NOT NULL,
    source_id         TEXT NOT NULL REFERENCES data_sources(source_id),
    PRIMARY KEY (psgc_code, indicator, reference_year)
);

-- Scores (plan §77, §137-138) -------------------------------------------------

CREATE TABLE score_runs (
    run_id           TEXT PRIMARY KEY,
    model_version    TEXT NOT NULL,
    feature_version  TEXT NOT NULL,
    data_version     TEXT NOT NULL,
    git_commit       TEXT NOT NULL,
    generated_at     TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE municipality_scores (
    run_id                 TEXT NOT NULL REFERENCES score_runs(run_id),
    psgc_code              CHAR(10) NOT NULL REFERENCES municipalities(psgc_code),
    need_score             NUMERIC CHECK (need_score BETWEEN 0 AND 100),
    capacity_score         NUMERIC CHECK (capacity_score BETWEEN 0 AND 100),
    access_score           NUMERIC CHECK (access_score BETWEEN 0 AND 100),
    supply_adequacy_score  NUMERIC CHECK (supply_adequacy_score BETWEEN 0 AND 100),
    mismatch_score         NUMERIC CHECK (mismatch_score BETWEEN 0 AND 100),
    resilience_score       NUMERIC CHECK (resilience_score BETWEEN 0 AND 100),
    data_quality_score     NUMERIC CHECK (data_quality_score BETWEEN 0 AND 100),
    confidence_score       NUMERIC CHECK (confidence_score BETWEEN 0 AND 100),
    rank_mean              NUMERIC,
    rank_std               NUMERIC,
    contributions          JSONB,
    PRIMARY KEY (run_id, psgc_code)
);
