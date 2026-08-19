# -*- coding: utf-8 -*-
from odoo import models, fields, api


class LearnCourse(models.Model):
    _name = 'learn.course'
    _description = 'Kursus'
    _order = 'sequence, name'
    _inherit = ['mail.thread']

    name = fields.Char(string='Nama Kursus', required=True, tracking=True)
    sequence = fields.Integer(string='Urutan', default=10)
    code = fields.Char(string='Kode Kursus', required=True)
    description = fields.Text(string='Deskripsi')
    short_description = fields.Char(string='Deskripsi Singkat', max_length=250)
    what_you_learn = fields.Text(string='Yang Akan Dipelajari', help='Satu poin per baris')

    path_id = fields.Many2one('learn.path', string='Jalur Pembelajaran', required=True, tracking=True)
    path_type = fields.Selection(related='path_id.path_type', string='Tipe Jalur')

    level = fields.Selection([
        ('beginner', 'Pemula'),
        ('intermediate', 'Menengah'),
        ('advanced', 'Lanjutan'),
        ('expert', 'Ahli'),
    ], string='Level', required=True, default='beginner')

    duration_weeks = fields.Integer(string='Durasi (Minggu)', default=8)
    total_hours = fields.Integer(string='Total Jam', default=40)

    price = fields.Float(string='Biaya (Rp)', default=0)
    is_free = fields.Boolean(string='Gratis', default=True)

    instructor_name = fields.Char(string='Nama Instructor')
    instructor_bio = fields.Text(string='Bio Instructor')

    image_1920 = fields.Image(string='Gambar Kursus', max_width=1920, max_height=1920)

    module_ids = fields.One2many('learn.module', 'course_id', string='Modul')
    module_count = fields.Integer(string='Jumlah Modul', compute='_compute_module_count', store=True)
    lesson_count = fields.Integer(string='Total Materi', compute='_compute_lesson_count', store=True)

    prerequisite_ids = fields.Many2many('learn.course', 'learn_course_prereq_rel', 'course_id', 'prereq_id', string='Prasyarat')
    next_course_ids = fields.Many2many('learn.course', 'learn_course_prereq_rel', 'prereq_id', 'course_id', string='Kursus Selanjutnya')

    website_published = fields.Boolean(string='Published', default=False)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published'),
    ], string='Status', default='draft', tracking=True)

    _sql_constraints = [
        ('unique_code', 'unique(code)', 'Kode kursus harus unik!'),
    ]

    @api.depends('module_ids')
    def _compute_module_count(self):
        for rec in self:
            rec.module_count = len(rec.module_ids)

    @api.depends('module_ids.lesson_ids')
    def _compute_lesson_count(self):
        for rec in self:
            rec.lesson_count = sum(len(m.lesson_ids) for m in rec.module_ids)

    def action_publish(self):
        for rec in self:
            rec.website_published = not rec.website_published
            rec.state = 'published' if rec.website_published else 'draft'
