# -*- coding:utf-8 -*-

from odoo import api, models, fields

class CinematographicResource(models.Model):
    _name = "cinematographic.resource"
    _description = 'Complemento a budget, simulando el modulo de inventario'

    name = fields.Char(string="Recurso Cinematografico")
    description = fields.Char(string="Descripcion")

    price = fields.Float(string="Precio")

    sales_contact_individual_id = fields.Many2one(
        comodel_name = 'res.partner',
        string="Cantacto del individuo vendedor",
        domain="[('is_company', '=', False)]"
    )
    #category_sales_contact_individual_id = fields.Many2one(comodel_name= 'res.partner.category', string="Categoria del vendedor", default = lambda self: self.env['res.partner'].search())

    image = fields.Binary(string="Imagen")