{% macro 
    is_offer_enabled(rule_id, offer_id, offer_start, offer_end  , parameters)
%}

Select 
    e.customer_id,
    e.offer_id,
    '{{rule_id}}' as rule_id,
    e.enrollment_date,
    @end_date AS evaluation_date,

    CASE WHEN of.offer_is_enabled IN(  
        {% for value in parameters.is_enabled %}
            '{{value}}'
            {% if not loop.last %},{% endif %}
            {% endfor %})
        THEN 1 ELSE 0 END AS measured_value,
    CASE 
        WHEN of.offer_is_enabled IN({% for value in parameters.is_enabled %}
            '{{value}}'
            {% if not loop.last %},{% endif %}
            {% endfor %}) 
            THEN TRUE ELSE FALSE
    END  AS meets_condition
from 
    offers of 
Join 
    offer_enrollments e
    ON e.offer_id  =  of.offer_id
    AND of.created_at <= e.enrollment_date
Where 
    of.offer_is_enabled  IN(
        {% for value in parameters.is_enabled %}
            '{{value}}'
            {% if not loop.last %},{% endif %}
            {% endfor %}) 
    AND of.created_at <= e.enrollment_date

{% endmacro %}

   