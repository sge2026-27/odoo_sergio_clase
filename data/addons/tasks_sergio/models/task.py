from datetime import timedelta
from odoo import api, models, fields


class Task(models.Model):
    _name = 'tasks_sergio.task'
    _description = 'Tarea de un proyecto'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Introduzca el nombre de la tarea")

    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint")
    
    description = fields.Text(
        string="Descripción",
        help="Breve descripción de la tarea")

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Fecha y hora de inicio de la tarea")

    end_date = fields.Date(
        string="Fecha de fin",
        help="Fecha y hora de finalización de la tarea")

    is_done = fields.Boolean(
        string="Finalizada",
        help="Indica si la tarea ha sido finalizada o no")

    priority = fields.Selection(
        selection=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta'),
        ],
        string="Prioridad",
        help="Prioridad de la tarea")

    sprint_id = fields.Many2one(
        'tasks_sergio.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea")

    technology_ids = fields.Many2many(
        'tasks_sergio.technology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea")

    # *********** CAMPOS COMPUTADOS ********************
    @api.depends('sprint_id.name')
    def _compute_code(self):
        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)

