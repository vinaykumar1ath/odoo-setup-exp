from odoo import models
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from io import BytesIO
import base64
import tempfile
from pypdf.generic import NameObject, ArrayObject, BooleanObject, NumberObject

image_position_data = {
    "height": 71,
    "width":71,
    "orientation": 'horizontal',
    "x_positions": [76,152,238,314], # +10 gap for 2nd product images
    "y_positions": [320],
}

class SaleOrderPDFGenerator(models.AbstractModel):
    _name = 'sale.order.jwns.pdf.generator'
    _description = 'Custom Sale Order PDF Generator'

    def _generate_pdf_blank(self, records):
        output = BytesIO()
        return output.getvalue()

    def _save_temp_image(self, image_base64):
        import tempfile
        import base64
        from PIL import Image
        from io import BytesIO

        if not image_base64:
            return None

        try:
            # Decode base64
            img_bytes = base64.b64decode(image_base64)

            # Open image (auto-detect format: webp/jpeg/png/etc.)
            img = Image.open(BytesIO(img_bytes))

            # Normalize format (VERY IMPORTANT)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGBA")  # keeps transparency
            else:
                img = img.convert("RGB")

            # Save as real PNG
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
            img.save(tmp, format="PNG")
            tmp.close()

            return tmp.name

        except Exception as e:
            print("Invalid image skipped:", e)
            return None

    def _build_single_pdf(self, order):

        reader = PdfReader('/mnt/extra-addons/jwns/assets/jwns_quotation.pdf')
        writer = PdfWriter()
        writer.append(reader)

        # Fill text fields
        writer.update_page_form_field_values(
            writer.pages[0],
            {
                "create_date": order.create_date or '',
                "first_order_line_id__jwns_full_product_name":	order.first_order_line_id.jwns_full_product_name or '',
                "first_order_line_id__price_unit": order.first_order_line_id.price_unit or '',
                "first_order_line_id__product_uom_qty":	order.first_order_line_id.product_uom_qty or '',
                "name": order.name or '',
                "partner_id__email": order.partner_id.email or '',
                "partner_id__full_address": order.partner_id.full_address or '',
                "partner_id__name": order.partner_id.name or '',
                "partner_id__phone": order.partner_id.phone or '',
                "second_order_line_id__jwns_full_product_name": order.second_order_line_id.jwns_full_product_name or '',
                "second_order_line_id__price_unit": order.second_order_line_id.price_unit or '',
                "second_order_line_id__product_uom_qty": order.second_order_line_id.product_uom_qty or '',
                "third_order_line_id__jwns_full_product_name": order.third_order_line_id.jwns_full_product_name or '',	
                "third_order_line_id__price_unit": order.third_order_line_id.price_unit or '',
                "third_order_line_id__product_uom_qty": order.third_order_line_id.product_uom_qty or '',	
                "validity_date": order.validity_date or '',
                "amount_untaxed": order.amount_untaxed or '',
                "amount_tax": order.amount_tax or '',
                "amount_total": order.amount_total or '',
                "jwns_notes": order.jwns_notes or '',
                "jwns_tnc_prices": order.jwns_tnc_prices or '',
                "jwns_tnc_delivery": order.jwns_tnc_delivery or '',
                "jwns_tnc_payment": order.jwns_tnc_payment or '',
                "jwns_tnc_tax": order.jwns_tnc_tax or '',
            }
        )

#        # 🔥 Remove form fields (flatten)
#        for page in writer.pages:
#            if "/Annots" in page:
#                for annot in page["/Annots"]:
#                    obj = annot.get_object()
#                    obj.update({
#                        NameObject("/Ff"): NumberObject(1)  # ReadOnly flag
#                    })

        for page in writer.pages:
            if "/Annots" in page:
                for annot in page["/Annots"]:
                    obj = annot.get_object()

                    field_name = obj.get("/T")

                    # Only apply to long text fields
                    if field_name in [
                        "jwns_notes",
                        "jwns_tnc_prices",
                        "jwns_tnc_delivery",
                        "jwns_tnc_payment",
                        "jwns_tnc_tax",
                        "partner_id__full_address",
                    ]:
                        # Multiline flag = 4096
                        # ReadOnly flag = 1
                        obj.update({
                            NameObject("/Ff"): NumberObject(4096 | 1)
                        })
                    else:
                        obj.update({
                            NameObject("/Ff"): NumberObject(1)
                        })

        # Create overlay for images
        packet = BytesIO()
        c = canvas.Canvas(packet)

        # adjust based on layout
        ipd = image_position_data
        y_pos = ipd["y_positions"][0]
        x_positions = ipd["x_positions"]

        idx = 0

        for line in order.order_line:
            if idx >= len(x_positions):
                break  # avoid overflow

            # image_one
            if line.jwns_image_one:
                img_path = self._save_temp_image(line.jwns_image_one)
                c.drawImage(img_path, x_positions[idx], y_pos, width=ipd["width"], height=ipd["height"])
                idx += 1

            if idx >= len(x_positions):
                break

            # image_two
            if line.jwns_image_two:
                img_path = self._save_temp_image(line.jwns_image_two)
                c.drawImage(img_path, x_positions[idx], y_pos, width=ipd["width"], height=ipd["height"])
                idx += 1

        c.save()
        packet.seek(0)

        overlay_pdf = PdfReader(packet)
        writer.pages[0].merge_page(overlay_pdf.pages[0])

        output = BytesIO()
        writer.write(output)

        return output.getvalue()

    def _generate_pdf(self, records):

        output = BytesIO()

        for order in records:
            pdf_bytes = self._build_single_pdf(order)
            output.write(pdf_bytes)

        return output.getvalue()
