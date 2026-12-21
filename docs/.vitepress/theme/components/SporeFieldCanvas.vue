<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const canvasRef = ref<HTMLCanvasElement | null>(null)

interface Node {
  x: number
  y: number
  vx: number
  vy: number
  r: number
  pulse: number
}

let rafId = 0
let resizeObserver: ResizeObserver | null = null

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  let width = 0
  let height = 0
  let dpr = Math.min(window.devicePixelRatio || 1, 2)
  let nodes: Node[] = []
  const mouse = { x: -9999, y: -9999, active: false }

  function initNodes() {
    const count = Math.max(32, Math.min(68, Math.floor((width * height) / 18000)))
    nodes = Array.from({ length: count }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      vx: (Math.random() - 0.5) * 0.28,
      vy: (Math.random() - 0.5) * 0.28,
      r: Math.random() * 1.4 + 0.7,
      pulse: Math.random() * Math.PI * 2
    }))
  }

  function resize() {
    if (!canvas) return
    const rect = canvas.getBoundingClientRect()
    width = rect.width
    height = rect.height
    dpr = Math.min(window.devicePixelRatio || 1, 2)
    canvas.width = Math.floor(width * dpr)
    canvas.height = Math.floor(height * dpr)
    ctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
    initNodes()
  }

  function onMouseMove(e: MouseEvent) {
    if (!canvas) return
    const rect = canvas.getBoundingClientRect()
    const x = e.clientX - rect.left
    const y = e.clientY - rect.top
    if (x >= 0 && x <= rect.width && y >= 0 && y <= rect.height) {
      mouse.x = x
      mouse.y = y
      mouse.active = true
    } else {
      mouse.active = false
    }
  }

  function onMouseLeave() {
    mouse.active = false
  }

  function draw() {
    if (!ctx) return
    ctx.clearRect(0, 0, width, height)

    // Subtle tactical dot-grid backdrop
    const grid = 36
    ctx.fillStyle = 'rgba(255, 255, 255, 0.045)'
    for (let gx = grid / 2; gx < width; gx += grid) {
      for (let gy = grid / 2; gy < height; gy += grid) {
        ctx.fillRect(gx, gy, 1, 1)
      }
    }

    const linkDist = 135
    const mouseDist = 175

    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i]
      if (!reducedMotion) {
        n.x += n.vx
        n.y += n.vy
        n.pulse += 0.018

        // Gentle mouse interaction
        if (mouse.active) {
          const dx = mouse.x - n.x
          const dy = mouse.y - n.y
          const d = Math.hypot(dx, dy)
          if (d < mouseDist && d > 12) {
            const force = ((mouseDist - d) / mouseDist) * 0.012
            n.vx += (dx / d) * force
            n.vy += (dy / d) * force
          }
        }

        // Dampen velocity to keep motion calm and restrained
        n.vx *= 0.992
        n.vy *= 0.992
        const speed = Math.hypot(n.vx, n.vy)
        if (speed < 0.08) {
          n.vx += (Math.random() - 0.5) * 0.02
          n.vy += (Math.random() - 0.5) * 0.02
        } else if (speed > 0.65) {
          n.vx = (n.vx / speed) * 0.65
          n.vy = (n.vy / speed) * 0.65
        }

        if (n.x < -10) n.x = width + 10
        if (n.x > width + 10) n.x = -10
        if (n.y < -10) n.y = height + 10
        if (n.y > height + 10) n.y = -10
      }

      // Connect nearby nodes
      for (let j = i + 1; j < nodes.length; j++) {
        const m = nodes[j]
        const dist = Math.hypot(n.x - m.x, n.y - m.y)
        if (dist < linkDist) {
          const alpha = (1 - dist / linkDist) * 0.14
          const nearMouse =
            mouse.active &&
            (Math.hypot(mouse.x - n.x, mouse.y - n.y) < mouseDist ||
              Math.hypot(mouse.x - m.x, mouse.y - m.y) < mouseDist)

          ctx.strokeStyle = nearMouse
            ? `rgba(225, 29, 72, ${Math.min(0.36, alpha * 2.4)})`
            : `rgba(255, 255, 255, ${alpha})`
          ctx.lineWidth = nearMouse ? 0.9 : 0.65
          ctx.beginPath()
          ctx.moveTo(n.x, n.y)
          ctx.lineTo(m.x, m.y)
          ctx.stroke()
        }
      }

      // Connect to mouse pointer cleanly
      if (mouse.active) {
        const md = Math.hypot(mouse.x - n.x, mouse.y - n.y)
        if (md < mouseDist) {
          const mAlpha = (1 - md / mouseDist) * 0.34
          ctx.strokeStyle = `rgba(244, 63, 94, ${mAlpha})`
          ctx.lineWidth = 0.8
          ctx.beginPath()
          ctx.moveTo(n.x, n.y)
          ctx.lineTo(mouse.x, mouse.y)
          ctx.stroke()
        }
      }

      // Draw crisp node dot
      const near = mouse.active && Math.hypot(mouse.x - n.x, mouse.y - n.y) < mouseDist
      const glow = 0.28 + Math.sin(n.pulse) * 0.14
      ctx.fillStyle = near ? 'rgba(244, 63, 94, 0.85)' : `rgba(255, 255, 255, ${glow})`
      ctx.beginPath()
      ctx.arc(n.x, n.y, near ? n.r * 1.35 : n.r, 0, Math.PI * 2)
      ctx.fill()
    }

    if (!reducedMotion) {
      rafId = requestAnimationFrame(draw)
    }
  }

  resize()
  draw()

  resizeObserver = new ResizeObserver(() => resize())
  resizeObserver.observe(canvas)
  window.addEventListener('mousemove', onMouseMove, { passive: true })
  window.addEventListener('mouseleave', onMouseLeave)

  onUnmounted(() => {
    cancelAnimationFrame(rafId)
    resizeObserver?.disconnect()
    window.removeEventListener('mousemove', onMouseMove)
    window.removeEventListener('mouseleave', onMouseLeave)
  })
})
</script>

<template>
  <canvas ref="canvasRef" class="spore-canvas" aria-hidden="true"></canvas>
</template>

<style scoped>
.spore-canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  display: block;
  pointer-events: none;
}
</style>
