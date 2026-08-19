# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class EducationEnrollment(models.Model):
    _name = 'education.enrollment'
    _description = 'Pendaftaran Siswa'
    _inherit = ['mail.thread']
    _order = 'create_date desc'

    name = fields.Char(string='Nomor Pendaftaran', required=True, readonly=True, default='/')
    student_name = fields.Char(string='Nama Lengkap Siswa', required=True, tracking=True)
    student_nisn = fields.Char(string='NISN')
    student_birth_date = fields.Date(string='Tanggal Lahir')
    student_gender = fields.Selection([
        ('male', 'Laki-laki'),
        ('female', 'Perempuan'),
    ], string='Jenis Kelamin')
    student_address = fields.Text(string='Alamat Siswa')

    parent_name = fields.Char(string='Nama Orang Tua / Wali', required=True)
    parent_phone = fields.Char(string='No. Telepon Orang Tua')
    parent_email = fields.Char(string='Email Orang Tua')
    parent_address = fields.Text(string='Alamat Orang Tua')

    program_id = fields.Many2one('education.program', string='Program Pendidikan', required=True, tracking=True)
    program_level = fields.Selection(related='program_id.level', string='Jenjang')
    enrollment_date = fields.Date(string='Tanggal Pendaftaran', default=fields.Date.context_today, tracking=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Dikonfirmasi'),
        ('paid', 'Dibayar'),
        ('active', 'Aktif'),
        ('cancelled', 'Dibatalkan'),
    ], string='Status', default='draft', tracking=True, required=True)

    notes = fields.Text(string='Catatan')
    payment_method = fields.Selection([
        ('cash', 'Tunai'),
        ('transfer', 'Transfer Bank'),
        ('ewallet', 'E-Wallet'),
    ], string='Metode Pembayaran')

    company_id = fields.Many2one('res.company', string='Cabang', default=lambda self: self.env.company)

    _sql_constraints = [
        ('unique_student_program', 'unique(student_name, program_id, student_nisn)',
         'Siswa sudah terdaftar di program ini!'),
    ]

    @api.model
    def create(self, vals):
        if vals.get('name', '/') == '/':
            vals['name'] = self.env['ir.sequence'].next_by_code('education.enrollment') or '/'
        return super().create(vals)

    def action_confirm(self):
        self.write({'state': 'confirmed'})

    def action_pay(self):
        self.write({'state': 'paid'})

    def action_activate(self):
        self.write({'state': 'active'})

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_draft(self):
        self.write({'state': 'draft'})
