<template>
  <div>
    <h2>组件内局部注册的 `v-focus` 指令</h2>
    <p>这个输入框使用了在本组件内局部注册的 `v-focus` 指令:</p>
    <input v-focus placeholder="我会自动聚焦" />
  </div>
</template>

<script>
export default {
  name: "FocusDirectiveExample",
  directives: {
    focus: {
      mounted(el) {
        el.focus();
      }
    }
  }
};
</script>

<style scoped>
div {
  margin-top: 20px;
  padding: 10px;
  border: 1px solid #ccc;
}
</style>