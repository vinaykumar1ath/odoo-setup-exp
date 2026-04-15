from odoo import models
import io
import pikepdf

class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def _render_qweb_pdf(self, report_ref, res_ids=None, data=None):
        pdf_content, pdf_format = super()._render_qweb_pdf(report_ref, res_ids=res_ids, data=data)

        if report_ref == 'sale.report_saleorder':
            # Open the PDF in pikepdf
            input_pdf = pikepdf.open(io.BytesIO(pdf_content))
            
            # Remove last page
            if len(input_pdf.pages) > 0:
                del input_pdf.pages[-1]

            # Write PDF to bytes
            pdf_bytes = io.BytesIO()
            input_pdf.save(pdf_bytes)
            input_pdf.close()
            
            return pdf_bytes.getvalue(), pdf_format
        else:
            return pdf_content, pdf_format