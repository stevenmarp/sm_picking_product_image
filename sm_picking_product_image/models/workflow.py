from odoo import fields, models


class StockMove(models.Model):
    _inherit = "stock.move"

    sm_picking_product_image = fields.Image(string="Product Image", related="product_id.image_128", readonly=True)
