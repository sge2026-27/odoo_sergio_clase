from odoo import fields, models


class Category(models.Model):
    _name = 'kitchen_tunombre.category'
    _description = 'Categoría de platos'

    name = fields.Char(string="Nombre", required=True)
    dish_ids = fields.One2many('kitchen_tunombre.dish', 'category_id', string="Platos")
