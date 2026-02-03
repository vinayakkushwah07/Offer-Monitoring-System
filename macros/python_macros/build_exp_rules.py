from sqlmesh.core.macros import macro
import yaml


from macros.python_macros.build_qualific_exp import build_qualification_expr
from macros.python_macros.define_render_rule import render_rules




    
@macro()
def build_offer_model(evaluator, end_date_val):
    full_path = './offer_configs/offers.yaml'
    with open(full_path, 'r') as f:
        config = yaml.safe_load(f)


    offer_config = config["offer_config"]

    offer_id = offer_config["offer_id"]
    offer_start = offer_config["offer_start_date"]
    offer_end = offer_config["offer_end_date"]
    monitoring_end_date = offer_config["monitoring_end_date"]
    rules = offer_config["monitoring_rules"]
    qualification = offer_config["qualification_condition"]
    reward = offer_config["reward"]

    cte_blocks = []
    for rule in rules:
        rule_cte = f"""
        {rule['rule_id']}_results AS (
        {render_rules(rule, offer_id, offer_start, offer_end, end_date_val)}
        )
        """
        cte_blocks.append(rule_cte)

    all_rules_union = []

    for rule in rules:
        all_rules_union.append(f"""
        SELECT
            customer_id,
            offer_id,
            rule_id,
            enrollment_date,
            CAST(evaluation_date AS DATE) AS evaluation_date,
            measured_value,
            meets_condition
        FROM {rule['rule_id']}_results
        """)

    all_rules_cte = f"""
    all_rules AS (
        {" UNION ALL ".join(all_rules_union)}
    )
    """

    pivot_columns = []

    for rule in rules:
        pivot_columns.append(f"""
        BOOL_OR(
            CASE WHEN rule_id = '{rule['rule_id']}'
            THEN meets_condition::BOOLEAN END
        ) AS {rule['rule_id']}_met
        """)

        pivot_columns.append(f"""
        MAX(
            CASE WHEN rule_id = '{rule['rule_id']}'
            THEN measured_value::NUMERIC END
        ) AS {rule['rule_id']}_value
        """)

    pivoted_cte = f"""
    pivoted AS (
        SELECT
            customer_id,
            offer_id,
            enrollment_date,
            MAX(evaluation_date) AS evaluation_date,
            {",".join(pivot_columns)}
        FROM all_rules
        GROUP BY customer_id, offer_id, enrollment_date
    )
    """

    final_columns = []

    for rule in rules:
        final_columns.append(f"{rule['rule_id']}_met")
        final_columns.append(f"{rule['rule_id']}_value")

    final_sql = f"""
    WITH
    {",".join(cte_blocks)},
    {all_rules_cte},
    {pivoted_cte}

    SELECT
        customer_id,
        offer_id,
        enrollment_date,
        evaluation_date,
        {",".join(final_columns)},
        {build_qualification_expr(qualification) }AS is_qualified,
        CASE
            WHEN {build_qualification_expr(qualification)}
            THEN {reward['amount']}
            ELSE 0
        END AS payout_amount,
        '{reward['type']}' AS reward_type
    FROM pivoted
    """

    return final_sql

