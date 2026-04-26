from odoo import api, models, fields

class PatientAppointment(models.Model):
    _name = "patient.appointment"
    _description = "In here all appointment store"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = "patient_id"
    _rec_names_search = ['ref', 'patient_id.name']
    
    ref = fields.Char(string="Reference", default="NEW", readonly=True, tracking=True)
    patient_id = fields.Many2one('hospital.patient',string="Patient", tracking=True, ondelete='restrict')
    appointment_date = fields.Date(string="Date", tracking=True)
    note = fields.Text(string="Note", tracking=True)
    state = fields.Selection([         # ✅ Add this
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string="Status", default='draft', tracking=True)
    tags = fields.Many2many('patient.tag', string="Tags")
    appointment_line_id = fields.One2many('hospital.appointment.line', 'appointment_id', string="Lines")
    total_quantity = fields.Float(compute='compute_total_quantity', string="Total quantity")
    dob = fields.Date(related='patient_id.date_of_birth')
    
    @api.depends('appointment_line_id.qty')
    def compute_total_quantity(self):
        for rec in self:
            self.total_quantity = 0
            for line in self.appointment_line_id:
                self.total_quantity += line.qty
    
    @api.model
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('ref', 'NEW') == 'NEW':
                vals['ref'] = self.env['ir.sequence'].next_by_code('patient.appointment') or 'New'
        return super(PatientAppointment, self).create(vals)
    
    # button action
        
    def action_confirm(self):
        self.state = 'confirmed'
        
    def action_done(self):
        self.state = 'done'
        
    def action_cancel(self):
        self.state = 'cancelled'
        
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f"[{rec.ref}] {rec.patient_id.name}"