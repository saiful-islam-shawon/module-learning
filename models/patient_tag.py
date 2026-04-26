from odoo import api, models, fields

class PatientTag(models.Model):
    _name = "patient.tag"
    _description = "this is patient tag"
    
    name = fields.Char(string="Tag Name")
    color = fields.Integer(string="Color", default=0)
    
    
    
class HospitalAppointmentLine(models.Model):
    _name = "hospital.appointment.line"
    _description = "this is hospital appointment line"
    
    product_id = fields.Many2one('product.product',string="Products")
    appointment_id = fields.Many2one('patient.appointment', string="Appointments")
    qty = fields.Float(string="Quantity")