from odoo.api import SUPERUSER_ID

def jwns_post_init_hook(env):
    """Post-init hook (new-style, Odoo 16+)"""

    # Enable quotation templates (correct way)
    settings = env['res.config.settings'].create({
        'group_sale_order_template': True,
    })
    settings.execute()

    # Enable PDF Quote Builder
    env['ir.config_parameter'].sudo().set_param('sale.pdf_quote_builder', 'true')