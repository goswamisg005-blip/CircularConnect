
-- ==========================================
-- CIRCULARCONNECT
-- SQL DATA ANALYSIS AND MATERIAL MATCHING
-- ==========================================


-- QUERY 1: Display all business records

SELECT *
FROM business_waste;


-- QUERY 2: Count total business records

SELECT COUNT(*) AS total_records
FROM business_waste;


-- QUERY 3: Calculate total leftover material

SELECT
    SUM(leftover_quantity) AS total_leftover_quantity
FROM business_waste;


-- QUERY 4: Calculate material-wise leftover quantities

SELECT
    material,
    SUM(leftover_quantity) AS total_quantity
FROM business_waste
GROUP BY material
ORDER BY total_quantity DESC;


-- QUERY 5: Calculate material-wise estimated value

SELECT
    material,
    SUM(estimated_value_inr) AS total_estimated_value
FROM business_waste
GROUP BY material
ORDER BY total_estimated_value DESC;


-- QUERY 6: Identify reusable materials being discarded

SELECT
    business_name,
    business_type,
    material,
    leftover_quantity,
    unit,
    disposal_method
FROM business_waste
WHERE reuse_potential = 'Yes'
AND disposal_method = 'Thrown away';


-- QUERY 7: Create material demand table

CREATE TABLE IF NOT EXISTS material_demand (
    demand_id INTEGER PRIMARY KEY,
    business_name TEXT,
    business_type TEXT,
    material_needed TEXT,
    required_quantity INTEGER,
    unit TEXT
);


-- QUERY 8: Match available leftover materials
-- with the material requirements of other businesses

SELECT
    w.business_name AS supplier,
    w.material AS material_available,
    w.leftover_quantity AS available_quantity,
    d.business_name AS potential_receiver,
    d.required_quantity AS required_quantity,

    CASE
        WHEN w.leftover_quantity >= d.required_quantity
        THEN 'Full quantity available'
        ELSE 'Partial quantity available'
    END AS match_status

FROM business_waste w

JOIN material_demand d
    ON LOWER(TRIM(w.material)) =
       LOWER(TRIM(d.material_needed))
    AND LOWER(TRIM(w.unit)) =
        LOWER(TRIM(d.unit))

WHERE w.reuse_potential = 'Yes'
AND w.disposal_method = 'Thrown away'

ORDER BY w.material;
