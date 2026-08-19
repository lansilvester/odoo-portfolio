# -*- coding: utf-8 -*-
from odoo import models, fields, tools


class EducationProgramReport(models.Model):
    _name = 'education.program.report'
    _description = 'Laporan Program Pendidikan'
    _auto = False
    _order = 'program_name'

    program_id = fields.Many2one('education.program', string='Program', readonly=True)
    program_name = fields.Char(string='Nama Program', readonly=True)
    program_code = fields.Char(string='Kode', readonly=True)
    level = fields.Selection([
        ('sd', 'SD'), ('smp', 'SMP'), ('sma', 'SMA'),
        ('smk', 'SMK'), ('kursus', 'Kursus'), ('lainnya', 'Lainnya'),
    ], string='Jenjang', readonly=True)
    category = fields.Selection([
        ('akademik', 'Akademik'), ('teknis', 'Teknis'),
        ('olahraga', 'Olahraga'), ('seni', 'Seni'), ('teknologi', 'Teknologi'),
    ], string='Kategori', readonly=True)
    state = fields.Selection([
        ('draft', 'Draft'), ('active', 'Aktif'),
        ('full', 'Penuh'), ('closed', 'Ditutup'),
    ], string='Status Program', readonly=True)

    total_enrollment = fields.Integer(string='Total Pendaftar', readonly=True)
    confirmed_enrollment = fields.Integer(string='Dikonfirmasi', readonly=True)
    paid_enrollment = fields.Integer(string='Dibayar', readonly=True)
    active_enrollment = fields.Integer(string='Aktif', readonly=True)
    cancelled_enrollment = fields.Integer(string='Dibatalkan', readonly=True)
    capacity = fields.Integer(string='Kuota', readonly=True)
    occupancy_rate = fields.Float(string='Okupansi (%)', readonly=True)

    price = fields.Float(string='Biaya', readonly=True)
    total_revenue = fields.Float(string='Total Pendapatan', readonly=True)

    enrollment_date = fields.Date(string='Tanggal Pendaftaran', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    row_number() OVER () AS id,
                    ep.id AS program_id,
                    ep.name AS program_name,
                    ep.code AS program_code,
                    ep.level,
                    ep.category,
                    ep.state,
                    ep.capacity,
                    ep.price,
                    COALESCE(ee.total, 0) AS total_enrollment,
                    COALESCE(ee.confirmed, 0) AS confirmed_enrollment,
                    COALESCE(ee.paid, 0) AS paid_enrollment,
                    COALESCE(ee.active_count, 0) AS active_enrollment,
                    COALESCE(ee.cancelled, 0) AS cancelled_enrollment,
                    CASE WHEN ep.capacity > 0
                        THEN ROUND((COALESCE(ee.confirmed, 0)::numeric / ep.capacity) * 100, 1)
                        ELSE 0
                    END AS occupancy_rate,
                    COALESCE(ee.confirmed, 0) * ep.price AS total_revenue,
                    ee.latest_date AS enrollment_date
                FROM education_program ep
                LEFT JOIN (
                    SELECT
                        program_id,
                        COUNT(*) AS total,
                        COUNT(*) FILTER (WHERE state = 'confirmed') AS confirmed,
                        COUNT(*) FILTER (WHERE state = 'paid') AS paid,
                        COUNT(*) FILTER (WHERE state = 'active') AS active_count,
                        COUNT(*) FILTER (WHERE state = 'cancelled') AS cancelled,
                        MAX(enrollment_date) AS latest_date
                    FROM education_enrollment
                    GROUP BY program_id
                ) ee ON ee.program_id = ep.id
            )
        """ % self._table)
