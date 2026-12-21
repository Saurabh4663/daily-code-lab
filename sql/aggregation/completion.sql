-- Include shops with zero orders. Count an order only after delivery.
SELECT s.name,
       COUNT(o.id) AS attempts,
       SUM(CASE WHEN o.status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
       ROUND(100.0 * SUM(CASE WHEN o.status = 'delivered' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(o.id), 0), 1) AS completion_pct
FROM shops AS s
LEFT JOIN orders AS o ON o.shop_id = s.id
GROUP BY s.id, s.name
ORDER BY s.id;
