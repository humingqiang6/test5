<template>
  <div id="app">
    <h1>Custom Vue Focus Directive Demo</h1>
    <form>
      <label for="input1">Input 1 (Normal):</label>
      <input type="text" id="input1" placeholder="I won't be focused automatically" />
      <br /><br />

      <label for="input2">Input 2 (With v-focus):</label>
      <input type="text" id="input2" v-focus placeholder="I will be focused on page load!" />
      <br /><br />

      <label for="input3">Input 3 (Normal):</label>
      <input type="text" id="input3" placeholder="I won't be focused either" />
    </form>
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  padding: 20px;
}
input {
  padding: 8px;
  font-size: 16px;
}
</style>