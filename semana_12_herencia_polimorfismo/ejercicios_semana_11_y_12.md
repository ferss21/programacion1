# Diez ejercicios: repaso de semanas 11 y 12

Estos ejercicios se trabajan en la carpeta de semana 12 y combinan clases y objetos (semana 11) con herencia y polimorfismo (semana 12). Resuélvelos en archivos Python separados. En los ejercicios 6 al 10, usa al menos una clase base, dos subclases y una lista polimórfica.

## Clases y objetos

1. **Estudiantes:** crea una clase `Estudiante` con nombre y carrera. Agrega un método para cambiar la carrera y otro para mostrar los datos. Crea tres estudiantes.
2. **Productos:** crea una clase `Producto` con nombre, precio y cantidad. Implementa el subtotal y un método que aplique un descuento indicado como porcentaje. Crea varios productos y muestra sus subtotales.
3. **Tickets:** crea una clase `Ticket` con número, título y estado. Permite cambiarlo entre `Abierto`, `En proceso` y `Cerrado`, validando que el nuevo estado exista. Crea cuatro tickets y cuenta los pendientes.
4. **Equipos prestados:** modela un equipo con código, descripción y disponibilidad. Incluye métodos para prestar y devolver; evita prestar uno ocupado o devolver uno disponible.
5. **Cuenta de ahorro:** crea una clase con titular y saldo. Agrega métodos para depositar y retirar; rechaza montos no positivos y retiros mayores al saldo. Muestra el saldo final de tres cuentas.

## Herencia y polimorfismo

6. **Tickets especializados:** crea `Ticket` y subclases `TicketUrgente` y `TicketConsulta`. Usa `super()` para inicializar los datos comunes y sobrescribe `tiempo_estimado()`. Recorre todos los tickets llamando a ese método.
7. **Personal del centro:** crea `Empleado` y subclases `Docente` y `Asistente`. Cada una implementa `calcular_pago()` de forma distinta. Guarda varios empleados en una lista y muestra su pago.
8. **Vehículos:** crea `Vehiculo`, `Automovil` y `Motocicleta`. Sobrescribe `descripcion()` para incluir datos propios. Imprime las descripciones recorriendo una sola lista.
9. **Notificaciones:** crea una clase base con destinatario y mensaje, y subclases para correo y SMS. Cada canal sobrescribe `enviar()`. Agrega también una notificación de aplicación como tercera subclase.
10. **Figuras:** crea una clase base y subclases para rectángulo, círculo y triángulo. Cada una sobrescribe `calcular_area()`. Guarda las figuras en una lista y muestra cada área.

## Criterios de revisión

- Cada clase tiene atributos y métodos relacionados con su responsabilidad.
- Las subclases reutilizan la inicialización común con `super()` cuando corresponde.
- El recorrido polimórfico llama al mismo método sin usar `type()` ni `isinstance()`.
- Cada ejercicio incluye objetos de ejemplo y una salida que permite comprobar el resultado.
