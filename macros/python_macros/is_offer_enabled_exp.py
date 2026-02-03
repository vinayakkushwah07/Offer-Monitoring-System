def is_offer_enabled(rule_id, offer_id, params, offer_start, offer_end, end_date_val):
    query = f"""
Select 
    e.customer_id,
    e.offer_id,
    {f" '{rule_id}'"} as rule_id,
    e.enrollment_date,
    {end_date_val} AS evaluation_date,
    CASE WHEN of.offer_is_enabled
      IN({", ".join(f"'{item}'" for item in params['is_enabled'] )})THEN 1 ELSE 0 END AS measured_value,
    CASE 
        WHEN of.offer_is_enabled IN({", ".join(f"'{item}'" for item in params['is_enabled'])} )THEN TRUE ELSE FALSE
    END  AS meets_condition
    from 
        offers of 
    Join 
        offer_enrollments e
    ON e.offer_id  =  of.offer_id
    AND of.created_at <= e.enrollment_date
    Where 
        of.offer_is_enabled IN({", ".join(f"'{item}'" for item in params['is_enabled'])} )
    AND of.created_at <= e.enrollment_date

"""
    return query
