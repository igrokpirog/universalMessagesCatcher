<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

// Реактивные переменные: когда они меняются, интерфейс обновляется сам
const messages = ref([])
const isConnected = ref(false)
let socket = null

// Функция подключения к нашему FastAPI WebSocket
const connectWebSocket = () => {
  socket = new WebSocket('ws://127.0.0.1:8000/ws')

  socket.onopen = () => {
    isConnected.value = true
    console.log('Подключено к серверу FastAPI!')
  }

  // Срабатывает каждый раз, когда FastAPI делает manager.broadcast(payload)
  socket.onmessage = (event) => {
    const data = JSON.parse(event.data)
    if (data.type === 'new_message') {
      // Добавляем новое сообщение в начало списка
      messages.value.unshift(data)
    }
  }

  socket.onclose = () => {
    isConnected.value = false
    console.log('Соединение разорвано')
  }
}

// Запускаем подключение, когда страница открылась
onMounted(() => {
  connectWebSocket()
})

// Закрываем соединение при уходе со страницы
onUnmounted(() => {
  if (socket) socket.close()
})
</script>

<template>
  <div class="container">
    <header class="header">
      <h1>Universal Messenger</h1>
      <span :class="['status', isConnected ? 'online' : 'offline']">
        {{ isConnected ? 'Подключено к серверу' : 'Нет связи с сервером' }}
      </span>
    </header>

    <main class="feed">
      <p v-if="messages.length === 0" class="empty">
        Ожидание новых сообщений из Telegram...
      </p>

      <!-- Цикл v-for работает точно так же, как for msg in messages в Python -->
      <div v-for="(msg, index) in messages" :key="index" class="card">
        <div class="card-header">
          <span class="sender">{{ msg.sender_name }}</span>
          <span class="badge">{{ msg.source }}</span>
        </div>
        <p class="text">{{ msg.text }}</p>
        <span class="time">{{ new Date(msg.date).toLocaleTimeString() }}</span>
      </div>
    </main>
  </div>
</template>

<style scoped>
.container {
  background: #ffffff;
  max-width: 650px;
  margin: 0 auto;
  padding: 20px;
  font-family: system-ui, -apple-system, sans-serif;
  color: #1f2937;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2px solid #e5e7eb;
  padding-bottom: 12px;
  margin-bottom: 20px;
}

.status {
  padding: 14px 10px;
  border-radius: 12px;
  font-size: 13px;
  font-weight: 600;
}
.online { background: #dcfce7; color: #166534; }
.offline { background: #fee2e2; color: #991b1b; }

.empty {
  text-align: center;
  color: #6b7280;
  margin-top: 40px;
}

.card {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1px;
}

.sender { font-weight: 700; font-size: 16px; }
.badge {
  background: #e0f2fe;
  color: #0369a1;
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 6px;
  text-transform: uppercase;
}

.text { margin: 6px 0; font-size: 15px; line-height: 1.4; }
.time { font-size: 12px; color: #9ca3af; }
</style>