// Predstavitveni obrazec: vgrajena HTML validacija, brez pošiljanja in shranjevanja.
const obrazec = document.querySelector('#kontaktni-obrazec');
const obvestilo = document.querySelector('#obvestilo');
const gumb = document.querySelector('#preveri');

if (obrazec && obvestilo && gumb) {
  gumb.disabled = false;

  obrazec.addEventListener('submit', (dogodek) => {
    dogodek.preventDefault();
    // Dogodek submit se sproži šele po uspešni preverbi required in type="email".
    obvestilo.textContent = 'Vnos je veljaven. To je samo preizkus: sporočilo ni bilo poslano in podatki niso bili shranjeni.';
    obvestilo.hidden = false;
  });

  // Po spremembi podatkov prejšnja potrditev ne velja več.
  obrazec.addEventListener('input', () => {
    obvestilo.hidden = true;
    obvestilo.textContent = '';
  });
}
