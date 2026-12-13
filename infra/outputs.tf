output "function_app_url" {
  value = "https://${azurerm_container_app.func.ingress[0].fqdn}"
}
