# CÓDIGO DE MÓDULO: va en models/res_partner.py, NO en una acción de servidor
from odoo import fields, models


class ResPartner(models.Model):     # una clase que hereda de models.Model
    _inherit = 'res.partner'        # amplía el modelo de contactos existente

    nivel_fidelidad = fields.Selection(   # nuevo atributo = nueva columna en la tabla
        [('bronce', 'Bronce'), ('plata', 'Plata'), ('oro', 'Oro')],
        default='bronce')

    def write(self, vals):              # sobrescribe un método del padre…
        res = super().write(vals)       # …conservando lo que ya hacía Odoo
        return res
