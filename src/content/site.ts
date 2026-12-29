/** Podatki, ki so v obeh jezikih enaki. Kar je še odprto, je zapisano v README.md. */
export const company = {
  brand: 'SinDa',
  legalName: 'Sinda, d. o. o.',
  street: 'Breznikova ulica 15',
  postcode: '1230',
  city: 'Domžale',
  email: 'info@sinda.si',
  /** ZAČASNO: vnesite številko, npr. '+386 1 234 56 78'. Dokler je null, stran kaže opozorilo. */
  phone: null as string | null,
  vatId: 'SI88416933',
  monthly: 30,
  yearly: 300,
};

/** Predpone ID za DDV v sistemu VIES (Grčija ima EL). */
export const viesCodes = [
  'AT', 'BE', 'BG', 'CY', 'CZ', 'DE', 'DK', 'EE', 'EL', 'ES', 'FI', 'FR', 'HR', 'HU',
  'IE', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'PL', 'PT', 'RO', 'SE', 'SI', 'SK',
];
