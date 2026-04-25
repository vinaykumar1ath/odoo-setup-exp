{
    'name': 'JAIN WIRE NETTING STORES customizations',
    'version': '1.1.1',
    'license': 'Other proprietary',
    'depends': ['crm', 'sale_management', 'account', 'sale_pdf_quote_builder', 'base_automation', 'mail_gateway_whatsapp'],
    'author': 'Vinay',
    'category': 'JWNS',
    'description': 'Adds customizations related to JWNS',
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
            'jwns/assets/jwns_quotation_withimage.pdf',
        ],
    },
    'external_dependencies': {
        'python': ['pypdf', 'pikepdf', 'reportlab'],
    }
}
