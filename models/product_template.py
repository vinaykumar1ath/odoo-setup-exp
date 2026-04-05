from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    x_keywords = fields.Text(string="Keywords")