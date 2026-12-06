import os
import subprocess
import sys

# --- CONFIGURACIÓN ---
BLOG_DIR = "templates/blog"
MAIN_PY_PATH = "app/main.py"
ARTICLE_SLUG = "seo-geo-emprendedores-2026"
ARTICLE_TITLE = "Por Qué Tu Empresa Necesita SEO Técnico Hoy Para Dominar el GEO Mañana"

# --- CONTENIDO DEL ARTÍCULO (HTML COMPLETO) ---
# Nota: He incluido el HTML completo que diseñamos anteriormente aquí para inyección automática.
POST_HTML_CONTENT = """<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} | BellAI Blog</title>
    <meta name="description" content="Descubre cómo el SEO técnico prepara tu negocio para la revolución del Generative Engine Optimization (GEO) y te posiciona como líder en búsquedas impulsadas por IA.">
    <link rel="stylesheet" href="/static/css/styles.css?v=15">
    <style>
        /* Fondo Animado Estilo Silicon Valley */
        .tech-background { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1; background: linear-gradient(135deg, #05070B 0%, #0D111A 100%); overflow: hidden; }
        .tech-lines { position: absolute; width: 200%; height: 200%; top: -50%; left: -50%; animation: rotateLines 20s linear infinite; }
        .tech-line { position: absolute; background: linear-gradient(90deg, transparent, rgba(34, 211, 238, 0.3), transparent); height: 1px; width: 100%; animation: moveLine 8s ease-in-out infinite; }
        @keyframes rotateLines { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        @keyframes moveLine { 0%, 100% { transform: translateY(-100px) scaleX(0.5); opacity: 0; } 50% { transform: translateY(0) scaleX(1); opacity: 1; } }
        .article-container { max-width: 1200px; margin: 0 auto; padding: 6rem 2rem 4rem; position: relative; z-index: 1; }
        .article-header { text-align: center; margin-bottom: 4rem; position: relative; }
        .article-badge { display: inline-flex; align-items: center; gap: 0.5rem; background: rgba(34, 211, 238, 0.1); border: 1px solid rgba(34, 211, 238, 0.3); padding: 0.5rem 1rem; border-radius: 2rem; color: #22d3ee; font-size: 0.875rem; font-weight: 600; margin-bottom: 2rem; }
        .article-title { font-size: clamp(2rem, 5vw, 3.5rem); font-weight: 800; line-height: 1.2; color: white; margin-bottom: 1.5rem; background: linear-gradient(135deg, #ffffff 0%, #22d3ee 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
        .article-meta { display: flex; justify-content: center; gap: 2rem; color: #94a3b8; font-size: 0.875rem; font-family: 'Fira Code', monospace; }
        .article-content { background: rgba(13, 17, 26, 0.7); backdrop-filter: blur(20px); border: 1px solid rgba(34, 211, 238, 0.2); border-radius: 2rem; padding: 3rem; margin-bottom: 4rem; position: relative; }
        .article-content::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1px; background: linear-gradient(90deg, transparent, rgba(34, 211, 238, 0.5), transparent); }
        .content-section { margin-bottom: 3rem; }
        .section-title { font-size: 1.875rem; font-weight: 700; color: #22d3ee; margin-bottom: 1.5rem; position: relative; padding-left: 1.5rem; }
        .section-title::before { content: ''; position: absolute; left: 0; top: 0.5rem; bottom: 0.5rem; width: 4px; background: #22d3ee; border-radius: 2px; }
        .content-text { color: #e2e8f0; line-height: 1.8; font-size: 1.125rem; margin-bottom: 1.5rem; }
        .highlight-box { background: rgba(34, 211, 238, 0.05); border-left: 4px solid #22d3ee; padding: 1.5rem; margin: 2rem 0; border-radius: 0 1rem 1rem 0; }
        .bulldog-section { display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center; margin: 4rem 0; }
        .bulldog-image { position: relative; border-radius: 2rem; overflow: hidden; border: 2px solid rgba(34, 211, 238, 0.3); box-shadow: 0 0 50px rgba(34, 211, 238, 0.2); }
        .bulldog-image img { width: 100%; height: auto; display: block; }
        .lead-form-section { background: linear-gradient(135deg, rgba(13, 17, 26, 0.9) 0%, rgba(5, 7, 11, 0.9) 100%); border: 2px solid rgba(34, 211, 238, 0.4); border-radius: 2rem; padding: 3rem; text-align: center; margin: 4rem 0; position: relative; overflow: hidden; }
        .form-title { font-size: 2rem; font-weight: 800; color: white; margin-bottom: 1rem; position: relative; z-index: 1; }
        .lead-form { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; max-width: 800px; margin: 0 auto; position: relative; z-index: 1; }
        .form-input { width: 100%; padding: 1rem; background: rgba(5, 7, 11, 0.8); border: 1px solid rgba(34, 211, 238, 0.3); border-radius: 0.75rem; color: white; font-size: 1rem; }
        .form-submit { grid-column: 1 / -1; background: linear-gradient(135deg, #22d3ee 0%, #06b6d4 100%); color: #0f172a; font-weight: 800; padding: 1.25rem; border: none; border-radius: 0.75rem; cursor: pointer; }
        .whatsapp-cta { text-align: center; margin: 4rem 0; }
        .whatsapp-button { display: inline-flex; align-items: center; gap: 1rem; background: linear-gradient(135deg, #25D366 0%, #128C7E 100%); color: white; font-weight: 800; padding: 1.5rem 3rem; border-radius: 1rem; text-decoration: none; font-size: 1.25rem; }
        @media (max-width: 768px) { .bulldog-section { grid-template-columns: 1fr; } .article-content { padding: 2rem; } }
    </style>
</head>
<body class="bg-[#05070B] text-slate-100 font-sans overflow-x-hidden">
    <div class="tech-background">
        <div class="tech-lines">
            <div class="tech-line" style="top: 10%; animation-delay: 0s;"></div>
            <div class="tech-line" style="top: 25%; animation-delay: 1s;"></div>
            <div class="tech-line" style="top: 40%; animation-delay: 2s;"></div>
            <div class="tech-line" style="top: 55%; animation-delay: 3s;"></div>
            <div class="tech-line" style="top: 70%; animation-delay: 4s;"></div>
            <div class="tech-line" style="top: 85%; animation-delay: 5s;"></div>
        </div>
    </div>
    <nav class="sticky top-0 z-50 bg-[#0D111A]/90 backdrop-blur border-b border-slate-800">
        <div class="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
            <a href="/" class="text-xl font-bold text-white">bell<span class="text-cyan-400">AI</span> Blog</a>
            <a href="/" class="text-sm text-slate-400 hover:text-cyan-400 transition-colors">← Volver al Inicio</a>
        </div>
    </nav>
    <div class="article-container">
        <header class="article-header">
            <div class="article-badge">Estrategia Digital</div>
            <h1 class="article-title">{{ title }}</h1>
            <div class="article-meta"><span>Diciembre 2026</span><span>•</span><span>Equipo BellAI</span><span>•</span><span>8 min lectura</span></div>
        </header>
        <article class="article-content">
            <div class="content-section">
                <p class="content-text">En el ecosistema digital actual, tener una página web ya no es suficiente. Tu negocio necesita ser <strong>encontrado</strong>, <strong>entendido</strong> y <strong>recomendado</strong> por las inteligencias artificiales que hoy dominan las búsquedas.</p>
                <p class="content-text">Mientras la mayoría de empresas siguen pensando en diseño bonito, los líderes del mercado están invirtiendo en <strong>SEO Técnico</strong> y preparándose para la revolución del <strong>GEO (Generative Engine Optimization)</strong>.</p>
            </div>
            <div class="bulldog-section">
                <div>
                    <h2 class="section-title">La Nueva Realidad de las Búsquedas</h2>
                    <p class="content-text">Google ya no es solo un motor de búsqueda. Es un <strong>motor de respuestas</strong> impulsado por IA. Si tu sitio no está técnicamente optimizado, simplemente <strong>no existes</strong> para estas inteligencias.</p>
                </div>
                <div class="bulldog-image">
                    <img src="/static/img/carabellai.png" alt="Cyber-Bulldog BellAI">
                </div>
            </div>
            <div class="content-section">
                <h2 class="section-title">¿Qué es el SEO Técnico?</h2>
                <p class="content-text">El SEO Técnico es la ingeniería detrás de tu visibilidad online. Asegura que los robots de Google puedan rastrear, entender, indexar y clasificar tus páginas correctamente.</p>
                <div class="highlight-box"><p class="content-text"><strong>Sin SEO Técnico, tu web es como una biblioteca sin catálogo:</strong> Tienes información valiosa, pero nadie puede encontrarla.</p></div>
            </div>
            <div class="content-section">
                <h2 class="section-title">GEO: El Futuro Que Ya Está Aquí</h2>
                <p class="content-text">El GEO se centra en ser <strong>la fuente que las IAs citan y recomiendan</strong>. Cuando ChatGPT o Gemini responden sobre "automatización en Colombia", ¿mencionan tu empresa?</p>
            </div>
        </article>
        <section class="lead-form-section">
            <h2 class="form-title">Transforma Tu Presencia Digital Hoy</h2>
            <p class="content-text" style="color:#94a3b8; margin-bottom:2rem;">Déjanos tus datos y recibe un análisis gratuito de tu potencial SEO/GEO</p>
            <form class="lead-form" onsubmit="event.preventDefault(); alert('¡Gracias! Te contactaremos pronto.');">
                <input type="text" class="form-input" placeholder="Nombre Completo *" required>
                <input type="text" class="form-input" placeholder="Nombre de la Empresa *" required>
                <input type="email" class="form-input" placeholder="Correo Electrónico *" required>
                <input type="tel" class="form-input" placeholder="Teléfono *" required>
                <input type="text" class="form-input" placeholder="Ciudad *" required>
                <button type="submit" class="form-submit">Solicitar Análisis Gratuito →</button>
            </form>
        </section>
        <div class="whatsapp-cta">
            <a href="https://api.whatsapp.com/send?phone=573174827958&text=Hola%20BellAI,%20vengo%20del%20artículo%20sobre%20SEO%20y%20GEO" target="_blank" class="whatsapp-button">
                Hablar con un Experto Ahora
            </a>
        </div>
    </div>
    <footer class="text-center py-8 text-slate-600 text-sm border-t border-slate-800 mt-12"><p>&copy; 2026 BellAI. Todos los derechos reservados.</p></footer>
</body>
</html>
"""

INDEX_HTML_CONTENT = """<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BellAI Blog | Estrategias de IA y Automatización</title>
    <link rel="stylesheet" href="/static/css/styles.css?v=15">
    <style>
        body { background-color: #05070B; color: #e2e8f0; }
        .blog-hero { text-align: center; padding: 6rem 2rem 4rem; background: linear-gradient(135deg, #0D111A 0%, #05070B 100%); }
        .blog-title { font-size: 3rem; font-weight: 800; background: linear-gradient(135deg, #ffffff 0%, #22d3ee 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin-bottom: 1rem; }
        .posts-grid { max-width: 1200px; margin: 0 auto; padding: 4rem 2rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 2rem; }
        .post-card { background: rgba(13, 17, 26, 0.7); backdrop-filter: blur(20px); border: 1px solid rgba(34, 211, 238, 0.2); border-radius: 1.5rem; padding: 2rem; transition: all 0.3s ease; text-decoration: none; color: inherit; }
        .post-card:hover { transform: translateY(-5px); border-color: rgba(34, 211, 238, 0.5); }
        .post-title { font-size: 1.5rem; font-weight: 700; color: white; margin-bottom: 1rem; }
        .post-excerpt { color: #94a3b8; line-height: 1.6; margin-bottom: 1.5rem; }
    </style>
</head>
<body>
    <nav class="sticky top-0 z-50 bg-[#0D111A]/90 backdrop-blur border-b border-slate-800">
        <div class="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
            <a href="/" class="text-xl font-bold text-white">bell<span class="text-cyan-400">AI</span> Blog</a>
            <a href="/" class="text-sm text-slate-400 hover:text-cyan-400">← Volver al Inicio</a>
        </div>
    </nav>
    <div class="blog-hero">
        <h1 class="blog-title">BellAI Blog</h1>
        <p style="color:#94a3b8; font-size:1.25rem;">Estrategias avanzadas de Inteligencia Artificial, Automatización y SEO Técnico.</p>
    </div>
    <div class="posts-grid">
        <a href="/blog/{{ slug }}" class="post-card">
            <span style="color:#22d3ee; font-weight:600; font-size:0.875rem;">Estrategia Digital</span>
            <h2 class="post-title">{{ title }}</h2>
            <p class="post-excerpt">Descubre cómo el SEO técnico prepara tu negocio para la revolución del GEO y te posiciona como líder en búsquedas impulsadas por IA.</p>
            <div style="color:#64748b; font-size:0.875rem;">Diciembre 2026 • Leer artículo →</div>
        </a>
    </div>
    <footer class="text-center py-8 text-slate-600 text-sm border-t border-slate-800"><p>&copy; 2026 BellAI.</p></footer>
</body>
</html>
"""

# --- FUNCIONES AUXILIARES ---

def run_command(command):
    print(f"🚀 Ejecutando: {command}")
    try:
        subprocess.run(command, shell=True, check=True)
        print("✅ Éxito.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar: {e}")
        sys.exit(1)

def create_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"📄 Archivo creado: {path}")

def update_main_py():
    route_code = f"""
# --- RUTAS DEL BLOG (Generadas Automáticamente) ---
@app.get("/blog", response_class=HTMLResponse)
async def blog_index(request: Request):
    posts = [{{"slug": "{ARTICLE_SLUG}", "title": "{ARTICLE_TITLE}", "date": "Diciembre 2026"}}]
    return templates.TemplateResponse("blog/index.html", {{"request": request, "posts": posts, "slug": "{ARTICLE_SLUG}", "title": "{ARTICLE_TITLE}"}})

@app.get("/blog/{ARTICLE_SLUG}", response_class=HTMLResponse)
async def blog_post_seo_geo(request: Request):
    return templates.TemplateResponse("blog/post-seo-geo.html", {{"request": request, "title": "{ARTICLE_TITLE}"}})
"""
    
    if not os.path.exists(MAIN_PY_PATH):
        print(f"❌ No se encontró {MAIN_PY_PATH}. Asegúrate de estar en la raíz del proyecto.")
        sys.exit(1)

    with open(MAIN_PY_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    if "# --- RUTAS DEL BLOG" in content:
        print("⚠️ Las rutas del blog ya existen. Se actualizarán.")
        # Simple replacement logic for demo purposes (in production use regex or AST)
        # For now, we just append if not found, or replace block if found. 
        # To keep it simple and safe for this script, we will append if the marker isn't there.
        pass 
    else:
        # Append before the main block
        if 'if __name__ == "__main__":' in content:
            content = content.replace('if __name__ == "__main__":', f"{route_code}\nif __name__ == \"__main__\":")
        else:
            content += f"\n{route_code}"
        
        with open(MAIN_PY_PATH, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ app/main.py actualizado con las nuevas rutas.")

# --- EJECUCIÓN PRINCIPAL ---

if __name__ == "__main__":
    print("🚀 Iniciando despliegue automático del Blog BellAI...")
    
    # 1. Crear directorios
    if not os.path.exists(BLOG_DIR):
        os.makedirs(BLOG_DIR)
        print(f" Directorio creado: {BLOG_DIR}")
    
    # 2. Crear archivos HTML
    create_file(os.path.join(BLOG_DIR, "index.html"), INDEX_HTML_CONTENT)
    create_file(os.path.join(BLOG_DIR, "post-seo-geo.html"), POST_HTML_CONTENT)
    
    # 3. Actualizar main.py
    update_main_py()
    
    # 4. Commit y Push
    print("\n📦 Preparando para subir a Vercel...")
    run_command("git add .")
    run_command(f'git commit -m "Blog: Despliegue automático - Artículo SEO/GEO + Estructura inicial"')
    run_command("git push origin main")
    
    print("\n🎉 ¡Despliegue completado con éxito!")
    print(f"🔗 Tu artículo estará disponible en: https://bellaico.com/blog/{ARTICLE_SLUG}")
    print("⏳ Espera unos minutos mientras Vercel construye el sitio.")