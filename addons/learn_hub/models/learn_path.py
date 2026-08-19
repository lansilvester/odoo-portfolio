# -*- coding: utf-8 -*-
from odoo import models, fields, api


class LearnPath(models.Model):
    _name = 'learn.path'
    _description = 'Jalur Pembelajaran'
    _order = 'sequence, name'
    _inherit = ['mail.thread']

    name = fields.Char(string='Nama Jalur', required=True, tracking=True)
    sequence = fields.Integer(string='Urutan', default=10)
    code = fields.Char(string='Kode', required=True)
    description = fields.Text(string='Deskripsi')
    short_description = fields.Char(string='Deskripsi Singkat', max_length=200)

    path_type = fields.Selection([
        ('coding', 'Coding'),
        ('networking', 'Networking'),
    ], string='Tipe Jalur', required=True, tracking=True)

    icon_class = fields.Char(string='Icon CSS', help='Font Awesome class, misal: fa-code, fa-network-wired')
    color = fields.Integer(string='Warna')
    image_1920 = fields.Image(string='Gambar', max_width=1920, max_height=1920)

    course_ids = fields.One2many('learn.course', 'path_id', string='Kursus')
    course_count = fields.Integer(string='Jumlah Kursus', compute='_compute_course_count', store=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published'),
    ], string='Status', default='draft', tracking=True)

    website_published = fields.Boolean(string='Published on Website', default=False)

    _sql_constraints = [
        ('unique_code', 'unique(code)', 'Kode jalur harus unik!'),
    ]

    @api.depends('course_ids')
    def _compute_course_count(self):
        for rec in self:
            rec.course_count = len(rec.course_ids)

    def action_publish(self):
        for rec in self:
            rec.website_published = not rec.website_published
            if rec.website_published:
                rec.state = 'published'
            else:
                rec.state = 'draft'
