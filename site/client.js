const zh = document.documentElement.lang === 'zh-CN';
for (const btn of document.querySelectorAll('.snippet button')) {
  const label = btn.textContent;
  let timer;
  btn.addEventListener('click', async () => {
    const code = btn.parentNode.querySelector('code');
    try {
      await navigator.clipboard.writeText(code.textContent);
      btn.textContent = zh ? '已复制' : 'Copied';
    } catch {
      const selection = getSelection();
      selection.selectAllChildren(code);
      btn.textContent = zh ? '请手动复制' : 'Copy selection';
    }
    clearTimeout(timer);
    timer = setTimeout(() => { btn.textContent = label; }, 2000);
  });
}
