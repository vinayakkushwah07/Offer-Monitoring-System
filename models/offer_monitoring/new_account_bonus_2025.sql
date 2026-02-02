MODEL (
  name offer_monitoring.new_account_bonus_2025,
  kind INCREMENTAL_BY_TIME_RANGE (
    time_column evaluation_date
  ),
  grain (customer_id, evaluation_date),
  cron '@daily',
);


JINJA_QUERY_BEGIN;
{% set offers = get_yaml_data('./offer_configs/offers.yaml') %}
{% set config  = offers['offer_config'] %}

 
{{ build_offer_model(offers) }}




JINJA_END;