from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates  # <--- IMPORTANTE PARA EL BLOG
from fastapi.responses import Response, HTMLResponse  # <--- IMPORTANTE: Agregado HTMLResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.core.config import get_settings
from app.core.lifespan import lifespan
from app.core.logging import configure_logging
from app.core.middleware import RequestIDMiddleware, SecurityHeadersMiddleware
from app.routers import pages, chat, leads, health
import os

# Configuración inicial
settings = get_settings()
configure_logging(debug=settings.APP_DEBUG)

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title=settings.APP_NAME,
    description="BellAI — AI & Tech Agency. Ecosistema de automatización cognitiva.",
    version="1.0.0",
    lifespan=lifespan,
    # En producción, deshabilitamos docs:
    docs_url=None if settings.APP_ENV == "production" else "/docs",
    redoc_url=None if settings.APP_ENV == "production" else "/redoc",
    openapi_url=None if settings.APP_ENV == "production" else "/openapi.json",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Middleware (orden importa: seguridad envolvente + request ID)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestIDMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Configuración de Templates (Necesario para el Blog)
templates = Jinja2Templates(directory="templates")

# Static files y Routers principales
app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(pages.router, tags=["pages"])
app.include_router(chat.router, tags=["chat"])
app.include_router(leads.router, tags=["leads"])
app.include_router(health.router, tags=["health"])

# --- RUTA SITEMAP.XML ---
@app.get("/sitemap.xml")
async def get_sitemap():
    """Sirve el archivo sitemap.xml para SEO."""
    sitemap_path = os.path.join(os.path.dirname(__file__), "..", "static", "sitemap.xml")
    
    try:
        with open(sitemap_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        return Response(
            content=content,
            media_type="application/xml",
            headers={"Content-Disposition": "inline; filename=sitemap.xml"}
        )
    except FileNotFoundError:
        return Response(
            content="<?xml version='1.0' encoding='UTF-8'?><error>Sitemap no encontrado</error>",
            status_code=404,
            media_type="application/xml"
        )

# --- RUTAS DEL BLOG (Generadas Automáticamente) ---
@app.get("/blog", response_class=HTMLResponse)
async def blog_index(request: Request):
    posts = [
        {
            "slug": "seo-geo-emprendedores-2026", 
            "title": "Por Qué Tu Empresa Necesita SEO Técnico Hoy Para Dominar el GEO Mañana", 
            "date": "Diciembre 2026",
            "category": "Estrategia Digital",
            "excerpt": "Descubre cómo el SEO técnico prepara tu negocio para la revolución del Generative Engine Optimization (GEO) y te posiciona como líder en búsquedas impulsadas por IA."
        }
    ]
    return templates.TemplateResponse(
        "blog/index.html", 
        {"request": request, "posts": posts}
    )

@app.get("/blog/seo-geo-emprendedores-2026", response_class=HTMLResponse)
async def blog_post_seo_geo(request: Request):
    return templates.TemplateResponse(
        "blog/post-seo-geo.html", 
        {"request": request, "title": "Por Qué Tu Empresa Necesita SEO Técnico Hoy Para Dominar el GEO Mañana"}
    )