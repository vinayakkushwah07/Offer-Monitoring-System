-- {% macro 
--     is_offer_enabled((rule_id, offer_id, offer_start, offer_end ))
-- %}

-- Select 
--     e.customer_id,
--     e.offer_id,
--     '{{rule_id}}' as rule_id,
--     e.enrollment_date,
--     @end_date AS evaluation_date,

--     of.is_active AS measured_value,
--     CASE 
--         WHEN of.is_active = 'True' THEN TRUE ELSE FALSE
--     END  AS meets_condition
-- from 
--     offers of 
-- Join 
--     offer_enrollments e
--     ON e.offer_id  =  of.offer_id
--     AND of.created_at <= e.enrollment_date
-- Where 
--     of.is_active = 'True'
--     AND of.created_at <= e.enrollment_date

-- {% endmacro %}

   