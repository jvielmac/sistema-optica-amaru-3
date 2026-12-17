/* =========================================================
   Mis solicitudes: filtro por estado (solo en el navegador)
   ========================================================= */

document.addEventListener('DOMContentLoaded', () => {
  const botones = document.querySelectorAll('[data-filtro]');

  botones.forEach(boton => {
    boton.addEventListener('click', () => {
      const filtro = boton.dataset.filtro;
      botones.forEach(b => {
        b.classList.toggle('active', b === boton);
        b.setAttribute('aria-pressed', b === boton);
      });
      let visibles = 0;
      document.querySelectorAll('#listaSolicitudes [data-estado]').forEach(tarjeta => {
        const estado = tarjeta.dataset.estado;
        const mostrar = filtro === 'todas'
          || (filtro === 'activas' && estado !== 'entregada' && estado !== 'garantia_rechazada')
          || estado === filtro;
        tarjeta.classList.toggle('d-none', !mostrar);
        if (mostrar) visibles++;
      });
      document.getElementById('sinResultados').classList.toggle('d-none', visibles > 0);
    });
  });
});
