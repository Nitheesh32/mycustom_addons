from odoo import http
from odoo.http import request


class PatientController(http.Controller):

    @http.route(
        '/patient/register',
        type='http',
        auth='public',
        website=True
    )
    def patient_form(self, **kwargs):

        return request.render(
            'hospital_management.patient_registration_template'
        )

    @http.route(
        '/patient/submit',
        type='http',
        auth='public',
        website=True,
        methods=['POST'],
        csrf=True
    )
    def patient_submit(self, **post):

        request.env['hospital.patient'].sudo().create({
            'name': post.get('name'),
            'age': int(post.get('age') or 0),
            'gender': post.get('gender')
        })

        return request.render(
            'hospital_management.patient_success_template'
        )



    @http.route(
        '/api/patient/create',
        type='jsonrpc',
        auth='user',
        methods=['POST']
    )
    def create_patient(self, **kwargs):

        name = kwargs.get('name')
        age = kwargs.get('age')
        gender = kwargs.get('gender')

        if not name:
            return {
                'status': 'error',
                'message': 'Patient name is required'
            }

        patient = request.env['hospital.patient'].create({
            'name': name,
            'age': age,
            'gender': gender
        })

        return {
            'status': 'success',
            'message': 'Patient created successfully',
            'patient_id': patient.id,
            'patient_name': patient.name,
        }

    # API to list patients
    @http.route(
        '/api/patient/list',
        type='jsonrpc',
        auth='user',
        methods=['POST']
    )
    def list_patients(self, **kwargs):

        patients = request.env['hospital.patient'].search([])

        patient_list = []

        for patient in patients:
            patient_list.append({
                'id': patient.id,
                'name': patient.name,
                'age': patient.age,
                'gender': patient.gender
            })

        return {
            'status': 'success',
            'count': len(patient_list),
            'patients': patient_list,
        }