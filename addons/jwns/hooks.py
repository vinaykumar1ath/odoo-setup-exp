from odoo.api import SUPERUSER_ID

def jwns_post_init_hook(env):
    """Post-init hook (new-style, Odoo 16+)"""

    # Enable quotation templates
    settings = env['res.config.settings'].create({
        'group_sale_order_template': True,
    })
    settings.execute()

    # Enable PDF Quote Builder
    env['ir.config_parameter'].sudo().set_param(
        'sale.pdf_quote_builder', 'true'
    )

    # Set default quotation template
    template = env.ref('jwns.jwns_sale_order_template', raise_if_not_found=False)
    if template:
        env['ir.config_parameter'].sudo().set_param(
            'sale.default_sale_order_template_id',
            template.id
        )

    Lang = env['res.lang'].sudo()

    # Activate English (India)
    lang_en_in = Lang.search([('code', '=', 'en_IN')], limit=1)
    if lang_en_in:
        lang_en_in.active = True
    else:
        # Install if not present
        lang_en_in = env['base.language.install'].create({
            'lang': 'en_IN'
        })
        lang_en_in.lang_install()

        lang_en_in = Lang.search([('code', '=', 'en_IN')], limit=1)

    # Set as default language
    env['ir.config_parameter'].sudo().set_param(
        'res.lang', 'en_IN'
    )

    # Update all users
    users = env['res.users'].sudo().search([])
    users.write({'lang': 'en_IN'})

    # Update all partners (important for documents)
    partners = env['res.partner'].sudo().search([])
    partners.write({'lang': 'en_IN'})

    # Deactivate all other languages
    #other_langs = Lang.search([('code', '!=', 'en_IN')])
    #other_langs.write({'active': False})