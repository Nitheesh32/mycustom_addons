{
    'name': 'Custom Backend Theme',
    'version': '19.0.1.0.0',
    'category': 'Themes/Backend',
    'depends': ['web'],
    'assets': {
        'web.assets_backend': [
            'custom_backend_theme/static/src/scss/theme.css',
        ],
    },
    'installable': True,
    'application': False,
}
