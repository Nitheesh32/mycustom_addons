import re

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class Patients(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patients'


    name = fields.Char(string='Patient Name')
    date = fields.Date(sting="Appointment Date")
    age = fields.Integer(sting="Age")
    gender = fields.Selection([('m','Male'),('f','Female'),('o','Other')])
    email = fields.Char(string="Email")
    is_active = fields.Boolean(string="Is Active")
    street = fields.Char(string="Street")
    city = fields.Char(string="City")
    street2 = fields.Char(string="Street2")
    zip = fields.Char(string="Zipcode")
    state_id = fields.Many2one("res.country.state",string="State")
    country_id = fields.Many2one("res.country",string="Country")
    country_ids = fields.Many2many("res.country", string="Country")
    doctor_ids = fields.One2many("hospital.doctor","patient_id",string="Doctors")
    doctor_id = fields.Many2one("hospital.doctor",string="Doctor")
    state = fields.Selection([('draft','Draft'),('confirm','Confirm'),('validate','Validate'),('expired','Expired')],string="State",default='draft')
    is_address = fields.Boolean(string="Is Address")
    p_street = fields.Char(string="Permanent Street")
    p_city = fields.Char(string="Permanent City")
    p_street2 = fields.Char(string="Permanent Street2")
    p_zip = fields.Char(string="Permanent Zipcode")
    p_state_id = fields.Many2one("res.country.state", string="Permanent State")
    p_country_id = fields.Many2one("res.country", string="Permanent Country")


    def action_confirm(self):
        self.state = 'confirm'

    def action_draft(self):
        self.state = 'draft'

    def action_validate(self):
        self.state = 'validate'

    reference = fields.Char(
        string='reference',
        default='New'
    )


    @api.model_create_multi
    def create(self, vals_list):
        print("vals_list=======================",vals_list)
        for vals in vals_list:
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code(
                    'patient.sequence'
                ) or 'New'

        return super().create(vals_list)


    @api.constrains('email')
    def validate_email(self):
        for record in self:
            match_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
            if not re.match(match_pattern, record.email):
                raise ValidationError("Please enter a valid email address")


    @api.onchange('is_address')
    def onchange_address(self):
        if self.is_address:
            self.p_street = self.street
            self.p_street2 = self.street2
            self.p_zip = self.zip
            self.p_state_id = self.state_id
            self.p_country_id = self.country_id
            self.p_city = self.city
        else:
            self.p_street = False
            self.p_zip = False
            self.p_state_id = False
            self.p_country_id = False
            self.p_city = False
            self.p_street2 = False

    @api.model
    def expired_patients(self):
        patients = self.env['hospital.patient'].search([
            ('date','<',fields.Date.today())
        ])
        patients.write({
            'state':'expired'
        })
        return patients


    def expire_patients(self):
        for record in self:
            record.write({'state': 'expired'})
