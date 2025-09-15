<!-- /workspace/vue-directive-project/temp-project/src/App.vue -->
<script setup>
import { ref } from 'vue'

const inputText = ref('')
const showInput = ref(true)
</script>

<template>
  <div>
    <h1>Vue Custom Directive Demo</h1>
    <p>This is a demonstration of a custom 'v-focus' directive.</p>
    <div v-if="showInput">
      <label for="demo-input">Input box with custom focus directive:</label>
      <input id="demo-input" v-model="inputText" v-focus placeholder="I should be focused!">
    </div>
    <button @click="showInput = !showInput">Toggle Input</button>
    <p>Current text: {{ inputText }}</p>
  </div>
</template>

<style scoped>
#demo-input {
  padding: 8px;
  margin: 10px 0;
  display: block;
}
</style>