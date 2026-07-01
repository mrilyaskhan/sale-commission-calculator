# -*- coding: utf-8 -*-
from odoo import models, fields


class CommissionSlab(models.Model):
    _name = 'commission.slab'
    _description = 'Commission Slab'
    _order = 'user_id, min_amount'

    user_id = fields.Many2one(
        'res.users', string='Salesperson',
        help='Leave empty to use as the global default slab for all salespersons.',
    )
    min_amount = fields.Float(string='From Amount', required=True, default=0.0)
    max_amount = fields.Float(
        string='To Amount',
        help='Leave 0 for "and above" (highest tier).',
    )
    commission_rate = fields.Float(string='Commission %', required=True)
    active = fields.Boolean(default=True)
