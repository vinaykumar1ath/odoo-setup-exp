{
    'name': 'Custom Dimension Fields',
    'version': '1.0.8',
    'depends': ['crm', 'sale'],
    'author': 'Vinay',
    'category': 'JWC addon',
    'description': 'Adds dimension fields to CRM Lead and Sale Order',
    'data': [
        'views/crm_lead_views.xml',
        'views/sale_order_views.xml',
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': False,
}