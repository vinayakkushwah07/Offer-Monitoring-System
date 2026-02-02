{% macro 
    debit_card_rule(rule_id, offer_id,params, offer_start, offer_end ) 
%}

{% set transaction_codes = params.transaction_codes %}
{% set operator = params.operator %}
{% set threshold = params.threshold %}
{% set monitoring_days = params.monitoring_period_days %}


SELECT 
    e.customer_id,
    e.offer_id,
    '{{rule_id}}' as rule_id,
    e.enrollment_date,
    @end_date AS evaluation_date,

    COUNT(tr.transaction_id) AS measured_value,
    CASE 
        WHEN  COUNT(tr.transaction_id) {{operator}} {{threshold}} THEN TRUE ELSE FALSE
    END  AS meets_condition
from 
    transactions tr 
Join 
    offer_enrollments e
ON e.customer_id = tr.customer_id
AND tr.created_at BETWEEN e.enrollment_date
AND e.enrollment_date + {{monitoring_days}} 

AND tr.transaction_codes IN(
    {% for code in transaction_codes %}
        '{{code}}'
        {% if not loop.last %},{% endif %}
        {% endfor %}
)
WHERE
     e.enrollment_date >='{{offer_start}}'
    AND e.enrollment_date <= '{{offer_end}}'
    AND tr.transaction_codes = 'DEBIT_POS'
    AND e.enrollment_date + {{monitoring_days}}  <= @end_date  
    -- here iam filetering the enrollmrnt date + monitoring_period_days <= end date of offer 
GROUP BY 
    e.customer_id ,
     e.customer_id, 
    e.offer_id, 
    e.enrollment_date
HAVING
    COUNT(tr.transaction_id) {{operator}} {{threshold}}  

{% endmacro %}   


