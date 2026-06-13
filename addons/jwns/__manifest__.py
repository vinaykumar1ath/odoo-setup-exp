{
    'name': 'JAIN WIRE NETTING STORES',
    'version': '0.2.14',
    'license': 'Other proprietary',
    'depends': ['crm', 'sale_management', 'account', 'sale_pdf_quote_builder'],
    'author': 'vincrm',
    'category': 'JWNS',
    'description': 'Odoo addon for JAIN WIRE NETTING STORES, extending capabilities in product description, creating sale order,  quotation templating and adding crm capabilities',
    'installable': True,
    'application': False,
    'post_init_hook': 'jwns_post_init_hook',
    'data': [
        'views/sale_order_editable_name.xml',
        'views/sale_order_views.xml',
        'views/product_template_views.xml',
        'views/sale_order_tnc_views.xml',
        'data/sales_journal.xml',
        'data/quotation_template.xml',
        'data/jwns_quotation_pdf_fields.xml',
        'data/jwns_quotation.xml',
        'data/sale_order_sequence.xml',
        'jwns_quotation_withimage/sale_order_views.xml',
    ],
    'assets': {
        'web.assets_common': [
            'jwns/assets/jwns_quotation.pdf',
        ],
    },
    'external_dependencies': {
        'python': ['pypdf', 'pikepdf'],
    }
}
