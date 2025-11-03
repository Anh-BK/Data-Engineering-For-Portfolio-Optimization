CREATE DATABASE stockdb;

CREATE SCHEMA IF NOT EXISTS stockmarket;

CREATE TABLE IF NOT EXISTS stock_price (
  fund_id INT NOT NULL,
  timestamp BIGINT,
  price FLOAT,
  date DATE
);

CREATE TABLE IF NOT EXISTS fund (
    id SERIAL PRIMARY KEY,
    name TEXT,
    long_name TEXT,
    yahoo VARCHAR(225),
    portf TEXT,
    exp_ret FLOAT
);

INSERT INTO fund (id, name, long_name, yahoo, portf, exp_ret) VALUES
(1, 'SEB Hybrid', 'SEB Hybrid Capital Bond Fund R-EUR', '0P0001QM99.F', 'HYBRID', 0.078),
(2, 'T-Bills', 'Lazard Euro Short Term Money Market', '0P0000XBX1.F', NULL, 0.04),
(3, 'Corps', 'Invesco Euro Corporate Bond A EUR', '0P00005Z2A.F', NULL, 0.044),
(4, 'High Yield', 'SEB Global High Yield EUR', '0P0001CDNC.F', 'HYLDR HOLD', 0.064),
(5, 'Equity', 'SEB Europe Exposure Fund IC EUR', '0P000157DY.F', NULL, 0.10),
(6, 'Climate Focus', 'SEB Climate Focus High Yield Fund', '0P0000ZW1Z.F', 'EURHYL HOLD', 0.068),
(7, 'Asset Selection', 'SEB Asset Selection UC EUR', '0P0001CBFM.F', NULL, 0.08);
