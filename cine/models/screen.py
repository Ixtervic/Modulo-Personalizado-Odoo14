# -*- coding:utf-8 -*-

from odoo import api, models, fields

class Screen(models.Model):
    _name = "cine.screen"
    _description = "Sala de cine"

    name = fields.Char(string = "Nombre de la sala")

    screen_number = fields.Integer(string = "Numero de sala", required = True)

    cinema_id = fields.Many2one(
        comodel_name = "cine.cinema", 
        string = "Cine",
        required = True
    )

    movie_id = fields.Many2one(
        comodel_name = "movie.budget",
        string = "Pelicula",
        domain=[('state','=','approved')]
    )

    currency_id = fields.Many2one(
        related="movie_id.currency_id"
    )

    ticket_cost = fields.Monetary(
        related='movie_id.ticket_cost',
        currency_field="currency_id"
    )

    