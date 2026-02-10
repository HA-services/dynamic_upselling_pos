{
    'name': 'Axsync Dynamic Upselling POS',
    'author': 'Axsync',
    'category': 'Point of Sale',
    'summary': 'AxSync Intelligent Upsell Suggestions In POS',
    'license': 'LGPL-3',
    'depends': ['point_of_sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/dynamic_upselling_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'axsync_dynamic_upselling_pos/static/src/app/**/*.js',
            'axsync_dynamic_upselling_pos/static/src/app/**/*.xml',
            'axsync_dynamic_upselling_pos/static/src/app/**/*.scss',
        ],
    },

'images': [
        'static/description/icon.png',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    
    'currency':'USD',
    'price':'49.00',
    'images':['static/description/ban.png']
}
