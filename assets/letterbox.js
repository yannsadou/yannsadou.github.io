/* GitHub Pages serves the form. Formspree handles storage and delivery. */
(() => {
  'use strict';
  const form = document.querySelector('[data-letterbox]');
  if (!form) return;

  const id = String(window.YANN_LETTERBOX?.formId ?? '').trim();
  if (!/^[A-Za-z0-9]{6,32}$/.test(id)) return;
  const endpoint = 'https://formspree.io/f/' + id;
  const field = form.elements.message;
  const button = form.querySelector('button[type="submit"]');
  const status = form.querySelector('[data-letterbox-status]');
  const idle = form.querySelector('[data-letterbox-idle]');
  const privacy = form.querySelector('[data-letterbox-privacy]');
  let sending = false;
  form.action = endpoint;
  field.disabled = false;
  button.disabled = false;
  idle.hidden = true;
  privacy.hidden = false;

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (sending) return;
    const message = field.value.trim();
    if (!message || message.length > 1500) {
      status.dataset.state = 'error';
      status.textContent = 'Write a note of 1–1,500 characters.';
      field.focus();
      return;
    }
    const payload = new FormData(form);
    payload.set('message', message);
    sending = true;
    button.disabled = true;
    field.readOnly = true;
    form.setAttribute('aria-busy', 'true');
    status.dataset.state = 'sending';
    status.textContent = 'Posting your note…';
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 15000);
    try {
      const result = await fetch(endpoint, {
        method: 'POST',
        body: payload,
        headers: { Accept: 'application/json' },
        signal: controller.signal
      });
      // A transport success without the provider's JSON is not a confirmed post.
      const reply = await result.json().catch(() => null);
      if (!result.ok || !reply || reply.errors?.length || reply.ok === false) {
        status.dataset.state = 'error';
        status.textContent = result.status === 429
          ? 'The letterbox has received too many requests. Your note is still here.'
          : 'The letterbox could not confirm delivery. Your note is still here.';
        return;
      }
      form.reset();
      status.dataset.state = 'success';
      status.textContent = 'Posted. Thank you for leaving a note!';
    } catch {
      status.dataset.state = 'error';
      status.textContent = 'Delivery could not be confirmed. Your note is still here.';
    } finally {
      clearTimeout(timeout);
      sending = false;
      field.readOnly = false;
      button.disabled = false;
      form.removeAttribute('aria-busy');
    }
  });
})();
