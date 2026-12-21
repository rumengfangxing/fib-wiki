<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const canvasRef = ref<HTMLCanvasElement | null>(null)

interface SporeNode {
  x: number
  y: number
  vx: number
  vy: number
  size: number
  pulse: number
  kind: 'bone' | 'crimson' | 'moss'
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
  let nodes: SporeNode[] = []
  const mouse = { x: -9999, y: -9999, active: false }

  function initNodes() {
    const count = Math.max(36, Math.min(72, Math.floor((width * height) / 16500)))
    nodes = Array.from({ length: count }, (_, idx) => {
      const mod = idx % 10
      const kind: SporeNode['kind'] = mod < 3 ? 'moss' : mod < 6 ? 'crimson' : 'bone'
      return {
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.24,
        vy: kind === 'moss' ? -(Math.random() * 0.22 + 0.06) : (Math.random() - 0.5) * 0.24,
        size: kind === 'moss' ? (Math.random() > 0.5 ? 3 : 2) : 2,
        pulse: Math.random() * Math.PI * 2,
        kind
      }
    })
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

    // Crisp pixel dot-grid backdrop
    const grid = 32
    ctx.fillStyle = 'rgba(232, 227, 218, 0.042)'
    for (let gx = grid / 2; gx < width; gx += grid) {
      for (let gy = grid / 2; gy < height; gy += grid) {
        ctx.fillRect(Math.floor(gx), Math.floor(gy), 1, 1)
      }
    }

    const linkDist = 128
    const mouseDist = 170

    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i]
      if (!reducedMotion) {
        n.x += n.vx
        n.y += n.vy
        n.pulse += 0.02

        if (mouse.active) {
          const dx = mouse.x - n.x
          const dy = mouse.y - n.y
          const d = Math.hypot(dx, dy)
          if (d < mouseDist && d > 14) {
            const force = ((mouseDist - d) / mouseDist) * 0.011
            n.vx += (dx / d) * force
            n.vy += (dy / d) * force
          }
        }

        n.vx *= 0.992
        n.vy *= 0.992
        const speed = Math.hypot(n.vx, n.vy)
        if (speed < 0.07) {
          n.vx += (Math.random() - 0.5) * 0.018
          n.vy += n.kind === 'moss' ? -0.02 : (Math.random() - 0.5) * 0.018
        } else if (speed > 0.58) {
          n.vx = (n.vx / speed) * 0.58
          n.vy = (n.vy / speed) * 0.58
        }

        if (n.x < -10) n.x = width + 10
        if (n.x > width + 10) n.x = -10
        if (n.y < -10) n.y = height + 10
        if (n.y > height + 10) n.y = -10
      }

      // Connect nearby bone & crimson mycelial nodes
      if (n.kind !== 'moss') {
        for (let j = i + 1; j < nodes.length; j++) {
          const m = nodes[j]
          if (m.kind === 'moss') continue
          const dist = Math.hypot(n.x - m.x, n.y - m.y)
          if (dist < linkDist) {
            const alpha = (1 - dist / linkDist) * 0.15
            const nearMouse =
              mouse.active &&
              (Math.hypot(mouse.x - n.x, mouse.y - n.y) < mouseDist ||
                Math.hypot(mouse.x - m.x, mouse.y - m.y) < mouseDist)

            ctx.strokeStyle = nearMouse
              ? `rgba(212, 66, 78, ${Math.min(0.42, alpha * 2.6)})`
              : n.kind === 'crimson' || m.kind === 'crimson'
                ? `rgba(184, 50, 62, ${alpha * 1.15})`
                : `rgba(232, 227, 218, ${alpha * 0.85})`
            ctx.lineWidth = nearMouse ? 1 : 0.7
            ctx.beginPath()
            ctx.moveTo(n.x, n.y)
            ctx.lineTo(m.x, m.y)
            ctx.stroke()
          }
        }
      }

      // Mouse tether
      if (mouse.active) {
        const md = Math.hypot(mouse.x - n.x, mouse.y - n.y)
        if (md < mouseDist) {
          const mAlpha = (1 - md / mouseDist) * 0.32
          ctx.strokeStyle =
            n.kind === 'moss'
              ? `rgba(154, 184, 38, ${mAlpha})`
              : `rgba(212, 66, 78, ${mAlpha})`
          ctx.lineWidth = 0.8
          ctx.beginPath()
          ctx.moveTo(n.x, n.y)
          ctx.lineTo(mouse.x, mouse.y)
          ctx.stroke()
        }
      }

      // Crisp pixel-square spore particle (echoes logo pixel spores)
      const near = mouse.active && Math.hypot(mouse.x - n.x, mouse.y - n.y) < mouseDist
      const glow = 0.34 + Math.sin(n.pulse) * 0.2
      if (n.kind === 'moss') {
        ctx.fillStyle = near ? 'rgba(180, 212, 53, 0.95)' : `rgba(154, 184, 38, ${glow + 0.15})`
      } else if (n.kind === 'crimson') {
        ctx.fillStyle = near ? 'rgba(212, 66, 78, 0.92)' : `rgba(184, 50, 62, ${glow + 0.12})`
      } else {
        ctx.fillStyle = near ? 'rgba(232, 227, 218, 0.88)' : `rgba(232, 227, 218, ${glow})`
      }
      const s = near ? n.size + 1 : n.size
      ctx.fillRect(Math.round(n.x - s / 2), Math.round(n.y - s / 2), s, s)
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
