CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS assets (
 id uuid PRIMARY KEY,
 asset_key text UNIQUE NOT NULL,
 name text NOT NULL,
 asset_type text NOT NULL,
 geometry geometry(Geometry,4326) NOT NULL,
 metadata jsonb NOT NULL DEFAULT '{}',
 created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS assets_geometry_gix ON assets USING GIST (geometry);

CREATE TABLE IF NOT EXISTS observations (
 id uuid PRIMARY KEY,
 asset_id uuid NOT NULL REFERENCES assets(id) ON DELETE CASCADE,
 observed_at timestamptz NOT NULL,
 source text NOT NULL,
 item_id text,
 cloud_cover double precision,
 quality double precision NOT NULL DEFAULT 1,
 metadata jsonb NOT NULL DEFAULT '{}'
);
CREATE INDEX IF NOT EXISTS observations_asset_time_idx ON observations(asset_id, observed_at);

CREATE TABLE IF NOT EXISTS evidence (
 id uuid PRIMARY KEY,
 subject_id uuid NOT NULL,
 source text NOT NULL,
 observed_at timestamptz NOT NULL,
 locator text NOT NULL,
 description text NOT NULL,
 confidence double precision NOT NULL,
 geometry geometry(Geometry,4326),
 metadata jsonb NOT NULL DEFAULT '{}'
);
CREATE INDEX IF NOT EXISTS evidence_subject_idx ON evidence(subject_id, observed_at);
