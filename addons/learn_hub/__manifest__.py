# -*- coding: utf-8 -*-
{
    'name': 'LearnHub - Platform Pembelajaran Coding & Networking',
    'version': '17.0.1.0.0',
    'summary': 'Web pembelajaran coding dan networking dengan kurikulum bertingkat',
    'description': """
        LearnHub — Platform E-Learning Berbasis Odoo
        =============================================
        Fitur:
        - Landing page dengan copywriting menarik
        - Kurikulum bertingkat (Coding & Networking)
        - Detail kelas dengan modul & materi
        - Progress tracking siswa
        - Backend admin untuk manage konten
    """,
    'author': 'LearnHub',
    'category': 'Website/eLearning',
    'license': 'LGPL-3',
    'depends': ['website'],
    'data': [
        'security/ir.model.access.csv',
        'views/learn_path_views.xml',
        'views/website_templates.xml',
        'data/sample_curriculum.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
