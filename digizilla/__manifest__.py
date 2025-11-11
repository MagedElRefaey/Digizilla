{
    'name': "digizilla",
    'author': 'Abdeen ElRefaey',
    'version': '17.0',
    'category': 'Custom',
    'depends': ['base','mail','web'],
    'data': [
        'security/ir.model.access.csv',
        'report/digizilla_report_template.xml',
        'report/report.xml',
        'views/digizilla_views.xml',
        'views/digizilla_actions.xml', 
        'views/menu.xml',
    ],
    'assets':{
        'web.assets_backend': [
            'digizilla/static/src/js/digizilla_form.js',
        ],
    },
    'application': True,
    'summary': 'Custom Addons Module',
    'description': ""
}