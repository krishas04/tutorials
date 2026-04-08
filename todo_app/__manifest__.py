{
    'name': 'To-Do App',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'A simple to-do app to learn Odoo development',
    'description': """
        This module adds a To-Do task model.
        Learn:
        - Models and fields
        - Views (list, form)
        - Security
        - Actions & menus
    """,
    'author': 'Your Name',
    'depends': ['base'],  # core Odoo module
    'data': [
        'security/ir.model.access.csv',  # access rights
        'views/todo_views.xml',          # UI views
        'views/menu_views.xml',          # menu items
    ],
    'installable': True,
    'application': True,   # makes it appear as an app
    'auto_install': False,
}