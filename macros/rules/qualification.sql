{% 
    macro build_offer_model(config)
%}

{% set offer_config = config.offer_config %}


{% set offer_id = offer_config.offer_id %}
{% set offer_start = offer_config.offer_start_date %}
{% set offer_end = offer_config.offer_end_date %}
{% set monitoring_end_date = offer_config.monitoring_end_date %}
{% set rules = offer_config.monitoring_rules %}
{% set qualification = offer_config.qualification_condition %}
{% set reward = offer_config.reward %}


WITH

{% for rule in rules %}
    {{rule.rule_id}}_results AS (  
        {{render_rule(rule, offer_id, offer_start, offer_end) }}
    )
    {% if not loop.last %},{% endif %}
{% endfor %}
,

all_rules AS (
    {% for rule in rules %}
        SELECT
            customer_id,
            offer_id,
            rule_id,
            enrollment_date,
            CAST(evaluation_date AS DATE),
            measured_value,
            meets_condition
        FROM {{ rule.rule_id }}_results

        {% if not loop.last %}UNION ALL{% endif %}

    {% endfor %}
),
pivoted AS (
    SELECT
        customer_id,
        offer_id,
        enrollment_date,
        MAX(evaluation_date::DATE) AS evaluation_date,
        {% for rule in rules %}
            BOOL_OR(CASE WHEN rule_id = '{{ rule.rule_id }}' THEN meets_condition::BOOLEAN END)
                AS {{ rule.rule_id }}_met,
            MAX(CASE WHEN rule_id = '{{ rule.rule_id }}' THEN measured_value ::NUMERIC END) 
                AS {{ rule.rule_id }}_value
                {% if not loop.last %},{% endif %}
        {% endfor %}
    FROM all_rules
    GROUP BY customer_id, offer_id, enrollment_date
)


SELECT
    customer_id,
    offer_id,
    enrollment_date,
    evaluation_date,
    {% for rule in rules %}
        {{ rule.rule_id }}_met,
        {{ rule.rule_id }}_value,
    {% endfor %}

    {{ build_qualification_expr(qualification) }} AS is_qualified,

    CASE WHEN {{ build_qualification_expr(qualification) }} THEN {{ reward.amount }} ELSE 0 END AS payout_amount,
    '{{ reward.type }}' AS reward_type
    FROM pivoted
    
{% endmacro %}


