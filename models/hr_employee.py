from odoo import models, fields, api 


class HrEmployeeInherit(models.Model):
    _inherit = 'hr.employee'

    number = fields.Char(string='Number', required=True, copy=False,readonly=True,default='/')
    has_number = fields.Boolean(compute='_compute_has_number')

    @api.depends("number")
    def _compute_has_number(self):
        for record in self:
            if record.number != '/':
                record.has_number = True
            else:
                record.has_number = False



    @api.model_create_multi
    def create(self, vals_list):
        Sequence = self.env['ir.sequence'].sudo()
        for val in vals_list:
            if val.get("number", '/') == '/':
                seq = Sequence.search([('code', '=', 'hr.employee.number'), ('company_id', '=', self.env.company.id)], limit='1')
                if not seq:
                    seq = Sequence.create({
                        "name": f"Hr Employee Sequence Number - {self.env.company.name}",
                        "code": "hr.employee.number",
                        'prefix': "EMP-",
                        "padding":4,
                        "company_id": self.env.company.id
                    })
                val['number'] = seq.next_by_code('hr.employee.number') or '/'

                   

        return super(HrEmployeeInherit, self).create(vals_list)