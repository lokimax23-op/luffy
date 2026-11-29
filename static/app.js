document.addEventListener('DOMContentLoaded', () => {
  const menu = document.querySelector('.menu-button, .menu');
  const sidebar = document.querySelector('.sidebar');
  if (menu && sidebar) menu.addEventListener('click', () => sidebar.classList.toggle('open'));

  document.querySelectorAll('.mobile-nav a').forEach((link) => {
    if (link.getAttribute('href') === window.location.pathname) link.classList.add('active');
  });

  document.querySelectorAll('.chip').forEach((chip) => {
    chip.addEventListener('click', () => {
      document.querySelectorAll('.chip').forEach((item) => item.classList.remove('active'));
      chip.classList.add('active');
    });
  });

  document.querySelectorAll('.action-button').forEach((button) => {
    button.addEventListener('mousedown', () => button.animate([
      { transform: 'scale(1)' }, { transform: 'scale(.92)' }, { transform: 'scale(1)' }
    ], { duration: 220 }));
  });
});
