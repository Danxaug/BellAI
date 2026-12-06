/**
 * Constellation Background — Canvas-based particle network
 * Paleta: cyan (#22d3ee) sobre negro (#05070B)
 * Efecto: puntos flotantes + líneas que se conectan por distancia + reacción al cursor
 */
(function() {
    const canvas = document.getElementById('constellation-canvas');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    let width, height;
    let particles = [];
    let mouse = { x: null, y: null, radius: 150 };
    
    // Configuración
    const config = {
        particleCount: 80,
        particleSpeed: 0.4,
        particleRadius: 2,
        connectionDistance: 120,
        mouseDistance: 150,
        color: '34, 211, 238' // cyan-400
    };
    
    // Ajustar cantidad según pantalla
    if (window.innerWidth < 768) {
        config.particleCount = 40;
        config.connectionDistance = 80;
    }
    
    function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
    }
    
    class Particle {
        constructor() {
            this.x = Math.random() * width;
            this.y = Math.random() * height;
            this.vx = (Math.random() - 0.5) * config.particleSpeed;
            this.vy = (Math.random() - 0.5) * config.particleSpeed;
            this.radius = config.particleRadius;
        }
        
        update() {
            this.x += this.vx;
            this.y += this.vy;
            
            // Rebotar en bordes
            if (this.x < 0 || this.x > width) this.vx = -this.vx;
            if (this.y < 0 || this.y > height) this.vy = -this.vy;
            
            // Reacción al cursor
            if (mouse.x !== null && mouse.y !== null) {
                const dx = mouse.x - this.x;
                const dy = mouse.y - this.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < config.mouseDistance) {
                    const force = (config.mouseDistance - distance) / config.mouseDistance;
                    this.vx += (dx / distance) * force * 0.02;
                    this.vy += (dy / distance) * force * 0.02;
                }
            }
            
            // Limitar velocidad
            const speed = Math.sqrt(this.vx * this.vx + this.vy * this.vy);
            if (speed > config.particleSpeed * 2) {
                this.vx = (this.vx / speed) * config.particleSpeed * 2;
                this.vy = (this.vy / speed) * config.particleSpeed * 2;
            }
        }
        
        draw() {
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${config.color}, 0.8)`;
            ctx.fill();
            
            // Glow
            ctx.shadowBlur = 8;
            ctx.shadowColor = `rgba(${config.color}, 0.6)`;
        }
    }
    
    function init() {
        resize();
        particles = [];
        for (let i = 0; i < config.particleCount; i++) {
            particles.push(new Particle());
        }
    }
    
    function connectParticles() {
        for (let i = 0; i < particles.length; i++) {
            for (let j = i + 1; j < particles.length; j++) {
                const dx = particles[i].x - particles[j].x;
                const dy = particles[i].y - particles[j].y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < config.connectionDistance) {
                    const opacity = 1 - (distance / config.connectionDistance);
                    ctx.beginPath();
                    ctx.moveTo(particles[i].x, particles[i].y);
                    ctx.lineTo(particles[j].x, particles[j].y);
                    ctx.strokeStyle = `rgba(${config.color}, ${opacity * 0.4})`;
                    ctx.lineWidth = 0.5;
                    ctx.stroke();
                }
            }
        }
    }
    
    function animate() {
        ctx.clearRect(0, 0, width, height);
        
        particles.forEach(p => {
            p.update();
            p.draw();
        });
        
        connectParticles();
        
        requestAnimationFrame(animate);
    }
    
    // Event listeners
    window.addEventListener('resize', () => {
        resize();
        init();
    });
    
    window.addEventListener('mousemove', (e) => {
        mouse.x = e.clientX;
        mouse.y = e.clientY;
    });
    
    window.addEventListener('mouseleave', () => {
        mouse.x = null;
        mouse.y = null;
    });
    
    // Iniciar
    init();
    animate();
})();