from odoo import fields, models

NOTES_DEFAULT = """

ABOVE RATES ARE EX - GODOWN, BENGALURU.
EXTRA HANDLING CHARGES, EXTRA DELIVERY CHARGES AT ACTUAL & 
APPLICABLE GST WILL BE CHARGED ON H/C & OR DELIVERY CHARGES"""


PRICES_DEFAULT = """ Ex-Factory / Godown / Showroom, Bangalore. P & F, Loading, delivery charges will be  extra at actual And applicable GST will also be charged on such other charges. The quoted prices  are net & exclusive of tax, levy and such  other charges will be extra on the date of supply."""

DELIVERY_DEFAULT = """ Within  AS ABOVE   after receipt of  technically & commercially  complete & confirmed & amended Purchase Order excluding transit period. """

PAYMENT_DEFAULT = """ 100% Against Proforma Invoice Before Despatch Through RTGS / NEFT. """


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # Notes text filler inside product list Table
    jwns_notes = fields.Text(string="Notes", default=NOTES_DEFAULT)

    # First five T&C
    jwns_tnc_prices = fields.Text(string="Prices", default=PRICES_DEFAULT)
    jwns_tnc_tax = fields.Selection([
        ('5%', '5%.'),
        ('12%', '12%.'),
        ('18%', '18%.'),
        ('22%', '22%.'),
        ('28%', '28%.'),
        ('40%', '40%.'),
        ],string="Tax", default='18%')

    jwns_tnc_delivery = fields.Text(string="Delivery", default=DELIVERY_DEFAULT)
    jwns_tnc_payment = fields.Char(string="Payment", default=PAYMENT_DEFAULT)
