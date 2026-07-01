# -*- coding: utf-8 -*-
from odoo import models, fields, api


class ResUsers(models.Model):
    _inherit = 'res.users'

    commission_due = fields.Float(
        string='Commission Due',
        compute='_compute_commission_due',
    )

    @api.depends('commission_due')
    def _compute_commission_due(self):
        CommRecord = self.env['commission.record']
        for user in self:
            records = CommRecord.search([('user_id', '=', user.id), ('state', '=', 'due')])
            user.commission_due = sum(records.mapped('commission_amount'))
