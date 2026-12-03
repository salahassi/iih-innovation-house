const menuToggle = document.querySelector('.menu-toggle');
const mobileMenu = document.getElementById('mobile-nav');
const companyMenu = document.querySelector('.menu-disclosure');
function closeMobileMenu() {
  mobileMenu.hidden = true;
  menuToggle.setAttribute('aria-expanded', 'false');
  menuToggle.setAttribute('aria-label', 'Open navigation');
}
menuToggle.addEventListener('click', () => {
  if (!mobileMenu.hidden) {
    closeMobileMenu();
    return;
  }
  mobileMenu.hidden = false;
  menuToggle.setAttribute('aria-expanded', 'true');
  menuToggle.setAttribute('aria-label', 'Close navigation');
});
document.addEventListener('click', event => {
  if (!companyMenu.contains(event.target)) companyMenu.open = false;
  if (!mobileMenu.contains(event.target) && !menuToggle.contains(event.target)) closeMobileMenu();
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (companyMenu.open) {
    companyMenu.open = false;
    companyMenu.querySelector('summary').focus();
  }
  if (!mobileMenu.hidden) {
    closeMobileMenu();
    menuToggle.focus();
  }
});
window.matchMedia('(min-width:901px)').addEventListener('change', event => {
  if (event.matches) closeMobileMenu();
});
const form = document.getElementById('lead-form');
if (form) {
  const dialog = document.getElementById('inquiry-dialog');
  const preview = document.getElementById('inquiry-message');
  const selected = new URLSearchParams(window.location.search).get('interest');
  const interests = new Set(['AI Strategy And Transformation','AI Solutions And Delivery','AI Platforms And Products','Orbit HR','Qiyas AI','Partnership']);
  const interest = interests.has(selected) ? selected : '';
  if (interest) {
    const label = document.createElement('p');
    label.className = 'form-help';
    label.textContent = 'Inquiry for ' + interest;
    form.prepend(label);
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    const fields = new FormData(form);
    const values = [['Business Need Or Challenge','need'],['Priority Owner','owner'],['Budget Allocated?','budget'],['Purchasing Horizon','horizon'],['How Success Will Be Measured','success']];
    for (const [, key] of values) {
      if (!String(fields.get(key) || '').trim()) {
        const input = form.elements.namedItem(key);
        input.setCustomValidity('Please include a response.');
        input.reportValidity();
        input.addEventListener('input', () => input.setCustomValidity(''), {once: true});
        return;
      }
    }
    const subject = interest === 'Partnership' ? 'IIH Partner Conversation' : 'IIH Qualification Call Request' + (interest ? ' — ' + interest : '');
    const message = [subject, 'I would like to arrange a qualification call with IIH.', ...values.map(([title,key]) => title + '\n' + String(fields.get(key)).trim())].join('\n\n');
    preview.textContent = message;
    document.getElementById('copy-result').textContent = '';
    document.getElementById('send-email').href = 'mailto:mohammad.kaddoura@iih.ai?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(message);
    document.getElementById('send-message').href = 'https://wa.me/962771001414?text=' + encodeURIComponent(message);
    dialog.showModal();
  });
  dialog.querySelector('.dialog-x').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  document.getElementById('copy-inquiry').addEventListener('click', async () => {
    const status = document.getElementById('copy-result');
    try {
      await navigator.clipboard.writeText(preview.textContent);
      status.textContent = 'Inquiry copied.';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(preview);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'The inquiry is selected. Use your device’s copy command.';
    }
  });
}
