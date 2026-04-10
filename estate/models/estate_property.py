from odoo import models, fields
from datetime import timedelta

class EstateProperty(models.Model):
  _name="estate.property"
  _description="Real Estate Property"

 # Basic Fields
  name = fields.Char(string="Property Name", required=True)
  description = fields.Text(string="Description")
  postcode = fields.Char(string="Postcode")
  date_availability = fields.Date(
    string="Available From",
    copy=False,
    default=lambda self: fields.Date.today() + timedelta(days=90),
    )
  expected_price = fields.Float(string="Expected Price", required=True)
  selling_price = fields.Float(string="Selling Price",readOnly=True,copy=False)
  bedrooms = fields.Integer(string="Bedrooms",default=2)
  living_area = fields.Integer(string="Living Area (sqm)")
  facades = fields.Integer(string="Facades")
  garage = fields.Boolean(string="Garage")
  garden = fields.Boolean(string="Garden")
  garden_area = fields.Integer(string="Garden Area (sqm)")
  garden_orientation = fields.Selection(
      string="Garden Orientation",
      selection=[
          ('north', 'North'), # (stored in db , showed to user)
          ('south', 'South'),
          ('east', 'East'),
          ('west', 'West')
      ],
      help="Direction the garden faces"
  )
  active=fields.Boolean(default=True)
  state=fields.Selection(
    [
        ('new', 'New'),
        ('offer_received', 'Offer Received'),
        ('offer_accepted', 'Offer Accepted'),
        ('sold', 'Sold'),
        ('cancelled', 'Cancelled'),
  ],
  default='new',
  required=True,
  copy=False
  )