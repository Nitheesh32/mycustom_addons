from odoo import fields,models


class HospitalWizard(models.TransientModel):
    _name = 'hospital.wizard'
    _description = 'Hospital Wizard'


    patient_id = fields.Many2one('hospital.patient',string='Patient')
    date = fields.Date(string='Appointment Date')


    def action_appointment_confirm(self):
        print("Self ===================",self)
        patient = self.env['hospital.patient'].browse(self.patient_id.id)
        if patient.exists():
            return patient.write({"date":self.date})

    def action_print_pdf(self):
        self.ensure_one()

        data = {
            'patient_id': self.patient_id.id,
            'doctor_name': self.patient_id.doctor_id.name or '',
            'appointment_date': self.date if self.date else '',
        }

        return self.env.ref('hospital_management.action_patient_report').report_action(self, data=data)

    def action_print_excel(self):
        self.ensure_one()

        data = {
            'doctor_name': self.patient_id.doctor_id.name or '',
            'appointment_date': self.date if self.date else '',
        }

        return self.env.ref(
            'hospital_management.action_patient_excel_report'
        ).report_action(self, data=data)

