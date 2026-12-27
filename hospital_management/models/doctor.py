from odoo import fields, models, api


class Doctor(models.Model):
    _name = 'hospital.doctor'
    _description = 'Hospital Doctor'


    name = fields.Char(string='Doctor Name')
    patient_id = fields.Many2one("hospital.patient",string="Patient ID")
    age = fields.Float(string="Age")
    schedule_ids = fields.One2many("hospital.doctor.schedule","doctor_id",string="Schedules")
    patient_ids = fields.One2many(
        'hospital.patient',
        'doctor_id',
        string='Patients'
    )

    patient_count = fields.Integer(
        string='Patient Count',
        compute='_compute_patient_count'
    )



    @api.depends('patient_ids')
    def _compute_patient_count(self):
        for doctor in self:
            doctor.patient_count = len(doctor.patient_ids)

    def action_view_patients(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Patients',
            'res_model': 'hospital.patient',
            'view_mode': 'list,form',
            'domain': [('doctor_id', '=', self.id)],
            'context': {'default_doctor_id': self.id},
        }


    def action_delete_default_schedule(self):
        self.schedule_ids = [
            Command.delete(schedule.id)
            for schedule in self.schedule_ids]

    def action_create_default_schedule(self):
        self.schedule_ids = [
            Command.create({
                'days': day,
                'start_time': "09:30 am",
                'end_time': "06:30 pm",
            })
            for day in [
                'monday',
                'tuesday',
                'wednesday',
                'thursday',
                'friday',
            ]
        ]

    def action_update_schedule(self):
        schedules = self.env['hospital.doctor.schedule'].search([('doctor_id','=',self.id)])

        for doctor in self:
            doctor.schedule_ids = [
                Command.update(schedule.id, {
                    'start_time': "10:30 AM",
                    'end_time': "17:30 PM",
                })
                for schedule in schedules
            ]

    def action_link_schedule(self):
        schedules = self.env['hospital.doctor.schedule'].search(
            [('doctor_id', '=', False)])

        if schedules:
            for schedule in schedules:
                self.schedule_ids = [Command.link(schedule.id)]

    def action_set_schedules(self):
        for doctor in self:
            schedules = self.env['hospital.doctor.schedule'].search([
                ('doctor_id', '=', doctor.id),
                ('days', 'in', ['saturday', 'sunday']),
            ])

            doctor.schedule_ids = [
                Command.set(schedules.ids)
            ]



    def action_remove_default_schedule(self):
        self.schedule_ids = [Command.clear()]

    # @api.model_create_multi
    # def create(self, vals_list):
    #     print("Create function called")
    #
    #     records = super().create(vals_list)
    #
    #     return records

    # @api.model_create_multi
    def action_create_doctors(self):
        doctors = self.env['hospital.doctor'].create([
            {'name': 'Bob'},
            {'name': 'David'},
            {'name': 'Anu'},
        ])

        return doctors


class HospitalDoctorSchedule(models.Model):
    _name = 'hospital.doctor.schedule'
    _description = 'Doctor Working Schedule'

    doctor_id = fields.Many2one(
        'hospital.doctor',
        string="Doctor"
    )

    days = fields.Selection([
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    ], string="Day")

    start_time = fields.Char(string="Start Time")
    end_time = fields.Char(string="End Time")