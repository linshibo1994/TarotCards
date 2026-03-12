<script setup lang="ts">
// Footer component
</script>

<template>
  <footer class="w-full bg-[#0d1b2a] border-t border-[#d4af37]/20 py-8 px-4 mt-auto relative z-10">
    <div class="max-w-6xl mx-auto flex flex-col md:flex-row justify-between items-center text-center md:text-left">
      
      <!-- Brand & Copyright -->
      <div class="mb-4 md:mb-0">
        <h3 class="text-[#d4af37] font-bold text-lg mb-2">神秘塔罗</h3>
        <p class="text-[#f4e4bc]/60 text-sm">
          &copy; {{ new Date().getFullYear() }} 探索命运的指引
        </p>
      </div>

      <!-- Description -->
      <div class="max-w-md mb-4 md:mb-0">
        <p class="text-[#f4e4bc]/80 text-sm italic">
          "星辰指引方向，牌面揭示真理。在这里寻找内心的答案。"
        </p>
      </div>

      <!-- Social / Links -->
      <div class="flex space-x-4">
        <a href="#" class="text-[#f4e4bc]/60 hover:text-[#d4af37] transition-colors">条款</a>
        <a href="#" class="text-[#f4e4bc]/60 hover:text-[#d4af37] transition-colors">隐私</a>
        <a href="#" class="text-[#f4e4bc]/60 hover:text-[#d4af37] transition-colors">联系</a>
      </div>
    </div>
  </footer>
</template>
