from odoo import api, models, fields
from odoo.exceptions import ValidationError

class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _description = "this is a hospital patient model"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    
    name = fields.Char(string="Name", required=True, tracking=True)
    date_of_birth = fields.Date(string="DOB")
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string="Gender")
    is_ok = fields.Boolean(string="Is Ok")
    gurdian = fields.Char(string="Gurdian")
    
    def unlink(self):
        raise ValidationError("You cannot delete ")