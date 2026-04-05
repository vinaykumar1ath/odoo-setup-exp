from odoo import models, fields

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    x_length = fields.Text(string="Length")
    x_width = fields.Text(string="Width")
    x_thickness = fields.Text(string="Thickness")
    x_dimension = fields.Text(string="Dimension")

    # ✅ Product dropdown
    product_tmpl_id = fields.Many2one('product.template', string="Product")