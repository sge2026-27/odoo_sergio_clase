{
    'name': "Cocina",
    'summary': "Gestión de la carta de un restaurante",
    'description': """
Gestión de la carta de un restaurante: platos, categorías, menús e ingredientes.
    """,
    'author': "Tu nombre",
    'website': "https://www.ejemplo.com",
    'category': 'Uncategorized',
    'version': '0.1',
    'license': 'LGPL-3',
    'application': True,
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/dish_views.xml',
        'views/category_views.xml',
        'views/menu_views.xml',
        'views/ingredient_views.xml',
        'views/menus.xml',
    ],
    'application': True,
    'sequence' : '0', 

}
