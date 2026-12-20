/* =========================================================
   Menú lateral del sistema de gestión: mostrar / ocultar en pantallas pequeñas
   ========================================================= */

document.addEventListener('DOMContentLoaded', () => {
  const sidebar = document.getElementById('sidebar');
  const toggle = document.getElementById('sidebarToggle');
  if (!sidebar || !toggle) return;

  toggle.addEventListener('click', () => {
    const abierto = sidebar.classList.toggle('show');
    toggle.setAttribute('aria-expanded', abierto);
  });
});
