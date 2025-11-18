{
    'name': 'Project Task Work Reports',
    'version': '1.0',
    'summary': 'Add Work Reports tab inside Tasks',
    'author': 'Elaf',
    'category': 'Project',
    'depends': ['project', 'hr'],
   'data': [
    'security/ir.model.access.csv',
    'views/task_report_views.xml',
],

    'installable': True,
    'license': 'LGPL-3',
}
