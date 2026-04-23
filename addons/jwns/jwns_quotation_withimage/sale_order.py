from odoo import models, fields
from odoo import http
from odoo.http import request


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_print_jwns_quotation_withimage(self):
        self.ensure_one()

        # 🔹 Return PDF to browser (NO report engine)
        return {
            'type': 'ir.actions.act_url',
            'url': f'/odoo/sales/print_jwns_quotation_withimage/{self.id}',
            'target': 'new',
        }

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    # Two images for the product
    jwns_image_one = fields.Binary(string="Image 1")
    jwns_image_two = fields.Binary(string="Image 2")



class SaleOrderJWNSquotationWithImage(http.Controller):

    @http.route('/odoo/sales/print_jwns_quotation_withimage/<int:order_id>', type='http', auth='user')
    def download_custom_pdf(self, order_id, **kwargs):
        order = request.env['sale.order'].browse(order_id)

        pdf_bytes = request.env['sale.order.jwns.pdf.generator']._generate_pdf(order)

        return request.make_response(
            pdf_bytes,
            headers=[
                ('Content-Type', 'application/pdf'),
                ('Content-Disposition', f'attachment; filename="{order.name} - JWNS_Quotation - Image.pdf"')
            ]
        )
