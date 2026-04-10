from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    full_address = fields.Text(
        compute="_compute_full_address",
        store=False
    )

    def _compute_full_address(self):
        for partner in self:
            parts = [
                partner.street,
                partner.street2,
                f"{partner.city or ''} {partner.zip or ''}".strip(),
                partner.state_id.name if partner.state_id else '',
                partner.country_id.name if partner.country_id else '',
            ]
            partner.full_address = "\n".join(filter(None, parts))