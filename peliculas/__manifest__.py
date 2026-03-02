# -*- coding: utf-8 -*-
{
    'name': "Modulo de peliculas",

    'summary': """
        Modulo de presupuestos para peliculas""",

    'description': """
        Modulo para hacer presupuestos de películas
    """,

    'author': "Hazel",
    'website': "https://github.com/Ixtervic",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/14.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Pelicula',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['contacts','mail'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'report/reporte_pelicula.xml',
        'data/secuencia.xml',
        'data/categoria.xml',
        'wizard/update_wizard_views.xml',
        'views/menu.xml',
        'views/presupuesto_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
