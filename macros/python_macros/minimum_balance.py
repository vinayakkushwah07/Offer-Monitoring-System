from datetime import date
from sqlmesh import macro

def minimum_balance_rule(rule_id, offer_id, params, offer_start, offer_end, end_date_val):
    query = f""" SELECT 
    e.customer_id,
    e.offer_id,
    {f" '{rule_id}'" }as rule_id,
    e.enrollment_date,
    {end_date_val} AS evaluation_date,
    MIN(b.balance) AS measured_value,
    CASE 
    WHEN MIN(b.balance) {params['operator']} {params['threshold']} THEN TRUE ELSE FALSE
    END  AS meets_condition
    FROM offer_enrollments e
    JOIN daily_balances b
    ON  e.customer_id = b.customer_id
    AND b.balance_date BETWEEN e.enrollment_date
    AND e.enrollment_date + {params['monitoring_period_days']} AND b.account_type IN ({", ".join(f"'{item.upper()}'" for item in params['account_types'])})
    WHERE e.offer_id = '{offer_id}'
    AND e.enrollment_date ::DATE  >= '{offer_start}'  AND e.enrollment_date::DATE  <= '{offer_end}'  AND e.enrollment_date + {params['monitoring_period_days'] } <= {end_date_val}
    GROUP BY e.customer_id,e.offer_id,e.enrollment_date
     """
    return query


