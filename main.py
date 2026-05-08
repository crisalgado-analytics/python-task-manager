# Gestor de lista de tareas

tareas = []

while True:
  opcion = input('Ingrese el número de la opcion:\n1. Agregar tarea\n2. Ver lista de tareas\n3. Marcar estado de la tarea\n4. Eliminar una tarea\n5. Cerrar el programa\n').strip()
  # Pregunta siempre una opción

  match opcion:
    case '1': # Agregar tareas
      tarea = input('Ingrese la tarea: ')
      estado = input('Ingrese el estado de la tarea (completada / pendiente): ').strip().lower()

      if estado == 'completada'.strip().lower(): # Valida información y convierte a booleano
        estado = True
      elif estado == 'pendiente'.strip().lower():
        estado = False
      else:
        print('Ingrese un estado valido')
        continue

      tareas.append({'Tarea': tarea, 'Estado': estado}) # Agrega la tarea a la lista

    case '2': # Ver la lista de tareas
      if len(tareas) == 0: # Valida si la lista esta vacia
        print('No hay tareas')
      else:
        for i, deber in enumerate(tareas, start=1): # Enumera la lista y extrae los valores del dict
          nombre_estado = 'Completada' if deber['Estado'] == True else 'Pendiente' # Valida el estado de la tarea  # noqa: E712
          print(f'Indice: {i:<5} | Tarea: {deber["Tarea"]:<20} | Estado: {nombre_estado:<20}')

    case '3': # Marcar el estado de la tarea
      for i, deber in enumerate(tareas, start=1): # Enumera la lista y extrae los valores del dict
        nombre_estado = 'Completada' if deber['Estado'] == True else 'Pendiente' # Valida el estado de la tarea  # noqa: E712
        print(f'Indice: {i:<5} | Tarea: {deber["Tarea"]:<20} | Estado: {nombre_estado:<20}')

      marcar = input('Ingrese el número de indice de la tarea: ').strip()

      if marcar.isdigit(): # Valida si la información
        marcar = int(marcar)

        if 1 <= marcar <= len(tareas): # Valida si el indice existe
          tarea_seleccionada = tareas[marcar - 1] # Obtiene la tarea
          tarea_seleccionada['Estado'] = not tarea_seleccionada['Estado'] # Si el indice coincide con la tarea registrada cambia el estado

          print(f'✅ Tarea {tarea_seleccionada['Tarea']} actualizada')

        else:
          print('❌ El indice no esta en la lista')
      else:
        print('❌ Ingrese un número valido')


    case '4': # Eliminar tarea de la lista
      for i, deber in enumerate(tareas, start=1): # Enumera la lista y extrae los valores del dict
        print(f'Indice: {i:<5} | Tarea: {deber["Tarea"]:<20} | Estado: {nombre_estado:<20}')

      eliminar = input('Ingrese el número de indice de la tarea: ').strip()

      if eliminar.isdigit():
        eliminar = int(eliminar)

        if 1 <= eliminar <= len(tareas):
          tareas.pop(eliminar - 1)
          print('✅ Tarea eliminada')
        else:
          print('❌ El indice no esta en la lista')
      else:
        print('❌ Ingrese un número valido')

    case '5': # Cerrar el programa
      print('Se cerro el programa')
      break

    case _: # Opcion invalida
       print('Opcion invalida, debes escribir el indice de la opción')