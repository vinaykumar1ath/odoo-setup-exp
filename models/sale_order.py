from odoo import models, fields
import logging
_logger = logging.getLogger(__name__)

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    x_dimensions = fields.Text(string="Dimensions")