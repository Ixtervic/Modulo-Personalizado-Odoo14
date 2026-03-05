# -*- coding: utf-8 -*-
{
    'name': "cine",

    'summary': """
        Modulo para cine""",

    'description': """
        Este modulo sera para heredar el modulo de movie
    """,

    'author': "hazel",
    'website': "https://github.com/Ixtervic",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/14.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Cinema',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['movie'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/movie_inherit_views.xml',
        'views/cinema_views.xml',
        'views/cinema_menu.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
