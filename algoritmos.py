# Algoritmos clásicos con menú gráfico usando tkinter
import tkinter as tk
from tkinter import messagebox

def euclides_mcd():
	context = (
		"Algoritmo de Euclides para calcular el Máximo Común Divisor (MCD) de dos números.\n"
		"Este algoritmo recibe dos números enteros y calcula el mayor número que los divide a ambos.\n"
		"Objetivo: Encontrar el MCD de dos números ingresados por el usuario.\n"
		"Por favor, ingrese dos números enteros."
	)
	def calcular():
		try:
			a = int(entry_a.get())
			b = int(entry_b.get())
		except ValueError:
			messagebox.showerror("Error", "Ingrese valores válidos.")
			return
		x, y = a, b
		while b:
			a, b = b, a % b
		messagebox.showinfo("Resultado", f"El MCD de {x} y {y} es {a}")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Algoritmo de Euclides (MCD)")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Primer número:").grid(row=0, column=0, padx=5, pady=2)
	entry_a = tk.Entry(frame, width=10)
	entry_a.grid(row=0, column=1, padx=5, pady=2)
	tk.Label(frame, text="Segundo número:").grid(row=1, column=0, padx=5, pady=2)
	entry_b = tk.Entry(frame, width=10)
	entry_b.grid(row=1, column=1, padx=5, pady=2)
	tk.Button(top, text="Calcular", command=calcular).pack(pady=10)

def criba_eratostenes():
	context = (
		"Criba de Eratóstenes para encontrar todos los números primos hasta un número n.\n"
		"Este algoritmo encuentra todos los números primos menores o iguales a un número n dado.\n"
		"Objetivo: Mostrar todos los números primos hasta el valor n que ingrese el usuario.\n"
		"Por favor, ingrese un número entero mayor o igual a 2."
	)
	def calcular():
		try:
			n = int(entry_n.get())
			if n < 2:
				raise ValueError
		except ValueError:
			messagebox.showerror("Error", "Ingrese un número entero mayor o igual a 2.")
			return
		primos = [True] * (n+1)
		primos[0:2] = [False, False]
		for i in range(2, int(n**0.5)+1):
			if primos[i]:
				for j in range(i*i, n+1, i):
					primos[j] = False
		resultado = [str(i) for i, es_primo in enumerate(primos) if es_primo]
		messagebox.showinfo("Resultado", f"Primos hasta {n}:\n{', '.join(resultado)}")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Criba de Eratóstenes")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Valor de n:").grid(row=0, column=0, padx=5, pady=2)
	entry_n = tk.Entry(frame, width=10)
	entry_n.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Calcular", command=calcular).pack(pady=10)

def seleccion():
	context = (
		"Ordenamiento por Selección: Algoritmo para ordenar una lista de números.\n"
		"Este algoritmo ordena una lista de números de menor a mayor usando el método de selección.\n"
		"Objetivo: Ordenar los números que ingrese el usuario.\n"
		"Por favor, ingrese los números separados por coma en una sola línea."
	)
	def calcular():
		entrada = entry_lista.get()
		if not entrada:
			messagebox.showerror("Error", "Ingrese al menos un número.")
			return
		try:
			arr = [int(x) for x in entrada.split(',')]
		except ValueError:
			messagebox.showerror("Error", "Ingrese solo números separados por coma.")
			return
		for i in range(len(arr)):
			min_idx = i
			for j in range(i+1, len(arr)):
				if arr[j] < arr[min_idx]:
					min_idx = j
			arr[i], arr[min_idx] = arr[min_idx], arr[i]
		messagebox.showinfo("Resultado", f"Lista ordenada: {arr}")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Ordenamiento por Selección")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Números separados por coma:").grid(row=0, column=0, padx=5, pady=2)
	entry_lista = tk.Entry(frame, width=30)
	entry_lista.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Ordenar", command=calcular).pack(pady=10)

def busqueda_binaria():
	context = (
		"Búsqueda Binaria: Busca un elemento en una lista ordenada.\n"
		"Este algoritmo busca un número específico dentro de una lista ordenada de números.\n"
		"Objetivo: Indicar si el número buscado está o no en la lista.\n"
		"Por favor, primero ingrese los números ordenados separados por coma y luego el número a buscar."
	)
	def calcular():
		entrada = entry_lista.get()
		if not entrada:
			messagebox.showerror("Error", "Ingrese al menos un número.")
			return
		try:
			arr = [int(x) for x in entrada.split(',')]
			x = int(entry_buscar.get())
		except ValueError:
			messagebox.showerror("Error", "Ingrese solo números válidos.")
			return
		l, r = 0, len(arr)-1
		encontrado = False
		while l <= r:
			m = (l + r) // 2
			if arr[m] == x:
				encontrado = True
				break
			elif arr[m] < x:
				l = m + 1
			else:
				r = m - 1
		if encontrado:
			messagebox.showinfo("Resultado", f"{x} encontrado en la lista.")
		else:
			messagebox.showinfo("Resultado", f"{x} no está en la lista.")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Búsqueda Binaria")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Números ordenados por coma:").grid(row=0, column=0, padx=5, pady=2)
	entry_lista = tk.Entry(frame, width=30)
	entry_lista.grid(row=0, column=1, padx=5, pady=2)
	tk.Label(frame, text="Número a buscar:").grid(row=1, column=0, padx=5, pady=2)
	entry_buscar = tk.Entry(frame, width=10)
	entry_buscar.grid(row=1, column=1, padx=5, pady=2)
	tk.Button(top, text="Buscar", command=calcular).pack(pady=10)

def fibonacci_iter():
	context = (
		"Sucesión de Fibonacci (Iterativa): Calcula los primeros n términos.\n"
		"La sucesión de Fibonacci es una secuencia de números donde cada número es la suma de los dos anteriores, "
		"comenzando con 0 y 1. Es decir: 0, 1, 1, 2, 3, 5, 8, 13, ...\n"
		"Este algoritmo genera los primeros n términos de la sucesión de Fibonacci usando un método iterativo (no recursivo).\n"
		"Objetivo: Mostrar la secuencia de Fibonacci hasta el término n que ingrese el usuario.\n"
		"Por favor, ingrese un número entero positivo para la cantidad de términos."
	)
	def calcular():
		try:
			n = int(entry_n.get())
			if n <= 0:
				raise ValueError
		except ValueError:
			messagebox.showerror("Error", "Ingrese un número entero positivo.")
			return
		fib = [0, 1]
		for i in range(2, n):
			fib.append(fib[-1] + fib[-2])
		resultado = fib[:n]
		messagebox.showinfo("Resultado", f"{resultado}")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Fibonacci (Iterativa)")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Cantidad de términos:").grid(row=0, column=0, padx=5, pady=2)
	entry_n = tk.Entry(frame, width=10)
	entry_n.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Calcular", command=calcular).pack(pady=10)

def es_palindromo():
	context = (
		"Verificación de Palíndromos: Determina si una palabra o frase es palíndroma.\n"
		"Este algoritmo verifica si una palabra o frase se lee igual de izquierda a derecha que de derecha a izquierda.\n"
		"Objetivo: Indicar si el texto ingresado es un palíndromo.\n"
		"Por favor, ingrese una palabra o frase."
	)
	def calcular():
		texto = entry_texto.get()
		if not texto:
			messagebox.showerror("Error", "Ingrese una palabra o frase.")
			return
		limpio = ''.join(c.lower() for c in texto if c.isalnum())
		if limpio == limpio[::-1]:
			messagebox.showinfo("Resultado", "¡Es un palíndromo!")
		else:
			messagebox.showinfo("Resultado", "No es un palíndromo.")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Verificación de Palíndromos")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Palabra o frase:").grid(row=0, column=0, padx=5, pady=2)
	entry_texto = tk.Entry(frame, width=30)
	entry_texto.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Verificar", command=calcular).pack(pady=10)

def decimal_a_binario():
	context = (
		"Convertir Decimal a Binario: Convierte un número decimal a su representación binaria.\n"
		"Este algoritmo convierte un número decimal (base 10) a su equivalente en binario (base 2).\n"
		"Objetivo: Mostrar el número binario correspondiente al número decimal ingresado.\n"
		"Por favor, ingrese un número entero no negativo."
	)
	def calcular():
		try:
			n = int(entry_n.get())
			if n < 0:
				raise ValueError
		except ValueError:
			messagebox.showerror("Error", "Ingrese un número entero no negativo.")
			return
		binario = bin(n)[2:]
		messagebox.showinfo("Resultado", f"{n} en binario es {binario}")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Decimal a Binario")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Número decimal:").grid(row=0, column=0, padx=5, pady=2)
	entry_n = tk.Entry(frame, width=10)
	entry_n.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Convertir", command=calcular).pack(pady=10)

def numeros_armstrong():
	context = (
		"Números Armstrong: Verifica si un número es un número Armstrong.\n"
		"Un número Armstrong es aquel que es igual a la suma de sus dígitos elevados a la cantidad de dígitos que tiene.\n"
		"Objetivo: Indicar si el número ingresado es un número Armstrong.\n"
		"Por favor, ingrese un número entero no negativo."
	)
	def calcular():
		try:
			n = int(entry_n.get())
			if n < 0:
				raise ValueError
		except ValueError:
			messagebox.showerror("Error", "Ingrese un número entero no negativo.")
			return
		suma = sum(int(d)**len(str(n)) for d in str(n))
		if suma == n:
			messagebox.showinfo("Resultado", f"{n} es un número Armstrong.")
		else:
			messagebox.showinfo("Resultado", f"{n} no es un número Armstrong.")
		top.destroy()
	top = tk.Toplevel(root)
	top.title("Números Armstrong")
	tk.Label(top, text=context, justify="left", wraplength=350).pack(pady=10)
	frame = tk.Frame(top)
	frame.pack(pady=5)
	tk.Label(frame, text="Número:").grid(row=0, column=0, padx=5, pady=2)
	entry_n = tk.Entry(frame, width=10)
	entry_n.grid(row=0, column=1, padx=5, pady=2)
	tk.Button(top, text="Verificar", command=calcular).pack(pady=10)


def salir():
	root.destroy()

opciones = [
	("Algoritmo de Euclides (MCD)", euclides_mcd),
	("Criba de Eratóstenes", criba_eratostenes),
	("Ordenamiento por Selección", seleccion),
	("Búsqueda Binaria", busqueda_binaria),
	("Sucesión de Fibonacci (Iterativa)", fibonacci_iter),
	("Verificación de Palíndromos", es_palindromo),
	("Convertir Decimal a Binario", decimal_a_binario),
	("Números Armstrong", numeros_armstrong),
	("Salir", salir)
]


root = tk.Tk()
root.title("Algoritmos clásicos")
root.geometry("450x500")

titulo = tk.Label(root, text="Algoritmos clásicos", font=("Arial", 18, "bold"))
titulo.pack(pady=20)

texto_opciones = "\n".join([f"{i+1}. {nombre}" for i, (nombre, _) in enumerate(opciones)])
label_opciones = tk.Label(root, text=texto_opciones, font=("Arial", 12), justify="left")
label_opciones.pack(pady=10)

label_ingreso = tk.Label(root, text="Digite el número de la opción que desea ver:", font=("Arial", 12))
label_ingreso.pack(pady=10)

entrada_opcion = tk.Entry(root, font=("Arial", 12), width=5, justify="center")
entrada_opcion.pack(pady=5)

def ejecutar_opcion(event=None):
	valor = entrada_opcion.get()
	if not valor.isdigit():
		messagebox.showerror("Error", "Por favor, ingrese un número válido.")
		return
	num = int(valor)
	if 1 <= num <= len(opciones):
		opciones[num-1][1]()
		if num == 9:
			root.quit()
	else:
		messagebox.showerror("Error", "Opción fuera de rango.")

boton_ejecutar = tk.Button(root, text="Ejecutar", font=("Arial", 12), command=ejecutar_opcion)
boton_ejecutar.pack(pady=10)

entrada_opcion.bind('<Return>', ejecutar_opcion)

root.mainloop()
