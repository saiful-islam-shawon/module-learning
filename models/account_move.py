from odoo import api, fields, models

class AppointMove(models.Model):
    _inherit = 'account.move'
    
    appointment_id = fields.Many2one('patient.appointment', string="Appointment")