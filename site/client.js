const zh = document.documentElement.lang === 'zh-CN';
const picker = document.querySelector('#agent');
const profile = document.querySelector('#profile');
const level = document.querySelector('#level');
const snippets = Array.from(document.querySelectorAll('.snippet'), box => {
  const code = box.querySelector('code');
  return {code, scenario: !!box.closest('#scenario'), source: code.textContent, type: box.querySelector('small').textContent};
});
function renderAgent() {
  const id = picker.value;
  const folder = picker.selectedOptions[0].dataset.folder;
  document.querySelector('#where').textContent = '~/' + folder;
  for (const {code, source, type, scenario} of snippets) {
    if (type === 'paths') continue;
    let text = source.replaceAll('.agents/skills', folder);
    if (scenario && profile && level) {
      text = text.replace('--profile web --level 2', '--profile ' + profile.value + ' --level ' + level.value);
    }
    if (id !== 'shared') {
      text = text.replace(/python3 (?:~\/SoSkills\/)?soskills\.py (install|list|update|uninstall|doctor)\b/g, '$& --agent ' + id);
    }
    if (type === 'prompt' && !['shared','codex'].includes(id)) {
      text = text.replace(/^\$([a-z0-9-]+)/, (_, name) =>
        id === 'claude' ? '/' + name : zh ? '请使用 '+name+' 技能。' : 'Use the '+name+' skill.');
    }
    code.textContent = text;
  }
  try { localStorage.setItem('soskills-agent', id); } catch {}
}
if (picker) {
  try {
    const saved = localStorage.getItem('soskills-agent');
    if (Array.from(picker.options).some(opt => opt.value === saved)) picker.value = saved;
  } catch {}
  profile?.addEventListener('change', renderAgent);
  level?.addEventListener('change', renderAgent);
  picker.addEventListener('change', renderAgent);
  renderAgent();
}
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
