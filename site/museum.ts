// The first small piece of the museum: the plain pages of the engine in the museum's own colours. The layouts of site/design.json are not built yet.
import { firstPiece } from '#engine/site/faith/museum.ts';

export default firstPiece({
  site: import.meta.dirname,
  sheet: ['fonts.css', 'colours.css', 'pages.css'],
  firstFonts: ['Gelasio', 'Reddit Sans'],
  themeColour: { dark: '#2A1533', light: '#EFE6F1' },
  nav: [
    ["/all/feast/", "Calendar"],
    ["/all/passage/", "Texts"],
    ["/all/tradition/", "Communities"],
    ["/all/place/", "Centres"],
    ["/all/", "All records"],
    ["/search/", "Search"],
  ],
});
