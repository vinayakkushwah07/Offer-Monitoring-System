def build_qualification_expr(node):
    if node['operator'] :
        parts=[]
        for condition in node['conditions']:
            parts.append(f""" {condition['rule_id']}_met = 'TRUE' """)

        result = f"{ node['operator']} ".join(map(str, parts))
        return result
        

