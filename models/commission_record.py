# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class CommissionRecord(models.Model):
    _name = 'commission.record'
    _description = 'Salesperson Commission Record'
    _order = 'order_date desc'

    sale_order_id = fields.Many2one('sale.order', string='Sale Order', required=True, ondelete='cascade')
    user_id = fields.Many2one('res.users', string='Salesperson', required=True)
    order_date = fields.Date(string='Order Date')
    order_amount = fields.Float(string='Order Amount (Taxed)')
    commission_rate = fields.Float(string='Rate %')
    commission_amount = fields.Float(string='Commission Amount')
    state = fields.Selection(
        [('due', 'Due'), ('paid', 'Paid')],
        string='Status', default='due',
    )
    paid_date = fields.Date(string='Paid On', readonly=True)
    currency_id = fields.Many2one('res.currency', related='sale_order_id.currency_id')

    def action_mark_paid(self):
        for rec in self:
            rec.write({'state': 'paid', 'paid_date': fields.Date.context_today(self)})
            rec.message_post(body=_("Commission marked as paid by %s.") % self.env.user.name)
