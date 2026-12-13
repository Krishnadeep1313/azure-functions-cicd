resource "azurerm_resource_group" "rg" {
  name     = "rg-krishfunc-cicd"
  location = "eastus"
}

resource "azurerm_storage_account" "sa" {
  name                     = "stkrishfuncjq5p29"
  resource_group_name      = azurerm_resource_group.rg.name
  location                 = azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
}

resource "azurerm_container_app_environment" "env" {
  name                = "cae-krishfunc-cicd"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
}

resource "azurerm_container_app" "func" {
  name                         = "ca-krishfunc-cicd"
  container_app_environment_id = azurerm_container_app_environment.env.id
  resource_group_name          = azurerm_resource_group.rg.name
  revision_mode                = "Single"

  template {
    min_replicas = 1
    max_replicas = 2

    container {
      name   = "python-func"
      image  = "mcr.microsoft.com/azure-functions/python:4-python3.11"
      cpu    = 0.5
      memory = "1.0Gi"

      env {
        name  = "AzureWebJobsStorage"
        value = azurerm_storage_account.sa.primary_connection_string
      }
      env {
        name  = "FUNCTIONS_WORKER_RUNTIME"
        value = "python"
      }
      env {
        name  = "AzureWebJobsFeatureFlags"
        value = "EnableWorkerIndexing"
      }
    }
  }

  ingress {
    external_enabled = true
    target_port      = 80
    traffic_weight {
      latest_revision = true
      percentage      = 100
    }
  }
}
