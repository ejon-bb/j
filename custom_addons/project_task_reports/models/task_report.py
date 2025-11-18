# from odoo import models, fields

# class TaskReport(models.Model):
#     _name = 'task.report'
#     _description = 'Task Report'

#     name = fields.Char(string="Report Title", required=True)
#     description = fields.Text(string="Details")
#     date = fields.Date(string="Report Date", default=fields.Date.today())

#     task_id = fields.Many2one(
#         'project.task',
#         string='Task',
#         required=True,
#         ondelete='cascade',
#     )
# اني مااريد بس هالحقول اريد Supervisor : Employees record 
# Date Of Work : Date 
# Start time : Time 
# End time : Time
# ورقم التقرير يكون تاريخ اليوم ثم رقم يونيك يبدي من ال1 ثم يزداد 
# , 6 مراتب ,
# مثلا 16-11-2025-000001
from odoo import models, fields, api
from datetime import datetime

class TaskReport(models.Model):
    _name = 'task.report'
    _description = 'Task Work Report'
    _order = 'id desc'

    name = fields.Char(
        string="Report Number",
        readonly=True,
        copy=False
    )

    supervisor_id = fields.Many2one(
        'hr.employee',
        string="Supervisor",
        required=True
    )

    date_of_work = fields.Date(
        string="Date of Work",
        required=True,
        default=fields.Date.today
    )

    start_time = fields.Float(string="Start Time")
    end_time = fields.Float(string="End Time")

    description = fields.Text(string="Details")

    task_id = fields.Many2one(
        'project.task',
        string='Task',
        required=True,
        ondelete='cascade'
    )

    @api.model
    def create(self, vals):
        record = super().create(vals)
        date_str = datetime.today().strftime('%d-%m-%Y')
        seq = str(record.id).zfill(6)
        record.name = f"{date_str}-{seq}"
        return record
