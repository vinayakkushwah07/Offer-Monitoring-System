import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

OFFERS_YAML = BASE_DIR / "offer_configs" / "offers.yaml"
OUTPUT_DIR = BASE_DIR / "models" / "offer_monitoring"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(OFFERS_YAML, "r") as f:
    offers = yaml.safe_load(f)

if not isinstance(offers, dict):
    raise ValueError("offers.yaml must be a mapping of offer_key -> offer_config")

for offer_key, offer_config in offers.items():
    offer_id = offer_config["offer_id"]

    sql_model = f"""
MODEL (
  name offer_monitoring.{offer_id},
  kind INCREMENTAL_BY_TIME_RANGE(
  time_column evaluation_date,
  ),
  grain (customer_id, evaluation_date),
  cron '@daily'
);

JINJA_QUERY_BEGIN;

{{% set offers = get_yaml_data('./offer_configs/offers.yaml') %}}
{{% set config = offers['{offer_key}'] %}}

{{{{ build_offer_model(offers) }}}}
JINJA_END;
""".strip()

    model_path = OUTPUT_DIR / f"{offer_id}.sql"

    with open(model_path, "w") as f:
        f.write(sql_model)

    print(f"Generated SQL model: {model_path}")
