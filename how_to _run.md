1. In `C:\Users\krisha\Documents\odoo_folder\odoo`:
  you can run this command on its terminal without changing its **config file** as it **overrides** config file.
  ```python odoo-bin --addons-path="addons,../tutorials" -d odoo-test -u estate```
  
  instead you can Update config file(odoo.conf):
  ```addons_path = C:\Users\krisha\Documents\odoo_folder\odoo\addons,C:\Users\krisha\Documents\odoo_folder\tutorials```
  
  then run following command:
    ```python odoo-bin -d odoo-test -u estate```

2. the web URL where your local Odoo server runs:
  `http://localhost:8069/`

## Without `-c odoo.conf`, Odoo only looks in the default `addons` folder. It won't look in your `tutorials` folder, so it won't find the `estate` module. so run this command:
  ```python odoo-bin -c odoo.conf -d odoo-test -u estate```

  **NOTE: Run the command with `-i estate` instead of `-u estate` the very first time**

## If this is the FIRST time you are adding this module to the database:
  ```python odoo-bin -c odoo.conf -d odoo-test -i estate```

  ### Once the server has finished loading, open your database console:
  ```psql -d odoo-test -U odoo```
  where `odoo` is the user specified in `odoo.conf`, When it asks for a password, type: `odoo123`

  ### In your psql window and run
  ```SELECT count(*) FROM estate_property;```

  ### To check the structure (the columns, data types, and constraints) of a table in PostgreSQL, you use the `\d` (describe) command.
  ```\d estate_property```

  ### If you want to see even more details (like indexes or foreign keys), you can use:
  ```\d+ estate_property```
