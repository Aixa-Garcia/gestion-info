# -*- coding: utf-8 -*-
from odoo import models, fields

class Equipo(models.Model):
    _name = 'info.equipo'
    _description = 'Equipo INFO'
    _order = 'ubicacion, nombre'

    nombre = fields.Char(string='Nombre del equipo', required=True)
    codigo = fields.Char(string='Código', required=True)
    tipo = fields.Selection([
        ('pc', 'PC Sobremesa'),
        ('portatil', 'Portátil'),
        ('servidor', 'Servidor'),
        ('switch', 'Switch'),
        ('router', 'Router'),
        ('impresora', 'Impresora'),
        ('otro', 'Otro'),
    ], string='Tipo', required=True, default='pc')
    ubicacion = fields.Selection([
        ('aula1', 'Aula 1'),
        ('aula2', 'Aula 2'),
        ('aula3', 'Aula 3'),
        ('servidores', 'Sala de Servidores'),
        ('almacen', 'Almacén'),
    ], string='Ubicación', required=True, default='aula1')
    sistema_operativo = fields.Selection([
        ('windows10', 'Windows 10'),
        ('windows11', 'Windows 11'),
        ('ubuntu', 'Ubuntu Linux'),
        ('debian', 'Debian Linux'),
        ('otro', 'Otro'),
    ], string='Sistema Operativo', default='windows10')
    descripcion = fields.Text(string='Descripción')
    tecnico_id = fields.Many2one('info.tecnico', string='Técnico responsable', ondelete='set null')
    estado = fields.Selection([
        ('operativo', 'Operativo'),
        ('mantenimiento', 'En mantenimiento'),
        ('averiado', 'Averiado'),
        ('baja', 'Dado de baja'),
    ], string='Estado', default='operativo')
    fecha_adquisicion = fields.Date(string='Fecha de adquisición')
    color = fields.Integer(string='Color')
