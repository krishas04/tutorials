{
    'name': 'To-Do App Extension',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'Adds Remark field to To-Do tasks',
    'depends': ['todo_app'],  # depends on your todo_app
    'data': [
        'views/todo_extension_views.xml',
    ],
    'installable': True,
    'application': True,   # makes it appear as an app
    'auto_install': False,
}