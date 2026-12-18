import logging

from odoo import api, fields, models
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class Dish(models.Model):
    _name = 'kitchen_tunombre.dish'
    _description = 'Plato de la carta'

    _name_unique = models.Constraint('UNIQUE(name)', "Ya existe un plato con ese nombre.")

    def _default_category(self):
        category = self.env['kitchen_tunombre.category'].search([('name', '=', 'Sin clasificar')], limit=1)
        if not category:
            _logger.warning("No existe la categoría 'Sin clasificar'")
        return category

    name = fields.Char(string="Nombre", required=True, help="Nombre del plato")
    description = fields.Text(string="Descripción", help="Descripción del plato")
    price = fields.Float(string="Precio", required=True, help="Precio del plato en euros")
    preparation_time = fields.Integer(string="Tiempo de preparación", help="Tiempo de preparación en minutos")
    available = fields.Boolean(string="Disponible", default=True, help="Indica si el plato se puede pedir")
    category_id = fields.Many2one('kitchen_tunombre.category', string="Categoría", ondelete='set null', default=_default_category, help="Categoría del plato")
    menu_ids = fields.Many2many('kitchen_tunombre.menu', string="Menús", help="Menús en los que aparece el plato")
    ingredient_ids = fields.Many2many('kitchen_tunombre.ingredient', string="Ingredientes", help="Ingredientes del plato")

    code = fields.Char(string="Código", compute="_compute_code")
    price_with_vat = fields.Float(string="Precio con IVA", compute="_compute_price_with_vat")
    discount = fields.Float(string="Descuento (%)")
    final_price = fields.Float(string="Precio final", compute="_compute_final_price", store=True)

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)

    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            dish.price_with_vat = dish.price * 1.10

    @api.depends('price', 'discount')
    def _compute_final_price(self):
        for dish in self:
            dish.final_price = dish.price * (1 - dish.discount / 100.0)

    @api.constrains('price')
    def _check_price(self):
        for dish in self:
            if dish.price <= 0:
                raise ValidationError("El precio del plato debe ser mayor que cero.")

    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240:
                raise ValidationError("El tiempo de preparación debe estar entre 1 y 240 minutos.")

    @api.constrains('discount')
    def _check_discount(self):
        for dish in self:
            if dish.discount < 0 or dish.discount > 100:
                raise ValidationError("El descuento debe estar entre 0 y 100.")
