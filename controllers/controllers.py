# -*- coding: utf-8 -*-
# from odoo import http


# class Sponsoring(http.Controller):
#     @http.route('/sponsoring/sponsoring', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sponsoring/sponsoring/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sponsoring.listing', {
#             'root': '/sponsoring/sponsoring',
#             'objects': http.request.env['sponsoring.sponsoring'].search([]),
#         })

#     @http.route('/sponsoring/sponsoring/objects/<model("sponsoring.sponsoring"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sponsoring.object', {
#             'object': obj
#         })

