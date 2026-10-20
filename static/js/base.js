/**
 * PORTFOLIO CLIENT ENGINE & 3D INTERACTION SCRIPT
 * Abdullah Noman - Full-Stack Developer & Software Engineer Portfolio
 */

document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    initThreeCanvas();
    initTypewriter();
    initScrollSpy();
    initTiltCards();
    initGitHubHeatmap();
    initContactForm();
    initResumeModal();
    initCursorSpotlight();
    initBackToTop();
    initMobileDrawer();
});

/* --------------------------------------------------------------------------
   1. Theme Management (Dark / Light)
   -------------------------------------------------------------------------- */
function initTheme() {
    const themeToggleBtn = document.getElementById('themeToggleBtn');
    const htmlEl = document.documentElement;
    const savedTheme = localStorage.getItem('noman_portfolio_theme') || localStorage.getItem('mim_portfolio_theme') || 'dark';

    htmlEl.setAttribute('data-theme', savedTheme);

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const current = htmlEl.getAttribute('data-theme');
            const next = current === 'dark' ? 'light' : 'dark';
            htmlEl.setAttribute('data-theme', next);
            localStorage.setItem('noman_portfolio_theme', next);
            showToast(`Switched to ${next} mode`);
        });
    }
}

/* --------------------------------------------------------------------------
   2. Three.js Interactive 3D Model Canvas
   -------------------------------------------------------------------------- */
function initThreeCanvas() {
    const container = document.getElementById('threeCanvasContainer');
    const canvas = document.getElementById('heroThreeCanvas');
    if (!container || !canvas || typeof THREE === 'undefined') return;

    // Scene, Camera, Renderer
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(45, container.clientWidth / container.clientHeight, 0.1, 1000);
    camera.position.z = 4.2;

    const renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    // Lighting
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.7);
    scene.add(ambientLight);

    const cyanLight = new THREE.PointLight(0x00f2fe, 3, 50);
    cyanLight.position.set(3, 3, 3);
    scene.add(cyanLight);

    const purpleLight = new THREE.PointLight(0x8b5cf6, 2.5, 50);
    purpleLight.position.set(-3, -2, 2);
    scene.add(purpleLight);

    // 3D Geometry: Futuristic Wireframe Icosahedron inside a Torus Knot Core
    const group = new THREE.Group();
    scene.add(group);

    // 1. Central Core Torus Knot
    const coreGeo = new THREE.TorusKnotGeometry(0.85, 0.25, 120, 16);
    const coreMat = new THREE.MeshStandardMaterial({
        color: 0x00f2fe,
        metalness: 0.85,
        roughness: 0.2,
        wireframe: false,
    });
    const coreMesh = new THREE.Mesh(coreGeo, coreMat);
    group.add(coreMesh);

    // 2. Outer Wireframe Cage (Icosahedron)
    const cageGeo = new THREE.IcosahedronGeometry(1.6, 1);
    const cageMat = new THREE.MeshBasicMaterial({
        color: 0x8b5cf6,
        wireframe: true,
        transparent: true,
        opacity: 0.35,
    });
    const cageMesh = new THREE.Mesh(cageGeo, cageMat);
    group.add(cageMesh);

    // 3. Orbiting Data Nodes (Particle Cloud)
    const particlesCount = 140;
    const positions = new Float32Array(particlesCount * 3);
    for (let i = 0; i < particlesCount * 3; i += 3) {
        positions[i] = (Math.random() - 0.5) * 5;
        positions[i + 1] = (Math.random() - 0.5) * 4;
        positions[i + 2] = (Math.random() - 0.5) * 4;
    }
    const particleGeo = new THREE.BufferGeometry();
    particleGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    const particleMat = new THREE.PointsMaterial({
        color: 0x38bdf8,
        size: 0.05,
        transparent: true,
        opacity: 0.75,
    });
    const particles = new THREE.Points(particleGeo, particleMat);
    group.add(particles);

    // Mouse Interaction
    let mouseX = 0;
    let mouseY = 0;
    let targetX = 0;
    let targetY = 0;
    let isDragging = false;
    let prevMouseX = 0;
    let prevMouseY = 0;

    container.addEventListener('mousemove', (e) => {
        const rect = container.getBoundingClientRect();
        mouseX = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        mouseY = -(((e.clientY - rect.top) / rect.height) * 2 - 1);
    });

    container.addEventListener('mousedown', (e) => {
        isDragging = true;
        prevMouseX = e.clientX;
        prevMouseY = e.clientY;
    });

    window.addEventListener('mouseup', () => {
        isDragging = false;
    });

    window.addEventListener('mousemove', (e) => {
        if (!isDragging) return;
        const deltaX = e.clientX - prevMouseX;
        const deltaY = e.clientY - prevMouseY;
        group.rotation.y += deltaX * 0.008;
        group.rotation.x += deltaY * 0.008;
        prevMouseX = e.clientX;
        prevMouseY = e.clientY;
    });

    // Handle Resize
    window.addEventListener('resize', () => {
        if (!container.clientWidth || !container.clientHeight) return;
        camera.aspect = container.clientWidth / container.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(container.clientWidth, container.clientHeight);
    });

    // Animation Loop
    let clock = new THREE.Clock();
    function animate() {
        requestAnimationFrame(animate);
        const elapsedTime = clock.getElapsedTime();

        // Smooth rotation
        if (!isDragging) {
            group.rotation.y += 0.007;
            group.rotation.x += 0.004;

            targetX = mouseX * 0.45;
            targetY = mouseY * 0.45;
            group.position.x += (targetX - group.position.x) * 0.05;
            group.position.y += (targetY - group.position.y) * 0.05;
        }

        cageMesh.rotation.y -= 0.003;
        particles.rotation.y += 0.002;

        renderer.render(scene, camera);
    }
    animate();
}

/* --------------------------------------------------------------------------
   3. Dynamic Typewriter Animation
   -------------------------------------------------------------------------- */
function initTypewriter() {
    const el = document.querySelector('.typewriter-text');
    if (!el) return;

    const phrases = [
        "Computer Science & Engineering Student",
        "Full-Stack Web Architect",
        "Django & React Developer",
        "Competitive Problem Solver",
    ];

    let phraseIdx = 0;
    let charIdx = 0;
    let isDeleting = false;
    let typingSpeed = 90;

    function typeLoop() {
        const currentPhrase = phrases[phraseIdx];

        if (isDeleting) {
            el.textContent = currentPhrase.substring(0, charIdx - 1);
            charIdx--;
            typingSpeed = 45;
        } else {
            el.textContent = currentPhrase.substring(0, charIdx + 1);
            charIdx++;
            typingSpeed = 90;
        }

        if (!isDeleting && charIdx === currentPhrase.length) {
            typingSpeed = 2000; // Pause at completion
            isDeleting = true;
        } else if (isDeleting && charIdx === 0) {
            isDeleting = false;
            phraseIdx = (phraseIdx + 1) % phrases.length;
            typingSpeed = 400; // Pause before new word
        }

        setTimeout(typeLoop, typingSpeed);
    }

    typeLoop();
}

/* --------------------------------------------------------------------------
   4. ScrollSpy & Left Floating Pill Navigation
   -------------------------------------------------------------------------- */
function initScrollSpy() {
    const navLinks = document.querySelectorAll('.nav-pill-link');
    const sections = document.querySelectorAll('section[id]');
    if (!navLinks.length || !sections.length) return;

    const observerOptions = {
        root: null,
        rootMargin: '-20% 0px -60% 0px',
        threshold: 0
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const currentId = entry.target.getAttribute('id');
                navLinks.forEach(link => {
                    if (link.getAttribute('data-section') === currentId) {
                        link.classList.add('active');
                    } else {
                        link.classList.remove('active');
                    }
                });
            }
        });
    }, observerOptions);

    sections.forEach(sec => observer.observe(sec));

    // Smooth scroll with offset
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const targetSec = document.querySelector(targetId);
            if (targetSec) {
                const navHeight = 70;
                const topPos = targetSec.getBoundingClientRect().top + window.pageYOffset - navHeight;
                window.scrollTo({
                    top: topPos,
                    behavior: 'smooth'
                });
            }
        });
    });
}

/* --------------------------------------------------------------------------
   5. 3D Tilt Hover Effect for Cards
   -------------------------------------------------------------------------- */
function initTiltCards() {
    const cards = document.querySelectorAll('.tilt-card');
    cards.forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = ((y - centerY) / centerY) * -7;
            const rotateY = ((x - centerX) / centerX) * 7;

            card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-4px)`;
        });

        card.addEventListener('mouseleave', () => {
            card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0px)';
        });
    });
}



/* --------------------------------------------------------------------------
   9. Simulated GitHub Activity Heatmap Grid
   -------------------------------------------------------------------------- */
function initGitHubHeatmap() {
    const grid = document.getElementById('gitHeatmapGrid');
    if (!grid) return;

    grid.innerHTML = '';
    const totalCells = 160;

    for (let i = 0; i < totalCells; i++) {
        const cell = document.createElement('div');
        cell.className = 'heat-cell';

        // Weight towards active days
        const rand = Math.random();
        let level = 0;
        if (rand > 0.75) level = 4;
        else if (rand > 0.55) level = 3;
        else if (rand > 0.35) level = 2;
        else if (rand > 0.15) level = 1;

        cell.classList.add(`lvl-${level}`);
        cell.title = `Activity level: ${level} contributions`;
        grid.appendChild(cell);
    }
}

/* --------------------------------------------------------------------------
   10. AJAX Contact Form Submission
   -------------------------------------------------------------------------- */
function initContactForm() {
    const form = document.getElementById('contactForm');
    const submitBtn = document.getElementById('contactSubmitBtn');
    const alertBox = document.getElementById('formAlert');
    if (!form || !submitBtn) return;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const btnText = submitBtn.querySelector('.btn-text');
        const spinner = submitBtn.querySelector('.btn-spinner');

        btnText.textContent = 'Sending...';
        if (spinner) spinner.style.display = 'inline-block';
        submitBtn.disabled = true;
        alertBox.style.display = 'none';

        const formData = new FormData(form);

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            });

            const result = await response.json();

            if (response.ok && result.status === 'success') {
                alertBox.className = 'form-feedback-alert success';
                alertBox.textContent = result.message;
                alertBox.style.display = 'block';
                form.reset();
                showToast('Message sent successfully!');
            } else {
                throw new Error(result.message || 'Error sending message. Please try again.');
            }
        } catch (err) {
            alertBox.className = 'form-feedback-alert error';
            alertBox.textContent = err.message || 'An error occurred. Please try again.';
            alertBox.style.display = 'block';
            showToast('Failed to send message');
        } finally {
            btnText.textContent = 'Send Message';
            if (spinner) spinner.style.display = 'none';
            submitBtn.disabled = false;
        }
    });
}

/* --------------------------------------------------------------------------
   11. Resume Preview Modal
   -------------------------------------------------------------------------- */
function initResumeModal() {
    const modal = document.getElementById('resumeModal');
    const openBtn = document.getElementById('btnOpenResumeModal');
    const closeBtn1 = document.getElementById('closeResumeModalBtn');
    const closeBtn2 = document.getElementById('closeResumeModalBtn2');

    if (!modal) return;

    function openModal() {
        modal.classList.add('show');
        document.body.style.overflow = 'hidden';
    }

    function closeModal() {
        modal.classList.remove('show');
        document.body.style.overflow = '';
    }

    if (openBtn) openBtn.addEventListener('click', openModal);
    if (closeBtn1) closeBtn1.addEventListener('click', closeModal);
    if (closeBtn2) closeBtn2.addEventListener('click', closeModal);

    modal.addEventListener('click', (e) => {
        if (e.target === modal) closeModal();
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal.classList.contains('show')) {
            closeModal();
        }
    });
}

/* --------------------------------------------------------------------------
   12. Cursor Spotlight Glow Effect
   -------------------------------------------------------------------------- */
function initCursorSpotlight() {
    const spotlight = document.getElementById('cursorSpotlight');
    if (!spotlight) return;

    window.addEventListener('mousemove', (e) => {
        spotlight.style.left = `${e.clientX}px`;
        spotlight.style.top = `${e.clientY}px`;
    });
}

/* --------------------------------------------------------------------------
   13. Floating Back to Top Button
   -------------------------------------------------------------------------- */
function initBackToTop() {
    const btn = document.getElementById('backToTopBtn');
    if (!btn) return;

    window.addEventListener('scroll', () => {
        if (window.pageYOffset > 400) {
            btn.classList.add('show');
        } else {
            btn.classList.remove('show');
        }
    });

    btn.addEventListener('click', () => {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

/* --------------------------------------------------------------------------
   14. Mobile Navigation Drawer
   -------------------------------------------------------------------------- */
function initMobileDrawer() {
    const mobileBtn = document.getElementById('mobileMenuBtn');
    const drawer = document.getElementById('mobileDrawer');
    const closeBtn = document.getElementById('closeDrawerBtn');
    const drawerLinks = document.querySelectorAll('.drawer-link');

    if (!mobileBtn || !drawer) return;

    mobileBtn.addEventListener('click', () => {
        drawer.classList.add('open');
    });

    if (closeBtn) {
        closeBtn.addEventListener('click', () => {
            drawer.classList.remove('open');
        });
    }

    drawerLinks.forEach(link => {
        link.addEventListener('click', () => {
            drawer.classList.remove('open');
        });
    });
}

/* --------------------------------------------------------------------------
   15. Toast Notification Utility
   -------------------------------------------------------------------------- */
function showToast(message) {
    const toast = document.getElementById('siteToast');
    const toastMsg = document.getElementById('toastMessage');
    if (!toast || !toastMsg) return;

    toastMsg.textContent = message;
    toast.classList.add('show');

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3200);
}
