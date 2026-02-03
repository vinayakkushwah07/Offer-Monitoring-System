
from macros.python_macros.minimum_balance import minimum_balance_rule
from macros.python_macros.debit_card_rule_exp import debit_card_rule
from macros.python_macros.is_offer_enabled_exp import is_offer_enabled


def render_rules(rule, offer_id, offer_start, offer_end , end_date_val) :
    if rule['rule_type'] == 'MinimumBalanceMonitoring':
        return  minimum_balance_rule(rule['rule_id'], offer_id, rule['rule_parameters'], offer_start, offer_end, end_date_val) 
    elif rule['rule_type'] == 'NumberOfTransactionsMonitoring': 
        return debit_card_rule(rule['rule_id'], offer_id, rule['rule_parameters'], offer_start, offer_end, end_date_val )
    # elif rule['rule_type'] == 'BalanceIncreaseMonitoring': 
    #     balance_increase_rule(rule['rule_id'], offer_id, rule['rule_parameters'], offer_start, offer_end, end_date_val)     
    elif rule['rule_type'] == 'checksIfOfferIsStillEnabled': 
        return is_offer_enabled(rule['rule_id'], offer_id, rule['rule_parameters'], offer_start, offer_end, end_date_val )
