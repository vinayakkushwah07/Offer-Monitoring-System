MODEL (
  name offer_monitoring.new_account_bonus_2025_A,
  kind INCREMENTAL_BY_TIME_RANGE(
  time_column evaluation_date,
  ),
  grain (customer_id, evaluation_date),
  cron '@daily'
);

@build_offer_model(@end_date)