CREATE DATABASE luxury_housing_db;
USE luxury_housing_db;
DESCRIBE luxury_housing;

SELECT COUNT(*) AS null_count;
SELECT 
  SUM(CASE WHEN Property_ID IS NULL THEN 1 ELSE 0 END) AS Property_ID_nulls,
  SUM(CASE WHEN Ticket_Price_Cr IS NULL THEN 1 ELSE 0 END) AS Ticket_Price_Cr_nulls,
  SUM(CASE WHEN Unit_Size_Sqft IS NULL THEN 1 ELSE 0 END) AS Unit_Size_Sqft_nulls,
  SUM(CASE WHEN Buyer_Type IS NULL THEN 1 ELSE 0 END) AS Buyer_Type_nulls,
  SUM(CASE WHEN Micro_Market IS NULL THEN 1 ELSE 0 END) AS Micro_Market_nulls
FROM luxury_housing;

-- Step 1: Add validation flag
ALTER TABLE luxury_housing ADD COLUMN Is_Validated BOOLEAN DEFAULT FALSE;

-- Step 2: Flag rows that are clean
UPDATE luxury_housing
SET Is_Validated = TRUE
WHERE Ticket_Price_Cr IS NOT NULL AND Unit_Size_Sqft IS NOT NULL;

-- Step 3 (Optional): Create issue table for audit
CREATE TABLE luxury_housing_issues AS
SELECT *
FROM luxury_housing
WHERE Ticket_Price_Cr IS NULL OR Unit_Size_Sqft IS NULL;

-- Step 4 (Optional): Create validated view for dashboard
CREATE VIEW vw_validated_housing AS
SELECT *
FROM luxury_housing
WHERE Is_Validated = TRUE;

SELECT COUNT(*) AS total_validated_rows
FROM vw_validated_housing;

SHOW TABLES;
