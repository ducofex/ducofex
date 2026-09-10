document.addEventListener('DOMContentLoaded', () => {
    
    // 1. THEME TOGGLE LOGIC
    const themeToggleBtn = document.getElementById('theme-toggle');
    const htmlEl = document.documentElement;
    
    // Check saved theme
    const savedTheme = localStorage.getItem('ducofex-theme') || 'dark';
    if (savedTheme === 'light') {
        htmlEl.classList.add('light-theme');
    }

    themeToggleBtn.addEventListener('click', () => {
        htmlEl.classList.toggle('light-theme');
        const isLight = htmlEl.classList.contains('light-theme');
        localStorage.setItem('ducofex-theme', isLight ? 'light' : 'dark');
        
        // Update 3D scene background if needed
        if (scene) {
            scene.fog.color.setHex(isLight ? 0xF5F5F7 : 0x0a0a0a);
        }
    });

    // 2. LENIS SMOOTH SCROLL
    const lenis = new Lenis({
        duration: 1.2,
        easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
        smooth: true,
    });

    function raf(time) {
        lenis.raf(time);
        requestAnimationFrame(raf);
    }
    requestAnimationFrame(raf);

    // Sync Lenis with GSAP ScrollTrigger
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((time) => {
        lenis.raf(time * 1000);
    });
    gsap.ticker.lagSmoothing(0);

    // 3. ANIME.JS INITIAL REVEAL
    anime.timeline({
        easing: 'easeOutExpo',
    })
    .add({
        targets: '.anime-element',
        opacity: [0, 1],
        translateY: [20, 0],
        duration: 800,
        delay: 200
    })
    .add({
        targets: '.anime-title',
        opacity: [0, 1],
        translateY: [30, 0],
        duration: 1000,
    }, '-=600')
    .add({
        targets: '.anime-desc',
        opacity: [0, 1],
        translateY: [20, 0],
        duration: 800,
    }, '-=800')
    .add({
        targets: '.anime-btns',
        opacity: [0, 1],
        translateY: [20, 0],
        duration: 800,
    }, '-=600');

    // 4. GSAP SCROLL REVEALS
    const revealElements = document.querySelectorAll('.gs-reveal');
    revealElements.forEach((el) => {
        gsap.fromTo(el, 
            { autoAlpha: 0, y: 50 }, 
            { 
                autoAlpha: 1, 
                y: 0, 
                duration: 1, 
                ease: "power3.out",
                scrollTrigger: {
                    trigger: el,
                    start: "top 85%",
                    toggleActions: "play none none reverse"
                }
            }
        );
    });

    // 5. THREE.JS 3D SCENE SETUP
    const container = document.getElementById('canvas-container');
    const scene = new THREE.Scene();
    
    // Add Fog for depth matching the theme
    const isLightInit = htmlEl.classList.contains('light-theme');
    scene.fog = new THREE.FogExp2(isLightInit ? 0xF5F5F7 : 0x0a0a0a, 0.04);

    const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 100);
    // Initial camera position (will be controlled by GSAP)
    camera.position.set(0, 0, 10);

    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    // Tone mapping for realistic lighting
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.0;
    container.appendChild(renderer.domElement);

    // Lighting
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
    scene.add(ambientLight);
    
    const dirLight = new THREE.DirectionalLight(0xffffff, 2);
    dirLight.position.set(5, 10, 7);
    scene.add(dirLight);

    const fillLight = new THREE.DirectionalLight(0x4A72FF, 1.5); // Brand blue accent
    fillLight.position.set(-5, 0, -5);
    scene.add(fillLight);

    // Model Loading (Using a placeholder GLTF or fallback Geometry)
    let modelGroup = new THREE.Group();
    scene.add(modelGroup);

    // Fallback Geometries (In case GLTF fails or loads slow)
    // We create an abstract industrial machine-like structure
    const material = new THREE.MeshStandardMaterial({ 
        color: 0x888888, 
        metalness: 0.8, 
        roughness: 0.2,
        wireframe: false
    });
    
    const baseGeo = new THREE.BoxGeometry(2, 0.5, 2);
    const baseMesh = new THREE.Mesh(baseGeo, material);
    baseMesh.position.y = -1;
    modelGroup.add(baseMesh);

    const armGeo = new THREE.CylinderGeometry(0.2, 0.2, 3);
    const armMesh = new THREE.Mesh(armGeo, material);
    armMesh.position.set(0, 0.5, 0);
    modelGroup.add(armMesh);

    const headGeo = new THREE.BoxGeometry(0.8, 0.8, 0.8);
    const headMesh = new THREE.Mesh(headGeo, material);
    headMesh.position.set(0, 2, 0);
    modelGroup.add(headMesh);

    // Move model slightly to the right for desktop layout
    modelGroup.position.set(3, -0.5, 0);

    // Resize handler
    window.addEventListener('resize', () => {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
        
        // Adjust model position for mobile
        if(window.innerWidth < 991) {
            modelGroup.position.set(0, 2, 0);
            camera.position.z = 15;
        } else {
            modelGroup.position.set(3, -0.5, 0);
            camera.position.z = 10;
        }
    });
    // Trigger resize once to set initial state
    window.dispatchEvent(new Event('resize'));

    // Animation Loop for idle floating
    const clock = new THREE.Clock();
    function animate3D() {
        requestAnimationFrame(animate3D);
        const elapsedTime = clock.getElapsedTime();
        
        // Gentle idle floating
        modelGroup.position.y += Math.sin(elapsedTime * 2) * 0.002;
        
        renderer.render(scene, camera);
    }
    animate3D();

    // 6. GSAP SCROLL ANIMATION FOR 3D MODEL
    // As user scrolls, the model rotates and pieces move apart (Apple Mac Studio style disassembly effect)
    const tl = gsap.timeline({
        scrollTrigger: {
            trigger: "body",
            start: "top top",
            end: "bottom bottom",
            scrub: 1, // Smooth scrubbing
        }
    });

    // Rotate entire group
    tl.to(modelGroup.rotation, {
        y: Math.PI * 2,
        x: 0.5,
        ease: "none"
    }, 0);

    // Explode parts (Disassembly)
    tl.to(headMesh.position, {
        y: 4,
        ease: "none"
    }, 0);
    
    tl.to(baseMesh.position, {
        y: -3,
        ease: "none"
    }, 0);

    // Optional: If a real CAD GLTF is available, you would load it here:
    /*
    const loader = new THREE.GLTFLoader();
    // Replace with your real CAD .glb URL when ready
    loader.load('https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Models/master/2.0/GearboxAssy/glTF/GearboxAssy.gltf', function (gltf) {
        // Remove fallback
        modelGroup.remove(baseMesh);
        modelGroup.remove(armMesh);
        modelGroup.remove(headMesh);
        
        const cadModel = gltf.scene;
        // Scale and position adjustment based on the model
        cadModel.scale.set(0.1, 0.1, 0.1); 
        modelGroup.add(cadModel);
        
        // You can traverse cadModel.children and add them to the GSAP timeline to explode them individually
    }, undefined, function (error) {
        console.error('Error loading 3D model:', error);
    });
    */

});
