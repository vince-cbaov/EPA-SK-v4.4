output "vm_public_ip" {
  value = azurerm_linux_virtual_machine.vm.public_ip_address
}

output "sql_server_name" {
  value = azurerm_mssql_server.sql.name
}