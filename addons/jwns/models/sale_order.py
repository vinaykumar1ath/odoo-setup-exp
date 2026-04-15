from odoo import models, fields, api
from odoo.exceptions import UserError
import logging
_logger = logging.getLogger(__name__)

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    jwns_variety = fields.Char(string="Variety")
    jwns_dimensions = fields.Char(string="Dimensions")
    jwns_full_product_name = fields.Text(
        compute="_compute_full_product_name",
        store=False
    )

    # Compute Dynamic product name using Variety and Dimensions
    def _compute_full_product_name(self):
        for line in self:
            parts = [
                line.product_id.display_name if line.product_id else '',
                line.jwns_variety,
                line.jwns_dimensions,
            ]

            line.jwns_full_product_name = " ".join(filter(None, parts)).strip()

    # Raise error if SaleOrder is locked while editing UnitPrice
    def write(self, vals):
        for line in self:
            if line.order_id.jwns_lock_price and 'price_unit' in vals:
                raise UserError("Price is locked, Unlock before editing")
        return super().write(vals)

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    jwns_lock_price = fields.Boolean(string="Lock Price")

    # Raise error if SaleOrder is not locked while confirming SaleOrder
    def action_confirm(self):
        for order in self:
            if not order.jwns_lock_price:
                raise UserError("Please lock the price before confirming the order")
        return super().action_confirm()

    first_order_line_id = fields.Many2one(
        'sale.order.line', compute='_compute_first_second_third_lines', store=True
    )
    second_order_line_id = fields.Many2one(
        'sale.order.line', compute='_compute_first_second_third_lines', store=True
    )
    third_order_line_id = fields.Many2one(
        'sale.order.line', compute='_compute_first_second_third_lines', store=True
    )

    @api.depends('order_line')
    def _compute_first_second_third_lines(self):
        for order in self:
            # Use slicing [:1], [1:2], [2:3] to avoid IndexError
            order.first_order_line_id = order.order_line[:1]
            order.second_order_line_id = order.order_line[1:2]
            order.third_order_line_id = order.order_line[2:3]