import os
from flask import Flask, render_template, jsonify, request

base_dir = os.path.abspath(os.path.dirname(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, "templates"),
    static_folder=os.path.join(base_dir, "static")
)

# Datos estructurados en Python
APP_DATA = {
    "profile": {
        "name": "Gonzalo Pérez",
        "tagline": "Y este soy yo",
        "role": "Desarrollador Full Stack & Diseñador de Software",
        "summary": "Frontend • Backend • Bases de Datos • Optimización Algorítmica",
        "github_user": "gonzaloap1",
        "github_url": "https://github.com/gonzaloap1",
        "email": "gonzaloaps3@gmail.com",
        "bio": (
            "Me apasiona resolver problemas y crear tecnología que funcione a la perfección. "
            "Disfruto cada parte del proceso: desde diseñar una interfaz limpia, interactiva y moderna "
            "en la que el usuario se sienta cómodo (Frontend), hasta construir servidores robustos y APIs "
            "eficientes (Backend) y organizar bases de datos estructuradas y veloces (Bases de Datos). "
            "Además, me apasiona aplicar la lógica matemática y los algoritmos para resolver retos complejos "
            "con elegancia y precisión técnica."
        )
    },
    "languages": [
        {"name": "Python", "level": "Avanzado", "category": "Backend & Algoritmos", "icon": "code-2", "color": "#3b82f6"},
        {"name": "JavaScript", "level": "Avanzado", "category": "Full Stack / Web", "icon": "file-code", "color": "#eab308"},
        {"name": "TypeScript", "level": "Intermedio / Avanzado", "category": "Frontend Tipado", "icon": "file-code-2", "color": "#38bdf8"},
        {"name": "C++", "level": "Intermedio", "category": "Alto Rendimiento & Lógica", "icon": "binary", "color": "#6366f1"},
        {"name": "Java", "level": "Intermedio", "category": "POO & Arquitectura", "icon": "coffee", "color": "#f97316"},
        {"name": "C#", "level": "Intermedio", "category": ".NET & Aplicaciones", "icon": "terminal", "color": "#a855f7"},
        {"name": "Ruby", "level": "Básico / Intermedio", "category": "Scripting & Backend", "icon": "gem", "color": "#ef4444"}
    ],
    "databases": [
        {"name": "PostgreSQL", "desc": "Consultas relacionales complejas, vistas y persistencia en producción.", "badge": "SQL Avanzado"},
        {"name": "MariaDB", "desc": "Administración de bases de datos relacionales de alta confiabilidad y rendimiento.", "badge": "RDBMS"},
        {"name": "phpMyAdmin / MySQL", "desc": "Gestión visual, diseño de esquemas, migraciones y optimización de índices.", "badge": "Gestión SQL"},
        {"name": "Supabase", "desc": "Postgres administrado en la nube con funciones y sincronización en tiempo real.", "badge": "Cloud DB"},
        {"name": "SQLite", "desc": "Bases de datos embebidas ligeras para desarrollo y microservicios locales.", "badge": "Embebido"}
    ],
    "projects": [
        {
            "id": "calculadora-lineal",
            "title": "Calculadora de Programación Lineal",
            "tagline": "Motor de optimización matemática y solver Simplex en Python/Flask",
            "category": "Backend & Math",
            "repo_name": "calculadora-programacion-lineal",
            "github_url": "https://github.com/gonzaloap1/calculadora-programacion-lineal",
            "badge_color": "indigo",
            "description": (
                "Aplicación web para la resolución interactiva de optimización lineal mediante "
                "Método Gráfico (2 variables), Simplex Primal y Método de las Dos Fases. "
                "Con diseño Cyberpunk Dark Glassmorphism, muestra iteraciones paso a paso, "
                "variables de holgura y matrices, además de contar con suite de pruebas unitarias (`test_solver.py`)."
            ),
            "tech_stack": ["Python", "Flask", "Método Simplex", "Dos Fases", "Cyberpunk Glassmorphism", "Vercel"],
            "highlights": [
                "Implementación pura de algoritmos de optimización matemática",
                "Cálculo interactivo paso a paso con matrices de coeficientes",
                "Interfaz visual moderna con dark glassmorphism",
                "Arquitectura testeada con suite de pruebas automáticas"
            ]
        },
        {
            "id": "sistema-panaderia",
            "title": "Sistema Integral de Gestión de Panadería",
            "tagline": "Plataforma comercial y de inventario con persistencia dual",
            "category": "Full Stack",
            "repo_name": "sistema-panaderia",
            "github_url": "https://github.com/gonzaloap1/sistema-panaderia",
            "badge_color": "emerald",
            "description": (
                "Sistema web comercial y de inventario para panaderías y confiterías. Desarrollado con "
                "arquitectura híbrida de bases de datos: SQLite para pruebas locales y PostgreSQL en Supabase "
                "para despliegue productivo. Integra generación automática de tickets y recibos gráficos con Pillow."
            ),
            "tech_stack": ["Python", "Flask", "PostgreSQL", "Supabase", "SQLite", "Pillow", "HTML5/CSS3"],
            "highlights": [
                "Conexión de base de datos híbrida (PostgreSQL / SQLite)",
                "Generación y exportación de tickets de venta con Pillow",
                "Gestión de órdenes, inventario y productos",
                "Desarrollado para alta disponibilidad y fácil mantenimiento"
            ]
        },
        {
            "id": "matriz-pedidos",
            "title": "Matriz de Pedidos App (SPA)",
            "tagline": "Single Page Application moderna en React 18 con Supabase",
            "category": "Frontend & Cloud",
            "repo_name": "matriz-pedidos-app",
            "github_url": "https://github.com/gonzaloap1/matriz-pedidos-app",
            "badge_color": "cyan",
            "description": (
                "Aplicación SPA reactiva para el control matricial de pedidos. Construida con "
                "React 18 y empaquetada con Vite para máxima velocidad. Sincronizada directamente "
                "con Supabase en la nube para persistencia en tiempo real, con diseño estilizado y microinteracciones."
            ),
            "tech_stack": ["React 18", "Vite", "JavaScript ES6+", "Supabase JS", "Lucide React", "Canvas Confetti"],
            "highlights": [
                "Control de estado reactivo y renderizado instantáneo",
                "Conexión directa en la nube con Supabase JS Client",
                "Microinteracciones con iconos modernos y animaciones dinámicas",
                "Componentes modulares y código limpio"
            ]
        },
        {
            "id": "calculo-numerico",
            "title": "Suite de Algoritmos de Cálculo Numérico",
            "tagline": "Implementación de métodos matemáticos y aproximación numérica",
            "category": "Algoritmos & Math",
            "repo_name": "Calculo-numerico-Gonzalo-Perez-CI-30729069",
            "github_url": "https://github.com/gonzaloap1/Calculo-numerico-Gonzalo-Perez-CI-30729069",
            "badge_color": "amber",
            "description": (
                "Colección de algoritmos numéricos en Python puro para la aproximación de raíces en ecuaciones "
                "no lineales e integración numérica: Métodos de Bisección, Newton-Raphson con cálculo analítico "
                "de derivadas, y aproximación integral por Sumas de Riemann."
            ),
            "tech_stack": ["Python", "Cálculo Numérico", "Newton-Raphson", "Bisección", "Sumas de Riemann"],
            "highlights": [
                "Algoritmos de convergencia iterativa de alta precisión",
                "Control estricto de tolerancias de error numérico",
                "Código modular y enfocado en ciencias de la computación"
            ]
        }
    ]
}

@app.route("/")
def index():
    return render_template("index.html", data=APP_DATA)

@app.route("/api/projects")
def get_projects():
    return jsonify(APP_DATA["projects"])

@app.route("/api/profile")
def get_profile():
    return jsonify(APP_DATA["profile"])

@app.route("/api/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "Amigo")
    return jsonify({
        "status": "success",
        "message": f"¡Gracias {name}! Tu mensaje ha sido recibido con éxito."
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🚀 Gonzalo Pérez - Servidor ejecutándose en: http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)
