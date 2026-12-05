CREATE OR REPLACE PROCEDURE category_price_change (category_to_change varchar(50), price_change_percent numeric)
LANGUAGE plpgsql AS 
$$
BEGIN 
    UPDATE products
    SET price = ROUND((price * (1 + price_change_percent / 100.0)) :: numeric, 2), 
        modify_timestamp = to_char(now(), 'YYYY-MM-DD HH24:MI:SS')
    WHERE category_id = (SELECT c.category_id FROM categories c WHERE c.category_name = category_to_change); 
END;
$$;


CALL category_price_change('Fruits', 0);

SELECT
    *
FROM
    products p
WHERE
    p.category_id IN (
        SELECT
            c.category_id
        FROM
            categories c
        WHERE
            c.category_name = 'Fruits');