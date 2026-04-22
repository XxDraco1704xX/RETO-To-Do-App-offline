To-Do(list)-App:



## **PROGRAMA PRINCIPAL**

1. Se le da la bienvenida al usuario
2. Muestra el menú
3. Puede **ingresar** una tarea que tenga pendiente.
4. Verifica si esta en una lista

&#x20; **si** la tarea esta dentro de la lista:

* **muestra** un mensaje alerta diciendo "Ya asignaste esta tarea" o "Ya estás haciendo esta tarea" -> 2 listas

### &#x20;Menu

El usuario ELIGIRÁ entre:

1. Ver tareas pendientes
2. Ingresar una nueva tarea
3. Consultar una tarea que este pospuesta 

3\. Quitar todas las tareas

4\. Agregar varias tareas a la vez.



### **VARIABLES**

* **Lista** por hacer
* **Una variable** que guarde **la tarea actual** que esta haciendo el usuario.
* **Una variable** que guarde la tarea que el usuario ingreso



### **FUNCIONES**

El apartado que definirá lo que hará el menú.

DEFINO **ver tareas pendientes:**

&#x20;**1. Imprime** la lista donde el usuario tiene guardadas las tareas



DEFINO **ingresar una nueva tarea**

&#x20;**1.** Deja que el usuario ingrese su tarea con \_input\_ 

&#x20;2. Empieza a validar si la tarea esta dentro de las pospuestas, o en efecto es nueva.



DEFINO **consultar tareas pospuestas:**

* Le mostrará al usuario que tareas tiene por hacer imprimiendo la lista POR\_HACER.
* Si esta haciendo alguna tarea **entonces** le mostrará de forma aislada qué tarea esta haciendo. 

2\. Le preguntará si desea hacer alguna 

3\. Validara la respuesta del usuario e imprimirá la tarea del usuario de lo contrario retornara el menú. 

DEFINO **quitar todas las tareas**:

* Agarra la lista de tareas por hacer y las elimina todas.

DEFINO **agregar varias tareas a la vez**:

1. Le indicará al usuario que debe ingresar varias tareas separadas por comas, esto se validará con if-else.

&#x20;











