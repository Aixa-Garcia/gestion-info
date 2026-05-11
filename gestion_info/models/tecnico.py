# -*- coding: utf-8 -*-
from odoo import models, fields

class Tecnico(models.Model):
    _name = 'info.tecnico'
    _description = 'Técnico INFO'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre completo', required=True)
    email = fields.Char(string='Email')
    telefono = fields.Char(string='Teléfono')
    especialidad = fields.Selection([
        ('redes', 'Redes'),
        ('sistemas', 'Sistemas'),
        ('seguridad', 'Seguridad'),
        ('desarrollo', 'Desarrollo'),
        ('soporte', 'Soporte Técnico'),
        ('otros', 'Otros'),
    ], string='Especialidad', default='soporte')
    activo = fields.Boolean(string='Activo', default=True)
    notas = fields.Text(string='Notas')

    # Relación inversa: equipos que gestiona este técnico
    equipo_ids = fields.One2many('info.equipo', 'tecnico_id', string='Equipos asignados')
    equipos_count = fields.Integer(string='Nº de equipos', compute='_compute_equipos_count')

    def _compute_equipos_count(self):
        for record in self:
            record.equipos_count = len(record.equipo_ids)
