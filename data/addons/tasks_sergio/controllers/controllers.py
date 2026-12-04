# from odoo import http


# class TasksSergio(http.Controller):
#     @http.route('/tasks_sergio/tasks_sergio', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_sergio/tasks_sergio/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_sergio.listing', {
#             'root': '/tasks_sergio/tasks_sergio',
#             'objects': http.request.env['tasks_sergio.tasks_sergio'].search([]),
#         })

#     @http.route('/tasks_sergio/tasks_sergio/objects/<model("tasks_sergio.tasks_sergio"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_sergio.object', {
#             'object': obj
#         })

