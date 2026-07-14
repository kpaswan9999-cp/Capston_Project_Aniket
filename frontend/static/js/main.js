/**
 * Crime Rate & Safety Analysis — Shared Utilities
 * 3D canvas background + API configuration
 */

// ══════════════════════════════════════════════════════════
// API CONFIG — update BACKEND_URL after deploying to Render
// ══════════════════════════════════════════════════════════
const CONFIG = {
  // Local development
  BACKEND_URL: window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1"
    ? "http://127.0.0.1:5000"
        : "https://crime-analysis-api-wbg2.onrender.com", // update after Render deploy
};

// ══════════════════════════════════════════════════════════
// 3D ANIMATED CANVAS BACKGROUND
// ══════════════════════════════════════════════════════════
class CrimeVizCanvas {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    if (!this.canvas) return;
    this.ctx = this.canvas.getContext("2d");
    this.nodes = [];
    this.edges = [];
    this.mouse = { x: 0, y: 0 };
    this.frame = 0;
    this.resize();
    this.init();
    this.animate();
    window.addEventListener("resize", () => this.resize());
    document.addEventListener("mousemove", (e) => {
      this.mouse.x = e.clientX;
      this.mouse.y = e.clientY;
    });
  }

  resize() {
    if (!this.canvas) return;
    this.canvas.width  = window.innerWidth;
    this.canvas.height = window.innerHeight;
    this.W = this.canvas.width;
    this.H = this.canvas.height;
  }

  init() {
    this.nodes = [];
    const count = Math.floor((this.W * this.H) / 18000);
    const colors = ["#3B82F6", "#8B5CF6", "#06B6D4", "#EC4899", "#10B981"];
    for (let i = 0; i < count; i++) {
      this.nodes.push({
        x: Math.random() * this.W,
        y: Math.random() * this.H,
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        r: Math.random() * 2 + 1,
        color: colors[Math.floor(Math.random() * colors.length)],
        pulse: Math.random() * Math.PI * 2,
        pulseSpeed: 0.02 + Math.random() * 0.03,
      });
    }
  }

  drawGrid() {
    const ctx = this.ctx;
    const spacing = 80;
    ctx.strokeStyle = "rgba(59,130,246,0.04)";
    ctx.lineWidth = 1;
    for (let x = 0; x < this.W; x += spacing) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, this.H); ctx.stroke();
    }
    for (let y = 0; y < this.H; y += spacing) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(this.W, y); ctx.stroke();
    }
  }

  drawConnections() {
    const ctx = this.ctx;
    const maxDist = 160;
    for (let i = 0; i < this.nodes.length; i++) {
      for (let j = i + 1; j < this.nodes.length; j++) {
        const a = this.nodes[i];
        const b = this.nodes[j];
        const dx = a.x - b.x;
        const dy = a.y - b.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < maxDist) {
          const alpha = (1 - dist / maxDist) * 0.25;
          ctx.beginPath();
          ctx.strokeStyle = `rgba(59,130,246,${alpha})`;
          ctx.lineWidth = 0.5;
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(b.x, b.y);
          ctx.stroke();
        }
      }
    }
  }

  drawMouseAura() {
    const ctx = this.ctx;
    const r = 200;
    const grad = ctx.createRadialGradient(
      this.mouse.x, this.mouse.y, 0,
      this.mouse.x, this.mouse.y, r
    );
    grad.addColorStop(0, "rgba(59,130,246,0.06)");
    grad.addColorStop(1, "rgba(59,130,246,0)");
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(this.mouse.x, this.mouse.y, r, 0, Math.PI * 2);
    ctx.fill();
  }

  draw3DParticle(node) {
    const ctx = this.ctx;
    node.pulse += node.pulseSpeed;
    const scale = 1 + 0.3 * Math.sin(node.pulse);
    const r = node.r * scale;

    // Shadow / depth
    ctx.shadowColor = node.color;
    ctx.shadowBlur = 8 * scale;

    ctx.beginPath();
    const grad = ctx.createRadialGradient(
      node.x - r * 0.3, node.y - r * 0.3, 0,
      node.x, node.y, r * 1.5
    );
    grad.addColorStop(0, node.color + "FF");
    grad.addColorStop(0.6, node.color + "AA");
    grad.addColorStop(1, node.color + "00");
    ctx.fillStyle = grad;
    ctx.arc(node.x, node.y, r * 1.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
  }

  animate() {
    if (!this.canvas) return;
    const ctx = this.ctx;
    this.frame++;

    ctx.clearRect(0, 0, this.W, this.H);
    this.drawGrid();
    this.drawMouseAura();
    this.drawConnections();

    for (const node of this.nodes) {
      // Move
      node.x += node.vx;
      node.y += node.vy;
      // Bounce
      if (node.x < 0 || node.x > this.W) node.vx *= -1;
      if (node.y < 0 || node.y > this.H) node.vy *= -1;
      this.draw3DParticle(node);
    }

    // Draw rotating 3D rings (decorative)
    if (this.frame % 2 === 0) {
      const cx = this.W * 0.8, cy = this.H * 0.25;
      const t = this.frame * 0.005;
      for (let i = 0; i < 3; i++) {
        const rx = 80 + i * 30;
        const ry = rx * Math.abs(Math.sin(t + i));
        ctx.beginPath();
        ctx.ellipse(cx, cy, rx, ry, t + i * 0.8, 0, Math.PI * 2);
        ctx.strokeStyle = `rgba(139,92,246,${0.08 - i * 0.02})`;
        ctx.lineWidth = 1;
        ctx.stroke();
      }
    }

    requestAnimationFrame(() => this.animate());
  }
}

// ══════════════════════════════════════════════════════════
// NAV HIGHLIGHT
// ══════════════════════════════════════════════════════════
function highlightNav() {
  const current = window.location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav-link").forEach((link) => {
    const href = link.getAttribute("href") || "";
    if (href.includes(current) || (current === "index.html" && href === "/" )) {
      link.classList.add("active");
    }
  });
}

// ══════════════════════════════════════════════════════════
// INIT ON DOM READY
// ══════════════════════════════════════════════════════════
document.addEventListener("DOMContentLoaded", () => {
  new CrimeVizCanvas("canvas-bg");
  highlightNav();
});
