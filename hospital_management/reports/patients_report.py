from odoo import models


class PatientExcelReport(models.AbstractModel):

    _name = 'report.hospital_management.patient_excel_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Hospital Patient Excel Report'

    def generate_xlsx_report(self, workbook, data, patients):

        worksheet = workbook.add_worksheet('Patients')


        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#D9EAF7',
            'border': 1,
            'align': 'center'
        })
        doctor_name = data.get('doctor_name', '')
        appointment_date = data.get('appointment_date', '')


        headers = ['S.No', 'Patient Name', 'Age', 'Email','Doctor Name','Appointment Date']


        for col, header in enumerate(headers):
            worksheet.write(0, col, header, header_format)


        for row, patient in enumerate(patients, start=1):

            worksheet.write(row, 0, row)
            worksheet.write(row, 1, patient.name or '')
            worksheet.write(row, 2, patient.age or 0)
            worksheet.write(row, 3, patient.email or '')
            worksheet.write(row, 4,doctor_name)
            worksheet.write(row, 5,appointment_date)

        worksheet.set_column('A:A', 10)
        worksheet.set_column('B:B', 25)
        worksheet.set_column('C:C', 10)
        worksheet.set_column('D:D', 30)
        worksheet.set_column('E:E', 35)
        worksheet.set_column('F:F', 35)