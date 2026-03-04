# -*- coding:utf-8 -*-

import logging

from odoo import fields, models, api
from odoo.exceptions import UserError

logger = logging.getLogger(__name__)

class Budget(models.Model):
    _name = 'movie.budget'
    _description = 'Movie Budget'
    _inherit = ['image.mixin']

    @api.depends("detail_budget_ids")
    def _compute_total(self):
        for record in self:
            sub_total = 0
            for line in record.detail_budget_ids:
                sub_total += line.amount
            record.base = sub_total
            record.taxes = sub_total * 0.18
            record.total = sub_total * 1.18

    name = fields.Char(string="Nombre")

    classification = fields.Selection(
        selection=[
            # PRIMER DATO: SE GUARDA EN LA BD  || SEGUNDO DATO: LO QUE SE MUESTRA ALUSUARIO
            ('G', 'G'),
            ('PG', 'PG'),
            ('PG-13', 'PG-13'),
            ('R', 'R'),
            ('NC-17', 'NC-17'),
        ],
        string="Clasificacion"
    )
    classification_description = fields.Char(string="Descripcion de clasificacion")

    release_date = fields.Date(string="Fecha de estreno")

    score = fields.Integer(string="Puntuacion", related="edit_score")
    edit_score = fields.Integer(string="Puntuacion")

    active = fields.Boolean(default=True, string= "Activo")

    director_id = fields.Many2one(
        comodel_name = 'res.partner',
        string = "Director"
    )
    category_director_id = fields.Many2one(
        comodel_name = 'res.partner.category',
        string = "Categorias del director",
        default = lambda self: self.env.ref('movie.category_director')
        #default = lambda self: self.env['res.partner.category'].search([('name', '=', 'Director')])
    )

    gender_ids = fields.Many2many(
        comodel_name = 'movie.gender',
        string = "Generos"
    )

    actor_ids = fields.Many2many(
        comodel_name='res.partner',
        string="Actores"
    )
    category_actor_id = fields.Many2one(
        comodel_name='res.partner.category',
        string="Categorias del actor",
        default = lambda self: self.env.ref('movie.category_actor')
    )

    general_view = fields.Text(string = "Descripcion")

    link_trailer = fields.Char(string= "Trailer")

    is_book = fields.Boolean (string="Version libro")

    book = fields.Binary(string = "Libro")
    book_filename = fields.Char(string="Nombre del libro")

    state = fields.Selection(
        selection=[
            ('draft', 'Borrador'),
            ('approved', 'Aprobado'),
            ('canceled', 'Cancelado'),
        ],
        default="draft",
        string="Estados",
        copy = False
    )
    approved_date = fields.Datetime(string = "Fecha aprovado", copy =False)

    budget_number = fields.Char(string="Numero de secuencia", copy=False)

    creation_date = fields.Datetime(string= "Fecha de creacion", copy=False, default=lambda self: fields.Datetime.now())

    opinion = fields.Html(string="Opinion")

    detail_budget_ids = fields.One2many(
        comodel_name = "movie.detail.budget",
        inverse_name = "budget_id",
        string = "Detalle de presupuesto"
    )

    hidden_fields = fields.Boolean(string="campos ocultos")

    currency_id = fields.Many2one(
        comodel_name= "res.currency",
        string = "Moneda",
        default= lambda self: self.env.company.currency_id.id
    )

    terms = fields.Text(string = "Terminos")

    base = fields.Monetary(string = "Base de impuestos", compute = "_compute_total")

    taxes = fields.Monetary(string = "Impuestos", compute="_compute_total")

    total = fields.Monetary(string="Total", compute="_compute_total")

    def budget_approved(self):
        logger.info("Se cambio el state a aprovado")
        self.state= "approved"
        self.approved_date= fields.Datetime.now()

    def budget_draft(self):
        logger.info("Se cambio el state a cancelado")
        self.state = "draft"

    def unlink (self):
        logger.info("Se ejecuta la funcion unlink sobreescrita")
        for record in self:
            if record != "canceled":
                raise UserError(
                    "No se puede eliminar un presupuesto que no esta cancelado"
                )
            super(Budget, record).unlink()

    @api.model
    def create(self,variables):
        logger.info("Variables: {0}".format(variables) )
        sequence_obj = self.env['ir.sequence']
        correlative = sequence_obj.next_by_code('movie.budget.sequence')
        variables["budget_number"] = correlative
        return super (Budget,self).create(variables)

    def write (self, variables):
        logger.info("variables: {0}".format(variables))
        if "classification" in variables:
            raise UserError("La clasificacion no puede ser editada")
        return super(Budget, self).write(variables)

    def copy(self, default=None):
        default = dict(default or {})
        default["name"] = self.name + "(Copia)"
        default["edit_score"] = 0 
        return super(Budget, self).copy(default)
    
    @api.onchange("classification")
    def _onchange_classification(self):
        if self.classification:
            if self.classification == "G":
                self.classification_description = "Para todo publico"
            if self.classification == "PG":
                self.classification_description = "S recomeinda la compania de un adulto"
            if self.classification == "PG-13":
                self.classification_description = "Para mayores de 13 anios"
            if self.classification == "R":
                self.classification_description = "Con compania de un adulto"
            if self.classification == "NC-17":
                self.classification_description = "Mayores de 18 anios"

        else:
            self.classification_description = False


#Clase de detalle para budget

class DetailBudget(models.Model):
    _name="movie.detail.budget"

    budget_id = fields.Many2one(
        comodel_name = "movie.budget", 
        string = "Presupuesto"
    )

    name=fields.Many2one(
        comodel_name="cinematographic.resource",
        string="Recurso"
    )

    description = fields.Char(string="Description", related="name.description")

    sales_contact_individual_id = fields.Many2one(
        comodel_name="res.partner",
        string = "Contacto",
        related = "name.sales_contact_individual_id"
    )

    image = fields.Binary(string="Imagen", related="name.image")

    quantity = fields.Float(string="Cantidad", default=1.0, digits=(16, 4))

    price = fields.Float(string="Precio", digits = "Product Price")

    amount = fields.Monetary(
        string="Importe",
        currency_field="currency_id"
    )
    currency_id = fields.Many2one(
        comodel_name = "res.currency", 
        string = "Moneda", 
        related = "budget_id.currency_id"
    )

    @api.onchange("name")
    def _on_change_name(self):
        if self.name:
            self.price = self.name.price

    @api.onchange("quantity", "price")
    def _on_change_amount(self):
        self.amount = self.quantity * self.price