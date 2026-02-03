def debit_card_rule(rule_id, offer_id, params, offer_start, offer_end, end_date_val):
    transaction_codes = params['transaction_codes']
    operator = params['operator'] 
    threshold = params['threshold'] 
    monitoring_days = params['monitoring_period_days'] 

    final_result =  f"""
    SELECT 
    e.customer_id,
    e.offer_id,
    {f"'{rule_id}'"} as rule_id,
    e.enrollment_date,
    { end_date_val } AS evaluation_date,

    COUNT(tr.transaction_id) AS measured_value,
    CASE 
        WHEN  COUNT(tr.transaction_id) {operator} {threshold} THEN TRUE ELSE FALSE
    END  AS meets_condition
from 
    transactions tr 
Join 
    offer_enrollments e
ON e.customer_id = tr.customer_id
AND tr.created_at BETWEEN e.enrollment_date
AND e.enrollment_date + {monitoring_days} 
AND tr.transaction_codes IN({", ".join(f"'{item.upper()}'" for item in transaction_codes)})
WHERE
     e.enrollment_date >={f"'{offer_start}'"}
    AND e.enrollment_date <= {f"'{offer_end}'"}
    AND tr.transaction_codes = 'DEBIT_POS'
    AND e.enrollment_date::DATE + {monitoring_days}   <= { end_date_val }  
    -- here iam filetering the enrollmrnt date + monitoring_period_days <= end date of offer 
GROUP BY 
    e.customer_id ,
     e.customer_id, 
    e.offer_id, 
    e.enrollment_date
HAVING
    COUNT(tr.transaction_id) {operator} {threshold} 


"""
    return final_result


