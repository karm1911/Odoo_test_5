import json
import logging
from odoo import http
from odoo.http import request, Response
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class TeacherController(http.Controller):

    def _response(self, success=True, data=None, error=None):
        return {
            'success': success,
            'data': data,
            'error': error
        }



    @http.route('/api/v1/teachers', type='http', auth='public', methods=['GET'], csrf=False)
    def get_teachers(self, **kwargs):
        try:
            page = int(kwargs.get('page', 1))
            limit = int(kwargs.get('limit', 10))
            offset = (page - 1) * limit

            Teacher = request.env['school.teacher'].sudo()
            teachers = Teacher.search([], limit=limit, offset=offset)
            total = Teacher.search_count([])

            data = {
                'items': [{'id': t.id, 'name': t.name, 'subject': t.subject, 'email': t.email} for t in teachers],
                'pagination': {
                    'page': page,
                    'limit': limit,
                    'total': total,
                    'pages': (total + limit - 1) // limit if limit else 1
                }
            }
            return Response(json.dumps(self._response(success=True, data=data)), content_type='application/json')
        except Exception as e:
            return Response(json.dumps(self._response(success=False, error=str(e))), status=500, content_type='application/json')

    @http.route('/api/v1/teachers', type='http', auth='public', methods=['POST'], csrf=False)
    def create_teacher(self, **kwargs):
        try:
            # Parse body
            body = request.httprequest.data
            try:
                data = json.loads(body)
            except json.JSONDecodeError:
                return Response(json.dumps(self._response(success=False, error="Invalid JSON")), status=400, content_type='application/json')

            # Validation
            name = data.get('name')
            if not name:
                return Response(json.dumps(self._response(success=False, error="Missing required field: name")), status=400, content_type='application/json')
            
            email = data.get('email')
            if email:
                existing = request.env['school.teacher'].sudo().search([('email', '=', email)], limit=1)
                if existing:
                    return Response(json.dumps(self._response(success=False, error="Teacher with this email already exists")), status=409, content_type='application/json')


            # Create
            teacher = request.env['school.teacher'].sudo().create({
                'name': name,
                'subject': data.get('subject'),
                'email': email
            })


            return Response(json.dumps(self._response(success=True, data={'id': teacher.id, 'message': 'Teacher created'})), status=201, content_type='application/json')

        except Exception as e:
             _logger.exception("Error in create_teacher")
             return Response(json.dumps(self._response(success=False, error=str(e))), status=500, content_type='application/json')
