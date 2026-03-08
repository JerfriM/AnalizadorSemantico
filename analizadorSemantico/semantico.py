import tkinter as tk
from tkinter import scrolledtext

# ==========================================
# 1. MOTOR SEMÁNTICO (Lógica basada en Aho)
# ==========================================
class TablaSimbolos:
    def __init__(self):
        self.simbolos = {}

    def declarar(self, nombre, tipo):
        if nombre in self.simbolos:
            return f"ERROR SEMÁNTICO: La variable '{nombre}' ya fue declarada."
        self.simbolos[nombre] = tipo
        return None

    def obtener_tipo(self, nombre):
        return self.simbolos.get(nombre)

class AnalizadorSemantico:
    def __init__(self):
        self.tabla = TablaSimbolos()
        self.resultados = []

    def analizar_codigo(self, texto):
        self.resultados = []
        lineas = texto.splitlines()
        
        for i, linea in enumerate(lineas, 1):
            linea = linea.strip()
            if not linea: continue
            
            # Limpiamos caracteres comunes de C/Java
            partes = linea.replace(";", "").replace("(", " ").replace(")", " ").split()
            
            # CASO A: Declaración (ej. int x)
            if partes[0] in ["int", "float"] and len(partes) == 2:
                error = self.tabla.declarar(partes[1], partes[0])
                if error:
                    self.resultados.append(f"Línea {i}: {error}")
                else:
                    self.resultados.append(f"Línea {i}: OK - Variable '{partes[1]}' declarada como {partes[0]}.")

            # CASO B: Asignación (ej. x = 10.5)
            elif len(partes) >= 3 and partes[1] == "=":
                nombre_var = partes[0]
                valor_crudo = partes[2]
                tipo_var_destino = self.tabla.obtener_tipo(nombre_var)

                if not tipo_var_destino:
                    self.resultados.append(f"Línea {i}: ERROR - '{nombre_var}' no ha sido declarada.")
                    continue

                # Identificar tipo del valor (Atributo Sintetizado)
                es_decimal = "." in valor_crudo
                tipo_dato_ingresado = "float" if es_decimal else "int"

                # Verificación de Tipos (Capítulo 5)
                if tipo_var_destino == "int" and tipo_dato_ingresado == "float":
                    self.resultados.append(f"Línea {i}: ERROR DE TIPO - No puedes asignar float ({valor_crudo}) a la variable int '{nombre_var}'.")
                else:
                    self.resultados.append(f"Línea {i}: OK - Asignación a '{nombre_var}' correcta.")
            
            else:
                self.resultados.append(f"Línea {i}: Error de sintaxis o formato no reconocido.")

        return self.resultados

# ==========================================
# 2. INTERFAZ GRÁFICA (GUI CORREGIDA)
# ==========================================
class AppCompilador:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador Semántico - Python & VS Code")
        self.root.geometry("700x550")
        self.root.configure(bg="#1e1e1e")

        # Título
        tk.Label(root, text="ANALIZADOR SEMÁNTICO", fg="#569cd6", bg="#1e1e1e", font=("Segoe UI", 14, "bold")).pack(pady=10)

        # Editor de Código (Vacío)
        tk.Label(root, text="Escribe tu código abajo:", fg="white", bg="#1e1e1e").pack()
        self.txt_codigo = scrolledtext.ScrolledText(root, width=80, height=12, font=("Consolas", 11), bg="#252526", fg="#d4d4d4", insertbackground="white")
        # CORRECCIÓN AQUÍ: de px=10 a padx=10
        self.txt_codigo.pack(pady=5, padx=10)

        # Botón
        self.btn_analizar = tk.Button(root, text="ANALIZAR SEMÁNTICA", command=self.ejecutar, 
                                      bg="#0e639c", fg="white", font=("Segoe UI", 10, "bold"), cursor="hand2")
        self.btn_analizar.pack(pady=10)

        # Consola de Salida (Vacía)
        tk.Label(root, text="Resultado del Análisis:", fg="white", bg="#1e1e1e").pack()
        self.txt_salida = scrolledtext.ScrolledText(root, width=80, height=10, font=("Consolas", 10), bg="#1e1e1e", fg="#b5cea8")
        # CORRECCIÓN AQUÍ: de px=10 a padx=10
        self.txt_salida.pack(pady=5, padx=10)

    def ejecutar(self):
        self.txt_salida.delete(1.0, tk.END)
        
        texto_fuente = self.txt_codigo.get(1.0, tk.END).strip()
        if not texto_fuente:
            self.txt_salida.insert(tk.END, "Error: El editor está vacío.")
            return

        # Creamos una nueva instancia por cada ejecución para limpiar la tabla de símbolos
        engine = AnalizadorSemantico()
        reporte = engine.analizar_codigo(texto_fuente)
        
        for linea_reporte in reporte:
            self.txt_salida.insert(tk.END, linea_reporte + "\n")

if __name__ == "__main__":
    ventana = tk.Tk()
    app = AppCompilador(ventana)
    ventana.mainloop()