# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    commission_amount = fields.Float(
        string='Commission Amount',
        compute='_compute_commission',
        store=True,
    )
    commission_rate = fields.Float(
        string='Commission Rate %',
        compute='_compute_commission',
        store=True,
    )
    commission_record_id = fields.Many2one('commission.record', string='Commission Record', readonly=True)

    @api.depends('amount_total', 'user_id', 'state')
    def _compute_commission(self):
        for order in self:
            if order.state not in ('sale', 'done') or not order.user_id:
                order.commission_rate = 0.0
                order.commission_amount = 0.0
                continue
            rate = order._get_commission_rate(order.user_id, order.amount_total)
            order.commission_rate = rate
            order.commission_amount = order.amount_total * rate / 100.0

    def _get_commission_rate(self, user, amount):
        Slab = self.env['commission.slab']
        slabs = Slab.search([('user_id', '=', user.id)], order='min_amount')
        if not slabs:
            slabs = Slab.search([('user_id', '=', False)], order='min_amount')
        for slab in slabs:
            if amount >= slab.min_amount and (not slab.max_amount or amount <= slab.max_amount):
                return slab.commission_rate
        return 0.0

    def action_confirm(self):
        res = super().action_confirm()
        for order in self:
            if order.user_id and order.commission_amount > 0 and not order.commission_record_id:
                record = self.env['commission.record'].create({
                    'sale_order_id': order.id,
                    'user_id': order.user_id.id,
                    'order_date': order.date_order.date() if order.date_order else fields.Date.today(),
                    'order_amount': order.amount_total,
                    'commission_rate': order.commission_rate,
                    'commission_amount': order.commission_amount,
                })
                order.commission_record_id = record.id
        return res
