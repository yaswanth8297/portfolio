document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') {
    const modalRoot = document.getElementById('project-modal-root');
    if (modalRoot && modalRoot.innerHTML.trim() !== '') {
      modalRoot.innerHTML = '';
      document.body.classList.remove('overflow-hidden');
    }
  }
});

document.body.addEventListener('htmx:afterSwap', (event) => {
  if (event.target && event.target.id === 'project-modal-root') {
    if (event.target.innerHTML.trim() !== '') {
      document.body.classList.add('overflow-hidden');
    } else {
      document.body.classList.remove('overflow-hidden');
    }
  }
});

window.closeProjectModal = function closeProjectModal() {
  const modalRoot = document.getElementById('project-modal-root');
  if (modalRoot) {
    modalRoot.innerHTML = '';
    document.body.classList.remove('overflow-hidden');
  }
};
