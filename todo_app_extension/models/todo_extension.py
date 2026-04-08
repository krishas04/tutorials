from odoo import models, fields

class TodoTaskInherit(models.Model):
    _inherit = 'todo.task'  # Inherit from existing model 
    
    # Add new field
    remark = fields.Text('Remark', help='Additional notes or comments')