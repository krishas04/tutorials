from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TodoTask(models.Model):
    _name = 'todo.task'          # database table name
    _description = 'To-Do Task'
    _order = 'deadline asc'      # default sorting by deadline

    name = fields.Char('Task Name', required=True)
    description = fields.Text('Description')
    is_done = fields.Boolean('Done?', default=False)
    deadline = fields.Date('Deadline')
    
    # Progress: % based on done status? Let's compute
    progress = fields.Float('Progress (%)', compute='_compute_progress', store=False)
    
    @api.depends('is_done')
    def _compute_progress(self):
        for task in self:
            task.progress = 100.0 if task.is_done else 0.0

    def toggle_done(self):
      for task in self:
          task.is_done = not task.is_done
    
