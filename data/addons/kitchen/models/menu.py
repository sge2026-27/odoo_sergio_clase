from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Menu(models.Model):
    _name = 'kitchen_tunombre.menu'
    _description = 'Menú'

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripción")
    menu_type = fields.Selection([('daily', 'Diario'), ('weekend', 'Fin de semana'), ('tasting', 'Degustación')], string="Tipo de menú")
    start_date = fields.Date(string="Fecha de inicio", required=True, default=fields.Date.context_today)
    end_date = fields.Date(string="Fecha de fin")
    is_active = fields.Boolean(string="Activo")
    dish_ids = fields.Many2many('kitchen_tunombre.dish', string="Platos")
    user_id = fields.Many2one('res.users', string="Responsable", default=lambda self: self.env.user)
    total_price = fields.Float(string="Precio total", compute="_compute_total_price", store=True)

    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        for menu in self:
            menu.total_price = sum(menu.dish_ids.mapped('final_price'))

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError("La fecha de fin del menú no puede ser anterior a la de inicio.")

    @api.constrains('is_active', 'dish_ids')
    def _check_active_dishes(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError("Un menú activo debe tener al menos un plato.")
