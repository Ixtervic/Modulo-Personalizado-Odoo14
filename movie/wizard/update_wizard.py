# -*- coding:utf-8 -*-

from odoo import api, models, fields

class UpdateWizard(models.TransientModel):
    _name = "update.wizard"
    _description = "Update Wizard"

    name = fields.Text(string="Nueva descripcion")

    def update_general_view(self):
        budget_obj = self.env['movie.budget']
        # budget_id = budget_obj.search([('id','=',self._context['active_ids'])])
        budget_id = budget_obj.browse(self._context['active_id'])
        budget_id.general_view = self.name