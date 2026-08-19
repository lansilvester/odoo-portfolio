# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import json


class LokonEducationController(http.Controller):

    @http.route('/programs', type='http', auth='public', website=True, sitemap=True)
    def programs_list(self, **kwargs):
        programs = request.env['education.program'].sudo().search([
            ('website_published', '=', True),
            ('state', '=', 'active'),
        ])
        return request.render('lokon_education.programs_page', {
            'programs': programs,
        })

    @http.route('/program/<model("education.program"):program>', type='http', auth='public', website=True)
    def program_detail(self, program, **kwargs):
        return request.render('lokon_education.program_detail', {
            'program': program,
        })

    @http.route('/program/<model("education.program"):program>/enroll', type='http', auth='public', website=True)
    def program_enroll_form(self, program, **kwargs):
        if program.available_slots <= 0:
            return request.redirect(f'/program/{program.id}')
        return request.render('lokon_education.enrollment_form', {
            'program': program,
        })

    @http.route('/program/enroll/submit', type='http', auth='public', website=True, methods=['POST'], csrf=True)
    def program_enroll_submit(self, **post):
        program_id = int(post.get('program_id', 0))
        program = request.env['education.program'].sudo().browse(program_id)

        if not program.exists() or program.available_slots <= 0:
            return request.redirect('/programs')

        enrollment = request.env['education.enrollment'].sudo().create({
            'program_id': program.id,
            'student_name': post.get('student_name', ''),
            'student_nisn': post.get('student_nisn', ''),
            'student_birth_date': post.get('student_birth_date') or False,
            'student_gender': post.get('student_gender', ''),
            'student_address': post.get('student_address', ''),
            'parent_name': post.get('parent_name', ''),
            'parent_phone': post.get('parent_phone', ''),
            'parent_email': post.get('parent_email', ''),
        })

        return request.render('lokon_education.enrollment_success', {
            'enrollment': enrollment,
        })

    @http.route('/api/programs', type='http', auth='public', methods=['GET'], csrf=False)
    def api_get_programs(self, **kwargs):
        programs = request.env['education.program'].sudo().search_read(
            [('website_published', '=', True), ('state', '=', 'active')],
            ['name', 'code', 'description', 'level', 'category', 'price', 'monthly_fee', 'capacity', 'enrolled_count', 'available_slots']
        )
        return request.make_json_response({
            'status': 'ok',
            'data': programs,
        })

    @http.route('/api/programs/<int:program_id>', type='http', auth='public', methods=['GET'], csrf=False)
    def api_get_program(self, program_id, **kwargs):
        program = request.env['education.program'].sudo().browse(program_id)
        if not program.exists():
            return request.make_json_response({'status': 'error', 'message': 'Program not found'}, status=404)

        data = program.read(['name', 'code', 'description', 'level', 'category', 'price', 'monthly_fee', 'capacity', 'enrolled_count', 'available_slots'])[0]
        return request.make_json_response({
            'status': 'ok',
            'data': data,
        })

    @http.route('/api/programs/enroll', type='http', auth='public', methods=['POST'], csrf=False)
    def api_enroll(self, **post):
        data = json.loads(request.httprequest.data)
        program_id = data.get('program_id')
        program = request.env['education.program'].sudo().browse(program_id)

        if not program.exists():
            return {'status': 'error', 'message': 'Program not found'}
        if program.available_slots <= 0:
            return {'status': 'error', 'message': 'Program is full'}

        enrollment = request.env['education.enrollment'].sudo().create({
            'program_id': program.id,
            'student_name': data.get('student_name', ''),
            'student_nisn': data.get('student_nisn', ''),
            'student_birth_date': data.get('student_birth_date', False),
            'student_gender': data.get('student_gender', ''),
            'student_address': data.get('student_address', ''),
            'parent_name': data.get('parent_name', ''),
            'parent_phone': data.get('parent_phone', ''),
            'parent_email': data.get('parent_email', ''),
        })

        return request.make_json_response({
            'status': 'ok',
            'enrollment_id': enrollment.id,
            'enrollment_name': enrollment.name,
            'message': 'Enrollment created successfully',
        })

    @http.route('/webhook/enrollment/status', type='http', auth='public', methods=['POST'], csrf=False)
    def webhook_enrollment_status(self, **kwargs):
        """Webhook endpoint untuk menerima update status pendaftaran dari sistem eksternal.
        Contoh: integrasi payment gateway yang mengirim notifikasi pembayaran.
        """
        data = json.loads(request.httprequest.data)
        token = data.get('token', '')
        expected_token = request.env['ir.config_parameter'].sudo().get_param('lokon_education.webhook_token', 'lokon-webhook-secret-2024')

        if token != expected_token:
            return request.make_json_response({'status': 'error', 'message': 'Invalid token'}, status=403)

        enrollment_id = data.get('enrollment_id')
        new_status = data.get('status')

        if not enrollment_id or not new_status:
            return request.make_json_response({'status': 'error', 'message': 'Missing enrollment_id or status'}, status=400)

        valid_states = ['draft', 'confirmed', 'paid', 'active', 'cancelled']
        if new_status not in valid_states:
            return request.make_json_response({'status': 'error', 'message': f'Invalid status. Must be one of: {", ".join(valid_states)}'}, status=400)

        enrollment = request.env['education.enrollment'].sudo().browse(int(enrollment_id))
        if not enrollment.exists():
            return request.make_json_response({'status': 'error', 'message': 'Enrollment not found'}, status=404)

        enrollment.sudo().write({'state': new_status})

        return request.make_json_response({
            'status': 'ok',
            'enrollment_id': enrollment.id,
            'new_state': new_status,
            'message': f'Enrollment status updated to {new_status}',
        })

    @http.route('/webhook/enrollment/callback', type='http', auth='public', methods=['GET', 'POST'], csrf=False)
    def webhook_enrollment_callback(self, **kwargs):
        """Webhook callback untuk menerima data dari sistem pihak ketiga.
        Contoh: notifikasi dari SMS gateway atau email service.
        Mendukung both GET (query params) dan POST (JSON body).
        """
        if request.httprequest.method == 'POST':
            data = request.jsonrequest
        else:
            data = kwargs

        enrollment_name = data.get('enrollment_name', '')
        callback_status = data.get('status', '')
        callback_message = data.get('message', '')

        if not enrollment_name:
            return request.make_json_response({
                'status': 'error',
                'message': 'Missing enrollment_name parameter',
            }, status=400)

        enrollment = request.env['education.enrollment'].sudo().search([
            ('name', '=', enrollment_name),
        ], limit=1)

        if not enrollment:
            return request.make_json_response({
                'status': 'error',
                'message': f'Enrollment {enrollment_name} not found',
            }, status=404)

        enrollment.message_post(
            body=f'<b>Webhook Callback:</b><br/>'
                 f'Status: {callback_status}<br/>'
                 f'Message: {callback_message}',
        )

        return request.make_json_response({
            'status': 'ok',
            'enrollment_id': enrollment.id,
            'message': 'Callback processed successfully',
        })
