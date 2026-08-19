# -*- coding: utf-8 -*-
{
    'name': 'Lokon Education',
    'version': '17.0.1.0.0',
    'summary': 'Manajemen Program Pendidikan Yayasan Pendidikan Lokon',
    'description': """
        Custom module untuk Yayasan Pendidikan Lokon.
        Fitur:
        - Manajemen Program Pendidikan
        - Pendaftaran Siswa
        - Integrasi Website & eCommerce
    """,
    'author': 'Yayasan Pendidikan Lokon',
    'category': 'Education',
    'website': 'https://www.yplokon.sch.id',
    'license': 'LGPL-3',
    'depends': ['website', 'website_sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/education_program_views.xml',
        'views/education_program_website_views.xml',
        'views/education_enrollment_views.xml',
        'views/education_program_report_views.xml',
        'data/sample_programs.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
