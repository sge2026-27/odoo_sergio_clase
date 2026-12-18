from odoo import fields, models


class Ingredient(models.Model):
    _name = 'kitchen_tunombre.ingredient'
    _description = 'Ingrediente'

    name = fields.Char(string="Nombre", required=True)
    is_allergen = fields.Boolean(string="Alérgeno")
    description = fields.Text(string="Descripción")
    dish_ids = fields.Many2many('kitchen_tunombre.dish', string="Platos")
