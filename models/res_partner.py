from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    full_address = fields.Text(
        compute="_compute_full_address",
        store=False
    )

    def _compute_full_address(self):
        for partner in self:
            partner.full_address = partner._display_address()