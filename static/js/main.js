// Navigation Interactions
const navLinks = document.querySelectorAll('nav a');
navLinks.forEach(link => {
    link.addEventListener('click', function() {
        navLinks.forEach(nav => nav.classList.remove('active'));
        this.classList.add('active');
    });
});

// Smooth Scrolling
const smoothScroll = (target, duration) => {
    const targetElement = document.querySelector(target);
    const targetPosition = targetElement.getBoundingClientRect().top;
    const startPosition = window.pageYOffset;
    const startTime = null;

    const ease = (t, b, c, d) => {
        t /= d / 2;
        if (t < 1) return c / 2 * t * t + b;
        t--;
        return -c / 2 * (t * (t - 2) - 1) + b;
    };

    const animation = currentTime => {
        if (!startTime) startTime = currentTime;
        const timeElapsed = currentTime - startTime;
        const run = ease(timeElapsed, startPosition, targetPosition, duration);
        window.scrollTo(0, run);
        if (timeElapsed < duration) requestAnimationFrame(animation);
    };

    requestAnimationFrame(animation);
};

// Example usage
// document.querySelector('.scroll-to').addEventListener('click', function() {
//     smoothScroll('#target-element', 1000);
// });

// Dynamic Content Loading
async function loadContent(url, containerSelector) {
    try {
        const response = await fetch(url);
        const data = await response.text();
        document.querySelector(containerSelector).innerHTML = data;
    } catch (error) {
        console.error('Error loading content:', error);
    }
}

// Example usage
// loadContent('/api/market-data', '#market-data-container');