{
    'name': 'Teacher API',
    'version': '1.0',
    'summary': 'API for Teachers',
    'description': 'Module to manage teachers and expose API endpoints.',
    'category': 'Tools',
    'author': 'Karm Chauhan',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': True,
    'pre_init_hook': 'pre_init_hook',
    'post_init_hook': 'post_init_hook',
}
