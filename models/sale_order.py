from odoo import models, fields
import logging
_logger = logging.getLogger(__name__)

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    x_length = fields.Text(string="Length")
    x_width = fields.Text(string="Width")
    x_thickness = fields.Text(string="Thickness")