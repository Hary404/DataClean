import pandas as pd

# Cuatro clientes ficticios con errores a propósito
clientes = pd.DataFrame({
    "tipo_documento": ["CC", "CC", "CE", "CC"],
    "numero_documento": ["00123", "456", "789", "00123"],
    "nombre": ["María Pérez", "  juan   gómez ", "Ana Ruiz", "María Pérez"],
    "correo": ["maria@example.com", "juan@example", None, "maria@example.com"],
    "ciudad": ["Bogotá", "bogota", "Medellín", "Bogotá"],
})

print(clientes)

print("\nValores vacíos por columna:")
print(clientes.isna().sum())

documento = ["tipo_documento", "numero_documento"]
repetidos = clientes[clientes.duplicated(subset=documento, keep=False)]
print("\nDocumentos repetidos:")
print(repetidos)