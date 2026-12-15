from datetime import timedelta
from odoo import api, models, fields


class Technology(models.Model):
    _name = 'tasks_sergio.technology'
    _description = 'Tecnología'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Nombre de la tecnología")

    description = fields.Text(
        string="Descripción",
        help="Breve descripción de la tecnología")

    image = fields.Image(
        string="Logo",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología")

    task_ids = fields.Many2many(
        'tasks_sergio.task',
        string="Tareas",
        help="Tareas en las que se usa esta tecnología")