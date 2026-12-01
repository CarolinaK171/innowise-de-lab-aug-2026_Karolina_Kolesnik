CREATE TEMP TABLE temp_employees AS
SELECT
    e.*
FROM
    employees e
WHERE
    NOT EXISTS (
        SELECT
            1
        FROM
            sales s
        WHERE
            s.employee_id = e.employee_id);

SELECT * 
FROM temp_employees;


DELETE FROM employees e
WHERE e.employee_id IN (
        SELECT
            te.employee_id
        FROM
            temp_employees te);

SELECT
    *
FROM
    employees e
WHERE
    e.employee_id IN (
        SELECT
            te.employee_id
        FROM
            temp_employees te);


INSERT INTO employees
SELECT
    *
FROM
    temp_employees;


DROP TABLE temp_employees;

