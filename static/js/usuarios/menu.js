/* =========================================================
   Menú lateral del sitio de clientes: mostrar / ocultar en pantallas pequeñas
   ========================================================= */

document.addEventListener('DOMContentLoaded', () => {
  const sidebar = document.getElementById('sidebar');
  const toggle = document.getElementById('sidebarToggle');
  const fondo = document.getElementById('sidebarFondo');
  if (!sidebar || !toggle || !fondo) return;

  function setMenu(abierto) {
    sidebar.classList.toggle('show', abierto);
    fondo.classList.toggle('show', abierto);
    toggle.setAttribute('aria-expanded', abierto);
  }

  toggle.addEventListener('click', () => setMenu(!sidebar.classList.contains('show')));
  fondo.addEventListener('click', () => setMenu(false));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
});
