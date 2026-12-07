// Progress bar de lectura
window.addEventListener('scroll', () => {
    const bar = document.getElementById('readingProgress');
    if (!bar) return;
    const s = document.body.scrollTop || document.documentElement.scrollTop;
    const h = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const pct = (s / h) * 100;
    bar.style.setProperty('--progress', pct + '%');
});

// Efecto fade-in del título (Reemplaza el scramble buggy)
(function fadeInTitle() {
    const el = document.getElementById('articleTitle');
    if (!el) return;
    
    const finalText = el.getAttribute('data-text') || el.textContent;
    el.textContent = finalText;
    
    el.style.opacity = '0';
    el.style.transition = 'opacity 0.8s ease-in-out';
    void el.offsetWidth;
    el.style.opacity = '1';
})();