<script setup lang="ts">
import { RotateCcw, X } from '@lucide/vue'
import * as kontra from 'kontra'
import { computed, nextTick, onBeforeUnmount, shallowRef, useTemplateRef, watch } from 'vue'

const props = defineProps<{
  open: boolean
  blockLabels: string[]
}>()

const emit = defineEmits<{
  close: []
  complete: []
}>()

type GameState = 'idle' | 'playing' | 'won' | 'lost' | 'unsupported'

interface Rect {
  x: number
  y: number
  width: number
  height: number
}

interface Ball extends Rect {
  dx: number
  dy: number
}

interface Block extends Rect {
  active: boolean
  color: string
  label: string
}

const GAME_WIDTH = 900
const GAME_HEIGHT = 540
const PADDLE_WIDTH = 132
const PADDLE_HEIGHT = 14
const PADDLE_Y = GAME_HEIGHT - 46
const BALL_SIZE = 16
const BLOCK_COLS = 4
const BLOCK_HEIGHT = 42
const BLOCK_GAP = 12
const BLOCK_TOP = 82
const BLOCK_SIDE = 54
const BLOCK_COLORS = ['#38BDF8', '#22C55E', '#F59E0B', '#FB7185', '#A78BFA', '#42B883']
const MOVE_CODES = new Set(['ArrowLeft', 'ArrowRight', 'KeyA', 'KeyD'])

const canvasRef = useTemplateRef<HTMLCanvasElement>('gameCanvas')
const dialogRef = useTemplateRef<HTMLElement>('dialogPanel')

const score = shallowRef(0)
const lives = shallowRef(3)
const remainingBlocks = shallowRef(0)
const gameState = shallowRef<GameState>('idle')

const normalizedBlockLabels = computed(() => props.blockLabels.map((label) => label.trim()).filter(Boolean))
const blockLabelsAttribute = computed(() => normalizedBlockLabels.value.join(','))
const showGameMessage = computed(() => ['won', 'lost', 'unsupported'].includes(gameState.value))
const gameMessageTitle = computed(() => {
  if (gameState.value === 'won') {
    return 'Studio cleared'
  }
  if (gameState.value === 'lost') {
    return 'Signal lost'
  }
  if (gameState.value === 'unsupported') {
    return 'Canvas unavailable'
  }
  return ''
})
const gameMessageBody = computed(() => {
  if (gameState.value === 'won') {
    return 'Every block is down.'
  }
  if (gameState.value === 'lost') {
    return 'The banner fought back.'
  }
  if (gameState.value === 'unsupported') {
    return 'This browser cannot start the hidden game.'
  }
  return ''
})

let context: CanvasRenderingContext2D | null = null
let loop: ReturnType<typeof kontra.GameLoop> | null = null
let controlsBound = false
let completeEmitted = false
let paddle: Rect = createPaddle()
let ball: Ball = createBall()
let blocks: Block[] = []
const pressedCodes = new Set<string>()

watch(
  () => props.open,
  async (isOpen) => {
    if (!isOpen) {
      stopGame()
      return
    }

    await nextTick()
    startGame()
    dialogRef.value?.focus()
  },
  { flush: 'post', immediate: true },
)

watch(
  normalizedBlockLabels,
  () => {
    if (props.open) {
      resetGame()
    }
  },
)

onBeforeUnmount(() => {
  stopGame()
})

function startGame(): void {
  stopGame()
  const canvas = canvasRef.value
  if (!canvas) {
    return
  }

  try {
    context = kontra.init(canvas).context
  } catch {
    gameState.value = 'unsupported'
    return
  }

  if (!context) {
    gameState.value = 'unsupported'
    return
  }

  bindControls(canvas)
  resetGame()
  loop = kontra.GameLoop({
    context,
    fps: 60,
    update: updateGame,
    render: renderGame,
  })
  loop.start()
}

function stopGame(): void {
  loop?.stop()
  loop = null
  context = null
  unbindControls()
  pressedCodes.clear()
  gameState.value = 'idle'
}

function resetGame(): void {
  paddle = createPaddle()
  ball = createBall()
  blocks = createBlocks(normalizedBlockLabels.value)
  score.value = 0
  lives.value = 3
  remainingBlocks.value = blocks.length
  completeEmitted = false
  gameState.value = blocks.length > 0 ? 'playing' : 'won'
}

function restartGame(): void {
  if (!context) {
    startGame()
    return
  }

  resetGame()
}

function bindControls(canvas: HTMLCanvasElement): void {
  if (controlsBound) {
    return
  }

  window.addEventListener('keydown', handleKeydown)
  window.addEventListener('keyup', handleKeyup)
  canvas.addEventListener('pointerdown', handlePointerMove)
  canvas.addEventListener('pointermove', handlePointerMove)
  controlsBound = true
}

function unbindControls(): void {
  if (!controlsBound) {
    return
  }

  const canvas = canvasRef.value
  window.removeEventListener('keydown', handleKeydown)
  window.removeEventListener('keyup', handleKeyup)
  canvas?.removeEventListener('pointerdown', handlePointerMove)
  canvas?.removeEventListener('pointermove', handlePointerMove)
  controlsBound = false
}

function handleKeydown(event: KeyboardEvent): void {
  if (!props.open) {
    return
  }

  if (event.code === 'Escape') {
    emit('close')
    return
  }

  if (event.code === 'Space') {
    event.preventDefault()
    if (gameState.value !== 'playing') {
      restartGame()
    }
    return
  }

  if (MOVE_CODES.has(event.code)) {
    event.preventDefault()
    pressedCodes.add(event.code)
  }
}

function handleKeyup(event: KeyboardEvent): void {
  if (MOVE_CODES.has(event.code)) {
    event.preventDefault()
    pressedCodes.delete(event.code)
  }
}

function handlePointerMove(event: PointerEvent): void {
  const canvas = canvasRef.value
  if (!canvas || gameState.value !== 'playing') {
    return
  }

  const bounds = canvas.getBoundingClientRect()
  const pointerX = ((event.clientX - bounds.left) / bounds.width) * GAME_WIDTH
  centerPaddle(pointerX)
}

function updateGame(dt = 1 / 60): void {
  if (gameState.value !== 'playing') {
    return
  }

  const safeDt = Math.min(dt, 1 / 30)
  movePaddle(safeDt)
  moveBall(safeDt)
  collideWithWalls()
  collideWithPaddle()
  collideWithBlocks()
}

function movePaddle(dt: number): void {
  const direction = Number(pressedCodes.has('ArrowRight') || pressedCodes.has('KeyD'))
    - Number(pressedCodes.has('ArrowLeft') || pressedCodes.has('KeyA'))
  paddle.x = clamp(18, GAME_WIDTH - paddle.width - 18, paddle.x + direction * 560 * dt)
}

function moveBall(dt: number): void {
  ball.x += ball.dx * dt
  ball.y += ball.dy * dt
}

function collideWithWalls(): void {
  if (ball.x <= 0 || ball.x + ball.width >= GAME_WIDTH) {
    ball.x = clamp(0, GAME_WIDTH - ball.width, ball.x)
    ball.dx *= -1
  }

  if (ball.y <= 0) {
    ball.y = 0
    ball.dy = Math.abs(ball.dy)
  }

  if (ball.y > GAME_HEIGHT) {
    loseLife()
  }
}

function collideWithPaddle(): void {
  if (ball.dy <= 0 || !kontra.collides(ball, paddle)) {
    return
  }

  const paddleCenter = paddle.x + paddle.width / 2
  const ballCenter = ball.x + ball.width / 2
  const hitPosition = (ballCenter - paddleCenter) / (paddle.width / 2)
  ball.dx = hitPosition * 360
  ball.dy = -Math.max(260, Math.abs(ball.dy) + 10)
  ball.y = paddle.y - ball.height - 1
}

function collideWithBlocks(): void {
  for (const block of blocks) {
    if (!block.active || !kontra.collides(ball, block)) {
      continue
    }

    block.active = false
    score.value += 10
    remainingBlocks.value -= 1
    ball.dy *= -1

    if (remainingBlocks.value === 0) {
      gameState.value = 'won'
      if (!completeEmitted) {
        completeEmitted = true
        emit('complete')
      }
    }
    return
  }
}

function loseLife(): void {
  lives.value -= 1
  if (lives.value <= 0) {
    gameState.value = 'lost'
    return
  }

  ball = createBall()
}

function renderGame(): void {
  if (!context) {
    return
  }

  context.clearRect(0, 0, GAME_WIDTH, GAME_HEIGHT)
  drawBackdrop(context)
  blocks.forEach((block) => {
    if (block.active) {
      drawBlock(context as CanvasRenderingContext2D, block)
    }
  })
  drawPaddle(context, paddle)
  drawBall(context, ball)
}

function createPaddle(): Rect {
  return {
    x: GAME_WIDTH / 2 - PADDLE_WIDTH / 2,
    y: PADDLE_Y,
    width: PADDLE_WIDTH,
    height: PADDLE_HEIGHT,
  }
}

function createBall(): Ball {
  return {
    x: GAME_WIDTH / 2 - BALL_SIZE / 2,
    y: PADDLE_Y - 64,
    width: BALL_SIZE,
    height: BALL_SIZE,
    dx: 235,
    dy: -285,
  }
}

function createBlocks(labels: string[]): Block[] {
  const blockWidth = (GAME_WIDTH - BLOCK_SIDE * 2 - BLOCK_GAP * (BLOCK_COLS - 1)) / BLOCK_COLS
  return labels.map((label, index) => {
    const col = index % BLOCK_COLS
    const row = Math.floor(index / BLOCK_COLS)
    return {
      active: true,
      color: BLOCK_COLORS[index % BLOCK_COLORS.length],
      height: BLOCK_HEIGHT,
      label,
      width: blockWidth,
      x: BLOCK_SIDE + col * (blockWidth + BLOCK_GAP),
      y: BLOCK_TOP + row * (BLOCK_HEIGHT + BLOCK_GAP),
    }
  })
}

function centerPaddle(pointerX: number): void {
  paddle.x = clamp(18, GAME_WIDTH - paddle.width - 18, pointerX - paddle.width / 2)
}

function drawBackdrop(target: CanvasRenderingContext2D): void {
  const gradient = target.createLinearGradient(0, 0, GAME_WIDTH, GAME_HEIGHT)
  gradient.addColorStop(0, '#07111d')
  gradient.addColorStop(0.58, '#111827')
  gradient.addColorStop(1, '#030712')
  target.fillStyle = gradient
  target.fillRect(0, 0, GAME_WIDTH, GAME_HEIGHT)

  target.strokeStyle = 'rgba(125, 211, 252, 0.12)'
  target.lineWidth = 1
  for (let x = 0; x <= GAME_WIDTH; x += 36) {
    target.beginPath()
    target.moveTo(x, 0)
    target.lineTo(x, GAME_HEIGHT)
    target.stroke()
  }
  for (let y = 0; y <= GAME_HEIGHT; y += 36) {
    target.beginPath()
    target.moveTo(0, y)
    target.lineTo(GAME_WIDTH, y)
    target.stroke()
  }
}

function drawBlock(target: CanvasRenderingContext2D, block: Block): void {
  target.save()
  target.shadowColor = block.color
  target.shadowBlur = 18
  target.fillStyle = block.color
  drawRoundedRect(target, block.x, block.y, block.width, block.height, 8)
  target.fill()
  target.shadowBlur = 0
  target.fillStyle = '#020617'
  target.font = '900 14px Inter, ui-sans-serif, system-ui, sans-serif'
  target.textAlign = 'center'
  target.textBaseline = 'middle'
  target.fillText(block.label, block.x + block.width / 2, block.y + block.height / 2, block.width - 14)
  target.restore()
}

function drawPaddle(target: CanvasRenderingContext2D, targetPaddle: Rect): void {
  target.save()
  target.fillStyle = '#F8FAFC'
  target.shadowColor = '#38BDF8'
  target.shadowBlur = 22
  drawRoundedRect(target, targetPaddle.x, targetPaddle.y, targetPaddle.width, targetPaddle.height, 7)
  target.fill()
  target.restore()
}

function drawBall(target: CanvasRenderingContext2D, targetBall: Ball): void {
  target.save()
  target.fillStyle = '#F59E0B'
  target.shadowColor = '#F59E0B'
  target.shadowBlur = 18
  target.beginPath()
  target.arc(targetBall.x + targetBall.width / 2, targetBall.y + targetBall.height / 2, targetBall.width / 2, 0, Math.PI * 2)
  target.fill()
  target.restore()
}

function drawRoundedRect(
  target: CanvasRenderingContext2D,
  x: number,
  y: number,
  width: number,
  height: number,
  radius: number,
): void {
  target.beginPath()
  target.moveTo(x + radius, y)
  target.lineTo(x + width - radius, y)
  target.quadraticCurveTo(x + width, y, x + width, y + radius)
  target.lineTo(x + width, y + height - radius)
  target.quadraticCurveTo(x + width, y + height, x + width - radius, y + height)
  target.lineTo(x + radius, y + height)
  target.quadraticCurveTo(x, y + height, x, y + height - radius)
  target.lineTo(x, y + radius)
  target.quadraticCurveTo(x, y, x + radius, y)
  target.closePath()
}

function clamp(min: number, max: number, value: number): number {
  return Math.min(max, Math.max(min, value))
}
</script>

<template>
  <Transition name="secret-pong">
    <section
      v-if="open"
      ref="dialogPanel"
      aria-labelledby="secret-pong-title"
      aria-modal="true"
      class="secret-pong"
      role="dialog"
      tabindex="-1"
    >
      <div class="secret-pong__panel">
        <header class="secret-pong__header">
          <div class="secret-pong__title">
            <span class="secret-pong__kicker">Konami unlocked</span>
            <h2 id="secret-pong-title" class="secret-pong__heading">Pong Breakout</h2>
          </div>

          <dl class="secret-pong__stats">
            <div class="secret-pong__stat">
              <dt>Score</dt>
              <dd>{{ score }}</dd>
            </div>
            <div class="secret-pong__stat">
              <dt>Lives</dt>
              <dd>{{ lives }}</dd>
            </div>
            <div class="secret-pong__stat">
              <dt>Blocks</dt>
              <dd>{{ remainingBlocks }}</dd>
            </div>
          </dl>

          <VTooltip text="Close">
            <template #activator="{ props: tooltipProps }">
              <VBtn
                v-bind="tooltipProps"
                aria-label="Close Pong mode"
                icon
                variant="text"
                @click="emit('close')"
              >
                <X :size="20" aria-hidden="true" />
              </VBtn>
            </template>
          </VTooltip>
        </header>

        <div class="secret-pong__stage">
          <canvas
            ref="gameCanvas"
            aria-label="Hidden Pong Breakout game. Move the paddle with arrow keys, A, D, or pointer. Press Space to restart after a round."
            class="secret-pong__canvas"
            :data-block-labels="blockLabelsAttribute"
            height="540"
            width="900"
          />

          <div v-if="showGameMessage" class="secret-pong__message" aria-live="polite">
            <p class="secret-pong__message-title">{{ gameMessageTitle }}</p>
            <p class="secret-pong__message-body">{{ gameMessageBody }}</p>
            <VBtn color="primary" variant="flat" @click="restartGame">
              <RotateCcw :size="18" aria-hidden="true" />
              <span>Play again</span>
            </VBtn>
          </div>
        </div>
      </div>
    </section>
  </Transition>
</template>

<style scoped>
.secret-pong {
  position: fixed;
  z-index: 2600;
  inset: 0;
  display: grid;
  place-items: center;
  padding: 18px;
  background: rgba(2, 6, 23, 0.82);
  backdrop-filter: blur(16px);
}

.secret-pong__panel {
  display: grid;
  width: min(1040px, 100%);
  max-height: min(760px, calc(100vh - 36px));
  grid-template-rows: auto minmax(0, 1fr);
  gap: 14px;
  padding: 16px;
  overflow: hidden;
  color: #f8fafc;
  background:
    linear-gradient(135deg, rgba(56, 189, 248, 0.14), transparent 36%),
    linear-gradient(225deg, rgba(34, 197, 94, 0.12), transparent 34%),
    rgba(7, 11, 18, 0.96);
  border: 1px solid rgba(148, 163, 184, 0.24);
  border-radius: 8px;
  box-shadow: 0 34px 90px rgba(0, 0, 0, 0.5);
}

.secret-pong__header {
  display: flex;
  align-items: center;
  gap: 14px;
  min-width: 0;
}

.secret-pong__title {
  display: grid;
  min-width: 0;
  gap: 3px;
}

.secret-pong__kicker {
  color: #7dd3fc;
  font-size: 0.68rem;
  font-weight: 900;
  letter-spacing: 0;
  line-height: 1;
  text-transform: uppercase;
}

.secret-pong__heading {
  margin: 0;
  overflow: hidden;
  color: #f8fafc;
  font-size: 1.34rem;
  font-weight: 950;
  line-height: 1.08;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.secret-pong__stats {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 0 0 0 auto;
}

.secret-pong__stat {
  display: grid;
  min-width: 74px;
  gap: 1px;
  padding: 7px 10px;
  background: rgba(15, 23, 42, 0.66);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 8px;
}

.secret-pong__stat dt,
.secret-pong__stat dd {
  margin: 0;
}

.secret-pong__stat dt {
  color: #7dd3fc;
  font-size: 0.62rem;
  font-weight: 900;
  line-height: 1;
  text-transform: uppercase;
}

.secret-pong__stat dd {
  color: #e5e7eb;
  font-size: 0.85rem;
  font-weight: 900;
}

.secret-pong__stage {
  position: relative;
  display: grid;
  min-height: 0;
  place-items: center;
  overflow: hidden;
  background:
    linear-gradient(90deg, rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    #020617;
  background-size: 24px 24px, 24px 24px, auto;
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 8px;
}

.secret-pong__canvas {
  display: block;
  width: min(100%, 900px);
  max-height: calc(100vh - 190px);
  aspect-ratio: 5 / 3;
  border-radius: 8px;
}

.secret-pong__message {
  position: absolute;
  display: grid;
  justify-items: center;
  gap: 10px;
  min-width: min(320px, calc(100% - 32px));
  padding: 20px;
  text-align: center;
  background: rgba(2, 6, 23, 0.82);
  border: 1px solid rgba(148, 163, 184, 0.24);
  border-radius: 8px;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.45);
}

.secret-pong__message-title,
.secret-pong__message-body {
  margin: 0;
}

.secret-pong__message-title {
  color: #f8fafc;
  font-size: 1.12rem;
  font-weight: 950;
}

.secret-pong__message-body {
  color: #cbd5e1;
  font-size: 0.86rem;
  font-weight: 800;
}

.secret-pong-enter-active,
.secret-pong-leave-active {
  transition: opacity 0.18s ease;
}

.secret-pong-enter-from,
.secret-pong-leave-to {
  opacity: 0;
}

@media (max-width: 720px) {
  .secret-pong {
    padding: 10px;
  }

  .secret-pong__panel {
    max-height: calc(100vh - 20px);
    padding: 12px;
  }

  .secret-pong__header {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
  }

  .secret-pong__stats {
    grid-column: 1 / -1;
    order: 3;
    width: 100%;
    margin: 0;
  }

  .secret-pong__stat {
    min-width: 0;
    flex: 1 1 0;
  }

  .secret-pong__canvas {
    max-height: calc(100vh - 236px);
  }
}
</style>
