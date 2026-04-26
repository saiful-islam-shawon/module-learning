{
    'name': 'Module Learning',
    'version': '1.0',
    'summary': 'This is a learning module',
    'author': 'Saiful Islam Shawon',
    'category': 'learning',
    'depends': ['base', 'mail', 'product','account'],
    'data': [
        
        # security
        'security/security.xml',
        'security/ir.model.access.csv',
        
        # data
        'data/sequence.xml',
        
        # action
        'views/patient_view.xml',
        'views/all_patient.xml',
        'views/appointments_view.xml',
        'views/patient_tag_view.xml',
        'views/hospital_appointment_line_view.xml',
        'views/account_move_views.xml',
        
        # menu
        'views/menu.xml'
    ],
    'installable': True,
    'auto_install': False,
}