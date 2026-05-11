# -*- coding: utf-8 -*-
{
    'name': 'Gestión INFO',
    'version': '1.0',
    'summary': 'Gestor de equipos y técnicos del ciclo de Informática',
    'description': """
        Módulo para gestionar los equipos informáticos y los técnicos
        del ciclo formativo de Informática.
    """,
    'category': 'Education',
    'author': 'Tu Nombre',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/tecnico_views.xml',
        'views/equipo_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
