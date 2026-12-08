from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates
from slowapi import Limiter
from slowapi.util import get_remote_address
import json
from pathlib import Path
import copy

from app.core.config import get_settings
from app.core.translations import TRANSLATIONS

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")
limiter = Limiter(key_func=get_remote_address)
settings = get_settings()


# Función para cargar artículos del blog (siempre desde disco, sin caché en memoria)
def load_posts():
    posts_file = Path("data/posts.json")
    if posts_file.exists():
        with open(posts_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


# FIX: Función auxiliar que NO muta el diccionario original
def prepare_post_for_display(post: dict, lang: str) -> dict:
    """Crea una copia del post con los campos traducidos según el idioma."""
    display = copy.deepcopy(post)
    if lang == "en":
        display["title"] = post.get("title_en", post.get("title", ""))
        display["excerpt"] = post.get("excerpt_en", post.get("excerpt", ""))
        display["content"] = post.get("content_en", post.get("content", ""))
    return display


def render_blog_index(request: Request, lang: str = "es"):
    posts = load_posts()
    posts_display = [prepare_post_for_display(p, lang) for p in posts]

    return templates.TemplateResponse(
        "blog/index.html",
        {
            "request": request,
            "lang": lang,
            "t": TRANSLATIONS.get(lang, TRANSLATIONS["es"]),
            "posts": posts_display
        },
    )


def render_blog_post(request: Request, slug: str, lang: str = "es"):
    posts = load_posts()
    post = next((p for p in posts if p["slug"] == slug), None)

    if not post:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")

    display_post = prepare_post_for_display(post, lang)

    related = [prepare_post_for_display(p, lang) for p in posts if p["slug"] != slug][:2]

    return templates.TemplateResponse(
        "blog/post.html",
        {
            "request": request,
            "lang": lang,
            "t": TRANSLATIONS.get(lang, TRANSLATIONS["es"]),
            "post": display_post,
            "related": related
        },
    )


# ============================================
# RUTAS EN ESPAÑOL
# ============================================
@router.get("/", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request, "whatsapp_phone": settings.WHATSAPP_PHONE,
        "lang": "es", "t": TRANSLATIONS["es"]
    })


@router.get("/blog", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def blog_index(request: Request):
    return render_blog_index(request, lang="es")


@router.get("/blog/{slug}", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def blog_post(request: Request, slug: str):
    return render_blog_post(request, slug, lang="es")


# ============================================
# RUTAS EN INGLÉS
# ============================================
@router.get("/en", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def read_root_en(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request, "whatsapp_phone": settings.WHATSAPP_PHONE,
        "lang": "en", "t": TRANSLATIONS["en"]
    })


@router.get("/en/blog", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def blog_index_en(request: Request):
    return render_blog_index(request, lang="en")


@router.get("/en/blog/{slug}", response_class=HTMLResponse)
@limiter.limit("60/minute")
async def blog_post_en(request: Request, slug: str):
    return render_blog_post(request, slug, lang="en")


# ============================================
# OTRAS RUTAS
# ============================================
# FIX CRÍTICO: Las rutas ES de privacidad y términos ahora pasan 'lang' y 't'
# (antes solo pasaban 'request', lo que causaba 't' is undefined en base.html)
@router.get("/privacidad", response_class=HTMLResponse)
@limiter.limit("30/minute")
async def privacy(request: Request):
    return templates.TemplateResponse("privacy.html", {
        "request": request,
        "lang": "es",
        "t": TRANSLATIONS["es"]
    })


@router.get("/terminos", response_class=HTMLResponse)
@limiter.limit("30/minute")
async def terms(request: Request):
    return templates.TemplateResponse("terms.html", {
        "request": request,
        "lang": "es",
        "t": TRANSLATIONS["es"]
    })


@router.get("/en/privacidad", response_class=HTMLResponse)
@limiter.limit("30/minute")
async def privacy_en(request: Request):
    return templates.TemplateResponse("privacy.html", {
        "request": request,
        "lang": "en",
        "t": TRANSLATIONS["en"]
    })


@router.get("/en/terminos", response_class=HTMLResponse)
@limiter.limit("30/minute")
async def terms_en(request: Request):
    return templates.TemplateResponse("terms.html", {
        "request": request,
        "lang": "en",
        "t": TRANSLATIONS["en"]
    })


@router.get("/sitemap.xml")
async def sitemap(request: Request):
    sitemap_path = Path("static/sitemap.xml")
    if sitemap_path.exists():
        with open(sitemap_path, "r", encoding="utf-8") as f:
            content = f.read()
        return Response(content=content, media_type="application/xml")
    raise HTTPException(status_code=404, detail="Sitemap no encontrado")


@router.get("/robots.txt")
async def robots(request: Request):
    robots_content = """User-agent: *
Allow: /

Sitemap: https://bellaico.com/sitemap.xml
"""
    return Response(content=robots_content, media_type="text/plain")