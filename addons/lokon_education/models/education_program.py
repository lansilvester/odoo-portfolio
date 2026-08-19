# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class EducationProgram(models.Model):
    _name = 'education.program'
    _description = 'Program Pendidikan'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, name'

    name = fields.Char(string='Nama Program', required=True, tracking=True)
    sequence = fields.Integer(string='Urutan', default=10)
    code = fields.Char(string='Kode Program', required=True, tracking=True)
    description = fields.Text(string='Deskripsi')
    short_description = fields.Char(string='Deskripsi Singkat', size=200)

    level = fields.Selection([
        ('sd', 'Sekolah Dasar'),
        ('smp', 'Sekolah Menengah Pertama'),
        ('sma', 'Sekolah Menengah Atas'),
        ('smk', 'Sekolah Menengah Kejuruan'),
        ('kursus', 'Kursus / Pelatihan'),
        ('lainnya', 'Lainnya'),
    ], string='Jenjang', required=True, default='sma')

    category = fields.Selection([
        ('akademik', 'Akademik'),
        ('teknis', 'Teknis / Kejuruan'),
        ('olahraga', 'Olahraga'),
        ('seni', 'Seni & Budaya'),
        ('teknologi', 'Teknologi'),
    ], string='Kategori', required=True, default='akademik')

    price = fields.Float(string='Biaya Pendaftaran (Rp)', required=True, default=0)
    monthly_fee = fields.Float(string='SPP Bulanan (Rp)', default=0)

    capacity = fields.Integer(string='Kuota Siswa', required=True, default=30)
    enrolled_count = fields.Integer(string='Terdaftar', compute='_compute_enrolled_count', store=True)
    available_slots = fields.Integer(string='Sisa Kuota', compute='_compute_available_slots', store=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Aktif'),
        ('full', 'Penuh'),
        ('closed', 'Ditutup'),
    ], string='Status', default='draft', tracking=True, required=True)

    website_published = fields.Boolean(string='Published on Website', default=False)
    website_sequence = fields.Integer(string='Website Sequence')

    date_start = fields.Date(string='Tanggal Mulai')
    date_end = fields.Date(string='Tanggal Selesai')

    responsible_id = fields.Many2one('res.users', string='Penanggung Jawab', default=lambda self: self.env.user)
    teacher_ids = fields.Many2many('res.users', string='Guru / Pengajar')

    image_1920 = fields.Image(string='Gambar Program', max_width=1920, max_height=1920)
    image_128 = fields.Image(string='Gambar Thumbnail', max_width=128, max_height=128)

    enrollment_ids = fields.One2many('education.enrollment', 'program_id', string='Pendaftaran')
    tag_ids = fields.Many2many('education.program.tag', string='Tags')

    product_id = fields.Many2one('product.template', string='Produk eCommerce', compute='_compute_product_id')

    _sql_constraints = [
        ('unique_code', 'unique(code)', 'Kode program harus unik!'),
        ('positive_price', 'CHECK(price >= 0)', 'Biaya pendaftaran tidak boleh negatif!'),
        ('positive_capacity', 'CHECK(capacity > 0)', 'Kuota siswa harus lebih dari 0!'),
    ]

    @api.depends('enrollment_ids')
    def _compute_enrolled_count(self):
        for rec in self:
            rec.enrolled_count = self.env['education.enrollment'].search_count([
                ('program_id', '=', rec.id),
                ('state', '=', 'confirmed'),
            ])

    @api.depends('capacity', 'enrolled_count')
    def _compute_available_slots(self):
        for rec in self:
            rec.available_slots = rec.capacity - rec.enrolled_count

    @api.depends('name')
    def _compute_product_id(self):
        for rec in self:
            product = self.env['product.template'].search([
                ('name', '=', f'Pendaftaran {rec.name}'),
            ], limit=1)
            rec.product_id = product

    @api.constrains('date_start', 'date_end')
    def _check_dates(self):
        for rec in self:
            if rec.date_start and rec.date_end and rec.date_start > rec.date_end:
                raise ValidationError(_('Tanggal mulai tidak boleh setelah tanggal selesai!'))

    def action_activate(self):
        self.write({'state': 'active'})

    def action_close(self):
        self.write({'state': 'closed'})

    def action_publish(self):
        for rec in self:
            rec.website_published = not rec.website_published

    def action_create_product(self):
        for rec in self:
            if not rec.product_id:
                product = self.env['product.template'].create({
                    'name': f'Pendaftaran {rec.name}',
                    'list_price': rec.price,
                    'type': 'service',
                    'description': f'Biaya pendaftaran program {rec.name}\n\n{rec.description or ""}',
                    'sale_ok': True,
                    'purchase_ok': False,
                })
                rec.product_id = product


class EducationProgramTag(models.Model):
    _name = 'education.program.tag'
    _description = 'Tag Program Pendidikan'

    name = fields.Char(string='Nama Tag', required=True)
    color = fields.Integer(string='Warna')
