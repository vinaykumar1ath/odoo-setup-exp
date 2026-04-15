from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    full_address = fields.Text(
        compute="_compute_full_address",
        store=False
    )

    def _compute_full_address(self):
        for partner in self:
            street_line = ", ".join(filter(None, [partner.street, partner.street2])).strip()

            city_zip = " - ".join(filter(None, [
                partner.city,
                partner.zip
            ])).strip()

            state_country = ", ".join(filter(None, [
                partner.state_id.name if partner.state_id else None,
                partner.country_id.name if partner.country_id else None
            ])).strip()

            partner.full_address = "\n".join(
                filter(None, [street_line, city_zip, state_country])
            )