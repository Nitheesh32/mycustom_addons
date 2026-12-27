{
    "name":"Hospital Management",
    "version":"0.1",
    "category":"Health",
    "description":"""Hospital Management""",
    "author":"Nitheesh",
    "depends":["base","sale","report_xlsx"],
    "data":[
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/hospital_patient.xml",
        "views/hospital_doctor.xml",
        "views/patients_website_template.xml",
        "wizard/hospital_wizard.xml",
        "reports/patient_report_template.xml",
        "reports/reports.xml",
        "data/sequence.xml",
        "data/actions.xml"
        # "menus/hospital_menu.xml"
    ],
    "application":True,
    "auto_install":False
}