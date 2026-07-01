# -*- coding: utf-8 -*-
{
    'name': 'Salesperson Commission Calculator',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Tiered, configurable commission calculation for salespersons based on confirmed sales',
    'description': """
Salesperson Commission Calculator
===================================
Calculates salesperson commissions automatically on confirmed sales orders
using configurable slab/tiered commission rates — no spreadsheets needed.

Features
--------
* Commission Slab configuration per salesperson (or global default)
  e.g. 0–5000 SAR = 2%, 5001–20000 SAR = 3.5%, 20001+ SAR = 5%
* Commission auto-computed on each confirmed Sale Order line
* Monthly commission summary report per salesperson
* "Commission Due" field shown on the salesperson record
* Manager can mark commissions as "Paid" with a payment date
* Full audit trail: commission history per salesperson
    """,
    'author': 'Ilyas Khan',
    'website': 'https://github.com/',
    'license': 'LGPL-3',
    'depends': ['sale_management', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/commission_slab_views.xml',
        'views/sale_order_views.xml',
        'views/commission_summary_views.xml',
        'views/commission_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
