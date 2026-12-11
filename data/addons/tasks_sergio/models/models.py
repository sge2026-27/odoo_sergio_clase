from odoo import models, fields


class Task(models.Model):
    _name = 'tasks_sergio.task'
    _description = 'Tarea de un proyecto'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Introduzca el nombre de la tarea")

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
        help="Fecha y hora de finalización del sprint")

    task_ids = fields.One2many(
        'tasks_sergio.task',
        'sprint_id',
        string="Tareas del sprint")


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