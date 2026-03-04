# -*- coding: utf-8 -*-
{
    'name': "movie",

    'summary': """
        Modulo de presupuestos de peliculas""",

    'description': """
        module for making movie budgets
    """,

    'author': "Hazel",
    'website': "https://github.com/Ixtervic",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/14.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Movies',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': [
        'contacts',
    ],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/category.xml',
        'data/sequence.xml',
        'wizard/update_wizard_views.xml',
        'report/movie_report.xml',
        'views/views.xml',
        'views/templates.xml',
        'views/budge_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
