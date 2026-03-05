# -*- coding:utf-8 -*-

from odoo import api, models, fields

class Cinema(models.Model):
    _name = "cine.cinema"
    _descrition = "Cines"

    name  = fields.Char(string = "Nombre del cine")

    cinema_direction_id = fields.Many2one(
        comodel_name = "res.partner",
        string = "Direccion de cine",
        domain = "[('is_company', '=', True)]"
    )

    movies_available_ids = fields.Many2many(
        comodel_name = "movie.budget",
        string = "Peliculas Disponibles",
        domain=[('state','=','approved')] #aun falta ingresar a movie
    )
    
    screen_ids = fields.One2many(
        comodel_name = "cine.screen",
        inverse_name = "cinema_id",
        string = "Salas"
    )

