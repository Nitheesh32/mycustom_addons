from odoo import models,api


class PatientPDFReport(models.AbstractModel):
    _name = 'report.hospital_management.patient_report_template'
    _description = 'Hospital Patient PDF Report'


    @api.model
    def _get_report_values(self, docids, data=None):

        data = data or {}

        patient_id = data.get('patient_id')
        doctor_name = data.get('doctor_name')
        appointment_date = data.get('appointment_date')


        patient = self.env['hospital.patient'].browse(patient_id)



        return {
            'doc_ids': patient.ids,
            'doc_model': 'hospital.patient',
            'docs': patient,
            'doctor_name': doctor_name,
            'appointment_date': appointment_date,
        }