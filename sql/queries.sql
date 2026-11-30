
-- QUERY 1: Display all business records
SELECT *
FROM business_waste;


-- QUERY 2: Count total business records
SELECT COUNT(*) AS total_records
FROM business_waste;


-- QUERY 3: Find total leftover material
SELECT SUM(leftover_quantity) AS total_leftover_kg
FROM business_waste;


-- QUERY 4: Find material-wise leftover quantities
SELECT
    material,
    SUM(leftover_quantity) AS total_quantity
FROM business_waste
GROUP BY material
ORDER BY total_quantity DESC;


-- QUERY 5: Find the highest estimated material value
SELECT
    material,
    SUM(estimated_value_inr) AS total_value
FROM business_waste
GROUP BY material
ORDER BY total_value DESC;

-- QUERY 6: Find reusable materials being thrown away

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

-- QUERY 7: Create a table for businesses
-- that need reusable materials

CREATE TABLE IF NOT EXISTS material_demand (
    demand_id INTEGER PRIMARY KEY,
    business_name TEXT,
    business_type TEXT,
    material_needed TEXT,
    required_quantity INTEGER,
    unit TEXT
);

-- QUERY 8: Match leftover materials with business demand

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
    ON LOWER(TRIM(w.material)) = LOWER(TRIM(d.material_needed))
    AND LOWER(TRIM(w.unit)) = LOWER(TRIM(d.unit))

WHERE w.reuse_potential = 'Yes'
AND w.disposal_method = 'Thrown away'

ORDER BY w.material;
