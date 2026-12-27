from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    reference = fields.Char(string="Patient Reference")

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    patient_price = fields.Float(string="Patient Price")