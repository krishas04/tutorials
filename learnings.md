**Date: 24 feb,2026**
**Chapter 1: Architecture Overview**

1. `Three-Tier Architecture`
Odoo follows a modular, three-tier structure:
`Presentation Tier`: HTML5, JavaScript, and CSS.
*Note: Odoo is transitioning from legacy JS to the OWL (Odoo Web Library) framework.*
`Logic Tier`: Exclusively Python. This layer handles the business rules.
`Data Tier`: PostgreSQL RDBMS.

2. `Modules & Apps`
Everything in Odoo is a module (also called addons).
`Module`: A collection of functions and data targeting a specific purpose.
`App`: A module that is flagged as a main user-facing application (e.g., "Accounting" or "CRM").
`addons_path`: The directory where the Odoo server looks for these modules.

3. `Composition of a Module`
A module can contain:
`Business Objects`: Python classes mapped to the database via the ORM (Object-Relational Mapping).
`Object Views`: XML files defining the User Interface (UI).
`Data Files`: XML or CSV files for configuration, security rules, and demonstration data.
`Web Controllers`: Python code to handle browser requests (routing).
`Static Web Data`: Images, CSS, or JS files.

4. `Standard Module Structure`
A typical module directory looks like this:
your_module/
```
├── models/             # Business objects (Python)
│   ├── *.py
│   └── __init__.py
├── data/               # Configuration/Demo data (XML)
│   └── *.xml
├── views/              # UI Definitions (XML)
│   └── *.xml
├── __init__.py         # Imports Python packages
└── __manifest__.py     # Module metadata (name, version, dependencies)
```

5. Odoo Editions
`Community`: Open-source version.
`Enterprise`: Licensed version. Technical difference: Enterprise is simply a set of extra modules installed on top of the Community modules.


**Chapter 2: A New Application (Real Estate)**
1. `Project Goal: Real Estate Advertisement`
The tutorial focuses on building a Real Estate module from scratch.
Purpose: Manage property listings, types, and offers.
Key Logic: Sellers can accept/refuse offers; buyers can bid above or below price.

2. `Preparing the Addon Directory`
Every Odoo module must reside in a folder within the addons_path.
Module Name: estate
Location: /home/$USER/src/tutorials/estate

3. `The Minimum Skeleton`
A module requires at least two files to be recognized by Odoo:
- __init__.py: Tells Python the directory is a package. Can remain empty for now.
- __manifest__.py: The "ID Card" of the module. It contains metadata and configuration.

The __manifest__.py File
This file is a Python dictionary. Key fields learned:
- `name`: (Required) The display name of the module.
- `depends`: A list of other modules required for this one to work (e.g., ['base']).
- `application`: A boolean (True/False). If True, the module is categorized as an App (main business logic) rather than just a technical module.
- `installable`: (Implied) If the module can be installed.

Example Manifest:
{
    'name': 'Real Estate',
    'depends': ['base'],
    'application': True,
}

4. `How Odoo Handles Dependencies`
Dependencies in Odoo work like Linux package managers (apt, dnf):
If you install estate, Odoo will automatically install all modules in the depends list first.
If a dependency is uninstalled, any module depending on it is also uninstalled.

5. `Getting the Module to Appear`
To see your new module in the Odoo Interface:
Restart the Server: Odoo must scan the directory for new folders.
Enable Developer Mode: Go to Settings -> Activate the developer mode.
Update Apps List:
Go to the Apps menu.
Click Update Apps List (Only visible in Developer Mode).
Search for the module: Remove the default "Apps" filter if application: True was not set, or search for "estate".

6. `Key Takeaways`
Developer Mode is mandatory for administrative tasks like updating the app list.
Setting 'application': True makes the module easier to find in the UI.
Installing an "empty shell" module works, but it won't show any menus or views until they are explicitly defined.

**Pro-Tip**:
- `Issue`: Module not appearing.
- `Solution`: Check if the `addons_path` in the `config file` includes the `parent folder of estate`. Check if `Developer Mode is on`. Ensure __manifest__.py has no syntax errors.


**Date: 25 feb, 2026**
**Chapter 3: Models and Basic Fields**

1. `The ORM (Object-Relational Mapping)`
Odoo uses an `ORM layer` to manage database interactions.
`Why`? It prevents the need to write manual SQL, ensures security, and allows for easy extensibility.
`How`? You define a Python class, and Odoo automatically creates the corresponding table in PostgreSQL.

2. `Defining a Model`
A model is a Python class that inherits from `models.Model`.
- `_name`: (Required) Defines the internal identifier. By convention, use a dot notation (e.g., estate.property). This becomes the table name in the DB (dots are replaced by underscores: estate_property).
- `_description`: (Required) A user-friendly name for the model.

Example Code (models/estate_property.py):
```
from odoo import models, fields

class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Real Estate Property"
```

3. `Module File Structure for Models`
Odoo requires a specific `"import chain"` for the server to find your Python files:
- `estate/__init__.py`: Must contain from . import models.
- `estate/models/__init__.py`: Must contain from . import estate_property.
- `estate/models/estate_property.py`: Contains the actual class logic.

4. `Basic Field Types`
Fields define what data the model stores. Common types used:
- `Char`: Short text (e.g., Postcode).
- `Text`: Long text (e.g., Description).
- `Boolean`: True/False (e.g., Has Garage).
- `Integer`: Whole numbers (e.g., Bedrooms).
- `Float`: Decimal numbers (e.g., Expected Price).
- `Date`: Date picker (e.g., Date Availability).
- `Selection`: A dropdown list of predefined options.
Example: ```garden_orientation = fields.Selection([('north', 'North'), ('south', 'South')], string="Orientation")```

5. `Field Attributes`
You can configure `how fields behave` using parameters:
- `string`: The label shown to the user in the UI.
- `required=True`: Makes the field mandatory (SQL NOT NULL).
- `help`: Adds a tooltip for the user.
- `default`: Sets an initial value for the field.

6. `Automatic Fields`
Odoo automatically creates `5 fields` for every model. You shouldn't define these manually, but you can read them:
- `id`: The unique primary key.
- `create_date / create_uid`: When and by whom the record was created.
- `write_date / write_uid`: When and by whom the record was last updated.

7. `Running & Updating`
Whenever you change Python code in a model:
- Restart the Odoo Server.
- Update the Module. Use the command line for efficiency:

Powershell
```
python odoo-bin -u estate -d your_db_name
ie. python odoo-bin -u estate -d odoo-test
```
`-u estate`: Tells Odoo to update the "estate" module (apply Python/XML changes to the DB).
`-d your_db_name`: Specifies which database to update.