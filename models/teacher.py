from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = 'School Teacher'

    name = fields.Char(string='Name', required=True)
    subject = fields.Char(string='Subject')
    email = fields.Char(string='Email')

    _sql_constraints = [
        ('email_uniq', 'unique(email)', 'The email must be unique!'),
    ]

    @api.constrains('name')
    def _check_unique_name(self):
        pass
