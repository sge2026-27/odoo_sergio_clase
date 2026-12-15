from datetime import timedelta
from odoo import api, models, fields

class Sprint(models.Model):
    _name = 'tasks_sergio.sprint'
    _description = 'Sprint de un proyecto'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Introduzca el nombre del sprint")

    description = fields.Text(
        string="Descripción",
        help="Breve descripción del sprint")

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Fecha y hora de inicio del sprint")

    end_date = fields.Date(
        string="Fecha de fin",
        compute="_compute_end_date",
        store=True,
        help="Fecha y hora de finalización del sprint")

    duration = fields.Integer(
        string="Duración (días)",
        help="Número de días que dura el sprint")

    task_ids = fields.One2many(
        'tasks_sergio.task',
        'sprint_id',
        string="Tareas del sprint")


    # ********* campos computados
    @api.depends('start_date', 'duration')
    def _compute_end_date( self):
        for sprint in self:
            if sprint.start_date and sprint.duration > 0:
                sprint.end_date = sprint.start_date + timedelta(days=sprint.duration)
            else:
                sprint.end_date = sprint.start_date            

