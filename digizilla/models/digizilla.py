from odoo import models, fields

class Digizilla(models.Model):
    _name="digizilla.model"
    _description="Digizilla Model"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name=fields.Char(string="Name", required=True, tracking=True)
    gender=fields.Selection([
        ('male',"Male"),
        ('female',"Female"),
        ('other',"Other"),
    ],string="Gender", tracking=True)
    country=fields.Char(string="Country",tracking=True)
    joining_date=fields.Date(string="Joining Date",tracking=True)
    tags=fields.Many2many('digizilla.tag',string="Tags",tracking=True)

    customers = fields.Many2many(
        'res.partner',
        string ='Customers',
        tracking=True
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        tracking=True,
    )
    notes = fields.Text(string="Notes",tracking=True)
    comments = fields.Char(string="Comments",tracking=True)

    def print_digizilla_report(self):
        return self.env.ref('digizilla.action_report_digizilla').report_action(self)
    
class DigizillaTag(models.Model):
    _name="digizilla.tag"
    _description="Digizilla Tag"

    name=fields.Char(string="Tag Name", required=True)