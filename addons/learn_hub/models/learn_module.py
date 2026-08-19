# -*- coding: utf-8 -*-
from odoo import models, fields


class LearnModule(models.Model):
    _name = 'learn.module'
    _description = 'Modul Pembelajaran'
    _order = 'sequence, name'

    name = fields.Char(string='Nama Modul', required=True)
    sequence = fields.Integer(string='Urutan', default=10)
    description = fields.Text(string='Deskripsi')
    short_description = fields.Char(string='Deskripsi Singkat', max_length=200)

    course_id = fields.Many2one('learn.course', string='Kursus', required=True, ondelete='cascade')
    path_id = fields.Many2one(related='course_id.path_id', string='Jalur')

    lesson_ids = fields.One2many('learn.lesson', 'module_id', string='Materi')
    lesson_count = fields.Integer(string='Jumlah Materi', compute='_compute_lesson_count', store=True)

    estimated_hours = fields.Float(string='Estimasi Jam', default=4)

    icon_class = fields.Char(string='Icon')

    _sql_constraints = [
        ('unique_course_name', 'unique(course_id, name)', 'Nama modul harus unik dalam satu kursus!'),
    ]

    def _compute_lesson_count(self):
        for rec in self:
            rec.lesson_count = len(rec.lesson_ids)
