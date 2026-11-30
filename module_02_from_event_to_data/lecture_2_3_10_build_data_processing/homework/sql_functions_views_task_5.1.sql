CREATE OR REPLACE FUNCTION AvgSalesPerEmployee (employee_id_avg_sales int)
    RETURNS numeric
    AS $$
BEGIN
    RETURN (
        SELECT
            avg(s.total_price)
        FROM
            sales s
        WHERE
            s.employee_id = employee_id_avg_sales);
END;
$$
LANGUAGE plpgsql;


-- Выведем в качестве примера список всех сотрудников и значение средней суммы продаж каждого сотрудника в порядке убывания средней суммы продаж
SELECT
    e.employee_id, 
    COALESCE(AvgSalesPerEmployee(e.employee_id), 0) AS average_sale_by_employee
FROM employees e
ORDER BY average_sale_by_employee DESC;