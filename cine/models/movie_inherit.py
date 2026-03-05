# -*- coding:utf_8 -*- 

from odoo import api, models, fields

class MovieInherit(models.Model):
    _inherit = "movie.budget"
    
    currency_id = fields.Many2one(
        comodel_name = "res.currency",
        string = "Moneda",
        default = lambda self: self.env.company.currency_id,
        requiered = True
    )
    ticket_cost = fields.Monetary(
        string = "Costo de boleto",
        currency_field = "currency_id"
    )
    