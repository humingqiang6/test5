<template>
  <div id="app">
    <h1>自定义指令 `v-focus` 示例</h1>
    <p>页面加载后，下面的输入框会自动获得焦点:</p>
    <input v-focus placeholder="我会自动聚焦" />
    <p>这是一个普通的输入框:</p>
    <input placeholder="我不会自动聚焦" />
    <FocusDirectiveExample />
  </div>
</template>

<script>
import FocusDirectiveExample from './components/FocusDirectiveExample.vue'

export default {
  name: 'App',
  components: {
    FocusDirectiveExample
  }
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
</style>