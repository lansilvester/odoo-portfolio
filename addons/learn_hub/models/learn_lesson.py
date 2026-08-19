# -*- coding: utf-8 -*-
from odoo import models, fields


class LearnLesson(models.Model):
    _name = 'learn.lesson'
    _description = 'Materi Pembelajaran'
    _order = 'sequence, name'

    name = fields.Char(string='Judul Materi', required=True)
    sequence = fields.Integer(string='Urutan', default=10)

    module_id = fields.Many2one('learn.module', string='Modul', required=True, ondelete='cascade')
    course_id = fields.Many2one(related='module_id.course_id', string='Kursus', store=True)
    path_id = fields.Many2one(related='module_id.course_id.path_id', string='Jalur', store=True)

    content = fields.Html(string='Konten Materi')
    lesson_type = fields.Selection([
        ('text', 'Teks'),
        ('video', 'Video'),
        ('lab', 'Praktikum'),
        ('quiz', 'Quiz'),
    ], string='Tipe Materi', default='text')

    video_url = fields.Char(string='URL Video')
    duration_minutes = fields.Integer(string='Durasi (Menit)', default=15)

    is_preview = fields.Boolean(string='Gratis Preview', default=False)
