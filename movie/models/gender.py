# -*- coding:utf-8  -*-

from odoo import api, models, fields

class Gender (models.Model):
    _name = 'movie.gender'
    _description = 'Movie Gender'

    name = fields.Char(string="Nombre", required = True)