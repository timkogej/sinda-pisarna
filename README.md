# Virtualna pisarna SinDa

Samostojna statična stran (Astro) v italijanščini (`/`) in slovenščini (`/sl/`), s podstranjo za avtobusne prevoznike (`/autobus/`, `/sl/avtobusi/`). Pisava je Geist. Predvideni naslov: `pisarna.sinda.si`.

```bash
npm run dev      # razvoj, http://localhost:4330
npm run verify   # preverjanje tipov in gradnja v dist/
```

- `src/content/site.ts`: naslov, telefon, e-pošta, cena
- `src/content/it.ts`, `src/content/sl.ts`: besedila
- `src/sections/`: ena datoteka na razdelek
- `src/scripts/page.ts`: ime podjetja iz uvoda, animacija pošte, obrazec, meni
- `scripts/ovojnica.py`: izris ovojnic v Blenderju (`blender -b -P scripts/ovojnica.py -- <izhod.png> <velikost> <vzorci> [uvod|miza|ovojnica]`)

Obrazec nima strežnika: odpre obiskovalčev poštni program s pripravljenim sporočilom.

Astro je pripet na 7.3.8, ker novejše različice potrebujejo Node 22.22 ali novejši. Ob posodobitvi Noda posodobite tudi Astro, da odpravite opozorila `npm audit`.

## Potrditi z lastnikom pred objavo

- [ ] Telefon: `phone` v `site.ts` je prazen, stran kaže rumeno opozorilo.
- [ ] Cena: zdaj piše, da je DDV vključen. Ali to drži?
- [ ] Ali cena vključuje skeniranje in poštnino za preposlano pošto? Stran tega ne navaja.
- [ ] Trditev, da je sedež lahko na skoraj poljubnem naslovu (naj preveri računovodja ali pravnik).
- [ ] Trditev, da se strankam na internetu prikaže poslovna stavba (Googlova pravila za virtualne pisarne).
- [ ] Italijansko besedilo naj prebere materni govorec.
