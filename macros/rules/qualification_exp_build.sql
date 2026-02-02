{% macro build_qualification_expr(node) %}
    {% if node.operator is defined %}
        {% set parts = [] %}
        {% for condition in node.conditions %}
            {% do parts.append(condition.rule_id ~ '_met = TRUE') %}
        {% endfor %}

        ({{ parts | join(' ' ~ node.operator ~ ' ') }})

    {% endif %}
{% endmacro %}