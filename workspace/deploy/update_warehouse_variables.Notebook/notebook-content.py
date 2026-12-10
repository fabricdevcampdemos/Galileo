# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "4c55efee-1b86-49d7-a1d6-6b1f9f6e3479",
# META       "default_lakehouse_name": "deployment_logs",
# META       "default_lakehouse_workspace_id": "00000000-0000-0000-0000-000000000000",
# META       "known_lakehouses": [
# META         {
# META           "id": "4c55efee-1b86-49d7-a1d6-6b1f9f6e3479",
# META           "workspace_id": "00000000-0000-0000-0000-000000000000"
# META         }
# META       ]
# META     },
# META     "environment": {
# META       "environmentId": "b4ed7e7a-c771-4362-8857-98f5e329fe44",
# META       "workspaceId": "6f391243-5154-4a6f-8d36-7854c1f045ef"
# META     }
# META   }
# META }

# CELL ********************

from fabric_devops import AppLogger, FabricRestApi

AppLogger.log_step('Running deployment job to update variables for warehouse id and sql endpoint')

variable_library = FabricRestApi.get_item_by_name('environment_settings', 'VariableLibrary')
warehouse = FabricRestApi.get_item_by_name('sales', 'Warehouse')

warehouse_id = warehouse['id']
warehouse_sql_endpoint = FabricRestApi.get_sql_endpoint_for_warehouse(warehouse['id'])

variable_updates = {
    'gold_warehouse_id': warehouse_id,
    'gold_warehouse_sql_endpoint': warehouse_sql_endpoint
}

FabricRestApi.add_or_update_environment_variables(variable_library, variable_updates)

AppLogger.log_substep('Variable library successfully updated')


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
