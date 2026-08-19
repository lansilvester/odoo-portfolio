# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class LearnHubController(http.Controller):

    @http.route('/', type='http', auth='public', website=True)
    def landing_page(self, **kwargs):
        coding_paths = request.env['learn.path'].sudo().search([
            ('path_type', '=', 'coding'),
            ('website_published', '=', True),
        ])
        networking_paths = request.env['learn.path'].sudo().search([
            ('path_type', '=', 'networking'),
            ('website_published', '=', True),
        ])
        return request.render('learn_hub.landing_page', {
            'coding_paths': coding_paths,
            'networking_paths': networking_paths,
        })

    @http.route('/curriculum', type='http', auth='public', website=True)
    def all_curriculum(self, **kwargs):
        coding_paths = request.env['learn.path'].sudo().search([
            ('path_type', '=', 'coding'),
            ('website_published', '=', True),
        ])
        networking_paths = request.env['learn.path'].sudo().search([
            ('path_type', '=', 'networking'),
            ('website_published', '=', True),
        ])
        return request.render('learn_hub.all_curriculum_page', {
            'coding_paths': coding_paths,
            'networking_paths': networking_paths,
        })

    @http.route('/curriculum/<string:path_code>', type='http', auth='public', website=True)
    def curriculum_detail(self, path_code, **kwargs):
        path = request.env['learn.path'].sudo().search([
            ('code', '=', path_code),
            ('website_published', '=', True),
        ], limit=1)
        if not path:
            return request.redirect('/curriculum')
        courses = request.env['learn.course'].sudo().search([
            ('path_id', '=', path.id),
            ('website_published', '=', True),
        ])
        return request.render('learn_hub.curriculum_page', {
            'path': path,
            'courses': courses,
        })

    @http.route('/course/<int:course_id>', type='http', auth='public', website=True)
    def course_detail(self, course_id, **kwargs):
        course = request.env['learn.course'].sudo().browse(course_id)
        if not course.exists() or not course.website_published:
            return request.redirect('/curriculum')
        return request.render('learn_hub.course_detail_page', {
            'course': course,
        })
