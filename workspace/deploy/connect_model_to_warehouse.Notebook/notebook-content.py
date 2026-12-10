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

from fabric_devops import AppLogger, FabricRestApi, PowerBiRestApi

AppLogger.log_step('Running deployment job to connect semantic model to warehouse')

try:

  model = FabricRestApi.get_item_by_name('Product Sales Model', 'SemanticModel')
  warehouse = FabricRestApi.get_item_by_name('sales', 'Warehouse')

  FabricRestApi.update_model_with_warehouse_sql_datasource(model, warehouse)

  sql_datasource = PowerBiRestApi.get_sql_dataource_from_semantic_model(model['id'])

  connection = FabricRestApi.create_sql_connection_with_workspace_identity(
      sql_datasource['server'],
      sql_datasource['database'],
      warehouse)

  AppLogger.log_substep('Binding semantic model to ADLS connection')
  PowerBiRestApi.bind_semantic_model_to_connection(model['id'], connection['id'])

  AppLogger.log_substep('Refreshing imported data for semantic model')
  PowerBiRestApi.refresh_semantic_model(model['id'])

  AppLogger.log_substep('Deployment job completed successfully')

except Exception as ex:
    AppLogger.log_exception(ex)
    raise

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
