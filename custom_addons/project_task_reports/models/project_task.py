# from odoo import models, fields

# class ProjectTask(models.Model):
#     _inherit = 'project.task'

#     report_ids = fields.One2many(
#         'task.report',
#         'task_id',
#         string='Reports'
#     )
#اريدها تكون تاب اسمها Work Reports. 
# وتكون لاينات ظاهرة فيها المعلومات, واذا يضغط علية يودية علتقرير

from odoo import models, fields

class ProjectTask(models.Model):
    _inherit = 'project.task'

    report_ids = fields.One2many(
        'task.report',      # ← comodel الصحيح
        'task_id',
        string='Work Reports'
    )

